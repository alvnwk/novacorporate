/* ==========================================================================
   NOVA CORPORATE — changing page without cutting the music
   Safari lets no new page start a sound without a click, so a real page change
   always stops the music. While it plays, a link to another page of the site
   is fetched and put in place of this one, in the same window: the address,
   Back and Forward, the soft transition and each page's own scripts all work
   as usual. With the music off, or for anything that is not a page of this
   site (Archè, the private space, the game, other sites), nothing changes:
   the browser simply opens the link.
   Loaded after js/music.js and before the page's own scripts.
   ========================================================================== */
(function () {
  'use strict';
  var win = window, doc = document, root = doc.documentElement, music = win.NovaMusic;
  if (!music || !win.fetch || !win.DOMParser || !win.Promise || !history.pushState) return;

  var OTHER = /^\/(saas|arche|escld\/|thefinalshard\/play)/;   // not pages of the public site
  var STAYS = /(^|\/)js\/(lang|music|pages)\.js/;              // already here, never run twice
  var calm = win.matchMedia('(prefers-reduced-motion: reduce)');
  var listen = EventTarget.prototype.addEventListener;
  var later = win.setTimeout.bind(win);

  /* ---------------- what a page sets going, stopped when it is left */
  var undo = [], age = 0;
  [win, doc, root].forEach(function (t) {
    t.addEventListener = function (type, fn, opt) {
      undo.push(function () { t.removeEventListener(type, fn, opt); });
      return listen.call(t, type, fn, opt);
    };
  });
  var every = win.setInterval.bind(win), frame = win.requestAnimationFrame.bind(win);
  win.setInterval = function () { var id = every.apply(win, arguments); undo.push(function () { clearInterval(id); }); return id; };
  win.setTimeout = function (fn, ms) {
    if (typeof fn !== 'function') return later(fn, ms);
    var born = age, args = Array.prototype.slice.call(arguments, 2);
    return later(function () { if (born === age) fn.apply(win, args); }, ms);
  };
  win.requestAnimationFrame = function (fn) { var born = age; return frame(function (t) { if (born === age) fn(t); }); };

  /* --------------------------------------------------- reading a page */
  var read = {};
  function fetchPage(url) {
    var key = url.origin + url.pathname + url.search, old = read[key];
    if (old && Date.now() - old.at < 30000) return old.page;
    var page = fetch(key, { credentials: 'same-origin' }).then(function (r) {
      if (!r.ok || r.redirected || !/html/.test(r.headers.get('content-type') || '')) return null;
      return r.text();
    });
    page.catch(function () { delete read[key]; });
    read[key] = { at: Date.now(), page: page };
    return page;
  }
  function parse(html) {
    var d = html && new DOMParser().parseFromString(html, 'text/html');
    // only our own pages, the ones with the music button
    return d && d.querySelector('.hd-music') && !d.querySelector('meta[http-equiv="refresh"]') ? d : null;
  }

  /* --------------------------------------------------- putting it here */
  function dress(el, like) {
    Array.prototype.slice.call(el.attributes).forEach(function (a) { el.removeAttribute(a.name); });
    Array.prototype.slice.call(like.attributes).forEach(function (a) { el.setAttribute(a.name, a.value); });
  }
  function run(old) {
    return new Promise(function (done) {
      if (STAYS.test(old.getAttribute('src') || '')) return done();
      var s = doc.createElement('script');
      Array.prototype.slice.call(old.attributes).forEach(function (a) { s.setAttribute(a.name, a.value); });
      s.async = false;
      if (old.hasAttribute('src')) { s.onload = s.onerror = done; }
      else s.textContent = old.textContent;
      if (old.ownerDocument === doc && old.parentNode) old.parentNode.replaceChild(s, old); else doc.head.appendChild(s);
      if (!old.hasAttribute('src')) done();
    });
  }
  function inOrder(scripts) { return scripts.reduce(function (p, s) { return p.then(function () { return run(s); }); }, Promise.resolve()); }
  function atMost(ms, p) { return Promise.race([p, new Promise(function (ok) { later(ok, ms); })]); }

  function swap(d, url, y) {
    // leave the old page
    age++;
    undo.splice(0).forEach(function (f) { f(); });
    doc.querySelectorAll('audio, video').forEach(function (m) { m.pause(); });

    // head: keep the style sheets both pages share, replace the rest
    var kept = {}, sheets = [], first = [];
    var isSheet = function (n) { return n.nodeName === 'LINK' && /\bstylesheet\b/.test(n.rel); };
    var full = function (n) { return new URL(n.getAttribute('href'), url).href; };
    var wanted = {};
    d.head.querySelectorAll('link').forEach(function (n) { if (isSheet(n)) wanted[full(n)] = 1; });
    Array.prototype.slice.call(doc.head.children).forEach(function (n) {
      if (isSheet(n) && wanted[n.href] && !kept[n.href]) kept[n.href] = 1; else n.remove();
    });
    Array.prototype.slice.call(d.head.children).forEach(function (n) {
      if (n.nodeName === 'SCRIPT') { first.push(n); return; }
      if (isSheet(n) && kept[full(n)]) return;
      var c = doc.importNode(n, true);
      if (isSheet(n) && new URL(full(n)).origin === location.origin) sheets.push(new Promise(function (ok) { c.onload = c.onerror = ok; }));
      doc.head.appendChild(c);
    });

    dress(root, d.documentElement);
    return inOrder(first).then(function () {
      dress(doc.body, d.body);
      doc.body.innerHTML = d.body.innerHTML;
      music.arrived();
      return atMost(2500, Promise.all(sheets));
    }).then(function () {
      var all = Array.prototype.slice.call(doc.body.querySelectorAll('script'));
      var slow = function (s) { return s.hasAttribute('defer') && s.hasAttribute('src'); };
      return atMost(2000, inOrder(all.filter(function (s) { return !slow(s); }).concat(all.filter(slow))));
    }).then(function () {
      here = location.pathname + location.search;
      place(y);
      var main = doc.querySelector('main');
      if (main) { main.tabIndex = -1; main.style.outline = 'none'; main.focus({ preventScroll: true }); }
    });
  }
  function place(y) {
    var id = decodeURIComponent(location.hash.slice(1)), goal = y == null && id && doc.getElementById(id);
    if (goal) goal.scrollIntoView({ behavior: 'instant' }); else win.scrollTo({ top: y || 0, left: 0, behavior: 'instant' });
  }

  /* ---------------------------------------------------------- the visit */
  var here = location.pathname + location.search;
  var entry = 0, count = 0, heights = {}, turn = 0;   // where each step of the history was scrolled to

  function visit(href, back) {
    var url = new URL(href, location.href), mine = ++turn;
    var plain = function () { if (back) location.reload(); else location.href = url.href; };
    fetchPage(url).then(parse).then(function (d) {
      if (mine !== turn) return;
      if (!d) return plain();
      if (!back) {
        if (!entry) { entry = Date.now(); history.replaceState({ nova: entry }, ''); }
        heights[entry] = win.pageYOffset;
        entry = Date.now() + (++count);
        history.pushState({ nova: entry }, '', url.href);
      }
      history.scrollRestoration = 'manual';
      var go = function () { return swap(d, url, back ? back.y : null); };
      if (!doc.startViewTransition || calm.matches || doc.hidden) return go();
      var t = doc.startViewTransition(go);
      t.ready.catch(function () {});
      t.finished.catch(function () {});
      return t.updateCallbackDone;
    }).catch(function () { if (mine === turn) plain(); });
  }

  listen.call(win, 'popstate', function (e) {
    var id = e.state && e.state.nova;
    var same = location.pathname + location.search === here;
    if (same && history.scrollRestoration !== 'manual') return;   // an anchor on a page we never changed
    if (entry) heights[entry] = win.pageYOffset;
    entry = id || 0;
    if (same) place(heights[entry]);
    else visit(location.href, { y: heights[entry] || (location.hash ? null : 0) });
  });
  // a reload, or coming back from another site, is the browser's business
  listen.call(win, 'pagehide', function () { history.scrollRestoration = 'auto'; });

  /* ---------------------------------------------------------- the links */
  function linkOf(e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || !/^https?:$/.test(a.protocol) || (a.target && a.target !== '_self') || a.hasAttribute('download')) return null;
    return a;
  }
  function ours(u) { return u.origin === location.origin && !OTHER.test(u.pathname); }
  var samePage = function (u) { return u.origin === location.origin && u.pathname + u.search === location.pathname + location.search; };

  listen.call(doc, 'click', function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !music.playing()) return;
    var a = linkOf(e);
    if (!a) return;
    if (samePage(a)) { // the page we are on: back to its top, without reloading it
      if (!a.hash) { e.preventDefault(); win.scrollTo({ top: 0, behavior: calm.matches ? 'instant' : 'smooth' }); }
      return;
    }
    if (ours(a)) { e.preventDefault(); visit(a.href); }
    else music.leaving(220);
  });
  // read it as soon as it is pointed at: the change is then immediate
  ['pointerover', 'touchstart'].forEach(function (type) {
    listen.call(doc, type, function (e) {
      if (!music.playing()) return;
      var a = linkOf(e);
      if (a && ours(a) && !samePage(a)) fetchPage(new URL(a.href));
    }, { passive: true });
  });

  // for scripts that change page themselves: true when it is taken care of
  win.NovaPages = {
    go: function (href) {
      if (!music.playing() || !ours(new URL(href, location.href))) return false;
      visit(href);
      return true;
    }
  };
})();
