/* ==========================================================================
   NOVA CORPORATE — the eye of the poles
   The intro's eye, seen from the other side: you come out of its pupil
   instead of diving into it. White this time, written with its own source
   code in grey ink on white. When the voice has spoken, the pole's logo
   appears in the pupil, written in light glyphs, as if the eye reflected it.
   Used by poles.js: NovaPoleEye(canvas) -> { start, logo, hover, dive, stop, pupil }
   ========================================================================== */
(function poleEye() {
  'use strict';

  var MONO = '"SF Mono", "SFMono-Regular", Menlo, Monaco, Consolas, "Liberation Mono", monospace';
  var SRC = poleEye.toString().replace(/\s+/g, ' ');
  var DENSE = SRC.replace(/ /g, '');
  var GLITCH = '#%&@$*+=<>/\\|{}[]01';
  var LEVELS = 24, SPACE = 65535;
  var INK = 14; // #0e0e0e, the site's black

  var CHARS = [], charMap = new Map();
  function idx(c) {
    if (!charMap.has(c)) { charMap.set(c, CHARS.length); CHARS.push(c); }
    return charMap.get(c);
  }
  function toIdx(str) {
    var a = new Uint16Array(str.length);
    for (var i = 0; i < str.length; i++) a[i] = str[i] === ' ' ? SPACE : idx(str[i]);
    return a;
  }
  var SRC_I = toIdx(SRC), DENSE_I = toIdx(DENSE), GLITCH_I = toIdx(GLITCH);
  toIdx('ABCDEFGHIJKLMNOPQRSTUVWXYZ');
  var SN = SRC_I.length, DN = DENSE_I.length, GN = GLITCH_I.length;

  function ss(a, b, x) { var t = (x - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function clamp01(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function hash(a, b) {
    var h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263);
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
  }
  function vnoise(x, y) {
    var xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
    var u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
    var a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1);
    return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
  }
  function easeInOut(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }

  function create(cv) {
    var ctx = cv.getContext('2d', { alpha: false });
    if (!ctx) return null;
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* ------------------------------------------------------------ canvas */
    var bottomLimit = null;
    var drawMs = 0, frames = 0, coarse = 0;
    var W = 0, H = 0, dpr, cw, ch, cwPx, chPx, cols, rows, E, CX, CY;
    var atlas = document.createElement('canvas');
    var rowBase = [], rowSpeed = [];

    function paintAtlas() {
      atlas.width = cwPx * CHARS.length; atlas.height = chPx * LEVELS * 2;
      var a = atlas.getContext('2d');
      a.clearRect(0, 0, atlas.width, atlas.height);
      a.textAlign = 'center'; a.textBaseline = 'middle';
      for (var w = 0; w < 2; w++) {
        a.font = (w ? '700 ' : '400 ') + (cwPx * 1.25).toFixed(2) + 'px ' + MONO;
        for (var l = 0; l < LEVELS; l++) {
          var v = Math.round(INK + (255 - INK) * l / (LEVELS - 1));
          a.fillStyle = 'rgb(' + v + ',' + v + ',' + v + ')';
          var y = (w * LEVELS + l) * chPx + chPx * 0.55;
          for (var i = 0; i < CHARS.length; i++) a.fillText(CHARS[i], i * cwPx + cwPx / 2, y);
        }
      }
    }

    function resize() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = cv.clientWidth || window.innerWidth; H = cv.clientHeight || window.innerHeight;
      if (!W || !H) return;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      var css = Math.max(5, Math.min(7, W / 210)) * Math.pow(1.3, coarse);
      cwPx = Math.max(5, Math.round(css * dpr)); chPx = Math.round(cwPx * 1.62);
      cw = cwPx / dpr; ch = chPx / dpr;
      cols = Math.ceil(cv.width / cwPx); rows = Math.ceil(cv.height / chPx);
      E = H > W ? Math.min(W * 0.62, H * 0.42) : Math.min(W * 0.36, H * 0.62);
      CX = W / 2; CY = H * (H > W ? 0.42 : 0.46);
      // the skin around the eye must end above the subtitles (phones: Safari's
      // bars leave little height): the eye moves up and shrinks if needed
      var floor = bottomLimit ? bottomLimit() : 0;
      if (floor > 0) {
        var room = floor - 14;
        if (CY + 0.92 * E > room) { CY = Math.max(H * 0.34, room - 0.92 * E); }
        if (CY + 0.92 * E > room) E = Math.max(60, (room - CY) / 0.92);
      }
      for (var r = rowBase.length; r < rows; r++) {
        rowBase[r] = Math.floor(hash(r, 11) * SN);
        rowSpeed[r] = 0.7 + hash(r, 29) * 2.2;
      }
      paintAtlas();
    }

    /* ------------------------------------------- per-frame eye parameters */
    var OP = 1, GX = 0, GY = 0, ICX = 0, ICY = 0.04, PU = 0.34, ZM = 1, ZX = 0, ZY = 0;
    var NX = 0, NY = 0, FS = 0, IR = 0.38;
    var Z_BG = 0, Z_SKIN = 1, Z_SCLERA = 2, Z_PUPIL = 3, Z_IRIS = 4, Z_SPEC = 5;
    var zone = 0, skinFade = 0, PX = 0, PY = 0, overPupil = false;

    /* -------------------------------------------- the eye (as the intro) */
    function field(x, y) {
      if (ZM !== 1) { x = ZX + (x - ZX) / ZM; y = ZY + (y - ZY) / ZM; }
      var ax = Math.abs(x);
      var yU = 9, yL = -9, yUo = 0, wu = 0, wl = 0;
      if (ax < 1) {
        var tilt = -0.035 * x;
        var xu = x + 0.12 * (1 - x * x), xl = x - 0.1 * (1 - x * x);
        wu = 1 - xu * xu; wl = 1 - xl * xl;
        var yLo = 0.335 * Math.pow(wl, 1.05) + 0.03 + tilt + GY * 0.03 * wl;
        yUo = -0.4 * Math.pow(wu, 0.8) + 0.02 + tilt + GY * 0.07 * Math.sqrt(wu);
        yL = yLo - 0.04 * (1 - OP) * wl;
        yU = yL - (yL - yUo) * OP;
        if (y > yU && y < yL) return eyeball(x, y, ax, yU, yL);
      }
      return skin(x, y, ax, yU, yL, yUo, wu, wl);
    }

    function eyeball(x, y, ax, yU, yL) {
      var L;
      var dx = x - ICX, dy = y - ICY, ux = dx, uy = dy;
      if (FS > 0.001) {
        var dn = dx * NX + dy * NY, dp = -dx * NY + dy * NX, d2 = dn / (1 - FS);
        ux = d2 * NX - dp * NY; uy = d2 * NY + dp * NX;
      }
      var k = Math.sqrt(ux * ux + uy * uy) / IR;
      overPupil = k < PU;

      var Ls = 0.98 - 0.34 * Math.pow(ax, 2.4) - 0.1 * Math.max(0, y);
      Ls *= 0.92 + 0.08 * vnoise(x * 34, y * 34);
      if (ax > 0.5) { var vn = Math.abs(vnoise(x * 16 + 3, y * 16) - 0.5); if (vn < 0.03) Ls *= 0.78; }
      var cd = Math.hypot((x + 0.95) / 0.08, (y - 0.03) / 0.07);
      if (cd < 1) Ls = Ls * ss(0.6, 1, cd) + (0.42 + 0.14 * vnoise(x * 70, y * 70)) * (1 - ss(0.6, 1, cd));

      if (k < 1.09) {
        if (k < PU) { zone = Z_PUPIL; L = 0; PX = ux / (IR * PU); PY = uy / (IR * PU); }
        else if (k < 1) {
          zone = Z_IRIS;
          var q = (k - PU) / (1 - PU);
          var th = Math.atan2(uy, ux), nx = ux / IR, ny = uy / IR;
          var f1 = Math.sin(th * 36 + 1.7 * Math.sin(th * 5 + q * 4) + q * 3);
          var f2 = Math.sin(th * 21 - q * 7 + 2.4 * vnoise(nx * 4 + 7, ny * 4 + 7));
          var fib = 0.5 + 0.28 * f1 + 0.22 * f2;
          var cr = vnoise(nx * 6.5 + 13, ny * 6.5 + 2);
          var crypt = ss(0.6, 0.78, cr) * ss(0.06, 0.2, q) * (1 - ss(0.6, 0.85, q));
          var coll = Math.exp(-Math.pow((q - 0.3 - 0.04 * Math.sin(th * 9 + 1.5 * Math.sin(th * 4))) / 0.05, 2));
          L = (0.32 + 0.32 * (1 - q)) * (0.42 + 0.95 * fib) + 0.26 * coll;
          L *= 1 - 0.6 * crypt;
          L *= 1 - 0.55 * ss(0.1, 0, q);
          L *= 1 - 0.25 * Math.exp(-Math.pow((q - 0.7) / 0.02, 2)) * (0.5 + 0.5 * Math.sin(th * 2 + 1));
          L *= 1 - 0.88 * ss(0.76, 1, q);
        } else {
          var m = ss(1, 1.09, k);
          L = Ls * m + 0.06 * (1 - m);
          zone = Z_SCLERA;
        }
      } else { L = Ls; zone = Z_SCLERA; }

      L *= 1 - 0.62 * Math.exp(-(y - yU) / 0.055);
      L *= 1 - 0.28 * Math.exp(-(yL - y) / 0.028);

      if (y - yU > 0.012) {
        var hx = x - (ICX - 0.118 - 0.02 * GX), hy = y - (ICY - 0.125 - 0.012 * GY);
        // the corneal light: a small round glint (the intro's is larger)
        if (Math.hypot(hx / 0.03, hy / 0.026) < 1) { L = 1; zone = Z_SPEC; }
        var h2 = Math.hypot(x - (ICX + 0.13 + 0.015 * GX), y - (ICY + 0.12));
        if (h2 < 0.024) { L = 0.94; zone = Z_SPEC; }
      }
      return L;
    }

    // the skin is drawn in ink: this returns how dark it is (0 = paper)
    function skin(x, y, ax, yU, yL, yUo, wu, wl) {
      var rr = Math.hypot(x * 0.66, (y + 0.08) * 1.02);
      var fade = 1 - ss(0.42, 1.12, rr);
      skinFade = fade;
      if (fade <= 0) { zone = Z_BG; return 0; }
      var tex = vnoise(x * 24, y * 24) * 0.6 + vnoise(x * 7 + 5, y * 7) * 0.4;
      var L = 0.24 + 0.1 * (tex - 0.5);
      if (ax < 1) {
        var du = yU - y, dl = y - yL;
        if (du > 0) {
          var yCr = yUo - 0.12 * Math.pow(wu, 0.6) + 0.04 * (1 - OP) * wu;
          if (y > yCr) L += 0.12 * Math.sqrt(wu);
          L -= 0.2 * Math.exp(-Math.pow((y - yCr) / 0.024, 2)) * Math.pow(wu, 0.7);
          L += 0.06 * Math.exp(-Math.pow((y - yCr + 0.12) / 0.08, 2)) * wu;
          if (du < 0.03) L *= 0.08 + 0.5 * du / 0.03;
          var x0 = x - du * 0.95 * x - du * du * 3.2 * x;
          var u = x0 * 30 + 0.6 * vnoise(x0 * 20, 3);
          var len = (0.05 + 0.12 * wu) * (0.7 + 0.6 * hash(Math.floor(u), 3));
          if (du < len) {
            var fu = Math.abs(u - Math.floor(u) - 0.5);
            if (fu < 0.2 * (1 - du / len) + 0.04) L *= 0.1;
          }
        } else if (dl > 0) {
          if (dl < 0.018) L = (0.56 + 0.1 * tex) * (0.6 + 0.4 * wl);
          else if (dl < 0.03) L *= 0.3;
          L -= 0.13 * Math.exp(-Math.pow((y - (yL + 0.13 * wl)) / 0.035, 2)) * wl;
          var x1 = x - (dl - 0.03) * 0.8 * x;
          var u2 = x1 * 20 + 0.5 * vnoise(x1 * 15, 9);
          var len2 = 0.05 * wl * (0.6 + 0.8 * hash(Math.floor(u2), 5));
          if (dl > 0.03 && dl - 0.03 < len2 && Math.abs(u2 - Math.floor(u2) - 0.5) < 0.14) L *= 0.25;
        }
      }
      zone = Z_SKIN;
      return fade * clamp01((0.5 - L) * 1.7);
    }

    /* ------------------------------------------------------ the logo mask */
    var MS = 160, mask = null, word = null, logoMix = 0, logoOn = false, glow = 0;
    function setLogo(svg, name) {
      mask = null; word = null;
      var path = svg && svg.querySelector('path');
      if (!path) return;
      var vb = (svg.getAttribute('viewBox') || '0 0 100 100').split(/[\s,]+/).map(Number);
      var m = document.createElement('canvas'); m.width = m.height = MS;
      var mx = m.getContext('2d');
      var s = MS / Math.max(vb[2], vb[3]);
      mx.setTransform(s, 0, 0, s, (MS - vb[2] * s) / 2 - vb[0] * s, (MS - vb[3] * s) / 2 - vb[1] * s);
      try { mx.fill(new Path2D(path.getAttribute('d'))); } catch (err) { return; }
      var data = mx.getImageData(0, 0, MS, MS).data;
      mask = new Uint8Array(MS * MS);
      for (var i = 0; i < mask.length; i++) mask[i] = data[i * 4 + 3];
      word = toIdx((name || 'NOVA').toUpperCase().replace(/[^A-Z]/g, '') || 'NOVA');
    }
    // the pupil is a little convex mirror: the logo bulges in its centre
    function logoAt(px, py) {
      if (!mask) return 0;
      var r2 = px * px + py * py;
      if (r2 >= 1) return 0;
      var f = 1 + 0.32 * r2, size = 0.6; // share of the pupil the logo covers
      var sx = px * f / size, sy = py * f / size;
      if (sx <= -1 || sx >= 1 || sy <= -1 || sy >= 1) return 0;
      var a = mask[((sy + 1) * 0.5 * MS | 0) * MS + ((sx + 1) * 0.5 * MS | 0)] / 255;
      // revealed from the centre outwards
      return a * ss(Math.sqrt(r2) - 0.25, Math.sqrt(r2) + 0.05, logoMix * 1.3);
    }

    /* -------------------------------------------------------------- state */
    // modes: out (leaving the pupil) → live → logo → dive
    var mode = 'off', modeT = 0, running = false, last = 0, startT = 0;
    var openAmt = 1, blinkT = -1, nextBlink = 0;
    var tx = 0, ty = 0, gx = 0, gy = 0, lastMove = -1e9, nextSaccade = 0, sx = 0, sy = 0;
    var pupil = 0.96, pupilTarget = 0.34, hovering = false, glitch = 0.0015, onFrame = null;

    function aim(px, py) {
      var vx = (px - CX) / (E * 1.05), vy = (py - CY) / (E * 0.8);
      tx = vx / Math.sqrt(1 + vx * vx); ty = vy / Math.sqrt(1 + vy * vy);
    }
    function onMove(e) { lastMove = performance.now(); if (mode === 'live' || mode === 'out') aim(e.clientX, e.clientY); }

    function update(now, dt) {
      var t = now - startT, et = now - modeT;
      var still = mode === 'logo' || mode === 'dive';

      // gaze: wanders, follows the pointer; holds still once the logo is there
      if (still || (mode === 'out' && et < 1500)) { tx = 0; ty = 0; }
      else if (now - lastMove > 2600) {
        if (now > nextSaccade) {
          sx = (Math.random() * 2 - 1) * 0.5; sy = (Math.random() * 2 - 1) * 0.35;
          if (Math.random() < 0.4) { sx = 0; sy = 0; }
          nextSaccade = now + 700 + Math.random() * 1900;
        }
        tx = sx; ty = sy;
      }
      var kk = 1 - Math.exp(-dt * (still ? 6 : 12));
      gx += (tx - gx) * kk; gy += (ty - gy) * kk;
      GX = gx + 0.006 * Math.sin(t * 0.013) * (still ? 0.3 : 1);
      GY = gy + 0.005 * Math.cos(t * 0.017) * (still ? 0.3 : 1);
      ICX = GX * 0.36; ICY = 0.04 + GY * 0.14;
      var gm = Math.hypot(GX, GY);
      if (gm > 1e-4) { NX = GX / gm; NY = GY / gm; FS = Math.min(0.32, gm * 0.3); } else FS = 0;

      // lids: blinks while it listens, never while you leave it or dive in
      var b = 1;
      if (blinkT >= 0) {
        var e = now - blinkT;
        if (e < 80) b = 1 - (e / 80) * (e / 80);
        else if (e < 120) b = 0;
        else if (e < 320) { var s = (e - 120) / 200; b = 1 - Math.pow(1 - s, 3); }
        else { blinkT = -1; nextBlink = now + 2400 + Math.random() * 4000; }
      } else if (mode === 'live' && now > nextBlink && !reduce) blinkT = now;
      OP = openAmt * b;

      // pupil: wide open when you come out of it, opens again for the logo
      pupilTarget = mode === 'dive' ? 0.96 : mode === 'logo' ? (hovering ? 0.66 : 0.6) : 0.34;
      if (mode === 'out') pupil = 0.96 - 0.62 * easeInOut(Math.min(1, et / 2000));
      else pupil += (pupilTarget - pupil) * (1 - Math.exp(-dt * (mode === 'dive' ? 7 : 2.6)));
      PU = pupil + 0.01 * Math.sin(t * 0.0011) + 0.006 * Math.sin(t * 0.0037);

      if (logoOn && logoMix < 1 && et > 500) logoMix = Math.min(1, logoMix + dt * 0.75);
      glow += ((hovering ? 1 : 0) - glow) * (1 - Math.exp(-dt * 8));

      // the camera: out of the pupil, then (on click) back into it
      ZM = 1; ZX = ICX; ZY = ICY; glitch = 0.0015;
      if (mode === 'out' && !reduce) {
        var zt = Math.max(0, Math.min(1, (et - 200) / 1700));
        ZM = Math.exp((1 - easeInOut(zt)) * Math.log(70));
        glitch = 0.0015 + (1 - zt) * 0.05;
        if (zt >= 1) setMode('live');
      } else if (mode === 'out') setMode('live');
      if (mode === 'dive') {
        var dz = Math.max(0, Math.min(1, (et - 120) / 900));
        ZM = Math.exp(easeInOut(dz) * Math.log(70));
        glitch = 0.0015 + dz * 0.05;
      }
    }

    function setMode(m) { mode = m; modeT = performance.now(); if (m === 'live') nextBlink = modeT + 1200; }

    /* ------------------------------------------------------------- render */
    function lvl(v) { var l = (clamp01(v) * (LEVELS - 1) + 0.5) | 0; return l; }
    // two passes: the shades of every cell go into a tiny image drawn once,
    // smoothed, across the screen (a wash, like an engraving's tint); then
    // the glyphs are written on top in a darker ink
    var wash = document.createElement('canvas'), washX = wash.getContext('2d'), washImg = null;
    var gCi = new Uint16Array(0), gLv = new Uint8Array(0);
    function draw(now) {
      if (!washImg || washImg.width !== cols || washImg.height !== rows) {
        wash.width = cols; wash.height = rows;
        washImg = washX.createImageData(cols, rows);
        gCi = new Uint16Array(cols * rows); gLv = new Uint8Array(cols * rows);
      }
      var px = washImg.data, secs = now * 0.001, warp = ZM > 1 ? 1 + (ZM - 1) * 0.06 : 1;
      for (var r = 0; r < rows; r++) {
        var y = ((r + 0.5) * ch - CY) / E;
        var off = rowBase[r] + Math.floor(secs * rowSpeed[r] * warp);
        for (var c = 0; c < cols; c++) {
          var L = field(((c + 0.5) * cw - CX) / E, y);
          var k = off + c, ci = SPACE, v = 1, tone = 1, bold = 0, o = r * cols + c;
          if (zone === Z_SKIN) {
            v = 1 - L * 0.95; tone = 1 - L * 0.8;
            if (L >= 0.05) { ci = SRC_I[k % SN]; bold = L > 0.55 ? 1 : 0; }
          } else if (zone === Z_SPEC) { // corneal light
            tone = 1;
            if (overPupil) { ci = DENSE_I[k % DN]; v = 1; bold = 1; tone = 0.25; }
          } else if (zone === Z_PUPIL) { // a black disc, written in light grey
            tone = 0;
            var lg = logoOn ? logoAt(PX, PY) : 0;
            if (lg > 0.02) { // the logo, reflected
              ci = word[k % word.length]; bold = 1;
              v = 0.3 + 0.66 * lg * (0.9 + 0.1 * Math.sin(secs * 2.2 + c * 0.3)) + 0.06 * glow;
              tone = 0.42 * lg; // a pale glow behind its glyphs: the reflection
            } else { ci = DENSE_I[k % DN]; v = 0.2; }
          } else if (zone === Z_IRIS) {
            v = 0.06 + L * 0.72; tone = 1 - (1 - v) * 0.85;
            ci = DENSE_I[k % DN]; bold = v < 0.22 ? 1 : 0;
          } else if (zone === Z_SCLERA) { // barely grey: a white eye
            v = 0.5 + 0.5 * L; tone = 1 - (1 - v) * 0.85;
            if (v < 0.96) { ci = DENSE_I[k % DN]; bold = v < 0.6 ? 1 : 0; }
          }
          if (ci !== SPACE && Math.random() < glitch) ci = GLITCH_I[(Math.random() * GN) | 0];
          if (zone === Z_SKIN) v -= 0.24; // ink a little darker than its wash
          else if (zone === Z_IRIS || zone === Z_SCLERA) v -= 0.14;
          gCi[o] = ci; gLv[o] = bold * LEVELS + lvl(v);
          var g = INK + (255 - INK) * clamp01(tone);
          px[o * 4] = px[o * 4 + 1] = px[o * 4 + 2] = g; px[o * 4 + 3] = 255;
        }
      }
      washX.putImageData(washImg, 0, 0);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(wash, 0, 0, cols * cwPx, rows * chPx);
      for (var o2 = 0, n = cols * rows; o2 < n; o2++) {
        var cc = gCi[o2]; if (cc === SPACE) continue;
        var cx2 = o2 % cols, ry = (o2 - cx2) / cols;
        ctx.drawImage(atlas, cc * cwPx, gLv[o2] * chPx, cwPx, chPx, cx2 * cwPx, ry * chPx, cwPx, chPx);
      }
    }

    function loop(now) {
      if (!running) return;
      requestAnimationFrame(loop);
      if ((cv.clientWidth || window.innerWidth) !== W || (cv.clientHeight || window.innerHeight) !== H) resize();
      var dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
      update(now, dt);
      if (W > 0 && H > 0) {
        var t0 = performance.now(); draw(now);
        // a slow device gets bigger glyphs (fewer cells), once
        drawMs += (performance.now() - t0 - drawMs) * 0.1;
        if (++frames > 30 && drawMs > 40 && coarse < 1 && !window.__eyeFine) { coarse++; frames = 0; drawMs = 0; resize(); }
      }
      if (onFrame) onFrame();
    }

    return {
      start: function (cb, limit) {
        onFrame = cb || null; bottomLimit = limit || null;
        mask = null; word = null; logoOn = false; logoMix = 0; hovering = false; glow = 0;
        gx = gy = tx = ty = 0; pupil = reduce ? 0.34 : 0.96; blinkT = -1;
        startT = performance.now(); last = 0;
        setMode('out');
        resize();
        if (!running) { running = true; window.addEventListener('pointermove', onMove, { passive: true }); requestAnimationFrame(loop); }
      },
      logo: function (svg, name) { setLogo(svg, name); logoOn = !!mask; logoMix = reduce ? 1 : 0; setMode('logo'); },
      hover: function (on) { hovering = !!on; },
      dive: function () { hovering = false; setMode('dive'); },
      stop: function () { running = false; window.removeEventListener('pointermove', onMove); },
      // where the pupil is on screen, in CSS px
      pupil: function () {
        return { x: CX + (ZX + (ICX - ZX) * ZM) * E, y: CY + (ZY + (ICY - ZY) * ZM) * E, r: IR * PU * E * ZM };
      }
    };
  }

  window.NovaPoleEye = create;
})();
