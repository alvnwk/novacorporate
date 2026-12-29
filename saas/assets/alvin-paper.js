/* ==========================================================================
   Alvin Nowakowski (EI) — turns a quote or a contract into a page:
   NovaPaper.html(doc) for the preview, NovaPaper.pdf(doc) for the PDF file.
   Both read the same list of blocks, so they always say the same thing.
   Documents are in French; the workspace around them is in English.
   ========================================================================== */
(function () {
  'use strict';
  const N = window.Nova;
  const { esc } = N;
  const T = window.NovaAlvin;
  const NB = '\u00a0';

  /* ---------------------------------------------------------- French values */
  const eur = (cents) => (cents / 100).toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }).replace(/\s/g, NB) + NB + '€';
  const cents = (v) => Math.round((Number(v) || 0) * 100);
  const MONTHS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  function frDate(iso) {
    const [y, m, d] = String(iso || '').split('-').map(Number);
    return y && m && d ? `${d === 1 ? '1er' : d}${NB}${MONTHS[m - 1]}${NB}${y}` : '';
  }
  const days = (n) => `${Number(n) || 0}${NB}jour${Number(n) > 1 ? 's' : ''}`;
  /* French spacing: no line break before : ; ! ? » % € nor inside "article L. 1". */
  const typo = (s) => String(s).replace(/ ([:;!?»%€])/g, NB + '$1').replace(/« /g, '«' + NB).replace(/(\d) (?=(jours?|mois|ans)\b)/g, '$1' + NB).replace(/(\d) (?=B\b)/g, '$1' + NB).replace(/\b(articles?|n°|L\.|R\.|D\.) (?=[\dLRDC])/g, '$1' + NB);
  const oneLine = (s) => String(s == null ? '' : s).replace(/\s*\n\s*/g, ', ').replace(/\*\*|\[\[|\]\]/g, '').trim();
  const lower = (s) => (/^\p{Lu}\p{Ll}/u.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s);
  const todo = (label) => `[[${label}]]`;

  function totals(q) {
    const total = (q.lines || []).reduce((s, l) => s + Math.round(cents(l.price) * (Number(l.qty) || 0)), 0);
    const deposit = Math.round((total * (Number(q.deposit) || 0)) / 100);
    return { total, deposit, balance: total - deposit };
  }

  /* ----------------------------------------------------- text -> blocks */
  function fill(text, vars) {
    return text.replace(/\{([a-z_]+)\}/g, (m, k) => (k === 'espace' ? m : k in vars ? vars[k] : todo(k)));
  }
  function parse(text) {
    const out = [];
    let box = null;
    String(text).split('\n').forEach((raw) => {
      const l = raw.trim();
      if (l.startsWith('> ') || l === '>') { if (!box) out.push((box = { t: 'box', lines: [] })); box.lines.push(l.slice(1).trim()); return; }
      box = null;
      if (!l) return;
      if (l === '{espace}') out.push({ t: 'gap', h: 11 });
      else if (l.startsWith('## ')) out.push({ t: 'h2', text: l.slice(3) });
      else if (l.startsWith('# ')) out.push({ t: 'h1', text: l.slice(2) });
      else if (l.startsWith('- ')) out.push({ t: 'li', text: l.slice(2) });
      else if (/^\[ ?\] /.test(l)) out.push({ t: 'check', text: l.replace(/^\[ ?\] /, '') });
      else out.push({ t: 'p', text: l });
    });
    return out;
  }
  /* "a **b** [[c]]" -> [{s, b, todo}] */
  function runs(text) {
    return typo(text).split(/(\*\*.+?\*\*|\[\[.+?\]\])/).filter(Boolean).map((s) => (s.startsWith('**') ? { s: s.slice(2, -2), b: true } : s.startsWith('[[') ? { s: `[${s.slice(2, -2)}]`, todo: true } : { s }));
  }

  /* ----------------------------------------------------- document -> blocks */
  function parties(biz, c, names) {
    const person = c.type === 'person';
    const lines = (s) => String(s || '').split('\n').map((x) => oneLine(x)).filter(Boolean);
    return {
      t: 'parties', cols: [
        { label: names[0], lines: ['**Alvin Nowakowski, entrepreneur individuel (EI)**']
          .concat(lines(biz.address).length ? lines(biz.address) : [todo('votre adresse')])
          .concat([biz.siret ? `SIRET : ${oneLine(biz.siret)}` : todo('votre SIRET'), oneLine(biz.email), biz.phone ? oneLine(biz.phone) : todo('votre téléphone')]).filter(Boolean) },
        { label: names[1], lines: [c.name ? `**${oneLine(c.name)}**` : todo('nom du client')]
          .concat(lines(c.address).length ? lines(c.address) : [todo('adresse du client')])
          .concat([!person && c.siret ? `SIRET : ${oneLine(c.siret)}` : '', !person && c.rep ? `Représenté par ${oneLine(c.rep)}` : '', oneLine(c.email), oneLine(c.phone)]).filter(Boolean) },
      ],
    };
  }
  /* The provider's half of the signature block: the hint, or the date and the signature. */
  /* A signature is a vector drawing { w, h, path } (or a picture, for the first ones). */
  const okPath = (s) => !!s && s.w > 0 && s.h > 0 && /^(M-?[\d.]+ -?[\d.]+(C(-?[\d.]+ ?){6})+Z)+$/.test(s.path || '');
  const okImg = (s) => !!s && /^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(s.img || '');
  function signHtml(s) {
    if (okPath(s)) return `<svg class="sg" viewBox="0 0 ${Number(s.w)} ${Number(s.h)}" width="${Number(s.w)}" height="${Number(s.h)}" role="img" aria-label="Signature"><path d="${s.path}" fill="#1a1a19" fill-rule="evenodd"/></svg>`;
    return okImg(s) ? `<img src="${esc(s.img)}" alt="Signature">` : '';
  }
  function mine(signed, hint) {
    if (!okPath(signed) && !okImg(signed)) return ['Le prestataire', hint];
    const place = oneLine(signed.place);
    return ['Le prestataire', `${place ? `À ${place}, le` : 'Le'} ${frDate(signed.date)}`, signed];
  }
  const optionKey = (q, key) => (q.lines || []).some((l) => l.key === key);

  function quoteDoc(q, cfg) {
    const t = totals(q);
    return {
      name: `Devis ${q.number}`, size: 9.4, lh: 1.5, fine: 0.92, sections: [[
        { t: 'header', title: 'Devis', number: q.number },
        parties(cfg.biz, q.client || {}, ['Prestataire', 'Client']),
        { t: 'meta', items: [['Date', frDate(q.date)], ['Valable jusqu’au', frDate(q.valid_until)], ['Délai de réalisation', days(q.delay)], ['Projet', oneLine(q.project)]] },
        { t: 'table', head: ['Prestation', 'Quantité', 'Prix unitaire', 'Total'], rows: (q.lines || []).map((l) => ({ label: oneLine(l.label), desc: oneLine(l.desc), cells: [String(Number(l.qty) || 0).replace('.', ','), eur(cents(l.price)), eur(Math.round(cents(l.price) * (Number(l.qty) || 0)))] })) },
        { t: 'totals', big: ['Total à payer', eur(t.total)], small: t.deposit ? [[`Acompte de ${q.deposit} % à la signature`, eur(t.deposit)], ['Solde à la livraison', eur(t.balance)]] : [['À payer à la livraison', eur(t.total)]], note: oneLine(cfg.biz.vat) },
      ].concat(parse(fill(cfg.texts.quote, varsFor(q, null, cfg)))).concat([
        { t: 'sign', cols: [mine(q.signed, 'Date et signature'), ['Le client', 'Date, signature et mention « Bon pour accord »']] },
      ])],
    };
  }

  function varsFor(q, contract, cfg) {
    const t = totals(q), b = cfg.biz, balanceDays = days(q.balance_days == null ? cfg.terms.balance : q.balance_days);
    /* The contract follows what the quote says: option chosen, or removal written in the offer. */
    const inOffer = (q.lines || []).some((l) => T.offers.some((o) => o.key === l.key) && /retrait de la signature/i.test(l.desc || ''));
    const signature = (optionKey(q, 'signature') ? T.signature.removed : inOffer ? T.signature.included : T.signature.kept).replace('{prix_signature}', eur(cents(cfg.prices.signature)).replace(',00', ''));
    return {
      adresse: b.address ? oneLine(b.address) : todo('votre adresse'),
      telephone: b.phone ? oneLine(b.phone) : todo('votre téléphone'),
      mediateur: b.mediator ? oneLine(b.mediator) : todo('nom, adresse et site du médiateur'),
      email: oneLine(b.email), siret: oneLine(b.siret), tva: oneLine(b.vat),
      client: oneLine((q.client || {}).name) || todo('nom du client'),
      projet: oneLine(q.project),
      devis_numero: q.number, devis_date: frDate(q.date),
      contrat_numero: contract ? contract.number : '', contrat_date: contract ? frDate(contract.date) : '',
      prestations: (q.lines || []).map((l) => `- **${oneLine(l.label)}**${Number(l.qty) !== 1 ? ` (quantité : ${String(l.qty).replace('.', ',')})` : ''}${l.desc ? ` : ${lower(oneLine(l.desc))}` : ''}`).join('\n'),
      total: eur(t.total), acompte: eur(t.deposit), acompte_et: t.deposit ? 'de l’acompte et ' : '', solde: eur(t.balance), acompte_pourcent: `${q.deposit || 0}${NB}%`,
      echeancier: t.deposit
        ? `- Acompte de ${q.deposit} %, soit **${eur(t.deposit)}**, à la signature du contrat.\n- Solde, soit **${eur(t.balance)}**, à la livraison, dans les ${balanceDays} suivant la réception de la facture.`
        : `- La totalité, à la livraison, dans les ${balanceDays} suivant la réception de la facture.`,
      delai: days(q.delay),
      prix_retouche: eur(cents(cfg.prices.retouche)).replace(',00', ''),
      signature,
    };
  }

  function contractDoc(c, cfg) {
    const q = c.quote, vars = varsFor(q, c, cfg);
    const sections = [[
      { t: 'header', title: 'Contrat de création de site internet', number: c.number },
      parties(cfg.biz, q.client || {}, ['Le prestataire', 'Le client']),
    ].concat(parse(fill(c.text || cfg.texts.contract, vars))).concat([
      { t: 'sign', cols: [mine(c.signed, 'Lieu, date et signature'), ['Le client', 'Lieu, date, signature et mention « Lu et approuvé »']] },
    ])];
    if (c.annex) sections.push(parse(fill(cfg.texts.annex, vars)));
    return { name: `Contrat ${c.number}`, size: 9, lh: 1.48, sections };
  }

  /* =============================================================== preview */
  /* The AN logo: white letters on a black square of 100 x 100 with rounded corners (22). */
  const LOGO = [[[16.79, 74], [38.23, 27], [47.03, 27], [25.58, 74]], [[41.03, 27], [49.97, 27], [73.47, 74], [64.53, 74]], [[40, 27], [48, 27], [48, 74], [40, 74]], [[68, 27], [76, 27], [76, 74], [68, 74]], [[30, 57], [44, 57], [44, 63], [30, 63]]];
  const inline = (text) => runs(text).map((r) => (r.b ? `<b>${esc(r.s)}</b>` : r.todo ? `<mark>${esc(r.s)}</mark>` : esc(r.s))).join('');
  function blockHtml(b) {
    switch (b.t) {
      case 'header': return `<header class="pp-top"><svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="22"/>${LOGO.map((p) => `<polygon points="${p.map((x) => x.join(',')).join(' ')}"/>`).join('')}</svg><p>EI Alvin Nowakowski<small>Création de sites internet</small></p></header><div class="pp-title"><h2>${esc(b.title)}</h2><small>N° ${esc(b.number)}</small></div>`;
      case 'parties': return `<div class="pp-two">${b.cols.map((c) => `<div class="pp-box"><small>${esc(c.label)}</small>${c.lines.map((l) => `<p>${inline(l)}</p>`).join('')}</div>`).join('')}</div>`;
      case 'meta': return `<div class="pp-meta">${b.items.map(([l, v]) => `<div><small>${esc(l)}</small><b>${esc(typo(v)) || '—'}</b></div>`).join('')}</div>`;
      case 'table': return `<table class="pp-table"><thead><tr>${b.head.map((h) => `<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${b.rows.map((r) => `<tr><td><b>${esc(typo(r.label))}</b>${r.desc ? `<small>${esc(typo(r.desc))}</small>` : ''}</td>${r.cells.map((c, i) => `<td data-l="${esc(b.head[i + 1])}">${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
      case 'totals': return `<div class="pp-tot"><p class="big"><span>${esc(b.big[0])}</span><span>${esc(b.big[1])}</span></p>${b.small.map(([l, v]) => `<p><span>${esc(typo(l))}</span><span>${esc(v)}</span></p>`).join('')}</div><p class="pp-vat">${esc(typo(b.note))}</p>`;
      case 'h1': return `<h2 class="pp-h1">${inline(b.text)}</h2>`;
      case 'h2': return `<h3>${inline(b.text)}</h3>`;
      case 'li': return `<p class="pp-li">${inline(b.text)}</p>`;
      case 'check': return `<p class="pp-check">${inline(b.text)}</p>`;
      case 'gap': return '<div class="pp-gap"></div>';
      case 'box': return `<div class="pp-form">${b.lines.map((l) => `<p>${inline(l)}</p>`).join('')}</div>`;
      case 'sign': return `<div class="pp-two pp-sign">${b.cols.map(([a, c, sg]) => `<div><b>${esc(a)}</b><small>${esc(typo(c))}</small>${sg ? signHtml(sg) : ''}</div>`).join('')}</div>`;
      default: return `<p>${inline(b.text)}</p>`;
    }
  }
  /* A title and the text under it sit side by side: title on the left, text on the right. */
  function sectionHtml(blocks) {
    let out = '', open = false;
    const close = () => { if (open) out += '</div></div>'; open = false; };
    blocks.forEach((b) => {
      if (b.t === 'h2') { close(); out += `<div class="pp-art">${blockHtml(b)}<div>`; open = true; return; }
      if (b.t === 'sign' || b.t === 'h1') close();
      out += blockHtml(b);
    });
    close();
    return out;
  }
  const html = (doc) => `<article class="paper${doc.fine ? ' paper--fine' : ''}" lang="fr">${doc.sections.map((s) => `<section>${sectionHtml(s)}</section>`).join('')}</article>`;

  /* =================================================================== PDF */
  let lib = null;
  function load() {
    if (window.jspdf) return Promise.resolve(window.jspdf.jsPDF);
    lib = lib || new Promise((ok, ko) => {
      const s = document.createElement('script');
      s.src = '/saas/assets/vendor/jspdf-4.2.1.min.js';
      s.onload = () => ok(window.jspdf.jsPDF);
      s.onerror = () => { lib = null; s.remove(); ko(new Error('The PDF tool could not be loaded. Check your connection and try again.')); };
      document.head.appendChild(s);
    });
    return lib;
  }

  /* The PDF's built-in Helvetica covers Western European letters only: others are replaced (Ł -> L). */
  const EXTRA = '€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ', MAP = { 'ł': 'l', 'Ł': 'L', 'đ': 'd', 'Đ': 'D', 'ı': 'i', '−': '-', '‑': '-', '\u202f': ' ', '\u2009': ' ' };
  let replaced = false;
  function safe(s) {
    return Array.from(String(s).replace(/\u00a0/g, ' ')).map((ch) => {
      const code = ch.codePointAt(0);
      if ((code >= 32 && code < 127) || (code > 160 && code < 256) || EXTRA.includes(ch)) return ch;
      if (ch in MAP) { if (/\p{L}/u.test(ch)) replaced = true; return MAP[ch]; }
      replaced = true;
      const base = ch.normalize('NFD').charAt(0);
      return base.charCodeAt(0) < 256 ? base : '?';
    }).join('');
  }

  /* Letter widths of Helvetica (Adobe font metrics, 1/1000 of the size): regular, bold. */
  const AFM = [
    '278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584',
    '278 333 474 556 556 889 722 238 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 333 333 584 584 584 611 975 722 722 722 722 667 611 778 722 278 556 722 611 833 722 778 667 778 722 667 611 722 667 944 667 667 611 333 278 333 584 556 333 556 611 556 611 556 333 611 611 278 278 556 278 889 611 611 611 611 389 556 333 611 556 778 556 556 500 389 280 389 584',
  ].map((t) => t.split(' ').map(Number));
  /* €: 556 in Arial but 744 in the Mac's Helvetica; the larger one never overlaps. */
  const WIDE = { '€': 744, '‚': [222, 278], 'ƒ': 556, '„': [333, 500], '…': 1000, '†': 556, '‡': 556, 'ˆ': 333, '‰': 1000, '‹': 333, 'Œ': 1000, '‘': [222, 278], '’': [222, 278], '“': [333, 500], '”': [333, 500], '•': 350, '–': 556, '—': 1000, '˜': 333, '™': 1000, '›': 333, 'œ': 944,
    '¡': 333, '¢': 556, '£': 556, '¤': 556, '¥': 556, '¦': [260, 280], '§': 556, '¨': 333, '©': 737, 'ª': 370, '«': 556, '¬': 584, '\u00ad': 333, '®': 737, '¯': 333, '°': 400, '±': 584, '²': 333, '³': 333, '´': 333, 'µ': [556, 611], '¶': [537, 556], '·': 278, '¸': 333, '¹': 333, 'º': 365, '»': 556, '¼': 834, '½': 834, '¾': 834, '¿': 611, 'Æ': 1000, 'Ð': 722, '×': 584, 'Ø': 778, 'Þ': 667, 'ß': 611, 'æ': 889, 'ð': [556, 611], '÷': 584, 'ø': 611, 'þ': [556, 611], 'ì': 278, 'í': 278, 'î': 278, 'ï': 278 };
  const charWidth = (ch, bold) => { const w = WIDE[ch]; if (w) return w.length ? w[bold ? 1 : 0] : w; return AFM[bold ? 1 : 0][ch.normalize('NFD').charCodeAt(0) - 32] || 556; };

  /* SIDE: width of the left column that holds the titles. */
  const L = 20, R = 190, W = R - L, SIDE = 46, TOP = 20, BOTTOM = 275, PT = 0.3528;
  const INK = '#1a1a19', SOFT = '#5d5a54', MUTE = '#75716a', LINE = '#dedbd3';

  function layout(JsPDF, doc, scale) {
    const d = new JsPDF({ unit: 'mm', format: 'a4', compress: true });
    const base = doc.size * scale, body = base * (doc.fine || 1), tone = doc.fine ? SOFT : INK;
    let y = TOP, side = 0, artEnd = 0; /* side: SIDE once a title is on the left · artEnd: bottom of that title */
    const font = (size, bold) => { d.setFont('helvetica', bold ? 'bold' : 'normal'); d.setFontSize(size); };
    const width = (s, size, bold) => (Array.from(safe(s)).reduce((sum, ch) => sum + charWidth(ch, bold), 0) / 1000) * size * PT;
    const text = (s, x, yy, o) => {
      o = o || {};
      const size = o.size || base; font(size, o.bold); d.setTextColor(o.color || INK);
      d.text(safe(s), o.right ? x - width(s, size, o.bold) : x, yy);
    };
    const newPage = () => { d.addPage(); y = TOP; artEnd = 0; };
    const endArt = () => { y = Math.max(y, artEnd); artEnd = 0; side = 0; };
    const room = (h) => { if (y + h > BOTTOM) newPage(); };

    /* Cuts runs into lines; a no-break space never cuts. */
    function wrap(rs, w, size) {
      const lines = [[]]; let cur = 0;
      const words = [];
      rs.forEach((r) => r.s.split(/( +)/).filter(Boolean).forEach((s) => words.push({ s, b: r.b, todo: r.todo, glue: false })));
      /* words that touch (e.g. "**a**,") stay together */
      const groups = [];
      words.forEach((t) => { const sp = /^ +$/.test(t.s), last = groups[groups.length - 1]; if (sp) groups.push({ sp: true, ts: [t] }); else if (last && !last.sp) last.ts.push(t); else groups.push({ ts: [t] }); });
      groups.forEach((g) => {
        const gw = g.ts.reduce((s, t) => s + (t.w = width(t.s, size, t.b)), 0);
        if (g.sp) { if (cur) { lines[lines.length - 1].push(...g.ts); cur += gw; } return; }
        if (cur && cur + gw > w) { lines.push([]); cur = 0; }
        lines[lines.length - 1].push(...g.ts); cur += gw;
      });
      return lines.map((ln) => { while (ln.length && /^ +$/.test(ln[ln.length - 1].s)) ln.pop(); return ln; });
    }
    function drawLine(ln, x, yy, size, color) {
      let i = 0;
      while (i < ln.length) {
        let j = i, s = '', w = 0;
        while (j < ln.length && !!ln[j].b === !!ln[i].b && !!ln[j].todo === !!ln[i].todo) { s += ln[j].s; w += ln[j].w; j++; }
        if (ln[i].todo) { d.setFillColor('#ffe9a8'); d.roundedRect(x - 0.4, yy - size * PT * 0.82, w + 0.8, size * PT * 1.12, 0.6, 0.6, 'F'); }
        text(s, x, yy, { size, bold: ln[i].b, color });
        x += w; i = j;
      }
    }
    /* Flowing paragraph: never leaves a single line at the bottom or the top of a page. */
    function para(rs, x, w, o) {
      o = o || {};
      const size = o.size || base, lh = size * PT * (o.lh || doc.lh), lines = wrap(rs, w, size);
      let left = lines.length, k = 0;
      while (left) {
        let fit = Math.floor((BOTTOM - y + 0.01) / lh);
        if (fit < left) { if (left - fit === 1) fit--; if (fit < 2 && y > TOP) { newPage(); continue; } fit = Math.max(1, fit); }
        const n = Math.min(fit, left);
        for (let i = 0; i < n; i++, k++) { if (o.first && k === 0) o.first(y + lh * 0.72); drawLine(lines[k], x, y + lh * 0.72, size, o.color); y += lh; }
        left -= n;
        if (left) newPage();
      }
    }
    const heightOf = (rs, w, size, k) => wrap(rs, w, size).length * size * PT * (k || doc.lh);

    const hair = (x1, x2, yy) => { d.setDrawColor(LINE); d.setLineWidth(0.2); d.line(x1, yy, x2, yy); };
    const SIGN = 31;
    function drawSign(sg, x, yy, k) {
      d.setFillColor(INK);
      sg.path.split('Z').filter(Boolean).forEach((loop) => {
        const [start, ...curves] = loop.slice(1).split('C').map((c) => c.trim().split(' ').map((v, i) => (i % 2 ? yy : x) + Number(v) * k));
        d.moveTo(...start); curves.forEach((c) => d.curveTo(...c)); d.close();
      });
      d.fillEvenOdd();
    }
    /* Room a block needs so that the title before it is not left alone at the bottom of a page. */
    function keepOf(b, after) {
      if (!b) return 0;
      if (b.t === 'box') return boxHeight(b);
      if (!b.text) return 0;
      const dx = b.t === 'li' ? 4.2 : b.t === 'check' ? 5.4 : 0, lh = body * PT * doc.lh, n = wrap(runs(b.text), W - SIDE - dx, body).length;
      if (after && after.t === 'sign') return n * lh + SIGN + 8;
      if (after && after.t === 'gap') return n * lh + after.h;
      return (n <= 3 ? n : 2) * lh;
    }
    const boxHeight = (b) => b.lines.reduce((h, l) => h + heightOf(runs(l), W - SIDE, body) + 1.7, 0);

    const draw = {
      header(b) {
        const k = 11 / 100;
        d.setFillColor('#000000'); d.roundedRect(L, y, 11, 11, 2.42, 2.42, 'F');
        d.setFillColor('#f5f5f2');
        LOGO.forEach((p) => d.lines(p.slice(1).map((q, i) => [q[0] - p[i][0], q[1] - p[i][1]]), L + p[0][0] * k, y + p[0][1] * k, [k, k], 'F', true));
        text('EI Alvin Nowakowski', R, y + 4.6, { size: 9, right: true });
        text('Création de sites internet', R, y + 8.8, { size: 8.4, color: MUTE, right: true });
        y += 27;
        text(b.title, L, y, { size: b.title.length > 12 ? 18 : 24, bold: true });
        text(`N° ${b.number}`, R, y, { size: 9, color: MUTE, right: true });
        y += 10;
      },
      h1(b) { endArt(); room(16); para(runs(b.text).map((r) => Object.assign(r, { b: true })), L, W, { size: 18 * scale, lh: 1.25 }); y += 4; },
      parties(b) {
        const gap = 8, w = (W - gap) / 2, lh = base * PT * 1.5;
        const cols = b.cols.map((c) => c.lines.map((l) => wrap(runs(l), w, base)).flat());
        const h = 6 + Math.max(...cols.map((c) => c.length)) * lh;
        room(h);
        cols.forEach((lines, i) => {
          const x = L + i * (w + gap);
          text(b.cols[i].label, x, y + 2.6, { size: 8.4 * scale, color: MUTE });
          lines.forEach((ln, k) => drawLine(ln, x, y + 5 + lh * (k + 0.74), base));
        });
        y += h + 3 * scale;
      },
      meta(b) {
        const w = W / b.items.length, cols = b.items.map(([, v]) => wrap([{ s: typo(v) || '—' }], w - 4, base)), lh = base * PT * 1.4;
        y += 3 * scale; room(12);
        b.items.forEach(([l], i) => { text(l, L + i * w, y + 2.6, { size: 8.4 * scale, color: MUTE }); cols[i].forEach((ln, k) => drawLine(ln, L + i * w, y + 7.4 + k * lh, base)); });
        y += 7.4 + Math.max(...cols.map((c) => c.length)) * lh + 4 * scale;
      },
      table(b) {
        const xs = [R - 50, R - 25, R], w = W - 66, small = 8.6 * scale;
        const head = () => { b.head.forEach((h, i) => text(h, i ? xs[i - 1] : L, y + 3, { size: 8.4 * scale, color: MUTE, right: i > 0 })); y += 5.6; hair(L, R, y); };
        y += 1; room(20); head();
        b.rows.forEach((r) => {
          const lab = wrap([{ s: typo(r.label), b: true }], w, base), desc = r.desc ? wrap([{ s: typo(r.desc) }], w, small) : [];
          const l1 = base * PT * 1.4, l2 = small * PT * 1.5, pad = 3 * scale, h = 2 * pad + lab.length * l1 + (desc.length ? 0.6 : 0) + desc.length * l2;
          if (y + h > BOTTOM) { newPage(); head(); }
          const y0 = y + pad;
          lab.forEach((ln, k) => drawLine(ln, L, y0 + l1 * (k + 0.74), base));
          desc.forEach((ln, k) => drawLine(ln, L, y0 + lab.length * l1 + 0.6 + l2 * (k + 0.78), small, MUTE));
          r.cells.forEach((c, i) => text(c, xs[i], y0 + l1 * 0.74, { right: true }));
          y += h; hair(L, R, y);
        });
      },
      totals(b) {
        const x = R - 72, step = 5.4 * scale;
        y += 4 * scale; room(12 + b.small.length * step + 6);
        text(b.big[0], x, y + 4.6, { size: 13, bold: true }); text(b.big[1], R, y + 4.6, { size: 13, bold: true, right: true });
        y += 8;
        b.small.forEach(([l, v]) => { text(typo(l), x, y + 3.8, { color: SOFT }); text(v, R, y + 3.8, { color: SOFT, right: true }); y += step; });
        y += 1.6;
        wrap([{ s: typo(b.note) }], W, 8.4 * scale).forEach((ln) => { const lw = ln.reduce((s, t) => s + t.w, 0); drawLine(ln, R - lw, y + 3.4, 8.4 * scale, MUTE); y += 4.2; });
        y += 3 * scale;
      },
      h2(b, next, prev, after) {
        endArt();
        if (y > TOP) y += 4.4 * scale;
        const lh = body * PT * doc.lh, lines = wrap(runs(b.text).map((r) => Object.assign(r, { b: true })), SIDE - 6, body);
        room(Math.max(lines.length * lh, keepOf(next, after)) + 0.1);
        lines.forEach((ln, k) => drawLine(ln, L, y + lh * (k + 0.72), body));
        artEnd = y + lines.length * lh + 1; side = SIDE;
      },
      p(b, next, prev) {
        const rs = runs(b.text), w = W - side;
        if (next && next.t === 'sign') room(heightOf(rs, w, body) + SIGN + 8); /* the last sentence stays with the signatures */
        if (next && next.t === 'gap') room(heightOf(rs, w, body) + next.h);
        if (prev && prev.t === 'li') y += 0.8;
        para(rs, L + side, w, { size: body, color: tone }); y += 1.2;
      },
      li(b) { para(runs(b.text), L + side + 4.2, W - side - 4.2, { size: body, color: tone, first: (yy) => { d.setFillColor(MUTE); d.circle(L + side + 0.8, yy - body * PT * 0.3, 0.4, 'F'); } }); y += 0.6; },
      check(b) { y += 0.6; para(runs(b.text), L + side + 5.4, W - side - 5.4, { size: body, first: (yy) => { d.setDrawColor(INK); d.setLineWidth(0.2); d.rect(L + side + 0.1, yy - 2.6, 3, 3); } }); y += 1.4; },
      gap(b) { y += b.h; },
      box(b) {
        const h = boxHeight(b);
        if (h < BOTTOM - TOP) room(h);
        b.lines.forEach((l, i) => { para(runs(l), L + side, W - side, { size: body, color: i ? INK : MUTE }); y += 1.7; });
      },
      sign(b) {
        const gap = 8, w = (W - gap) / 2;
        endArt(); y += 6; room(SIGN);
        b.cols.forEach(([a, c, sg], i) => {
          const x = L + i * (w + gap);
          hair(x, x + w, y);
          text(a, x, y + 5.4, { size: 9, bold: true }); text(typo(c), x, y + 9.6, { size: 8.4, color: MUTE });
          if (sg) { const k = Math.min(52 / sg.w, 16 / sg.h); if (okPath(sg)) drawSign(sg, x, y + 15, k); else d.addImage(sg.img, 'PNG', x, y + 15, sg.w * k, sg.h * k); }
        });
        y += SIGN;
      },
    };
    let main = 0;
    doc.sections.forEach((s, i) => {
      if (i) { endArt(); newPage(); }
      s.forEach((b, k) => draw[b.t](b, s[k + 1], s[k - 1], s[k + 2]));
      if (!i) main = d.getNumberOfPages();
    });
    return { d, main, text };
  }

  async function pdf(doc) {
    const JsPDF = await load();
    replaced = false;
    /* Slightly smaller text if that saves a page (e.g. signatures alone on the last one). */
    let best = layout(JsPDF, doc, 1);
    for (const k of [0.97, 0.94, 0.91]) { if (best.main === 1) break; const t = layout(JsPDF, doc, k); if (t.main < best.main) { best = t; break; } }
    const { d, text } = best, n = d.getNumberOfPages();
    for (let i = 1; i <= n; i++) {
      d.setPage(i);
      text(`EI Alvin Nowakowski · ${doc.name}`, L, 287, { size: 7.5, color: MUTE });
      text(`${i} / ${n}`, R, 287, { size: 7.5, color: MUTE, right: true });
    }
    d.setProperties({ title: doc.name, author: 'EI Alvin Nowakowski', creator: 'EI Alvin Nowakowski' });
    d.setLanguage('fr-FR');
    return { file: d, name: `${doc.name}.pdf`, pages: n, replaced };
  }

  window.NovaPaper = { charWidth, signHtml, html, pdf, quoteDoc, contractDoc, totals, eur, cents, frDate };
})();
