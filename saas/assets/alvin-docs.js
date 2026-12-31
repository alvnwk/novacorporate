/* ==========================================================================
   Alvin Nowakowski (EI) — pages "Quotes" and "Contracts" of /saas-alvin/.
   Wording and prices: alvin-texts.js · preview and PDF: alvin-paper.js.
   Stored as items: kind "quote", "contract" and one "doc_settings".
   A draft always follows the current settings; once marked as sent, a document
   keeps the wording and details it had that day (field "frozen").
   Alvin's own signature is drawn or imported in Settings (private database,
   never in this public code). Signing a document copies it there with a date
   (field "signed") and freezes the wording; editing the document removes it.
   ========================================================================== */
(function () {
  'use strict';
  const N = window.Nova, T = window.NovaAlvin, Paper = window.NovaPaper;
  const { esc, icon } = N;
  const E = { draft: null, seq: 0 };
  let C = null;

  const Q_STATUS = [['draft', 'Draft'], ['sent', 'Sent'], ['accepted', 'Accepted'], ['declined', 'Declined']];
  const C_STATUS = [['draft', 'Draft'], ['sent', 'Sent'], ['signed', 'Signed'], ['ended', 'Ended']];
  const TONE = { accepted: ' badge--ok', signed: ' badge--ok', sent: ' badge--warn', declined: ' badge--danger' };

  /* ------------------------------------------------------------- settings */
  const settingsItem = () => C.rows('doc_settings')[0];
  /* Settings saved before the prices of 29/12/2026 (no "rev") kept a copy of every
     starting value: the untouched ones are dropped, so that they follow the new ones. */
  const REV = 2;
  function upgrade(s) {
    if (s.rev >= REV) return s;
    const out = Object.assign({}, s);
    Object.keys(T.previous).forEach((g) => {
      if (!s[g]) return;
      out[g] = Object.assign({}, s[g]);
      Object.keys(T.previous[g]).forEach((k) => { if (out[g][k] === T.previous[g][k]) delete out[g][k]; });
    });
    return out;
  }
  function config() {
    const s = upgrade(settingsItem() || {});
    const texts = Object.assign({}, T.texts, s.texts);
    Object.keys(T.texts).forEach((k) => { if (String(texts[k]).replace(/\r/g, '') === T.texts[k].replace(T.INDY_LINE, '')) texts[k] = T.texts[k]; });
    return { biz: Object.assign({}, T.biz, s.biz), terms: Object.assign({}, T.terms, s.terms), prices: Object.assign({}, T.prices, s.prices), texts };
  }
  async function saveSettings(patch) {
    const it = settingsItem(), data = Object.assign({ title: 'Quote and contract settings' }, it ? upgrade(C.clean(it)) : {}, { rev: REV });
    Object.keys(patch).forEach((k) => { data[k] = Object.assign({}, data[k], patch[k]); });
    if (it) await C.update(it.id, data); else await C.create('doc_settings', data);
  }
  const cfgOf = (doc) => doc.frozen || config();
  const quotes = () => C.rows('quote').sort((a, b) => String(b.number).localeCompare(String(a.number)));
  const contracts = () => C.rows('contract').sort((a, b) => String(b.number).localeCompare(String(a.number)));
  const contractFor = (id) => contracts().find((c) => c.quote_id === id);
  const paperOf = (kind, d) => (kind === 'quote' ? Paper.quoteDoc(d, cfgOf(d)) : Paper.contractDoc(d, cfgOf(d)));

  /* -------------------------------------------------------------- helpers */
  const addDays = (iso, n) => { const d = N.parseDay(iso); d.setDate(d.getDate() + (Number(n) || 0)); return N.isoDay(d); };
  function nextNumber(kind, letter, date) {
    const pre = `${letter}-${String(date).slice(0, 4)}-`;
    const max = C.rows(kind).reduce((m, r) => (String(r.number).startsWith(pre) ? Math.max(m, parseInt(String(r.number).slice(pre.length), 10) || 0) : m), 0);
    return pre + String(max + 1).padStart(3, '0');
  }
  const money = (cents) => N.fmtMoney(cents / 100);
  const expired = (q) => q.status === 'sent' && q.valid_until && q.valid_until < C.today();
  function badge(d, list) {
    if (expired(d)) return '<span class="badge badge--danger">Expired</span>';
    return `<span class="badge${TONE[d.status] || ''}">${esc((list.find((s) => s[0] === d.status) || list[0])[1])}</span>`;
  }
  const crumb = (page, last) => `<p class="crumb mono">${esc(C.P.name)} <span>/</span> <a href="#${page}">${N.cap(page)}</a> <span>/</span> ${esc(last)}</p>`;
  const titleFor = (number, client) => `${number} · ${client || 'No name'}`;
  const settingsBtn = () => `<a class="btn" href="#quotes/settings">${icon('sliders')}Settings</a>`;

  function missing(cfg, d, kind) {
    const out = [];
    if (!cfg.biz.address) out.push('your address');
    if (!cfg.biz.phone) out.push('your phone number');
    if (kind === 'contract' && d && d.annex && !cfg.biz.mediator) out.push('the consumer mediator');
    const c = d && (kind === 'contract' ? d.quote.client : d.client);
    if (c && !c.address) out.push('the client’s address');
    return out;
  }
  const listAnd = (a) => (a.length < 2 ? a.join('') : `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}`);
  function notice(list) {
    return list.length ? `<div class="card doc-note">${icon('alert')}<p>Missing on this document: <b>${esc(listAnd(list))}</b>. ${list.some((x) => x.startsWith('your') || x.includes('mediator')) ? '<a href="#quotes/settings">Fill in the settings</a>' : ''}</p></div>` : '';
  }

  /* ================================================================= lists */
  function listPage(view, o) {
    const all = o.all, sums = o.sums ? o.sums(all) : '';
    view.innerHTML = `
      ${C.head(o.title, sums || C.plural(all.length, o.one), `${settingsBtn()}${all.length || o.canAdd ? C.addBtn(o.add) : ''}`)}
      <section class="card pad">
        ${all.length ? `<div class="rows">${all.map((d) => `
          <div class="row">
            <span class="doc-ico">${icon(o.icon)}</span>
            <button class="row-main" type="button" data-act="open" data-id="${d.id}"><b data-raw>${esc(o.client(d).name || N.L.tr('No name'))}</b><small>${esc(d.number)} · ${esc(N.fmtDate(d.date))}${o.quote(d).project ? ' · ' + esc(o.quote(d).project) : ''}</small></button>
            <span class="doc-amount">${esc(money(Paper.totals(o.quote(d)).total))}</span>
            ${badge(d, o.status)}
          </div>`).join('')}</div>` : o.empty}
      </section>`;
    view.onclick = (e) => {
      const b = e.target.closest('[data-act]');
      if (!b) return;
      if (b.dataset.act === 'open') C.go(`${o.page}/${b.dataset.id}`);
      if (b.dataset.act === 'add') o.onAdd();
    };
  }

  function renderQuotes(view, ctx) {
    C = ctx;
    const sub = C.sub();
    if (sub === 'settings') return renderSettings(view);
    if (sub === 'new' || /\/edit$/.test(sub)) return renderEditor(view, sub === 'new' ? null : sub.replace(/\/edit$/, ''));
    if (sub) { const q = quotes().find((x) => x.id === sub); if (q) return renderDoc(view, 'quote', q); return C.go('quotes'); }
    listPage(view, {
      title: 'Quotes', one: 'quote', page: 'quotes', icon: 'file', all: quotes(), status: Q_STATUS, add: 'New quote', canAdd: false,
      client: (q) => q.client || {}, quote: (q) => q,
      sums: (all) => { const wait = all.filter((q) => q.status === 'sent' && !expired(q)); return `${C.plural(all.length, 'quote')}${wait.length ? ` · ${esc(money(wait.reduce((s, q) => s + Paper.totals(q).total, 0)))} waiting for an answer` : ''}`; },
      empty: C.empty('file', 'No quotes yet', 'Choose an offer, its options and the client: the quote is written for you, ready to save as a PDF.', C.addBtn('Create the first quote')),
      onAdd: () => { E.draft = null; C.go('quotes/new'); },
    });
  }

  function renderContracts(view, ctx) {
    C = ctx;
    const sub = C.sub();
    if (sub) { const c = contracts().find((x) => x.id === sub); if (c) return renderDoc(view, 'contract', c); return C.go('contracts'); }
    const ready = quotes().filter((q) => ['sent', 'accepted'].includes(q.status) && !contractFor(q.id));
    listPage(view, {
      title: 'Contracts', one: 'contract', page: 'contracts', icon: 'sign', all: contracts(), status: C_STATUS, add: 'New contract', canAdd: false,
      client: (c) => c.quote.client || {}, quote: (c) => c.quote,
      empty: C.empty('sign', 'No contracts yet', ready.length ? 'A contract is written from a quote that was sent or accepted.' : 'A contract is written from a quote. Create a quote first, then mark it as sent or accepted.', ready.length ? C.addBtn('Create a contract') : '<a class="btn" href="#quotes">Open quotes</a>'),
      onAdd: () => (ready.length ? newContract(ready) : N.toast('First mark a quote as sent or accepted.', 'error')),
    });
  }

  /* ======================================================== quote editor */
  const line = (o) => ({ k: ++E.seq, key: o.key || '', label: o.label || '', desc: o.desc || '', qty: o.qty == null ? 1 : o.qty, price: o.price == null ? '' : o.price });
  function blank() {
    const cfg = config(), date = C.today(), o = T.offers[1];
    return { id: null, client: { type: 'pro', name: '', address: '', siret: '', rep: '', email: '', phone: '' }, project: o.project, date, valid_until: addDays(date, cfg.terms.validity), delay: cfg.terms.delay, deposit: cfg.terms.deposit, balance_days: cfg.terms.balance, lines: [line(Object.assign({}, o, { price: cfg.prices[o.key] }))] };
  }
  const isOffer = (l) => T.offers.some((o) => o.key === l.key);
  const isAnim = (l) => T.animations.some((a) => a.key === l.key);
  const includes = (offerKey, key) => { const o = T.offers.find((x) => x.key === offerKey); return !!o && o.includes.includes(key); };

  /* The discount line follows the price of the offer; it leaves with an offer that has no discount. */
  const discountable = (offer) => !!offer && !T.discount.excluded.includes(offer.key);
  function syncDiscount(d) {
    const l = d.lines.find((x) => x.key === T.discount.key);
    if (!l) return;
    const o = d.lines.find(isOffer);
    if (!discountable(o)) { d.lines = d.lines.filter((x) => x !== l); return; }
    l.qty = 1;
    l.price = -Math.round((Number(o.price) || 0) * (Number(o.qty) || 0) * T.discount.rate) / 100;
  }

  function renderEditor(view, id) {
    if (!E.draft || (E.draft.id || null) !== (id || null)) {
      if (id) {
        const q = quotes().find((x) => x.id === id);
        if (!q || q.status !== 'draft') return C.go(q ? `quotes/${id}` : 'quotes');
        const d = JSON.parse(JSON.stringify(q));
        E.draft = Object.assign(blank(), d, { client: Object.assign(blank().client, d.client), lines: d.lines.map(line) });
      } else E.draft = blank();
      E.anims = E.draft.lines.some(isAnim);
    }
    const d = E.draft, c = d.client, cfg = config(), pro = c.type !== 'person';
    syncDiscount(d);
    const reduced = d.lines.some((l) => l.key === T.discount.key), canReduce = discountable(d.lines.find(isOffer));
    const offer = d.lines.find(isOffer), anims = d.lines.filter(isAnim).length, animIn = !!offer && includes(offer.key, 'animations'), known = {};
    const from = N.fmtMoney0(Math.min(...T.sizes.map((z) => Number(cfg.prices[z.key]))));
    quotes().forEach((q) => { if (q.client && q.client.name && !(q.client.name in known)) known[q.client.name] = q.client; });
    const f = (name, label, o) => { o = o || {}; const v = o.client ? c[name] : d[name]; const at = `id="q-${name}" data-${o.client ? 'c' : 'f'}="${name}"`; return `<div class="field${o.wide ? ' span-2' : ''}"><label for="q-${name}">${label}${o.opt ? '<em>optional</em>' : ''}</label>${o.area ? `<textarea ${at} rows="2" placeholder="${esc(o.ph || '')}">${esc(v)}</textarea>` : `<input ${at} type="${o.type || 'text'}" value="${esc(v)}" placeholder="${esc(o.ph || '')}"${o.attrs || ''} autocomplete="off">`}${o.hint ? `<small class="hint">${o.hint}</small>` : ''}</div>`; };
    view.innerHTML = `
      ${crumb('quotes', d.id ? d.number : 'New quote')}
      <div class="page-head"><div><h1 class="page-title">${d.id ? `Edit ${esc(d.number)}` : 'New quote'}</h1><p class="page-sub">The document itself is written in French.</p></div></div>
      <div class="cols cols--side doc-edit">
        <div class="stack builder">
          <section class="card pad">
            <div class="card-head"><h2 class="card-title">${icon('users')}Client</h2></div>
            <div class="form-grid">
              ${Object.keys(known).length && !d.id ? `<div class="field span-2"><label for="q-known">Existing client</label><select id="q-known" data-known><option value="">New client</option>${Object.keys(known).sort().map((k) => `<option${k === c.name ? ' selected' : ''}>${esc(k)}</option>`).join('')}</select></div>` : ''}
              <div class="field span-2"><span class="label">Type</span><div class="segctl" role="radiogroup" aria-label="Type of client">
                <label><input type="radio" name="q-type" data-type value="pro"${pro ? ' checked' : ''}><span>Business or association</span></label>
                <label><input type="radio" name="q-type" data-type value="person"${pro ? '' : ' checked'}><span>Individual</span></label></div></div>
              ${f('name', pro ? 'Name of the business' : 'First and last name', { client: 1, wide: 1 })}
              ${f('address', 'Address', { client: 1, wide: 1, area: 1, ph: 'Street\nPostcode and town' })}
              ${pro ? f('siret', 'SIRET', { client: 1, opt: 1 }) + f('rep', 'Represented by', { client: 1, opt: 1, ph: 'Name, position' }) : ''}
              ${f('email', 'Email', { client: 1, opt: 1, type: 'email' })}${f('phone', 'Phone', { client: 1, opt: 1, type: 'tel' })}
            </div>
          </section>

          <section class="card pad">
            <div class="card-head"><h2 class="card-title">${icon('grid')}Offer</h2></div>
            <div class="offer-grid" role="radiogroup" aria-label="Offer">${T.offers.map((o) => `
              <label class="offer"><input type="radio" name="q-offer" data-offer value="${o.key}"${offer && offer.key === o.key ? ' checked' : ''}><span><b>${esc(o.name)}</b><small>${esc(o.note)}</small><em>${esc(N.fmtMoney0 ? N.fmtMoney0(cfg.prices[o.key]) : N.fmtMoney(cfg.prices[o.key]))}</em></span></label>`).join('')}
              <label class="offer"><input type="radio" name="q-offer" data-offer value=""${offer ? '' : ' checked'}><span><b>Custom</b><small>Write your own lines</small><em>—</em></span></label>
            </div>
            <h3 class="group-title mono" style="margin:20px 0 6px">Options</h3>
            <div class="opt-grid">${T.options.map((o) => { const on = d.lines.some((l) => l.key === o.key), inc = !on && offer && includes(offer.key, o.key); return `<label class="check${inc ? ' is-inc' : ''}"><input type="checkbox" data-opt="${o.key}"${on || inc ? ' checked' : ''}${inc ? ' disabled' : ''}><span class="check-box">${icon('check')}</span><span>${esc(o.name)}<small class="hint">${inc ? (o.key === 'online' ? 'Included if the client takes a host and gives you access' : 'Included in this offer') : `${esc(N.fmtMoney(cfg.prices[o.key]))}${o.many ? ' each' : ''}`}</small></span></label>`; }).join('')}<label class="check"><input type="checkbox" data-discount${reduced ? ' checked' : ''}${canReduce ? '' : ' disabled'}><span class="check-box">${icon('check')}</span><span>${esc(T.discount.name)}<small class="hint">${canReduce ? 'On the offer. Student card, or declared non-profit' : 'Not on this offer'}</small></span></label></div>
            <div class="anim-head"><h3 class="group-title mono">Animations</h3><a class="btn btn-sm" href="${T.animationsUrl}" target="_blank" rel="noopener noreferrer">See the animations</a></div>
            ${animIn && !anims ? '<p class="hint">Included in this offer</p>' : `
            <details class="anims" data-anims${E.anims ? ' open' : ''}><summary><span>Choose animations</span><span class="hint">${anims ? `${anims} chosen` : `from ${from} each`}</span></summary>
              <p class="hint">Paid once. Approximate prices: adjust them in the lines below if needed.</p>
              <div class="opt-grid">${T.animations.map((a) => `<label class="check"><input type="checkbox" data-anim="${a.key}"${d.lines.some((l) => l.key === a.key) ? ' checked' : ''}><span class="check-box">${icon('check')}</span><span>${esc(a.name)}<small class="hint">${esc(N.fmtMoney0(cfg.prices[a.size]))}</small></span></label>`).join('')}</div>
            </details>`}
          </section>

          <section class="card pad">
            <div class="card-head"><h2 class="card-title">${icon('list')}Lines of the quote</h2></div>
            <p class="hint" style="margin:-6px 0 14px">Filled in by your choices above. You can change every text, quantity and price.</p>
            ${d.lines.map((l) => `
              <div class="qline" data-k="${l.k}">
                <div class="field qline-l"><label for="l-${l.k}">Service</label><input id="l-${l.k}" data-l="label" value="${esc(l.label)}"></div>
                <div class="field"><label for="n-${l.k}">Quantity</label><input id="n-${l.k}" data-l="qty" type="number" min="0" step="any" inputmode="decimal" value="${esc(l.qty)}"></div>
                <div class="field"><label for="p-${l.k}">Unit price (€)</label><input id="p-${l.k}" data-l="price" type="number" step="0.01" inputmode="decimal" value="${esc(l.price)}"></div>
                <button class="icon-btn danger" type="button" data-act="del-line" aria-label="Remove ${esc(l.label || 'this line')}" title="Remove">${icon('trash')}</button>
                <div class="field qline-d"><textarea data-l="desc" rows="2" aria-label="Description" placeholder="Description (optional)">${esc(l.desc)}</textarea></div>
              </div>`).join('') || '<p class="muted">No lines yet.</p>'}
            <button class="btn" type="button" data-act="add-line">${icon('plus')}Add a line</button>
          </section>

          <section class="card pad">
            <div class="card-head"><h2 class="card-title">${icon('calendar')}Terms</h2></div>
            <div class="form-grid">
              ${f('project', 'Project', { wide: 1 })}
              ${f('date', 'Date', { type: 'date' })}${f('valid_until', 'Valid until', { type: 'date' })}
              ${f('delay', 'Delivery time (days)', { type: 'number', attrs: ' min="1" step="1"', hint: 'Allow more during your exams.' })}
              ${f('deposit', 'Deposit (%)', { type: 'number', attrs: ' min="0" max="100" step="1"' })}
              ${f('balance_days', 'Days to pay the balance', { type: 'number', attrs: ' min="0" step="1"', hint: 'Used in the contract.' })}
            </div>
          </section>
        </div>
        <aside class="card pad doc-sum">
          <div data-sum></div>
          <p class="form-error" role="alert" data-err hidden></p>
          <button class="btn btn-primary" type="button" data-act="save">${d.id ? 'Save the quote' : 'Create the quote'}</button>
          <a class="btn" href="#quotes${d.id ? '/' + d.id : ''}" data-cancel>Cancel</a>
        </aside>
      </div>`;

    const sum = () => { syncDiscount(d); const dl = d.lines.find((l) => l.key === T.discount.key), field = dl && view.querySelector(`#p-${dl.k}`); if (field && field !== document.activeElement) field.value = dl.price; const t = Paper.totals(d); view.querySelector('[data-sum]').innerHTML = `<p class="kpi-label">Total</p><p class="kpi-value">${esc(money(t.total))}</p><p class="sum-l"><span>Deposit</span><b>${esc(money(t.deposit))}</b></p><p class="sum-l"><span>Balance</span><b>${esc(money(t.balance))}</b></p>`; };
    const again = (focus) => { const y = window.scrollY; renderEditor(view, id); window.scrollTo(0, y); const el = focus && view.querySelector(focus); if (el) el.focus({ preventScroll: true }); };
    sum();

    view.oninput = (e) => {
      const t = e.target;
      if (t.dataset.c) c[t.dataset.c] = t.value;
      if (t.dataset.f) {
        d[t.dataset.f] = t.value;
        if (t.dataset.f === 'date' && t.value) { d.valid_until = addDays(t.value, cfg.terms.validity); view.querySelector('#q-valid_until').value = d.valid_until; }
      }
      if (t.dataset.l) { const l = d.lines.find((x) => x.k === Number(t.closest('[data-k]').dataset.k)); if (l) l[t.dataset.l] = t.value; }
      sum();
    };
    view.onchange = (e) => {
      const t = e.target;
      if (t.dataset.known != null) { Object.assign(c, blank().client, known[t.value] || {}); again('#q-known'); }
      if (t.dataset.type != null) { c.type = t.value; again(`[data-type][value="${t.value}"]`); }
      if (t.dataset.offer != null) {
        const o = T.offers.find((x) => x.key === t.value), i = d.lines.findIndex(isOffer), old = i >= 0 && T.offers.find((x) => x.key === d.lines[i].key);
        if (i >= 0) d.lines.splice(i, 1);
        if (o) { d.lines.unshift(line(Object.assign({}, o, { price: cfg.prices[o.key] }))); if (!d.project || (old && d.project === old.project)) d.project = o.project; }
        if (o) d.lines = d.lines.filter((l) => !o.includes.includes(l.key) && !(o.includes.includes('animations') && isAnim(l)));
        again(`[data-offer][value="${t.value}"]`);
      }
      if (t.dataset.discount != null) {
        if (t.checked) d.lines.push(line(T.discount)); else d.lines = d.lines.filter((l) => l.key !== T.discount.key);
        again('[data-discount]');
      }
      if (t.dataset.opt) {
        const o = T.options.find((x) => x.key === t.dataset.opt);
        if (t.checked) d.lines.push(line(Object.assign({}, o, { price: cfg.prices[o.key] }))); else d.lines = d.lines.filter((l) => l.key !== o.key);
        again(`[data-opt="${o.key}"]`);
      }
      if (t.dataset.anim) {
        const a = T.animations.find((x) => x.key === t.dataset.anim);
        E.anims = true;
        if (t.checked) d.lines.push(line(Object.assign({}, a, { price: cfg.prices[a.size] }))); else d.lines = d.lines.filter((l) => l.key !== a.key);
        again(`[data-anim="${a.key}"]`);
      }
    };
    view.onclick = async (e) => {
      if (e.target.closest('[data-cancel]')) { E.draft = null; return; }
      if (e.target.closest('[data-anims] > summary')) E.anims = !e.target.closest('[data-anims]').open;
      const b = e.target.closest('[data-act]');
      if (!b) return;
      if (b.dataset.act === 'add-line') { d.lines.push(line({})); again(); view.querySelector(`#l-${d.lines[d.lines.length - 1].k}`).focus(); }
      if (b.dataset.act === 'del-line') { const k = Number(b.closest('[data-k]').dataset.k); d.lines = d.lines.filter((l) => l.k !== k); again(); }
      if (b.dataset.act === 'save') {
        const err = view.querySelector('[data-err]'), fail = (m, sel) => { err.textContent = m; err.hidden = false; const el = sel && view.querySelector(sel); if (el) el.focus(); };
        err.hidden = true;
        if (!c.name.trim()) return fail('Enter the client’s name.', '#q-name');
        if (!d.lines.length) return fail('Add at least one line.');
        const bad = d.lines.find((l) => !String(l.label).trim() || l.price === '' || isNaN(Number(l.price)) || !(Number(l.qty) > 0));
        if (bad) return fail('Each line needs a service, a quantity and a price.', `#${!String(bad.label).trim() ? 'l' : bad.price === '' || isNaN(Number(bad.price)) ? 'p' : 'n'}-${bad.k}`);
        if (Paper.totals(d).total < 0) return fail('The total cannot be negative.');
        if (!d.date || !d.valid_until) return fail('Enter the date and the end of validity.', d.date ? '#q-valid_until' : '#q-date');
        if (d.valid_until < d.date) return fail('The quote must be valid until a later date.', '#q-valid_until');
        if (!(Number(d.delay) >= 1)) return fail('Enter the delivery time, in days.', '#q-delay');
        const dep = Number(d.deposit); if (d.deposit === '' || !(dep >= 0 && dep <= 100)) return fail('The deposit must be between 0 and 100%.', '#q-deposit');
        if (d.balance_days === '' || !(Number(d.balance_days) >= 0)) return fail('Enter the number of days to pay the balance.', '#q-balance_days');
        const client = {}; Object.keys(c).forEach((k) => { client[k] = String(c[k] || '').trim(); });
        if (client.type === 'person') { client.siret = ''; client.rep = ''; }
        const number = d.number || nextNumber('quote', 'D', d.date);
        const data = { title: titleFor(number, client.name), number, status: 'draft', client, project: String(d.project || '').trim(), date: d.date, valid_until: d.valid_until, delay: Number(d.delay), deposit: dep, balance_days: Number(d.balance_days), lines: d.lines.map((l) => ({ key: l.key, label: String(l.label).trim(), desc: String(l.desc).trim(), qty: Number(l.qty), price: Number(l.price) })) };
        b.disabled = true; b.classList.add('is-loading');
        try {
          const row = d.id ? await C.update(d.id, data) : await C.create('quote', data);
          E.draft = null; C.updateCounts(); N.toast('Quote saved.'); C.go(`quotes/${row.id}`);
        } catch (ex) { b.disabled = false; b.classList.remove('is-loading'); fail(N.humanError(ex)); }
      }
    };
  }

  /* ======================================================== my signature */
  const INK = [26, 26, 25];
  const mySign = () => { const s = (settingsItem() || {}).sign; return s && (s.path || s.img) ? s : null; };
  async function saveSign(sign) {
    const it = settingsItem(), data = Object.assign({ title: 'Quote and contract settings' }, it ? upgrade(C.clean(it)) : {}, { rev: REV });
    if (sign) data.sign = sign; else delete data.sign;
    if (it) await C.update(it.id, data); else await C.create('doc_settings', data);
  }
  /* Turns the ink of a canvas into a vector drawing { w, h, path }: outline at half
     opacity (marching squares), then few points joined by smooth curves. */
  function trace(cv) {
    const w = cv.width + 2, h = cv.height + 2, px = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
    const a = new Float32Array(w * h);
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) a[y * w + x] = px[((y - 1) * cv.width + x - 1) * 4 + 3] / 255 - 0.5;
    for (let x = 0; x < w; x++) a[x] = a[(h - 1) * w + x] = -0.5;
    for (let y = 0; y < h; y++) a[y * w] = a[y * w + w - 1] = -0.5;
    /* each crossed cell gives segments between its edges; edge ids: 2 x cell (top side), 2 x cell + 1 (left side) */
    const next = new Map(), at = (id) => {
      const c = id >> 1, x = c % w, y = (c / w) | 0, v = a[c];
      if (id & 1) { const u = a[c + w]; return [x, y + v / (v - u)]; }
      const u = a[c + 1]; return [x + v / (v - u), y];
    };
    for (let y = 0; y < h - 1; y++) for (let x = 0; x < w - 1; x++) {
      const c = y * w + x, k = (a[c] > 0) | ((a[c + 1] > 0) << 1) | ((a[c + w + 1] > 0) << 2) | ((a[c + w] > 0) << 3);
      if (!k || k === 15) continue;
      const T0 = 2 * c, L0 = 2 * c + 1, R0 = 2 * (c + 1) + 1, B0 = 2 * (c + w);
      ({ 1: [[L0, T0]], 2: [[T0, R0]], 3: [[L0, R0]], 4: [[R0, B0]], 5: [[L0, T0], [R0, B0]], 6: [[T0, B0]], 7: [[L0, B0]], 8: [[B0, L0]], 9: [[B0, T0]], 10: [[T0, R0], [B0, L0]], 11: [[B0, R0]], 12: [[R0, L0]], 13: [[R0, T0]], 14: [[T0, L0]] })[k].forEach(([p, q]) => next.set(p, q));
    }
    const loops = [];
    while (next.size) {
      const first = next.keys().next().value, pts = []; let id = first;
      while (next.has(id)) { const n = next.get(id); next.delete(id); pts.push(at(id)); id = n; }
      let area = 0; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length]; area += p[0] * q[1] - q[0] * p[1]; });
      if (Math.abs(area) / 2 > 14) loops.push(pts);
    }
    if (!loops.length) return null;
    const thin = (p, i, j, keep) => { /* Douglas-Peucker */
      const stack = [[i, j]];
      while (stack.length) {
        const [s0, e0] = stack.pop(), A = p[s0], B = p[e0], dx = B[0] - A[0], dy = B[1] - A[1], len = Math.hypot(dx, dy); let m = 0.3, k = -1;
        for (let n = s0 + 1; n < e0; n++) { const t = len ? Math.max(0, Math.min(1, ((p[n][0] - A[0]) * dx + (p[n][1] - A[1]) * dy) / (len * len))) : 0, r = Math.hypot(p[n][0] - A[0] - t * dx, p[n][1] - A[1] - t * dy); if (r > m) { m = r; k = n; } }
        if (k > 0) { keep[k] = 1; stack.push([s0, k], [k, e0]); }
      }
    };
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    const lines = loops.map((raw) => {
      let p = raw;
      for (let r = 0; r < 3; r++) p = p.map((c, i) => { const b = p[(i + p.length - 1) % p.length], n = p[(i + 1) % p.length]; return [(b[0] + 2 * c[0] + n[0]) / 4, (b[1] + 2 * c[1] + n[1]) / 4]; });
      p.forEach(([x, y]) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); });
      let far = 0, best = 0; p.forEach((c, i) => { const r = Math.hypot(c[0] - p[0][0], c[1] - p[0][1]); if (r > best) { best = r; far = i; } });
      const ring = p.concat([p[0]]), keep = new Uint8Array(ring.length); keep[0] = keep[far] = 1;
      thin(ring, 0, far, keep); thin(ring, far, ring.length - 1, keep);
      return p.filter((c, i) => keep[i]);
    }).filter((p) => p.length > 2);
    if (!lines.length || (x1 - x0 < 12 && y1 - y0 < 12)) return null;
    const f = (v) => String(Math.round(v * 10) / 10), P = (x, y) => `${f(x - x0)} ${f(y - y0)}`;
    const path = lines.map((p) => {
      const n = p.length, dir = p.map((c, i) => {
        const b = p[(i + n - 1) % n], e = p[(i + 1) % n], l1 = Math.hypot(c[0] - b[0], c[1] - b[1]) || 1, l2 = Math.hypot(e[0] - c[0], e[1] - c[1]) || 1;
        const u = [(c[0] - b[0]) / l1, (c[1] - b[1]) / l1], v = [(e[0] - c[0]) / l2, (e[1] - c[1]) / l2];
        if (u[0] * v[0] + u[1] * v[1] < 0.55) return null; /* a real corner stays sharp */
        const tx = u[0] * l1 + v[0] * l2, ty = u[1] * l1 + v[1] * l2, t = Math.hypot(tx, ty) || 1;
        return [tx / t, ty / t];
      });
      return `M${P(...p[0])}` + p.map((c, i) => {
        /* handles are shortened so that a curve never leaves its chord by more than about half a pixel */
        const k = (i + 1) % n, e = p[k], l = Math.hypot(e[0] - c[0], e[1] - c[1]) || 1, u = [(e[0] - c[0]) / l, (e[1] - c[1]) / l];
        const [s1, s2] = [dir[i], dir[k]].map((t) => { const d = t || u, m = Math.min(l / 3, 0.7 / (Math.abs(d[0] * u[1] - d[1] * u[0]) + 1e-6)); return [d[0] * m, d[1] * m]; });
        return `C${P(c[0] + s1[0], c[1] + s1[1])} ${P(e[0] - s2[0], e[1] - s2[1])} ${P(...e)}`;
      }).join('') + 'Z';
    }).join('');
    return { w: Math.ceil(x1 - x0), h: Math.ceil(y1 - y0), path };
  }
  /* A photo or a scan: the paper becomes transparent, the ink becomes black. */
  async function fromFile(file) {
    const url = URL.createObjectURL(file), im = new Image();
    try { im.src = url; await im.decode(); } catch (e) { throw new Error('This image cannot be read. Use a PNG or JPG file.'); } finally { URL.revokeObjectURL(url); }
    const k = Math.min(4, 1400 / Math.max(im.naturalWidth, im.naturalHeight, 1)), c = document.createElement('canvas');
    c.width = Math.max(1, Math.round(im.naturalWidth * k)); c.height = Math.max(1, Math.round(im.naturalHeight * k));
    const g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, c.width, c.height);
    const data = g.getImageData(0, 0, c.width, c.height), p = data.data, n = p.length / 4, lum = new Float32Array(n), hist = new Uint32Array(256);
    let clear = 0;
    for (let i = 0; i < n; i++) { if (p[i * 4 + 3] < 40) clear++; lum[i] = 0.299 * p[i * 4] + 0.587 * p[i * 4 + 1] + 0.114 * p[i * 4 + 2]; hist[Math.round(lum[i])]++; }
    let paper = 0; for (let s = 0; paper < 255 && s < n * 0.6; paper++) s += hist[paper];
    const cut = clear > n * 0.05;
    for (let i = 0; i < n; i++) {
      if (!cut) p[i * 4 + 3] = Math.max(0, Math.min(1, (paper * 0.8 - lum[i]) / (paper * 0.3))) * 255;
      for (let j = 0; j < 3; j++) p[i * 4 + j] = INK[j];
    }
    g.putImageData(data, 0, 0);
    const out = trace(c);
    if (!out) throw new Error('No signature was found in this image.');
    return out;
  }
  /* Draw with the finger, the trackpad or the mouse, or import an image. Resolves to true once saved. */
  function signaturePad() {
    const W = 1200, H = 440;
    let strokes = [], cur = null, file = null, cv, g;
    const paint = () => {
      g.clearRect(0, 0, W, H); g.lineWidth = 7; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = g.fillStyle = `rgb(${INK})`;
      strokes.forEach((s) => {
        g.beginPath();
        if (s.length < 3) { g.arc(s[0][0], s[0][1], 4, 0, 7); g.fill(); return; }
        g.moveTo(s[0][0], s[0][1]);
        for (let i = 1; i < s.length - 1; i++) g.quadraticCurveTo(s[i][0], s[i][1], (s[i][0] + s[i + 1][0]) / 2, (s[i][1] + s[i + 1][1]) / 2);
        g.lineTo(...s[s.length - 1]); g.stroke();
      });
    };
    return N.modal({
      title: 'My signature', subtitle: 'Draw it below, or import a photo of your signature on white paper.', submit: 'Save', noFocus: true,
      body: `<div class="sign-pad"><canvas width="${W}" height="${H}" role="img" aria-label="Area to draw your signature"></canvas><span aria-hidden="true"></span></div>
        <div class="sign-tools"><button class="btn btn-sm" type="button" data-clear>Clear</button><label class="btn btn-sm">${icon('upload')}Import an image<input type="file" accept="image/png,image/jpeg,image/webp,image/svg+xml" class="sr-only"></label></div>
        <p class="hint">Stored in the private database, never on the public site.</p>`,
      onOpen: (form) => {
        cv = form.querySelector('canvas'); g = cv.getContext('2d', { willReadFrequently: true });
        const at = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * (W / r.width), (e.clientY - r.top) * (H / r.height)]; };
        cv.addEventListener('pointerdown', (e) => { if (e.button) return; e.preventDefault(); if (file) { file = null; strokes = []; } cv.setPointerCapture(e.pointerId); cur = [at(e)]; strokes.push(cur); paint(); });
        cv.addEventListener('pointermove', (e) => { if (!cur) return; (e.getCoalescedEvents && e.getCoalescedEvents().length ? e.getCoalescedEvents() : [e]).forEach((x) => cur.push(at(x))); paint(); });
        ['pointerup', 'pointercancel'].forEach((t) => cv.addEventListener(t, () => { cur = null; }));
        form.querySelector('[data-clear]').addEventListener('click', () => { strokes = []; file = null; paint(); });
        const err = form.querySelector('.form-error');
        form.querySelector('input[type=file]').addEventListener('change', async (e) => {
          const f = e.target.files[0]; e.target.value = '';
          if (!f) return;
          err.hidden = true;
          try {
            const got = await fromFile(f), k = Math.min((W * 0.8) / got.w, (H * 0.8) / got.h);
            strokes = []; paint(); file = got;
            g.save(); g.translate((W - got.w * k) / 2, (H - got.h * k) / 2); g.scale(k, k); g.fill(new Path2D(got.path), 'evenodd'); g.restore();
          } catch (ex) { err.textContent = N.humanError(ex); err.hidden = false; }
        });
      },
      onSubmit: async () => {
        const sign = file || (strokes.length ? trace(cv) : null);
        if (!sign) throw new Error('Draw your signature or import an image.');
        await saveSign(sign); N.toast('Signature saved.');
      },
    });
  }
  /* A signature saved as a picture (first version) becomes a vector drawing. */
  async function upgradeSign() {
    const s = mySign();
    if (!s || s.path) return;
    try { await saveSign(await fromFile(await (await fetch(s.img)).blob())); } catch (e) { /* the picture still works */ }
  }
  async function signDoc(kind, d) {
    const cfg = cfgOf(d), miss = missing(cfg, d, kind);
    if (miss.length && !(await N.confirm({ title: 'Some details are missing', text: `This document does not show ${listAnd(miss)}. Sign it anyway?`, submit: 'Sign it anyway', danger: false }))) return;
    if (!mySign() && !(await signaturePad())) return;
    await upgradeSign();
    const town = String(cfg.biz.address || '').trim().split('\n').pop().replace(/^\s*\d{5}\s*/, '').trim();
    await N.formModal({
      title: kind === 'quote' ? 'Sign the quote' : 'Sign the contract', kicker: d.number, raw: 'kicker', small: true, submit: 'Sign',
      intro: `<div class="sign-view">${Paper.signHtml(mySign())}</div>`,
      fields: [{ name: 'date', label: 'Signed on', type: 'date', required: true, span: 2 }].concat(kind === 'contract' ? [{ name: 'place', label: 'Signed at', required: true, span: 2 }] : []),
      values: { date: C.today(), place: town },
      onSubmit: async (v) => {
        const data = C.clean(d);
        data.signed = Object.assign({ date: v.date, place: v.place || '' }, mySign());
        if (!data.frozen) data.frozen = config();
        await C.update(d.id, data); N.toast('Document signed.'); C.route();
      },
    });
  }

  /* ================================================= one quote or contract */
  function renderDoc(view, kind, d) {
    const isQ = kind === 'quote', page = isQ ? 'quotes' : 'contracts', list = isQ ? Q_STATUS : C_STATUS;
    const q = isQ ? d : d.quote, client = q.client || {}, linked = isQ ? contractFor(d.id) : quotes().find((x) => x.id === d.quote_id);
    const draft = d.status === 'draft', cfg = cfgOf(d), miss = missing(cfg, d, kind);
    view.innerHTML = `
      ${crumb(page, d.number)}
      <div class="page-head"><div><h1 class="page-title" data-raw>${esc(client.name || N.L.tr('No name'))}</h1><p class="page-sub">${isQ ? 'Quote' : 'Contract'} ${esc(d.number)} · ${esc(money(Paper.totals(q).total))}</p></div>
        <div class="page-actions">${draft ? `<button class="btn" type="button" data-act="edit">${icon('edit')}${isQ ? 'Edit' : 'Edit the text'}</button>` : ''}<button class="btn btn-primary" type="button" data-act="pdf">${icon('download')}Download PDF</button></div></div>
      ${notice(miss)}
      <div class="cols cols--side doc-view">
        <div class="card doc-sheet">${Paper.html(paperOf(kind, d))}</div>
        <aside class="stack">
          <section class="card pad doc-side">
            <h2 class="card-title">Status ${expired(d) ? badge(d, list) : ''}</h2>
            <div class="field"><select data-status aria-label="Status">${list.map(([v, l]) => `<option value="${v}"${v === d.status ? ' selected' : ''}>${l}</option>`).join('')}</select></div>
            <p class="hint">${draft && d.signed ? 'Signed: its wording no longer changes. Editing it removes your signature.' : draft ? 'A draft follows your settings. Once sent, its wording no longer changes.' : 'This document is locked. Set it back to draft to change it.'}</p>
          </section>
          <section class="card pad doc-side">
            <h2 class="card-title">Next steps</h2>
            ${d.signed ? `<p class="hint sign-ok">${icon('check')}<span>Signed by you on <span data-raw>${esc(N.fmtDate(d.signed.date))}</span></span></p>${['draft', 'sent'].includes(d.status) ? '<button class="btn" type="button" data-act="unsign">Remove my signature</button>' : ''}`
              : ['declined', 'ended'].includes(d.status) ? '' : `<button class="btn${draft ? ' btn-primary' : ''}" type="button" data-act="sign">${icon('sign')}Sign</button>`}
            ${isQ ? (linked ? `<a class="btn" href="#contracts/${linked.id}">${icon('sign')}Open contract ${esc(linked.number)}</a>` : ['sent', 'accepted'].includes(d.status) ? `<button class="btn" type="button" data-act="contract">${icon('sign')}Create the contract</button>` : '<p class="hint">Mark the quote as sent or accepted to create its contract.</p>')
              : linked ? `<a class="btn" href="#quotes/${linked.id}">${icon('file')}Open quote ${esc(linked.number)}</a>` : ''}
            ${client.email ? `<a class="btn" href="${esc(mail(kind, d, client))}">${icon('external')}Write to the client</a><p class="hint">Opens your mail app with a message ready. Attach the PDF yourself.</p>` : ''}
            ${isQ ? `<button class="btn" type="button" data-act="copy">${icon('copy')}Duplicate</button>` : ''}
            <button class="btn btn-quiet-danger" type="button" data-act="del">${icon('trash')}Delete</button>
          </section>
        </aside>
      </div>`;

    view.onchange = async (e) => {
      if (e.target.dataset.status == null) return;
      const to = e.target.value, back = () => { e.target.value = d.status; };
      if (to === 'draft' && isQ && linked) { back(); return N.toast('Delete its contract first to change this quote.', 'error'); }
      if (draft && miss.length) {
        const ok = await N.confirm({ title: 'Some details are missing', text: `This document does not show ${listAnd(miss)}. Lock it anyway?`, submit: 'Lock it anyway', danger: false });
        if (!ok) return back();
      }
      const data = C.clean(d); data.status = to;
      if (to === 'draft') { delete data.frozen; delete data.signed; } else if (!data.frozen) data.frozen = config();
      try { await C.update(d.id, data); N.toast('Status updated.'); C.route(); } catch (ex) { back(); N.toast(N.humanError(ex), 'error'); }
    };
    view.onclick = async (e) => {
      const b = e.target.closest('[data-act]');
      if (!b) return;
      const a = b.dataset.act;
      if (a === 'pdf') {
        b.disabled = true; b.classList.add('is-loading');
        try { const r = await Paper.pdf(paperOf(kind, d)); r.file.save(r.name); if (r.replaced) N.toast('Some accented letters could not be written in the PDF: check the names.', 'error'); }
        catch (ex) { N.toast(N.humanError(ex), 'error'); }
        b.disabled = false; b.classList.remove('is-loading');
      }
      if (a === 'edit') { if (isQ) { E.draft = null; C.go(`quotes/${d.id}/edit`); } else editText({ title: `Text of ${d.number}`, subtitle: 'For this contract only. The template is in Settings.', value: d.text || config().texts.contract, original: config().texts.contract, save: async (v) => { const data = C.clean(d); delete data.signed; delete data.frozen; if (v) data.text = v; else delete data.text; await C.update(d.id, data); } }); }
      if (a === 'contract') newContract([d]);
      if (a === 'sign') { try { await signDoc(kind, d); } catch (ex) { N.toast(N.humanError(ex), 'error'); } }
      if (a === 'unsign') {
        const data = C.clean(d); delete data.signed; if (draft) delete data.frozen;
        try { await C.update(d.id, data); N.toast('Signature removed.'); C.route(); } catch (ex) { N.toast(N.humanError(ex), 'error'); }
      }
      if (a === 'copy') { const n = JSON.parse(JSON.stringify(d)), fresh = blank(); E.draft = Object.assign(fresh, { client: Object.assign(fresh.client, n.client), project: n.project, delay: n.delay, deposit: n.deposit, balance_days: n.balance_days, lines: n.lines.map(line) }); C.go('quotes/new'); }
      if (a === 'del') {
        if (isQ && linked) return N.toast('Delete its contract first.', 'error');
        C.askDelete(d.id, `${isQ ? 'quote' : 'contract'} ${d.number}`);
      }
    };
  }

  function mail(kind, d, client) {
    const isQ = kind === 'quote', what = isQ ? `devis n° ${d.number}` : `contrat n° ${d.number}`;
    const body = isQ
      ? `Bonjour,\n\nVous trouverez ci-joint le ${what}${d.project ? ` pour votre projet (${d.project.toLowerCase()})` : ''}. Il est valable jusqu’au ${Paper.frDate(d.valid_until)}.\n\nS’il vous convient, il suffit de me le renvoyer daté et signé, avec la mention « Bon pour accord ».\n\nBien cordialement,\nAlvin Nowakowski`
      : `Bonjour,\n\nVous trouverez ci-joint le ${what}, accompagné du devis n° ${d.quote.number}. Merci de me le renvoyer daté et signé, avec la mention « Lu et approuvé ».\n\nBien cordialement,\nAlvin Nowakowski`;
    return `mailto:${encodeURIComponent(client.email).replace('%40', '@')}?subject=${encodeURIComponent(N.cap(what))}&body=${encodeURIComponent(body.replace(/\u00a0/g, ' '))}`;
  }

  function newContract(list) {
    return N.formModal({
      title: 'New contract', submit: 'Create the contract',
      fields: [
        list.length > 1 ? { name: 'quote', label: 'Quote', type: 'select', span: 2, options: list.map((q) => ({ value: q.id, label: titleFor(q.number, q.client.name) })) } : { name: 'date', label: 'Date', type: 'date', required: true, span: 2, value: C.today() },
        list.length > 1 ? { name: 'date', label: 'Date', type: 'date', required: true, span: 2, value: C.today() } : null,
        { name: 'annex', label: 'Add the consumer page', type: 'checkbox', span: 2, value: list[0].client.type === 'person', hint: 'Right to change their mind, legal guarantee, mediator. Always added for an individual; tick it for a small business that has the same rights.' },
      ].filter(Boolean),
      onSubmit: async (v) => {
        const q = list.find((x) => x.id === v.quote) || list[0], number = nextNumber('contract', 'C', v.date);
        const snap = C.clean(q); delete snap.frozen; delete snap.signed; delete snap.status; delete snap.title;
        const row = await C.create('contract', { title: titleFor(number, q.client.name), number, status: 'draft', date: v.date, quote_id: q.id, quote: snap, annex: !!v.annex || q.client.type === 'person' });
        C.updateCounts(); C.go(`contracts/${row.id}`);
      },
    });
  }

  /* ============================================================== settings */
  const MARKUP = '<b>## Title</b> · <b>- bullet</b> · <b>**bold**</b> · <b>[ ] tick box</b> · <b>&gt; form line</b>. Words between braces, such as <b>{total}</b> or <b>{delai}</b>, are filled in automatically: keep them.';
  function editText(o) {
    return N.modal({
      title: o.title, subtitle: o.subtitle, wide: true, submit: 'Save', noFocus: true,
      body: `<div class="field"><textarea name="text" class="doc-text" rows="20" lang="fr" spellcheck="true" aria-label="${esc(o.title)}">${esc(o.value)}</textarea><small class="hint">${MARKUP}</small></div>`,
      extra: '<button type="button" class="btn btn-quiet" data-original>Restore the original</button>',
      onOpen: (form) => form.querySelector('[data-original]').addEventListener('click', () => { form.elements.text.value = o.original; }),
      onSubmit: async (form) => {
        const v = form.elements.text.value.trim();
        if (!v) throw new Error('The text cannot be empty.');
        await o.save(v === o.original.trim() ? '' : v);
        N.toast('Text saved.'); C.route();
      },
    });
  }

  function renderSettings(view) {
    const cfg = config(), miss = missing(cfg).concat(cfg.biz.mediator ? [] : ['the consumer mediator (for individuals)']);
    const kv = (l, v) => `<p class="sum-l"><span>${l}</span><b>${esc(v || 'Missing')}</b></p>`;
    const cards = [
      ['biz', 'users', 'My details', kv('Address', String(cfg.biz.address).replace(/\n/g, ', ')) + kv('Phone', cfg.biz.phone) + kv('Email', cfg.biz.email) + kv('SIRET', cfg.biz.siret) + kv('Mediator', cfg.biz.mediator)],
      ['terms', 'calendar', 'Usual terms', kv('Quote valid for', `${cfg.terms.validity} days`) + kv('Delivery time', `${cfg.terms.delay} days`) + kv('Deposit', `${cfg.terms.deposit}%`) + kv('Balance paid within', `${cfg.terms.balance} days`)],
      ['prices', 'wallet', 'Prices', T.offers.concat(T.options, T.sizes).map((o) => kv(esc(o.name), N.fmtMoney(cfg.prices[o.key]))).join('')],
    ];
    const texts = [['quote', 'Conditions of the quote'], ['contract', 'Contract'], ['annex', 'Consumer page']];
    view.innerHTML = `
      ${crumb('quotes', 'Settings')}
      <div class="page-head"><div><h1 class="page-title">Settings</h1><p class="page-sub">Used by new quotes and contracts, and by drafts. Documents already sent do not change.</p></div></div>
      ${miss.length ? `<div class="card doc-note">${icon('alert')}<p>Still to fill in: <b>${esc(listAnd(miss))}</b>.</p></div>` : ''}
      <div class="set-grid">
        ${cards.map(([k, ic, t, body]) => `<section class="card pad"><div class="card-head"><h2 class="card-title">${icon(ic)}${t}</h2><button class="btn btn-sm" type="button" data-act="${k}" aria-label="Edit ${t.toLowerCase()}">Edit</button></div>${body}</section>`).join('')}
        <section class="card pad"><div class="card-head"><h2 class="card-title">${icon('sign')}My signature</h2><button class="btn btn-sm" type="button" data-sign="edit">${mySign() ? 'Replace' : 'Add'}</button></div>
          ${mySign() ? `<div class="sign-view">${Paper.signHtml(mySign())}</div><button class="btn btn-sm btn-quiet-danger" type="button" data-sign="del">${icon('trash')}Delete</button>` : '<p class="hint">Draw it once: you can then sign each quote and contract in one click.</p>'}
        </section>
        <section class="card pad"><div class="card-head"><h2 class="card-title">${icon('note')}Texts</h2></div>
          ${texts.map(([k, l]) => `<p class="sum-l"><span>${l}${cfg.texts[k] !== T.texts[k] ? ' <span class="badge">Changed</span>' : ''}</span><button class="btn btn-sm" type="button" data-text="${k}" aria-label="Edit: ${l.toLowerCase()}">Edit</button></p>`).join('')}
        </section>
      </div>`;
    const num = (name, label, min) => ({ name, label, type: 'number', required: true, min: min || 0, step: 'any', inputmode: 'decimal' });
    view.onclick = async (e) => {
      const sg = e.target.closest('[data-sign]');
      if (sg) {
        if (sg.dataset.sign === 'edit') { if (await signaturePad()) C.route(); return; }
        if (await N.confirm({ title: 'Delete your signature?', text: 'Documents already signed keep it.', submit: 'Delete' })) { try { await saveSign(null); N.toast('Signature deleted.'); C.route(); } catch (ex) { N.toast(N.humanError(ex), 'error'); } }
        return;
      }
      const tx = e.target.closest('[data-text]');
      if (tx) { const k = tx.dataset.text; return void editText({ title: texts.find((x) => x[0] === k)[1], subtitle: 'Template used for every new document.', value: cfg.texts[k], original: T.texts[k], save: async (v) => { const it = settingsItem(), now = Object.assign({}, it && it.texts); if (v) now[k] = v; else delete now[k]; const data = Object.assign({ title: 'Quote and contract settings' }, it ? C.clean(it) : {}, { texts: now }); if (it) await C.update(it.id, data); else await C.create('doc_settings', data); } }); }
      const b = e.target.closest('[data-act]');
      if (!b) return;
      const k = b.dataset.act;
      const fields = {
        biz: [
          { name: 'address', label: 'Address', type: 'textarea', rows: 2, span: 2, hint: 'Shown on your quotes and contracts only. Stored in the private database.' },
          { name: 'phone', label: 'Phone', type: 'tel' }, { name: 'email', label: 'Email', type: 'email', required: true },
          { name: 'siret', label: 'SIRET', required: true, span: 2 },
          { name: 'vat', label: 'VAT line', required: true, span: 2 },
          { name: 'mediator', label: 'Consumer mediator', type: 'textarea', rows: 2, span: 2, hint: 'Name, address and website. Needed before working for individuals.' },
        ],
        terms: [num('validity', 'Quote valid for (days)', 1), num('delay', 'Delivery time (days)', 1), num('deposit', 'Deposit (%)'), num('balance', 'Balance paid within (days)')],
        prices: T.offers.concat(T.options, T.sizes).map((o) => num(o.key, `${o.name} (€)`)),
      }[k];
      N.formModal({ title: cards.find((x) => x[0] === k)[2], fields, values: cfg[k], onSubmit: async (v) => { if (k === 'terms' && v.deposit > 100) throw new Error('The deposit must be between 0 and 100%.'); await saveSettings({ [k]: v }); N.toast('Settings saved.'); C.route(); } });
    };
  }

  const X = (window.NovaExtraPages = window.NovaExtraPages || {});
  X.quotes = { meta: { slug: 'quotes', label: 'Quotes', icon: 'file', group: 'Clients', kind: 'quote' }, render: renderQuotes };
  X.contracts = { meta: { slug: 'contracts', label: 'Contracts', icon: 'sign', group: 'Clients', kind: 'contract' }, render: renderContracts };
})();
