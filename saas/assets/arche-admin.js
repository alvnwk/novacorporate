/* ==========================================================================
   Nova — private workspace · Archè (/saas/arche/) — administrators only
   Two views:
   - Suggestions: readers send suggested edits from the "Suggest an edit" button on
     every Archè section (arche.js on archepedia.eu → arche_suggest in saas-setup/arche.sql).
     Nothing is published automatically: accept a suggestion here, apply it in the
     next site update, then mark it as published.
   - To re-check: every profile with the date it was last checked (the date in its
     banner), read from https://archepedia.eu/verification.json (written by arche/_build/build.py).
     Archè promises a check at least once a week: past 7 days, a profile is overdue.
   ========================================================================== */
(function () {
  'use strict';
  const N = window.Nova;
  const { esc, icon } = N;
  const app = document.getElementById('app');
  const S = { rows: [], tab: 'new', q: '', missing: false, view: location.hash === '#recheck' ? 'recheck' : 'suggestions', pages: null, pagesErr: false, last: null };
  const MAX_AGE = 7, SOON = 5;  // days: overdue after 7, due soon from 5
  const TABS = [
    { id: 'new', label: 'To review' },
    { id: 'accepted', label: 'Accepted' },
    { id: 'published', label: 'Published' },
    { id: 'rejected', label: 'Rejected' },
    { id: '', label: 'All' },
  ];
  const STATUS = { new: 'To review', accepted: 'Accepted · to publish', published: 'Published', rejected: 'Rejected' };

  const pageName = (p) => {
    const parts = String(p || '').replace(/^\/arche\//, '').replace(/\/$/, '').split('/');
    const lang = parts[0] === 'fr' ? 'FR' : 'EN';
    const slug = parts[0] === 'fr' ? parts.slice(1).join('/') : parts.join('/');
    const label = /^[a-z0-9]{2,4}$/.test(slug) ? slug.toUpperCase() : (slug || 'home').replace(/-/g, ' ').replace(/^./, (c) => c.toUpperCase());
    return { label, lang };
  };
  const linkOf = (r) => `https://archepedia.eu${String(r.page).replace(/^\/arche(?=\/)/, '')}${r.section ? '#' + encodeURIComponent(r.section) : ''}`;
  const when = (iso) => new Date(iso).toLocaleString(N.LOCALE, { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' });

  async function start() {
    const me = await N.boot({ admin: true });
    if (!me) return;
    app.innerHTML = `
      ${N.topbar({ me })}
      <main class="home">
        <p class="crumb mono">Nova <span>/</span> Archè</p>
        <div class="page-head">
          <div>
            <h1 class="page-title">Archè</h1>
            <p class="page-sub">Readers’ suggested edits, and the profiles to check again: Archè promises a check at least once a week.</p>
          </div>
          <div class="page-actions">
            <a class="btn" href="https://archepedia.eu/fr/modifications/" target="_blank" rel="noopener">${icon('list')}Latest changes</a>
            <a class="btn" href="https://archepedia.eu/fr/" target="_blank" rel="noopener">${icon('external')}Open Archè</a>
          </div>
        </div>
        <div class="kpis" data-kpis></div>
        <div class="seg arche-views" role="group" aria-label="View">
          <button type="button" data-view="suggestions">${icon('edit')}Suggestions</button>
          <button type="button" data-view="recheck">${icon('clock')}To re-check</button>
        </div>
        <section class="card pad" data-pane="suggestions">
          <div class="toolbar">
            <label class="search">${icon('search')}<input type="search" data-search placeholder="Search suggestions" aria-label="Search suggestions"></label>
            <div class="seg" role="group" aria-label="Status" data-tabs></div>
            <button class="btn btn-sm" type="button" data-act="copy">${icon('copy')}Copy accepted</button>
          </div>
          <div id="list"><div class="empty empty--sm"><span class="spinner"></span></div></div>
        </section>
        <section class="card pad" data-pane="recheck">
          <p class="page-sub" style="margin:0 0 6px">Oldest first. The date is the one shown in each profile’s banner (“Information checked on …”). To mark a profile as checked, update its date in _build in the archepedia repository (or ask Claude), then publish.</p>
          <div id="recheck"><div class="empty empty--sm"><span class="spinner"></span></div></div>
        </section>
      </main>`;
    N.bindTopbar(app);
    app.querySelector('[data-search]').addEventListener('input', (e) => { S.q = e.target.value.trim().toLowerCase(); draw(); });
    app.addEventListener('click', onClick);
    await Promise.all([load(), loadPages()]);
    draw();
  }

  async function load() {
    try { S.rows = await N.api.listSuggestions(); S.missing = false; }
    catch (e) {
      if (/arche_suggestions|does not exist|could not find|PGRST205|42P01|schema cache/i.test(String(e && (e.message || e.code)))) S.missing = true;
      else N.toast(N.humanError(e), 'error');
    }
    draw();
  }

  function tabs() {
    const n = (id) => (id ? S.rows.filter((r) => r.status === id).length : S.rows.length);
    app.querySelector('[data-tabs]').innerHTML = TABS.map((t) =>
      `<button type="button" data-tab="${t.id}" aria-pressed="${S.tab === t.id}">${esc(t.label)} <span class="mono" style="opacity:.6">${n(t.id)}</span></button>`).join('');
  }

  function filtered() {
    return S.rows.filter((r) => {
      if (S.tab && r.status !== S.tab) return false;
      if (S.q && !`${r.page} ${r.section_title || ''} ${r.proposal} ${r.source || ''} ${r.contact || ''} ${r.note || ''}`.toLowerCase().includes(S.q)) return false;
      return true;
    });
  }

  function actions(r) {
    const b = (act, ic, label, cls) => `<button class="btn btn-sm${cls ? ' ' + cls : ''}" type="button" data-act="${act}" data-id="${r.id}">${icon(ic)}${label}</button>`;
    const out = [];
    if (r.status === 'new') out.push(b('accepted', 'check', 'Accept', 'btn-primary'), b('rejected', 'x', 'Reject'));
    if (r.status === 'accepted') out.push(b('published', 'check', 'Mark as published', 'btn-primary'), b('new', 'refresh', 'Back to review'));
    if (r.status === 'rejected' || r.status === 'published') out.push(b('new', 'refresh', 'Back to review'));
    out.push(b('note', 'note', r.note ? 'Edit note' : 'Add note'));
    out.push(`<button class="icon-btn danger" type="button" data-act="delete" data-id="${r.id}" aria-label="Delete" title="Delete">${icon('trash')}</button>`);
    return out.join('');
  }

  function draw() {
    views();
    kpis();
    drawRecheck();
    tabs();
    const box = app.querySelector('#list');
    if (S.missing) {
      box.innerHTML = `<div class="empty">${icon('alert')}<b>Suggestions are not set up yet</b><p>Run the saas-setup/arche.sql script once in Supabase (SQL Editor → New query → Run), then reload this page. Until then, the button on Archè offers readers to send their suggestion by email.</p></div>`;
      return;
    }
    const rows = filtered();
    if (!rows.length) {
      box.innerHTML = `<div class="empty empty--sm">${icon('edit')}<b>${S.tab === 'new' ? 'Nothing to review' : 'No suggestions here'}</b><p>${S.rows.length ? 'Change the filter or the search.' : 'Suggestions from Archè readers will appear here.'}</p></div>`;
      return;
    }
    box.innerHTML = rows.map((r) => {
      const p = pageName(r.page);
      const src = N.safeUrl(r.source);
      return `
        <article class="sugg-item">
          <div class="sugg-head">
            <a href="${esc(linkOf(r))}" target="_blank" rel="noopener"><b>${esc(p.label)}</b> <span class="badge">${p.lang}</span>${r.section_title ? ` · ${esc(r.section_title)}` : ''} ${icon('arrow-up-right')}</a>
            <span class="sugg-meta mono">${esc(when(r.created_at))}</span>
            <span class="badge${r.status === 'new' ? ' badge--hl' : ''}">${esc(STATUS[r.status] || r.status)}</span>
          </div>
          <p class="sugg-text">${esc(r.proposal)}</p>
          <p class="sugg-meta">
            ${src ? `Source: <a href="${esc(src)}" target="_blank" rel="noopener nofollow">${esc(N.domainOf(src) || src)}</a>` : 'No source given'}
            ${r.contact ? ` · Reader: <a href="mailto:${esc(r.contact)}">${esc(r.contact)}</a>` : ''}
            ${r.updated_at ? ` · Handled ${esc(when(r.updated_at))}` : ''}
          </p>
          ${r.note ? `<p class="sugg-note">${icon('note')}${esc(r.note)}</p>` : ''}
          <div class="sugg-acts">${actions(r)}</div>
        </article>`;
    }).join('');
  }

  async function onClick(e) {
    const v = e.target.closest('[data-view]');
    if (v) { S.view = v.dataset.view; history.replaceState(null, '', S.view === 'recheck' ? '#recheck' : location.pathname); draw(); return; }
    const t = e.target.closest('[data-tab]');
    if (t) { S.tab = t.dataset.tab; draw(); return; }
    const b = e.target.closest('[data-act]');
    if (!b) return;
    const act = b.dataset.act, id = Number(b.dataset.id);
    const row = S.rows.find((r) => r.id === id);
    if (act === 'copy') return copyAccepted();
    if (!row) return;
    try {
      if (act === 'delete') {
        const ok = await N.confirm({ title: 'Delete this suggestion?', text: 'It will be removed for good. To keep a trace, reject it instead.', submit: 'Delete' });
        if (!ok) return;
        await N.api.deleteSuggestion(id);
        S.rows = S.rows.filter((r) => r.id !== id);
        N.toast('Suggestion deleted');
      } else if (act === 'note') {
        const note = prompt('Internal note (not visible to the reader):', row.note || '');
        if (note === null) return;
        Object.assign(row, await N.api.setSuggestion(id, { note: note.trim() || null }));
      } else {
        b.disabled = true;
        Object.assign(row, await N.api.setSuggestion(id, { status: act }));
        N.toast({ accepted: 'Accepted: it will go into the next update', rejected: 'Rejected', published: 'Marked as published', new: 'Back to review' }[act]);
      }
    } catch (err) { N.toast(N.humanError(err), 'error'); }
    draw();
  }

  /* ---- To re-check ---------------------------------------------------- */
  async function loadPages() {
    try {
      const [v, u] = await Promise.all([
        fetch('https://archepedia.eu/verification.json?t=' + Date.now(), { cache: 'no-store' }).then((r) => { if (!r.ok) throw 0; return r.json(); }),
        fetch('https://archepedia.eu/updates.json?t=' + Date.now(), { cache: 'no-store' }).then((r) => (r.ok ? r.json() : { pages: {} })).catch(() => ({ pages: {} })),
      ]);
      S.pages = v.pages || [];
      S.last = Object.values(u.pages || {}).reduce((m, d) => Math.max(m, Date.parse(d) || 0), 0) || null;
    } catch (e) { S.pagesErr = true; S.pages = []; }
  }

  // whole days since the check date, counted in Paris time
  const parisToday = () => { const p = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); return Date.parse(p + 'T00:00:00Z'); };
  const ageOf = (d) => Math.round((parisToday() - Date.parse(d + 'T00:00:00Z')) / 864e5);
  const stateOf = (age) => (age > MAX_AGE ? 'late' : age >= SOON ? 'soon' : 'ok');
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;

  function kpis() {
    const box = app.querySelector('[data-kpis]');
    const review = S.missing ? '—' : S.rows.filter((r) => r.status === 'new').length;
    const accepted = S.missing ? null : S.rows.filter((r) => r.status === 'accepted').length;
    const ps = S.pages || [];
    const late = ps.filter((p) => stateOf(ageOf(p.date)) === 'late').length;
    const soon = ps.filter((p) => stateOf(ageOf(p.date)) === 'soon').length;
    const k = (label, ic, value, foot) => `<div class="card kpi"><div class="kpi-label">${icon(ic)}${label}</div><div class="kpi-value">${value}</div><div class="kpi-foot">${foot}</div></div>`;
    box.innerHTML =
      k('Suggestions to review', 'edit', review, accepted == null ? 'Not set up yet' : `${plural(accepted, 'accepted suggestion')} to publish`) +
      k('Profiles overdue', 'alert', S.pages && !S.pagesErr ? late : '—', `Not checked for more than ${MAX_AGE} days`) +
      k('Due soon', 'clock', S.pages && !S.pagesErr ? soon : '—', `Checked ${SOON} to ${MAX_AGE} days ago`) +
      k('Last change to the site', 'refresh', S.last ? esc(new Date(S.last).toLocaleString(N.LOCALE, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Paris' })) : '—', 'Paris time');
  }

  function views() {
    app.querySelectorAll('[data-view]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.view === S.view)));
    app.querySelectorAll('[data-pane]').forEach((p) => { p.hidden = p.dataset.pane !== S.view; });
  }

  function drawRecheck() {
    const box = app.querySelector('#recheck');
    if (!S.pages) return;
    if (S.pagesErr) { box.innerHTML = `<div class="empty empty--sm">${icon('alert')}<b>Could not load the check dates</b><p>https://archepedia.eu/verification.json is missing or unreachable. Rebuild Archè (python3 _build/build.py in the archepedia repository) and publish.</p></div>`; return; }
    const rows = S.pages.map((p) => ({ ...p, age: ageOf(p.date) })).map((p) => ({ ...p, st: stateOf(p.age) }));
    const block = (st, title, empty) => {
      const xs = rows.filter((p) => p.st === st);
      return `<h3 class="recheck-h">${title} <span class="mono" style="opacity:.6">${xs.length}</span></h3>` + (xs.length ? `<div class="recheck">${xs.map(item).join('')}</div>` : `<p class="sugg-meta">${empty}</p>`);
    };
    box.innerHTML =
      block('late', 'Overdue', `Nothing overdue: every profile was checked in the last ${MAX_AGE} days.`) +
      block('soon', 'Due soon', 'Nothing due in the next days.') +
      block('ok', 'Up to date', `No profile checked in the last ${SOON} days.`);
  }

  function item(p) {
    const badge = p.st === 'late' ? `<span class="badge badge--hl">${plural(p.age - MAX_AGE, 'day')} overdue</span>`
      : p.st === 'soon' ? `<span class="badge">Due in ${plural(Math.max(0, MAX_AGE - p.age), 'day')}</span>`
      : '<span class="badge">Up to date</span>';
    return `
      <div class="recheck-item">
        <div class="recheck-name"><b>${esc(p.name[1])}${p.about ? ' · About' : ''}</b><small>${esc(p.group[1] || '')}</small></div>
        <div class="recheck-date"><span>Checked ${esc(p.label[1])}</span><small class="mono">${p.age <= 0 ? 'today' : p.age === 1 ? 'yesterday' : plural(p.age, 'day') + ' ago'}</small></div>
        ${badge}
        <div class="recheck-links">
          <a class="btn btn-sm" href="${esc(p.fr)}" target="_blank" rel="noopener">FR</a>
          <a class="btn btn-sm" href="${esc(p.en)}" target="_blank" rel="noopener">EN</a>
          <a class="btn btn-sm" href="https://archepedia.eu/fr/modifications/#${encodeURIComponent(p.k)}" target="_blank" rel="noopener" title="Latest changes to this profile">${icon('list')}Changes</a>
        </div>
      </div>`;
  }

  /* Copies the accepted suggestions as plain text, ready to paste when preparing the site update. */
  async function copyAccepted() {
    const rows = S.rows.filter((r) => r.status === 'accepted');
    if (!rows.length) return N.toast('No accepted suggestion to copy.', 'error');
    const text = `Archè — accepted suggestions to apply (${rows.length})\n\n` + rows.map((r, i) =>
      `${i + 1}. ${location.origin}${linkOf(r)}\n   Section: ${r.section_title || r.section || '—'}\n   Suggestion: ${r.proposal.replace(/\n+/g, ' ')}\n   Source: ${r.source || 'none'}${r.note ? `\n   My note: ${r.note}` : ''}`).join('\n\n');
    try { await navigator.clipboard.writeText(text); N.toast(`${rows.length} accepted suggestion${rows.length > 1 ? 's' : ''} copied`); }
    catch (e) { N.download(`arche-accepted-${N.isoDay()}.txt`, text, 'text/plain;charset=utf-8'); }
  }

  start();
})();
