/* ==========================================================================
   NOVA CORPORATE — the passage to a pole (Ventures page)
   Click a pole (or "Replay the scene" on a pole's page): the page turns white and its sentence is spoken, with
   subtitles at the bottom in the same style as the site intro (one line at
   a time, word by word, in time with the voice). Then the logo appears and
   the subtitle says "Click the logo". The logo opens the pole's page.
   Esc or "Close" brings you back.
   ========================================================================== */
(function () {
  'use strict';
  var pi = document.querySelector('.pi');
  if (!pi) return;

  var root = document.documentElement;
  var sub = pi.querySelector('.pi-sub');
  var logoBtn = pi.querySelector('.pi-logo');
  var closeBtn = pi.querySelector('.pi-close');
  var audio = pi.querySelector('audio');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var timers = [], raf = 0;
  var pole = null, opener = null, cues = [], lines = [];
  var speaking = false, finished = false, fakeStart = 0, onPlaying = null;

  var themeMeta = document.querySelector('meta[name="theme-color"]');
  var themeWas = themeMeta && themeMeta.getAttribute('content');
  function setTheme(c) { if (themeMeta) themeMeta.setAttribute('content', c || themeWas); }

  // js/music.js listens: the music goes down before the voice, up after it
  function tell(is, ms) { document.dispatchEvent(new CustomEvent('nova:voice', { detail: { is: is, in: ms || 0 } })); }

  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function stopAll() {
    timers.forEach(clearTimeout); timers = []; cancelAnimationFrame(raf);
    if (onPlaying) { audio.removeEventListener('playing', onPlaying); onPlaying = null; }
  }

  /* "I look back to the ancients, so I may stand unshaken today."
     + "0.05-1.55|1.93-3.97"  ->  two lines, each word with the time it is said */
  function buildCues(phrase, spec) {
    var spans = spec.split('|').map(function (r) { return r.split('-').map(Number); });
    var cut = phrase.indexOf(', ');
    var parts = cut > 0 && spans.length > 1 ? [phrase.slice(0, cut + 1), phrase.slice(cut + 2)] : [phrase];
    if (parts.length === 1) spans = [[spans[0][0], spans[spans.length - 1][1]]];
    return parts.map(function (text, i) {
      var from = spans[i][0], to = spans[i][1];
      var words = text.split(' ');
      var total = words.reduce(function (n, w) { return n + w.length + 1; }, 0);
      var acc = 0;
      return {
        from: from,
        words: words.map(function (w) { var at = from + (to - from) * 0.92 * acc / total; acc += w.length + 1; return [w, at]; })
      };
    });
  }

  function renderCues() {
    sub.textContent = '';
    lines = cues.map(function (cue) {
      var line = document.createElement('span');
      line.className = 'sub-line';
      cue.words.forEach(function (w, i) {
        if (i) line.appendChild(document.createTextNode(' '));
        var s = document.createElement('span');
        s.className = 'sub-word';
        s.textContent = w[0];
        line.appendChild(s);
      });
      sub.appendChild(line);
      return line;
    });
  }

  // The subtitles never depend on the state of the sound: they run on a
  // clock started with the voice, and only catch up with the voice when it
  // is ahead. They never go backwards, never freeze, and always run to the
  // end (iPhones may report the sound as paused, ended or stuck at 0 s).
  var lastT = 0, audioT = 0, audioMovedAt = 0;
  function clock() {
    var now = performance.now(), a = audio.currentTime || 0;
    if (a !== audioT) { audioT = a; audioMovedAt = now; }
    lastT = Math.max(lastT, (now - fakeStart) / 1000, a < 30 ? a : 0);
    return lastT;
  }
  function voiceMoving() { return !audio.paused && !audio.ended && performance.now() - audioMovedAt < 700; }

  // ?debug: a line at the top tells what the sound is doing (for phones)
  var dbg = null;
  if (/[?&]debug\b/.test(location.search)) {
    dbg = document.createElement('pre');
    dbg.style.cssText = 'position:absolute;left:8px;right:8px;top:8px;z-index:9;margin:0;font:11px/1.4 monospace;color:#c00;white-space:pre-wrap;pointer-events:none';
    pi.appendChild(dbg);
    ['play', 'playing', 'pause', 'waiting', 'stalled', 'ended', 'error', 'loadedmetadata', 'canplay'].forEach(function (ev) {
      audio.addEventListener(ev, function () { dbgEvents.push(ev + '@' + (audio.currentTime || 0).toFixed(2)); });
    });
  }
  var dbgEvents = [];
  function debugLine(t) {
    if (!dbg) return;
    dbg.textContent = 't=' + t.toFixed(2) + ' cur=' + (audio.currentTime || 0).toFixed(2) + ' dur=' + (audio.duration || 0).toFixed(2) +
      ' paused=' + audio.paused + ' ended=' + audio.ended + ' muted=' + audio.muted + ' ready=' + audio.readyState +
      (audio.error ? ' err=' + audio.error.code : '') + '\n' + dbgEvents.slice(-12).join(' ');
  }

  function tick() {
    var t = clock(), ci = -1;
    cues.forEach(function (c, i) { if (t >= c.from) ci = i; });
    lines.forEach(function (el, j) { el.classList.toggle('is-on', j === ci); });
    if (ci >= 0) {
      var words = lines[ci].querySelectorAll('.sub-word');
      cues[ci].words.forEach(function (w, j) { if (t >= w[1]) words[j].classList.add('is-on'); });
    }
    var last = cues[cues.length - 1].words.slice(-1)[0][1];
    debugLine(t);
    // the logo comes once the subtitles have run their course, and never
    // cuts the voice while it is still really playing
    var ended = t > last + 1.2 && !voiceMoving();
    if (ended) finish(); else raf = requestAnimationFrame(tick);
  }

  function open(btn) {
    stopAll();
    opener = btn;
    pole = btn.dataset;
    speaking = false; finished = false;
    cues = buildCues(pole.phrase, pole.cues);
    renderCues();
    logoBtn.innerHTML = (btn.querySelector('.pl-mark, .cp-mark') || (btn.closest('section') || document).querySelector('.cp-mark') || document.querySelector('.pp-mark')).innerHTML;
    logoBtn.setAttribute('aria-label', pole.go);

    // unlock the audio inside the click itself (Safari), then rewind
    audio.src = pole.audio;
    audio.muted = true;
    var unlock = audio.play();
    if (unlock && unlock.then) unlock.then(function () { if (!speaking) { audio.pause(); audio.currentTime = 0; } }).catch(function () {});

    setTheme('#ffffff');
    pi.className = 'pi';
    pi.hidden = false;
    root.classList.add('pi-on');
    pi.offsetWidth; // start the fade from transparent
    pi.classList.add('is-white');
    later(speak, reduce ? 150 : 1200);
    tell('soon', reduce ? 150 : 1200);
  }

  function speak() {
    speaking = true;
    audio.muted = false;
    audio.currentTime = 0;
    var p = audio.play();
    // phones may take a moment to start the sound: the subtitles wait for
    // the voice, or start alone if it is blocked or has not come after 2.5 s
    var started = false;
    var start = function () {
      if (started || !speaking) return;
      started = true;
      fakeStart = performance.now() - Math.min(audio.currentTime || 0, 1) * 1000;
      lastT = 0; audioT = audio.currentTime || 0; audioMovedAt = performance.now();
      raf = requestAnimationFrame(tick);
    };
    onPlaying = start;
    audio.addEventListener('playing', start, { once: true });
    if (p && p.catch) p.catch(start);
    later(start, 2500);
    later(function () { if (!finished) finish(); }, 25000); // last resort, if "ended" never comes
  }

  function finish() {
    if (finished) return;
    finished = true;
    tell('over');
    cancelAnimationFrame(raf);
    later(function () {
      lines.forEach(function (el) { el.classList.remove('is-on'); });
      pi.classList.add('is-logo');
      later(function () { // same prompt as the intro: "— Click the logo —"
        var p = document.createElement('span');
        p.className = 'sub-line sub-prompt';
        p.textContent = sub.getAttribute('data-hint');
        sub.appendChild(p);
        void p.offsetWidth;
        p.classList.add('is-on');
        logoBtn.focus({ preventScroll: true });
      }, reduce ? 100 : 1400);
    }, reduce ? 100 : 650);
  }

  function go() {
    if (!pole) return;
    stopAll();
    pi.classList.add('is-go');
    var href = pole.href;
    setTimeout(function () {
      if (window.NovaPages && window.NovaPages.go(href)) return; // music on: change page without cutting it
      location.href = href;
    }, reduce ? 0 : 750);
  }

  function close(now) {
    stopAll();
    tell('over');
    speaking = false;
    audio.pause();
    pi.classList.remove('is-white', 'is-logo', 'is-go');
    var done = function () {
      pi.hidden = true;
      sub.textContent = '';
      root.classList.remove('pi-on');
      setTheme(null);
      if (opener && !now) opener.focus({ preventScroll: true });
    };
    if (now || reduce) done(); else setTimeout(done, 700);
  }

  // Ventures page: the three poles; pole pages: "Replay the scene"
  document.querySelectorAll('.pl-btn, .pp-replay').forEach(function (btn) {
    btn.addEventListener('click', function () { open(btn); });
  });
  logoBtn.addEventListener('click', go);
  closeBtn.addEventListener('click', function () { close(false); });
  document.addEventListener('keydown', function (e) {
    if (pi.hidden) return;
    if (e.key === 'Escape') close(false);
    if (e.key === 'Tab') { // keep focus inside the white page
      var f = [closeBtn].concat(pi.classList.contains('is-logo') ? [logoBtn] : []);
      var i = f.indexOf(document.activeElement);
      e.preventDefault();
      f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
    }
  });
  // coming back with the browser's Back button: show the Ventures page again
  window.addEventListener('pageshow', function (e) { if (e.persisted && !pi.hidden) close(true); });
})();
