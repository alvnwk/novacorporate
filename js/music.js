/* ==========================================================================
   NOVA CORPORATE — music (the button next to EN / FR)
   - Never starts by itself: only a click on the button turns it on.
   - It goes on from page to page without a cut (js/pages.js), until it is
     turned off or the tab is closed. It pauses while you are in another tab or app.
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
  var every = window.setInterval.bind(window), later = window.setTimeout.bind(window); // js/pages.js minds the pages' own timers
  var audio = null, ctx = null, gain = null;
  var on = false;          // what the visitor wants
  var playing = false;     // what is really heard
  var away = false, leaving = false, waiting = false;
  var intro = false, voice = false, outside = false;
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
    // stopped from outside (pause key, headphones, the computer going to sleep):
    // the button says so; started again from outside, it follows too
    audio.addEventListener('pause', function () {
      if (!playing || leaving) return;
      outside = true; on = playing = false; level = 0;
      save(); paint();
    });
    audio.addEventListener('playing', function () {
      if (!outside || on || leaving) return;
      outside = false; on = playing = true;
      save(); paint(); glide(wanted(), 900);
    });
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
    timer = every(step, 30);
    step();
  }
  function wanted() { return intro || voice ? LOW : 1; }

  function start(ms) {
    make();
    outside = false;
    if (ctx && ctx.state !== 'running') ctx.resume();
    var ok = function () {
      if (!on || away || leaving) return;
      playing = true; waiting = false;
      paint();
      glide(wanted(), ms);
    };
    var p = audio.play();
    if (!p || !p.then) return ok();
    // a browser that wants a gesture first: pick it up at the next click or key
    var refused = function () { if (on && !playing && !away && !leaving) { waiting = true; paint(); } };
    p.then(ok, function (e) { if (e && e.name === 'NotAllowedError') refused(); });
    later(function () { if (audio.paused) refused(); }, 700); // Safari sometimes refuses in silence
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
  });

  /* -------------------------------------------------- from page to page */
  window.NovaMusic = {
    playing: function () { return playing; },
    // a real page change is coming (js/pages.js): fade rather than cut
    leaving: function (ms) {
      glide(0, ms);
      later(function () { if (!leaving) resettle(900); }, 3000); // it did not happen after all
    },
    // another page has taken the place of this one
    arrived: function () { voice = false; settle(); paint(); resettle(900); }
  };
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
  window.addEventListener('blur', function () { later(function () { if (!document.hasFocus()) goAway(); }, 0); });
  window.addEventListener('focus', comeBack);

  /* ---------------------------------------------------------------- begin */
  var was = read();
  on = !!was.on; at = was.t || 0;
  if (on) root.classList.add('music-on'); // before the first paint, so the button does not blink
  var watch = null;
  function settle() {
    if (watch) { watch.disconnect(); watch = null; }
    intro = false;
    // the eye is on screen: stay low until its last voice has spoken
    if (document.getElementById('intro') && !root.classList.contains('is-site')) {
      intro = true;
      watch = new MutationObserver(function () {
        if (!root.classList.contains('is-site')) return;
        watch.disconnect(); watch = null; intro = false; resettle(2600);
      });
      watch.observe(root, { attributes: true, attributeFilter: ['class'] });
    }
  }
  function ready() {
    settle();
    new MutationObserver(paint).observe(root, { attributes: true, attributeFilter: ['lang'] });
    paint();
    if (on) start(1100);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
