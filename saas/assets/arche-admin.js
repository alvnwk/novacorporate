/* ==========================================================================
   Nova — private workspace · Archè suggestions (/saas/arche/) — administrators only
   Readers send suggested edits from the "Suggest an edit" button on every Archè
   section (arche/arche.js → arche_suggest in saas-setup/arche.sql). Nothing is
   published automatically: accept a suggestion here, apply it in the next site
   update, then mark it as published.
   ========================================================================== */
(function () {
  'use strict';
  const N = window.Nova;
  const { esc, icon } = N;
  const app = document.getElementById('app');
  const S = { rows: [], tab: 'new', q: '', missing: false };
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
  const linkOf = (r) => `/arche${String(r.page).replace(/^\/arche/, '')}${r.section ? '#' + encodeURIComponent(r.section) : ''}`;
  const when = (iso) => new Date(iso).toLocaleString(N.LOCALE, { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' });

  async function start() {
    const me = await N.boot({ admin: true });
    if (!me) return;
    app.innerHTML = `
      ${N.topbar({ me })}
      <main class="home">
        <p class="crumb mono">Nova <span>/</span> Archè suggestions</p>
        <div class="page-head">
          <div>
            <h1 class="page-title">Archè suggestions</h1>
            <p class="page-sub">Edits suggested by readers with the “Suggest an edit” button. Nothing is published automatically: accept what is right and sourced, apply it in the next site update, then mark it as published.</p>
          </div>
          <div class="page-actions">
            <a class="btn" href="/arche/" target="_blank" rel="noopener">${icon('external')}Open Archè</a>
            <button class="btn" type="button" data-act="copy">${icon('copy')}Copy accepted</button>
          </div>
        </div>
        <section class="card pad">
          <div class="toolbar">
            <label class="search">${icon('search')}<input type="search" data-search placeholder="Search suggestions" aria-label="Search suggestions"></label>
            <div class="seg" role="group" aria-label="Status" data-tabs></div>
          </div>
          <div id="list"><div class="empty empty--sm"><span class="spinner"></span></div></div>
        </section>
      </main>`;
    N.bindTopbar(app);
    app.querySelector('[data-search]').addEventListener('input', (e) => { S.q = e.target.value.trim().toLowerCase(); draw(); });
    app.addEventListener('click', onClick);
    await load();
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
