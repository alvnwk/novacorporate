/* ==========================================================================
   Interface language: English (original texts, in the code) or French.
   In French, the texts of the page are replaced as they appear, using the
   dictionary in fr.js. Content written by members is never translated:
   it sits in elements marked data-raw (or in fields).
   ========================================================================== */
(function () {
  'use strict';
  const KEY = 'nova-lang';
  let lang = 'en';
  try { if (localStorage.getItem(KEY) === 'fr') lang = 'fr'; } catch (e) { /* not remembered */ }
  const fr = lang === 'fr';
  const D = { words: {}, nouns: {}, patterns: [], context: [] };
  const cache = new Map();
  const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const NB = '\u00a0';
  const tidy = (s) => s.replace(/ ([:;?!»%€])/g, NB + '$1').replace(/« /g, '«' + NB);

  /* "Question {n} of {m}": {n…} number · {t…} translated too · {x…} left as is */
  function compile([en, out]) {
    const names = [];
    const re = en.replace(/[.*+?^$()|[\]\\]/g, '\\$&').replace(/\{(\w+)\}/g, (_, k) => { names.push(k); return k[0] === 'n' ? '(\\d[\\d.,\\s\\u202f]*)' : '(.+?)'; });
    return { re: new RegExp('^' + re + '$'), names, out: tidy(out) };
  }
  function add(d) {
    Object.keys(d.words).forEach((k) => { D.words[k] = tidy(d.words[k]); });
    Object.assign(D.nouns, d.nouns);
    D.patterns = D.patterns.concat(d.patterns.map(compile));
    D.context = D.context.concat(d.context.map(([sel, map]) => [sel, map]));
  }
  function one(s) {
    if (has(D.words, s)) return D.words[s];
    const c = /^(\d[\d.,\s\u202f\u00a0]*) ([A-Za-z][a-z ]*)$/.exec(s);
    if (c) {
      const w = has(D.nouns, c[2]) ? D.nouns[c[2]] : has(D.nouns, c[2].replace(/s$/, '')) ? D.nouns[c[2].replace(/s$/, '')] : null;
      if (w) return c[1] + NB + (parseFloat(c[1].replace(/[\s\u202f\u00a0]/g, '')) < 2 ? w[0] : w[1] || w[0] + 's');
    }
    for (const p of D.patterns) {
      const m = p.re.exec(s);
      if (m) return p.out.replace(/\{(\w+)\}/g, (_, k) => { const v = m[p.names.indexOf(k) + 1]; return k[0] === 't' ? tr(v) : v; });
    }
    return null;
  }
  function listOf(s) {
    const parts = s.split(/, | and /);
    return parts.length > 1 && parts.every((p) => has(D.words, p)) ? parts.map((p) => D.words[p]).join(', ').replace(/, ([^,]*)$/, s.includes(' and ') ? ' et $1' : ', $1') : null;
  }
  /* Returns the French text, or the text itself when there is no translation. */
  function tr(text) {
    if (!fr || text == null) return text;
    const src = String(text);
    if (cache.has(src)) return cache.get(src);
    const [, a, core, z] = /^(\s*)([\s\S]*?)(\s*)$/.exec(src);
    const s = core.replace(/[ \n\r\t]+/g, ' ');
    let out = null;
    if (/[A-Za-z]/.test(s)) {
      out = one(s);
      if (out == null) out = listOf(s);
      if (out == null && s.includes('·')) out = s.split(/(\s*·\s*)/).map((x) => (/^\s*·\s*$|^$/.test(x) ? x : tr(x))).join('');
    }
    const r = out == null ? src : a + out + z;
    if (cache.size > 4000) cache.clear();
    cache.set(src, r);
    return r;
  }

  /* ------------------------------------------------------- applied to the page */
  const RAW = '[data-raw],.paper,textarea,script,style';
  const ATTRS = ['title', 'aria-label', 'placeholder', 'data-l', 'alt'];
  const done = new WeakMap();
  function textNode(n) {
    const v = n.nodeValue;
    if (!/[A-Za-z]/.test(v) || done.get(n) === v) return;
    const el = n.parentElement;
    if (!el || el.closest(RAW)) return;
    const word = v.trim();
    const ctx = D.context.find(([sel, map]) => has(map, word) && el.closest(sel));
    const out = ctx ? v.replace(word, ctx[1][word]) : tr(v);
    /* an <option> without a value uses its text as the value: keep the original one */
    if (out !== v && el.tagName === 'OPTION' && !el.hasAttribute('value')) el.setAttribute('value', word);
    done.set(n, out);
    if (out !== v) n.nodeValue = out;
  }
  function attrs(el) {
    if (el.matches('[data-raw],.paper,.paper *')) return;
    let seen = done.get(el);
    ATTRS.forEach((k) => {
      const v = el.getAttribute(k);
      if (!v || (seen && seen[k] === v)) return;
      const out = tr(v);
      if (!seen) { seen = {}; done.set(el, seen); }
      seen[k] = out;
      if (out !== v) el.setAttribute(k, out);
    });
  }
  function apply(root) {
    if (!fr) return root;
    if (root.nodeType === 3) { textNode(root); return root; }
    if (root.nodeType !== 1 && root.nodeType !== 11) return root;
    if (root.nodeType === 1) attrs(root);
    const w = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) { if (n.nodeType === 3) textNode(n); else attrs(n); }
    return root;
  }
  function start() {
    document.documentElement.lang = lang;
    if (!fr) return;
    apply(document.documentElement);
    new MutationObserver((list) => list.forEach((m) => {
      if (m.type === 'childList') m.addedNodes.forEach(apply);
      else if (m.type === 'characterData') textNode(m.target);
      else attrs(m.target);
    })).observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
  }

  /* ---------------------------------------------------------------- FR / EN */
  /* Changing language reloads the page: warn if something typed would be lost. */
  const EDITOR = '.builder,.ballot-form,.ig-form';
  let typed = '';
  document.addEventListener('input', (e) => { if (e.target.closest && e.target.closest(EDITOR)) typed = location.href; });
  const unsaved = () => typed === location.href && !!document.querySelector(EDITOR);
  function set(l) { try { localStorage.setItem(KEY, l); } catch (e) { /* not remembered */ } location.reload(); }
  const button = () => (fr
    ? '<button class="icon-btn tb-lang" type="button" data-action="lang" data-raw lang="en" aria-label="Switch to English" title="Switch to English">EN</button>'
    : '<button class="icon-btn tb-lang" type="button" data-action="lang" data-raw lang="fr" aria-label="Passer en français" title="Passer en français">FR</button>');

  window.NovaLang = { lang, fr, locale: fr ? 'fr-FR' : 'en-GB', add, start, tr, apply, set, unsaved, button, pick: (en, f) => (fr ? f : en) };
})();
