/* ==========================================================================
   NOVA CORPORATE — v4 · site
   ========================================================================== */
(function () {
  'use strict';

  var root = document.documentElement;
  var site = document.getElementById('site');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;
  var GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  var FRENCH = root.lang === 'fr';

  /* ------------------------------------------------- hand-off from the eye */
  var revealed = false;
  function reveal(fromIntro) {
    if (revealed) return;
    revealed = true;
    if (site) site.inert = false;
    if (fromIntro) {
      window.scrollTo(0, 0);
      // the intro has been seen: next visits go straight to the site
      try { localStorage.setItem('nova-intro-seen', '1'); } catch (e) {}
    }
    root.classList.add('is-site');
    observeReveals();
    startLens();
  }
  window.Nova = { reveal: function () { reveal(true); } };
  if (root.classList.contains('is-site')) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { reveal(false); });
    else reveal(false);
  } else if (site) {
    site.inert = true;
  }

  /* ------------------------------------------------------------ cursor */
  // White dot + ring that grows over anything clickable. The system cursor is
  // hidden only while ours is really following the mouse: it comes back outside
  // the window, over an embedded frame, during a drag and before the first move.
  if (fine && !reduce && document.querySelector('.cursor')) {
    var cur = document.querySelector('.cursor');
    var dot = cur.querySelector('.cursor-dot'), ring = cur.querySelector('.cursor-ring');
    var mx = 0, my = 0, rx = 0, ry = 0, live = false, frame = 0;
    var follow = function () {
      rx += (mx - rx) * 0.2; ry += (my - ry) * 0.2;
      var near = Math.abs(mx - rx) + Math.abs(my - ry) < 0.2;
      if (near) { rx = mx; ry = my; }
      ring.style.transform = 'translate3d(' + rx.toFixed(1) + 'px,' + ry.toFixed(1) + 'px,0)';
      frame = live && !near ? requestAnimationFrame(follow) : 0;
    };
    var rest = function () {
      live = false;
      root.classList.remove('has-cursor');
      cur.classList.remove('is-hot');
    };
    var heat = function (t) {
      cur.classList.toggle('is-hot', !!(t && t.closest && t.closest('a, button, .slide, .card, .row, .car-track')));
    };
    window.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return rest();
      mx = e.clientX; my = e.clientY;
      dot.style.transform = 'translate3d(' + mx + 'px,' + my + 'px,0)';
      if (!live) { live = true; rx = mx; ry = my; root.classList.add('has-cursor'); heat(e.target); }
      if (!frame) frame = requestAnimationFrame(follow);
    }, { passive: true });
    document.addEventListener('pointerover', function (e) {
      if (e.target.nodeName === 'IFRAME') rest();
      else if (live) heat(e.target);
    });
    root.addEventListener('mouseleave', rest);
    window.addEventListener('pointercancel', rest);
    window.addEventListener('dragstart', rest);
    window.addEventListener('pagehide', rest);
    window.addEventListener('pageswap', rest); // no ghost of our cursor in the page transition
  }

  /* ----------------------------------------------------------- details */
  document.querySelectorAll('.year').forEach(function (y) { y.textContent = new Date().getFullYear(); });

  document.querySelectorAll('.replay').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      // ?intro always plays the intro, even after the first visit
      var url = new URL(a.getAttribute('href'), location.href);
      url.search = '?intro'; url.hash = '';
      if (window.NovaPages && window.NovaPages.go(url.href)) return; // music on: change page without cutting it
      location.href = url.href;
    });
  });

  var hd = document.querySelector('.hd');
  if (hd) {
    var onScroll = function () { hd.classList.toggle('is-scrolled', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------------------------------------------- lens over the headline */
  // A circle follows the cursor and shows, under the words, what Nova sees.
  var lensOn = false;
  function startLens() {
    var stage = document.getElementById('lens');
    if (!stage || lensOn) return;
    lensOn = true;
    var hero = stage.closest('.hero') || stage;
    var rev = stage.querySelector('.lens-reveal');
    var px = 0, py = 0, inside = false, visible = true;
    var x = 0, y = 0, r = 0, t0 = performance.now(), w = 0, h = 0, R = 120;
    function measure() {
      var b = rev.getBoundingClientRect();
      w = b.width; h = b.height;
      R = Math.max(70, Math.min(200, parseFloat(getComputedStyle(stage.querySelector('.lens-base')).fontSize) * 1.05));
      if (!x) { x = w * 0.5; y = h * 0.5; }
    }
    measure();
    window.addEventListener('resize', measure);
    hero.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var b = rev.getBoundingClientRect();
      px = e.clientX - b.left; py = e.clientY - b.top; inside = true;
    });
    hero.addEventListener('pointerleave', function () { inside = false; });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }).observe(hero);
    (function loop(now) {
      requestAnimationFrame(loop);
      if (!visible) return;
      var t = now - t0, tx, ty, tr;
      if (inside) { tx = px; ty = py; tr = R; }
      else { tx = w * (0.5 + 0.34 * Math.sin(t * 0.00042)); ty = h * (0.5 + 0.26 * Math.sin(t * 0.00071 + 1)); tr = R * 0.82; }
      var k = reduce ? 1 : 0.12;
      x += (tx - x) * k; y += (ty - y) * k; r += (tr - r) * 0.06;
      rev.style.setProperty('--x', x.toFixed(1) + 'px');
      rev.style.setProperty('--y', y.toFixed(1) + 'px');
      rev.style.setProperty('--r', r.toFixed(1) + 'px');
    })(t0);
  }

  /* ------------------------------------------------------ rolling numbers */
  var counters = document.querySelectorAll('[data-count]');
  counters.forEach(function (el) {
    var target = el.getAttribute('data-count');
    el.setAttribute('aria-label', target);
    el.textContent = '';
    target.split('').forEach(function (ch) {
      if (!/\d/.test(ch)) { var sep = document.createElement('span'); sep.className = 'sep'; sep.setAttribute('aria-hidden', 'true'); sep.textContent = ch; el.appendChild(sep); return; }
      var d = document.createElement('span'); d.className = 'digit'; d.setAttribute('aria-hidden', 'true');
      var col = document.createElement('span');
      for (var i = 0; i < 20; i++) { var n = document.createElement('i'); n.textContent = i % 10; col.appendChild(n); }
      col.dataset.to = 10 + parseInt(ch, 10);
      d.appendChild(col); el.appendChild(d);
    });
  });
  function roll(el) {
    el.querySelectorAll('.digit > span').forEach(function (col, i) {
      col.style.transitionDelay = (i * 0.12) + 's';
      col.style.transform = 'translateY(' + (-0.9 * col.dataset.to) + 'em)';
    });
  }

  /* --------------------------------------------------- reveal on scroll */
  function observeReveals() {
    var items = document.querySelectorAll('.rv, [data-count]');
    if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('in'); if (el.hasAttribute('data-count')) roll(el); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        if (en.target.hasAttribute('data-count')) roll(en.target);
        io.unobserve(en.target);
      });
    }, { threshold: 0.2, rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });

    // approach: the row in the middle of the screen lights up (handy on touch screens)
    var rows = document.querySelectorAll('.row');
    if (rows.length) {
      var rio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { en.target.classList.toggle('on', en.isIntersecting); });
      }, { rootMargin: '-42% 0px -42% 0px' });
      rows.forEach(function (r) { rio.observe(r); });
    }
  }

  /* -------------------------------------------- vision, read as you scroll */
  var vision = document.querySelector('[data-words]');
  if (vision) {
    var words = vision.textContent.trim().split(/\s+/);
    vision.innerHTML = words.map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    var spans = vision.querySelectorAll('.w');
    var paint = function () {
      var b = vision.getBoundingClientRect(), vh = window.innerHeight;
      var p = (vh * 0.8 - b.top) / (b.height + vh * 0.3);
      var n = Math.round(Math.max(0, Math.min(1, p)) * spans.length);
      for (var i = 0; i < spans.length; i++) spans[i].classList.toggle('on', i < n);
    };
    window.addEventListener('scroll', function () { requestAnimationFrame(paint); }, { passive: true });
    paint();
  }

  /* ------------------------------------- ventures carousel (v4, 2026-12) */
  // Native horizontal scroll with snap (touch, trackpad), plus mouse drag,
  // arrows, dots, a counter and the keyboard.
  document.querySelectorAll('[data-carousel]').forEach(function (car) {
    var track = car.querySelector('.car-track');
    var items = Array.prototype.slice.call(track.querySelectorAll('.slide'));
    var n = items.length;
    if (!n) return;
    var prev = car.querySelector('[data-prev]'), next = car.querySelector('[data-next]');
    var dotsWrap = car.querySelector('.car-dots');
    var countNow = car.querySelector('.car-count b'), countAll = car.querySelector('.car-count span');
    var pad2 = function (i) { return (i < 9 ? '0' : '') + (i + 1); };
    if (countAll) countAll.textContent = (n < 10 ? '0' : '') + n;

    var dots = items.map(function (it, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'car-dot';
      var name = it.querySelector('.slide-name');
      b.setAttribute('aria-label', (FRENCH ? 'Voir le projet ' : 'Show venture ') + (i + 1) + (name ? (FRENCH ? ' : ' : ': ') + name.textContent : ''));
      b.addEventListener('click', function () { go(i); });
      if (dotsWrap) dotsWrap.appendChild(b);
      return b;
    });

    function padStart() { return parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0; }
    function posOf(i) { return Math.max(0, Math.min(items[i].offsetLeft - track.offsetLeft - padStart(), track.scrollWidth - track.clientWidth)); }
    function nearest() {
      var x = track.scrollLeft, best = 0, d = Infinity;
      for (var i = 0; i < n; i++) { var di = Math.abs(posOf(i) - x); if (di < d) { d = di; best = i; } }
      return best;
    }
    var current = -1;
    function paint() {
      var i = nearest();
      if (i === current) return;
      current = i;
      items.forEach(function (it, j) {
        it.classList.toggle('is-active', j === i);
      });
      dots.forEach(function (d, j) { d.setAttribute('aria-current', j === i ? 'true' : 'false'); });
      if (countNow) countNow.textContent = pad2(i);
      if (prev) prev.disabled = i === 0;
      if (next) next.disabled = i === n - 1;
    }
    // while a glide is running, further presses count from where it is heading
    var freeTimer, target = null;
    function base() { return target === null ? nearest() : target; }
    function settle() { clearTimeout(freeTimer); target = null; track.classList.remove('is-free'); current = -1; paint(); }
    function go(i, instant) {
      i = Math.max(0, Math.min(n - 1, i));
      target = i;
      // snapping is paused while we glide, so the browser does not jump ahead
      track.classList.add('is-free');
      clearTimeout(freeTimer);
      track.scrollTo({ left: posOf(i), behavior: reduce || instant ? 'auto' : 'smooth' });
      freeTimer = setTimeout(settle, reduce || instant ? 50 : 1400);
    }
    track.addEventListener('scrollend', function () { if (target !== null && Math.abs(track.scrollLeft - posOf(target)) < 2) settle(); });
    if (prev) prev.addEventListener('click', function () { go(base() - 1); });
    if (next) next.addEventListener('click', function () { go(base() + 1); });

    var ticking = false;
    track.addEventListener('scroll', function () {
      if (ticking) return; ticking = true;
      requestAnimationFrame(function () { ticking = false; paint(); });
    }, { passive: true });
    window.addEventListener('resize', function () { current = -1; paint(); });

    // keyboard: on the track or on any slide inside it
    car.addEventListener('keydown', function (e) {
      if (e.target.closest && e.target.closest('.car-bar')) return;
      var k = e.key, i = base();
      if (k === 'ArrowRight') go(i + 1);
      else if (k === 'ArrowLeft') go(i - 1);
      else if (k === 'Home') go(0);
      else if (k === 'End') go(n - 1);
      else return;
      e.preventDefault();
    });
    // a slide reached with Tab comes into place
    items.forEach(function (it, i) { it.addEventListener('focus', function () { var kb = true; try { kb = it.matches(':focus-visible'); } catch (_) {} if (kb && nearest() !== i) go(i); }); });

    // mouse drag (touch and trackpads scroll natively)
    var down = false, moved = false, sx = 0, sl = 0, from = 0, lastX = 0, lastT = 0, v = 0;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = true; moved = false; sx = lastX = e.clientX; sl = track.scrollLeft; from = nearest(); lastT = performance.now(); v = 0;
    });
    window.addEventListener('pointermove', function (e) {
      if (!down) return;
      var dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 6) { moved = true; track.classList.add('is-drag'); }
      if (!moved) return;
      var t = performance.now();
      v = (e.clientX - lastX) / Math.max(1, t - lastT); lastX = e.clientX; lastT = t;
      track.scrollLeft = sl - dx;
      e.preventDefault();
    });
    window.addEventListener('pointerup', function (e) {
      if (!down) return;
      down = false;
      if (!moved) return;
      track.classList.remove('is-drag');
      var dx = e.clientX - sx, to = nearest();
      // a quick flick or a long pull moves at least one venture
      if (to === from && (Math.abs(v) > 0.35 || Math.abs(dx) > 70)) to = from + (dx < 0 ? 1 : -1);
      go(to);
    });
    // no click at the end of a drag
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });

    paint();
  });

  /* --------------------------- footer: a lens over the big NOVA (v4) */
  // Same idea as the headline: a circle follows the cursor and turns the
  // dark word into light. On touch screens it drifts on its own.
  document.querySelectorAll('.ft-lens').forEach(function (stage) {
    var lit = stage.querySelector('.ft-word-lit');
    if (!lit) return;
    var host = stage.closest('.ft') || stage;
    var px = 0, py = 0, inside = false, visible = false, x = 0, y = 0, r = 0, w = 0, h = 0, R = 120, t0 = performance.now();
    function measure() { var b = stage.getBoundingClientRect(); w = b.width; h = b.height; R = Math.max(60, Math.min(220, h * 0.42)); if (!x) { x = w * 0.5; y = h * 0.5; } }
    measure();
    window.addEventListener('resize', measure);
    host.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var b = stage.getBoundingClientRect(); px = e.clientX - b.left; py = e.clientY - b.top; inside = true;
    });
    host.addEventListener('pointerleave', function () { inside = false; });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) measure(); }).observe(stage);
    else visible = true;
    (function loop(now) {
      requestAnimationFrame(loop);
      if (!visible) return;
      var t = now - t0, tx, ty, tr;
      if (inside) { tx = px; ty = py; tr = R; }
      else { tx = w * (0.5 + 0.36 * Math.sin(t * 0.00038)); ty = h * (0.5 + 0.18 * Math.sin(t * 0.00067 + 2)); tr = R * 0.8; }
      var k = reduce ? 1 : 0.12;
      x += (tx - x) * k; y += (ty - y) * k; r += (tr - r) * 0.06;
      lit.style.setProperty('--x', x.toFixed(1) + 'px');
      lit.style.setProperty('--y', y.toFixed(1) + 'px');
      lit.style.setProperty('--r', r.toFixed(1) + 'px');
    })(t0);
  });

  /* ------------------------ a short film of the game, on hover (v4) */
  // Loaded only when first needed. With a mouse it plays on hover; on a
  // touch screen it plays while its slide is the one in front.
  document.querySelectorAll('.slide-video').forEach(function (v) {
    var slide = v.closest('.slide');
    if (!slide) return;
    var loaded = false;
    function load() {
      if (loaded) return; loaded = true;
      [['mp4', 'video/mp4']].forEach(function (f) {
        var src = v.getAttribute('data-src-' + f[0]);
        if (!src) return;
        var s = document.createElement('source'); s.src = src; s.type = f[1]; v.appendChild(s);
      });
      v.load();
    }
    var playing = false, blocked = false;
    // the film shows only once a frame is ready, so a slow first load never shows a black box
    v.addEventListener('playing', function () { if (playing && !blocked) slide.classList.add('is-playing'); });

    // Safari set to "Never Auto-Play" refuses even a muted film without a click.
    // Then a flip book of the same clip (one image of 82 frames, 10 per second)
    // plays instead, and the first click or key anywhere unlocks the real film.
    var sheet = v.getAttribute('data-frames'), flip = null, flipReady = false, flipTimer = 0, frame = 0;
    var COLS = 6, ROWS = 14, FRAMES = 82;
    function startFlip() {
      if (!sheet) return;
      if (!flip) {
        flip = document.createElement('span');
        flip.className = 'slide-flip'; flip.setAttribute('aria-hidden', 'true');
        v.parentNode.appendChild(flip);
        var im = new Image();
        im.onload = function () { flipReady = true; flip.style.backgroundImage = 'url("' + im.src + '")'; if (playing) startFlip(); };
        im.src = new URL(sheet, document.baseURI).href;
      }
      if (!flipReady || flipTimer) return;
      slide.classList.add('is-playing', 'is-flip');
      flipTimer = setInterval(function () {
        frame = (frame + 1) % FRAMES;
        flip.style.backgroundPosition = (frame % COLS) * 100 / (COLS - 1) + '% ' + Math.floor(frame / COLS) * 100 / (ROWS - 1) + '%';
      }, 100);
    }
    function stopFlip() { clearInterval(flipTimer); flipTimer = 0; slide.classList.remove('is-flip'); }
    function unlock() {
      ['pointerdown', 'keydown', 'touchend'].forEach(function (e) { document.removeEventListener(e, unlock, true); });
      var p = v.play();
      if (p && p.then) p.then(function () {
        blocked = false;
        if (playing) { stopFlip(); slide.classList.add('is-playing'); } else v.pause();
      }, function () {});
    }
    function play() {
      if (playing) return; playing = true;
      if (blocked) { startFlip(); return; }
      load();
      var p = v.play();
      if (p && p.catch) p.catch(function (e) {
        if (!e || e.name !== 'NotAllowedError' || blocked) return;
        blocked = true;
        ['pointerdown', 'keydown', 'touchend'].forEach(function (ev) { document.addEventListener(ev, unlock, true); });
        if (playing) startFlip();
      });
    }
    function stop() { if (!playing) return; playing = false; slide.classList.remove('is-playing'); v.pause(); stopFlip(); }
    if (fine) {
      slide.addEventListener('mouseenter', play);
      slide.addEventListener('mouseleave', stop);
      slide.addEventListener('focus', play);
      slide.addEventListener('blur', stop);
    } else if (!reduce && 'MutationObserver' in window && 'IntersectionObserver' in window) {
      var onScreen = false;
      var check = function () { if (onScreen && slide.classList.contains('is-active')) play(); else stop(); };
      new MutationObserver(check).observe(slide, { attributes: true, attributeFilter: ['class'] });
      new IntersectionObserver(function (en) { onScreen = en[0].intersectionRatio > 0.6; check(); }, { threshold: [0, 0.6, 1] }).observe(slide);
    }
  });

  /* ---------------------------------------- a name that refuses to resolve */
  var redact = document.querySelector('.redact');
  if (redact && !reduce) {
    var word = redact.dataset.redact;
    var fit = function () { redact.textContent = word; redact.style.width = ''; redact.style.width = redact.getBoundingClientRect().width + 'px'; };
    fit();
    window.addEventListener('resize', fit);
    setInterval(function () {
      var out = '', settle = (Date.now() % 5200) < 1300;
      for (var i = 0; i < word.length; i++) out += settle && Math.random() < 0.85 ? word[i] : GLYPHS[(Math.random() * GLYPHS.length) | 0];
      redact.textContent = out;
    }, 90);
  }
})();
