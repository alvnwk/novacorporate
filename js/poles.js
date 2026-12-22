/* ==========================================================================
   NOVA CORPORATE — the passage to a pole (Ventures page)
   Click a pole (or "Replay the scene" on a pole's page): you come out of the
   pupil of the intro's eye, white this time (pole-eye.js), and the pole's
   sentence is spoken, with subtitles at the bottom in the same style as the
   site intro (one line at a time, word by word, in time with the voice).
   Then the pole's logo appears in the pupil, as if the eye reflected it, and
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

  // the eye: a canvas behind the subtitles; the logo button sits on its pupil
  var eye = null, cv = null, markSvg = null;
  if (window.NovaPoleEye) {
    cv = document.createElement('canvas');
    cv.className = 'pi-eye';
    cv.setAttribute('aria-hidden', 'true');
    pi.insertBefore(cv, pi.firstChild);
    eye = window.NovaPoleEye(cv);
    if (eye) pi.classList.add('has-eye'); else cv.remove();
  }
  // top of the subtitle area, in CSS px: the eye stays above it
  function subTop() {
    var r = sub.getBoundingClientRect(), pr = pi.getBoundingClientRect();
    return r.height ? r.top - pr.top : 0;
  }
  function placeLogo() {
    var p = eye.pupil(), d = Math.max(64, Math.round(p.r * 2.1 / 8) * 8);
    logoBtn.style.left = Math.round(p.x) + 'px'; logoBtn.style.top = Math.round(p.y) + 'px';
    logoBtn.style.width = d + 'px'; logoBtn.style.height = d + 'px';
  }

  var timers = [], raf = 0;
  var pole = null, opener = null, cues = [], lines = [];
  var speaking = false, finished = false, fakeStart = 0, onPlaying = null;

  var themeMeta = document.querySelector('meta[name="theme-color"]');
  var themeWas = themeMeta && themeMeta.getAttribute('content');
  function setTheme(c) { if (themeMeta) themeMeta.setAttribute('content', c || themeWas); }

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

  // follow the voice while it really plays; if the phone holds it back
  // (still loading, blocked, silent), the subtitles run on their own time
  // The voice leads while it really advances. If it stalls (still loading,
  // or an iPhone busy drawing the eye), the subtitles go on with the clock
  // instead of freezing on the first words; the clock never goes backwards.
  var lastT = 0, audioT = 0, audioMovedAt = 0;
  function clock() {
    var now = performance.now(), a = audio.currentTime || 0;
    if (a !== audioT) { audioT = a; audioMovedAt = now; }
    var wall = (now - fakeStart) / 1000 - 0.3;
    lastT = Math.max(lastT, a, wall);
    return lastT;
  }
  function voiceMoving() { return !audio.paused && !audio.ended && performance.now() - audioMovedAt < 700; }

  function tick() {
    var t = clock(), ci = -1;
    cues.forEach(function (c, i) { if (t >= c.from) ci = i; });
    lines.forEach(function (el, j) { el.classList.toggle('is-on', j === ci); });
    if (ci >= 0) {
      var words = lines[ci].querySelectorAll('.sub-word');
      cues[ci].words.forEach(function (w, j) { if (t >= w[1]) words[j].classList.add('is-on'); });
    }
    var last = cues[cues.length - 1].words.slice(-1)[0][1];
    // never cut the voice: the logo waits until it has finished; without
    // sound, it comes once the subtitles have run their course
    var ended = audio.ended || (!voiceMoving() && t > last + 1.2);
    if (ended) finish(); else raf = requestAnimationFrame(tick);
  }

  function open(btn) {
    stopAll();
    opener = btn;
    pole = btn.dataset;
    speaking = false; finished = false;
    cues = buildCues(pole.phrase, pole.cues);
    renderCues();
    var mark = btn.querySelector('.pl-mark, .cp-mark') || (btn.closest('section') || document).querySelector('.cp-mark') || document.querySelector('.pp-mark');
    markSvg = mark && mark.querySelector('svg');
    logoBtn.innerHTML = eye ? '' : mark.innerHTML;
    logoBtn.setAttribute('aria-label', pole.go);

    // unlock the audio inside the click itself (Safari), then rewind
    audio.src = pole.audio;
    audio.muted = true;
    var unlock = audio.play();
    if (unlock && unlock.then) unlock.then(function () { if (!speaking) { audio.pause(); audio.currentTime = 0; } }).catch(function () {});

    setTheme('#ffffff');
    pi.className = eye ? 'pi has-eye' : 'pi';
    pi.hidden = false;
    root.classList.add('pi-on');
    if (eye) eye.start(placeLogo, subTop); // from inside the pupil, out to the whole eye
    pi.offsetWidth; // start the fade from transparent
    pi.classList.add('is-white');
    later(speak, reduce ? 150 : eye ? 2300 : 1200);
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
      fakeStart = performance.now() - (audio.currentTime || 0) * 1000;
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
    cancelAnimationFrame(raf);
    later(function () {
      lines.forEach(function (el) { el.classList.remove('is-on'); });
      if (eye) eye.logo(markSvg, pole.pole); // the logo, reflected in the pupil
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
    if (eye) eye.dive(); // back into the pupil, towards the pole
    pi.classList.add('is-go');
    var href = pole.href;
    setTimeout(function () { location.href = href; }, reduce ? 0 : eye ? 1050 : 750);
  }

  function close(now) {
    stopAll();
    speaking = false;
    audio.pause();
    pi.classList.remove('is-white', 'is-logo', 'is-go');
    var done = function () {
      pi.hidden = true;
      if (eye) eye.stop();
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
  if (eye) {
    ['pointerenter', 'focus'].forEach(function (t) { logoBtn.addEventListener(t, function () { if (pi.classList.contains('is-logo')) eye.hover(true); }); });
    ['pointerleave', 'blur'].forEach(function (t) { logoBtn.addEventListener(t, function () { eye.hover(false); }); });
  }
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
