/* ==========================================================================
   NOVA CORPORATE — music (the button next to EN / FR)
   - Never starts by itself: only a click on the button turns it on.
   - It goes on from page to page, where it was, until it is turned off
     or the tab is closed. It pauses while you are in another tab or app.
   - Before a voice speaks it goes down softly, then comes back up after it.
     The passage to a pole says so with "nova:voice" events (js/poles.js);
     the eye needs nothing, the music simply stays low until the site opens.
   ========================================================================== */
(function () {
  'use strict';
  var SRC = '/audio/made-in-black-and-white.mp3?v=20261230a';
  var KEY = 'nova-music';
  var LOW = 0.3;           // under a voice (heard as LOW * LOW, about -21 dB)

  var root = document.documentElement;
  var audio = null, ctx = null, gain = null;
  var on = false;          // what the visitor wants
  var playing = false;     // what is really heard
  var away = false, leaving = false, waiting = false;
  var intro = false, voice = false;
  var at = 0;              // where to pick the piece up, in seconds

  /* ------------------------------------------------ memory, for this tab */
  function read() { try { return JSON.parse(sessionStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() {
    if (audio && audio.currentTime) at = audio.currentTime;
    try { sessionStorage.setItem(KEY, JSON.stringify({ on: on, t: at })); } catch (e) {}
  }

  /* ---------------------------------------------------------------- sound */
  function make() {
    if (audio) return;
    audio = new Audio();
    audio.loop = true;
    audio.preload = 'auto';
    audio.src = SRC;
    audio.addEventListener('loadedmetadata', function () { if (at && at < audio.duration) audio.currentTime = at; });
    audio.addEventListener('timeupdate', function () { if (playing && !leaving) save(); });
    // iPhone and iPad ignore the volume of a sound: there it goes through a gain
    audio.volume = 0.5;
    if (audio.volume !== 0.5) {
      try {
        ctx = new (window.AudioContext || window.webkitAudioContext)();
        gain = ctx.createGain();
        ctx.createMediaElementSource(audio).connect(gain);
        gain.connect(ctx.destination);
      } catch (e) { ctx = gain = null; }
    }
    apply();
  }

  var level = 0, timer = 0;
  function apply() {
    var v = level * level;
    if (gain) gain.gain.value = v; else if (audio) audio.volume = v;
  }
  // glide to a level in ms, slowly at both ends
  function glide(to, ms, done) {
    clearInterval(timer);
    var from = level, t0 = performance.now();
    var step = function () {
      var k = ms > 0 ? Math.min(1, (performance.now() - t0) / ms) : 1;
      level = from + (to - from) * k * k * (3 - 2 * k);
      apply();
      if (k === 1) { clearInterval(timer); if (done) done(); }
    };
    timer = setInterval(step, 30);
    step();
  }
  function wanted() { return intro || voice ? LOW : 1; }

  function start(ms) {
    make();
    if (ctx && ctx.state !== 'running') ctx.resume();
    var ok = function () {
      if (!on || away || leaving) return;
      playing = true; waiting = false;
      paint();
      glide(wanted(), ms);
    };
    var p = audio.play();
    if (!p || !p.then) return ok();
    p.then(ok, function (e) {
      // a browser that wants a gesture first: pick it up at the next click or key
      if (e && e.name === 'NotAllowedError') { waiting = true; playing = false; paint(); }
    });
  }
  function hush(ms) {
    glide(0, ms, function () { if (audio) audio.pause(); });
    playing = false;
  }
  function resettle(ms) { if (playing && !away) glide(wanted(), ms); }

  ['click', 'touchend', 'keydown'].forEach(function (type) {
    document.addEventListener(type, function (e) {
      if (!waiting || !on || (e.target.closest && e.target.closest('.hd-music'))) return;
      start(1600);
    }, true);
  });

  /* --------------------------------------------------------------- button */
  function paint() {
    var lit = on && !waiting, fr = root.lang === 'fr';
    root.classList.toggle('music-on', lit);
    document.querySelectorAll('.hd-music').forEach(function (b) {
      b.setAttribute('aria-pressed', lit ? 'true' : 'false');
      b.setAttribute('aria-label', fr ? 'Musique' : 'Music');
      b.title = (lit ? (fr ? 'Couper le son' : 'Turn the sound off') : (fr ? 'Lancer le son' : 'Play the music')) + ' (made in black and white)';
    });
  }
  document.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('.hd-music')) return;
    if (on && !waiting) { on = false; save(); hush(500); }
    else { on = true; away = false; start(1600); save(); }
    paint();
  });

  /* --------------------------------------------------------------- voices */
  document.addEventListener('nova:voice', function (e) {
    var d = e.detail || {};
    if (d.is === 'soon') { voice = true; resettle(Math.min(1050, Math.max(0, d.in - 50))); }
    else if (d.is === 'over') { voice = false; resettle(2200); }
    else if (d.is === 'leave' && playing) glide(0, d.in);
  });

  /* -------------------------------------------------- from page to page */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!playing || !a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if ((a.target && a.target !== '_self') || a.hasAttribute('download') || !/^https?:$/.test(a.protocol)) return;
    if (a.origin === location.origin && a.pathname === location.pathname && a.search === location.search) return;
    glide(0, 220);
    setTimeout(function () { if (!leaving) resettle(900); }, 3000); // the page did not change after all
  });
  window.addEventListener('pagehide', function () {
    if (on) save();
    leaving = true; playing = false;
    clearInterval(timer);
    level = 0;
    if (audio) { apply(); audio.pause(); }
  });
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return;
    // back to a page the browser had kept: do as the visitor last asked
    var was = read();
    leaving = away = voice = waiting = false;
    on = !!was.on; at = was.t || 0;
    if (audio && at) audio.currentTime = at;
    paint();
    if (on) start(900);
  });

  /* ---------------------------------------------- another tab, another app */
  function goAway() { if (on && !away && !leaving) { away = true; if (playing) hush(300); } }
  function comeBack() { if (away && !leaving && !document.hidden) { away = false; if (on) start(1200); } }
  document.addEventListener('visibilitychange', function () { if (document.hidden) goAway(); else comeBack(); });
  window.addEventListener('blur', function () { setTimeout(function () { if (!document.hasFocus()) goAway(); }, 0); });
  window.addEventListener('focus', comeBack);

  /* ---------------------------------------------------------------- begin */
  var was = read();
  on = !!was.on; at = was.t || 0;
  if (on) root.classList.add('music-on'); // before the first paint, so the button does not blink
  function ready() {
    // the eye is on screen: stay low until its last voice has spoken
    if (document.getElementById('intro') && !root.classList.contains('is-site')) {
      intro = true;
      var watch = new MutationObserver(function () {
        if (!root.classList.contains('is-site')) return;
        watch.disconnect(); intro = false; resettle(2600);
      });
      watch.observe(root, { attributes: true, attributeFilter: ['class'] });
    }
    new MutationObserver(paint).observe(root, { attributes: true, attributeFilter: ['lang'] });
    paint();
    if (on) start(1100);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
