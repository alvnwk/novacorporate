/* ==========================================================================
   Nova — private workspace · Archè project (/saas-arche/)
   Pages added to the standard workspace (calendar, notes, links… stay as usual):
   - Overview: what needs doing on archepedia.eu today.
   - Alerts: deadlines coming up, past deadlines to complete, red banners, and
     the phone notifications (what is sent, when).
   - Suggestions (administrators): readers' suggested edits (saas-setup/arche.sql).
   - To re-check: profiles by last check date (Archè promises one a week).
   - Instagram: the post generator (1080×1350, Archè house style), with captions.
   Site data is read from https://archepedia.eu/alerts.json, verification.json
   and updates.json, written by _build/build.py in the archepedia repository.
   The ntfy topic is a GitHub secret: it never appears here.
   ========================================================================== */
(function () {
  'use strict';
  const N = window.Nova;
  const { esc, icon } = N;
  const LI = N.L.fr ? 0 : 1;  // the site data gives each text as [French, English]
  const SITE = 'https://archepedia.eu';
  const REPO = 'https://github.com/alvnwk/archepedia';
  const MAX_AGE = 7, SOON = 5;  // days: a profile is overdue after 7, due soon from 5
  const A = { loading: null, at: 0, alerts: null, alertsErr: false, pages: null, pagesErr: false, last: null, sugg: [], suggMissing: false, suggErr: false };
  let C = null;  // workspace context

  /* ------------------------------------------------------------- helpers */
  const abs = (u) => (/^https?:/.test(u || '') ? u : SITE + (u || '/'));
  const plural = (n, w, ws) => `${n} ${n === 1 ? w : ws || w + 's'}`;
  const parisDay = (d) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit' }).format(d || new Date());
  const dayNum = (iso) => Date.parse(iso + 'T00:00:00Z') / 864e5;
  const daysFrom = (iso) => Math.round(dayNum(iso) - dayNum(parisDay()));
  const ageOf = (iso) => -daysFrom(iso);
  const stateOf = (age) => (age > MAX_AGE ? 'late' : age >= SOON ? 'soon' : 'ok');
  const isAdmin = () => !!(C && C.S.me && C.S.me.is_admin);
  const missingTable = (e) => /arche_suggestions|does not exist|could not find|PGRST205|42P01|schema cache/i.test(String(e && (e.message || e.code)));
  const getJson = (name) => fetch(`${SITE}/${name}?t=${Date.now()}`, { cache: 'no-store' }).then((r) => { if (!r.ok) throw new Error(name); return r.json(); });
  const MONTHS_FR = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  const frDate = (iso) => { const [y, m, d] = (iso || parisDay()).split('-').map(Number); return `${d === 1 ? '1er' : d} ${MONTHS_FR[m - 1]} ${y}`; };

  /* Loads the site data once (again after 5 minutes, or on "Refresh"). */
  function load(force) {
    if (!force && A.loading && Date.now() - A.at < 300000) return A.loading;
    A.at = Date.now();
    A.loading = Promise.all([
      getJson('alerts.json').then((a) => { A.alerts = a; A.alertsErr = false; }).catch(() => { A.alertsErr = true; A.alerts = null; }),
      Promise.all([getJson('verification.json'), getJson('updates.json').catch(() => ({ pages: {} }))])
        .then(([v, u]) => {
          A.pages = v.pages || []; A.pagesErr = false;
          A.last = Object.values(u.pages || {}).reduce((m, d) => Math.max(m, Date.parse(d) || 0), 0) || null;
        })
        .catch(() => { A.pagesErr = true; A.pages = []; }),
      isAdmin()
        ? N.api.listSuggestions().then((r) => { A.sugg = r; A.suggMissing = false; A.suggErr = false; })
          .catch((e) => { if (missingTable(e)) A.suggMissing = true; else A.suggErr = true; })
        : Promise.resolve(),
    ]).then(() => { A.ready = true; if (C) updateCounts(); });
    return A.loading;
  }

  /* Calendar items, sorted again from today's date (the site may not have been rebuilt yet). */
  function agenda() {
    const a = A.alerts;
    if (!a) return { up: [], past: [] };
    const today = parisDay(), month = today.slice(0, 7);
    const seen = new Set(), all = [];
    [].concat(a.upcoming || [], a.to_complete || []).forEach((x) => {
      const key = `${x.k}|${x.h[LI]}|${x.end || x.month}`;
      if (!seen.has(key)) { seen.add(key); all.push(x); }
    });
    const isPast = (x) => (x.end ? x.end < today : x.month < month);
    const up = all.filter((x) => !isPast(x)).sort((p, q) => (p.date || p.month + '-32').localeCompare(q.date || q.month + '-32'));
    const past = all.filter(isPast).sort((p, q) => (q.end || q.month).localeCompare(p.end || p.month));
    return { up, past };
  }
  const within = (x, n) => x.date && daysFrom(x.date) <= n && daysFrom(x.end || x.date) >= 0;
  const checks = () => (A.pages || []).map((p) => { const age = ageOf(p.date); return Object.assign({}, p, { age, st: stateOf(age) }); });

  const updateCounts = () => { if (C && C.updateCounts) C.updateCounts(); };

  /* ------------------------------------------------------------ shared UI */
  const card = (title, body, link) => `<section class="card pad"><div class="card-head"><h2 class="card-title">${title}</h2>${link || ''}</div>${body}</section>`;
  const small = (html) => html.replace('class="empty"', 'class="empty empty--sm"');
  const kpi = (label, ic, value, foot, href) => `<${href ? `a href="${href}"` : 'div'} class="card kpi"><div class="kpi-label">${icon(ic)}${label}</div><div class="kpi-value">${value}</div><div class="kpi-foot">${foot}</div></${href ? 'a' : 'div'}>`;
  function dbox(x) {
    if (!x.date) return `<span class="datebox"><b>${esc(x.month.slice(5))}</b><span>month</span></span>`;
    const d = N.parseDay(x.date);
    const today = x.date <= parisDay() && (x.end || x.date) >= parisDay();
    return `<span class="datebox${today ? ' datebox--today' : ''}"><b>${d.getDate()}</b><span>${esc(d.toLocaleDateString(N.LOCALE, { month: 'short' }))}</span></span>`;
  }
  function when(x) {
    if (!x.date) return 'This month';
    const n = daysFrom(x.date), e = daysFrom(x.end || x.date);
    if (n <= 0 && e >= 0) return n === 0 && e === 0 ? 'Today' : 'Under way';
    if (e < 0) return e === -1 ? 'Ended yesterday' : `Ended ${-e} days ago`;
    return n === 1 ? 'Tomorrow' : `In ${n} days`;
  }
  const postBtn = (i, kind) => `<button class="btn btn-sm" type="button" data-act="post" data-kind="${kind}" data-i="${i}" title="Make an Instagram post from this">${icon('image')}Post</button>`;
  const siteBtns = (x, hash) => `<a class="btn btn-sm" href="${esc(abs(x.fr) + (hash || ''))}" target="_blank" rel="noopener">FR</a><a class="btn btn-sm" href="${esc(abs(x.en) + (hash || ''))}" target="_blank" rel="noopener">EN</a>`;
  function itemRow(x, i, kind) {
    const tags = [x.el ? '<span class="badge badge--hl">Election</span>' : '', x.hot ? '<span class="badge badge--warn">Key date</span>' : ''].join('');
    return `
      <div class="arow">
        ${dbox(x)}
        <div class="row-main"><b>${esc(x.name[LI])} · ${esc(x.h[LI])}</b><small>${esc(x.d[LI])} · ${esc(when(x))}</small></div>
        <div class="arow-tags">${tags}</div>
        <div class="arow-acts">${siteBtns(x, '#agenda')}${postBtn(i, kind)}</div>
      </div>`;
  }
  function errBox(what) {
    return `<div class="empty empty--sm">${icon('alert')}<b>Could not load ${esc(what)}</b><p>archepedia.eu is unreachable, or the file is missing: rebuild Archè (python3 _build/build.py in the archepedia repository) and publish.</p></div>`;
  }
  const refreshBtn = '<button class="btn" type="button" data-act="refresh">' + icon('refresh') + 'Refresh</button>';
  const siteBtn = `<a class="btn" href="${SITE}/fr/" target="_blank" rel="noopener">${icon('external')}Open Archè</a>`;

  /* Starts the generator with a prefilled post. */
  function toPost(fill) {
    try { sessionStorage.setItem('arche-ig-prefill', JSON.stringify(fill)); } catch (e) { /* private mode */ }
    C.go('instagram');
  }
  function postFromItem(x) {
    return { tag: x.name[0], kicker: x.d[0], title: x.h[0], sub: '', date: frDate(), credit: '', template: 'plain' };
  }
  function postFromBanner(b) {
    const first = (b.text[0].split(/(?<=\.)\s/)[0] || '').replace(/\.$/, '');
    return { tag: b.name[0], kicker: 'Alerte', title: first, sub: b.text[0].slice(first.length + 1).trim(), date: frDate(), credit: '', template: 'plain' };
  }

  async function withData(view, title, sub, draw) {
    if (!A.ready) {
      view.innerHTML = C.head(title, sub) + '<div class="card"><div class="empty empty--sm"><span class="spinner"></span></div></div>';
      const page = C.S.page;
      await load();
      if (C.S.page !== page) return;
    }
    draw();
  }
  /* Click handler of a page, with the shared "Refresh" button. */
  function clicks(view, again, handler) {
    view.onclick = async (e) => {
      const r = e.target.closest('[data-act="refresh"]');
      if (r) { r.disabled = true; r.classList.add('is-loading'); await load(true); if (document.body.contains(r)) again(); return; }
      if (handler) handler(e);
    };
  }

  /* ============================================================ overview */
  function pageOverview(view, ctx) {
    C = ctx;
    const draw = () => {
      const { up, past } = agenda();
      const week = up.filter((x) => within(x, 7));
      const ps = checks();
      const late = ps.filter((p) => p.st === 'late'), soon = ps.filter((p) => p.st === 'soon');
      const review = A.sugg.filter((r) => r.status === 'new').length;
      const banners = (A.alerts && A.alerts.banners) || [];
      const team = C.rows('event').filter((e) => (e.end_date || e.date) >= C.today()).sort((a, b) => (a.date + (a.start || '')).localeCompare(b.date + (b.start || ''))).slice(0, 4);
      const todo = []
        .concat(past.slice(0, 6).map((x) => ({ ic: 'note', t: `${x.name[LI]} · ${x.h[LI]}`, s: `Add the result to the profile · ${x.d[LI]}`, href: abs(x.fr) + '#agenda' })))
        .concat(late.slice(0, 6).map((p) => ({ ic: 'clock', t: `Re-check ${p.name[LI]}`, s: `Checked ${p.label[LI]} · ${p.age} days ago`, href: abs(p.fr) })));

      view.innerHTML = `
        ${C.head('Overview', esc(N.fmtLong()) + (A.last ? ` · site updated ${esc(N.ago(new Date(A.last).toISOString()))}` : ''), refreshBtn + siteBtn)}
        <div class="stack">
          <div class="kpis">
            ${isAdmin() ? kpi('Suggestions to review', 'edit', A.suggMissing ? '—' : review, A.suggMissing ? 'Not set up yet' : `${plural(A.sugg.filter((r) => r.status === 'accepted').length, 'accepted suggestion')} to publish`, '#suggestions') : ''}
            ${kpi('To complete', 'note', A.alertsErr ? '—' : past.length, 'Past deadlines without their result', '#alerts/to-complete')}
            ${kpi('Profiles overdue', 'clock', A.pagesErr ? '—' : late.length, `${soon.length} more due in the coming days`, '#to-recheck')}
            ${kpi('Red banners', 'alert', A.alertsErr ? '—' : banners.length, 'Alerts shown on the profiles', '#alerts/banners')}
          </div>
          <div class="cols">
            ${card(`Next 7 days <span class="badge">${week.length}</span>`,
              A.alertsErr ? errBox('alerts.json') : week.length ? `<div class="alist">${week.slice(0, 8).map((x) => itemRow(x, up.indexOf(x), 'up')).join('')}</div>` : small(C.empty('calendar', 'Nothing this week', 'The next deadlines written in the profiles will show up here.')),
              `<a class="card-link" href="#alerts">All alerts ${icon('arrow-right')}</a>`)}
            ${card(`Needs attention <span class="badge">${todo.length}</span>`,
              todo.length ? `<div class="stack-list">${todo.slice(0, 8).map((t) => `
                <a class="mini" href="${esc(t.href)}" target="_blank" rel="noopener">
                  <span class="mini-top mono">${icon(t.ic)}${t.ic === 'note' ? 'To complete' : 'To re-check'}</span>
                  <b>${esc(t.t)}</b><small>${esc(t.s)}</small>
                </a>`).join('')}</div>` : small(C.empty('check', 'All clear', 'No past deadline to complete and no profile overdue.')))}
          </div>
          <div class="cols">
            ${card('Quick actions', `<div class="qgrid">
                <a class="qbtn" href="#instagram">${icon('image')}<b>Make a post</b><small>Instagram, Archè style</small></a>
                ${isAdmin() ? `<a class="qbtn" href="#suggestions">${icon('edit')}<b>Readers’ suggestions</b><small>${review ? plural(review, 'new one') : 'Nothing new'}</small></a>` : ''}
                <a class="qbtn" href="#alerts/notifications">${icon('bell')}<b>Phone alerts</b><small>What is sent, and when</small></a>
                <a class="qbtn" href="${SITE}/fr/modifications/" target="_blank" rel="noopener">${icon('list')}<b>Latest changes</b><small>archepedia.eu</small></a>
              </div>`)}
            ${card('Team calendar', team.length ? `<div class="rows">${team.map((e) => `<div class="row">${dbox({ date: e.date })}<div class="row-main"><b>${esc(e.title)}</b><small>${esc(C.relDay(e.date))}${e.place ? ' · ' + esc(e.place) : ''}</small></div><span></span></div>`).join('')}</div>`
              : small(C.empty('calendar', 'Nothing planned', 'Meetings and publishing dates of the team.', '<a class="btn" href="#calendar">Open the calendar</a>')), `<a class="card-link" href="#calendar">Calendar ${icon('arrow-right')}</a>`)}
          </div>
        </div>`;
      clicks(view, draw, (e) => {
        const b = e.target.closest('[data-act="post"]');
        if (b) toPost(postFromItem(agenda().up[Number(b.dataset.i)]));
      });
    };
    withData(view, 'Overview', esc(N.fmtLong()), draw);
  }

  /* ============================================================== alerts */
  const ALERT_TABS = [
    { id: 'coming-up', label: 'Coming up' },
    { id: 'to-complete', label: 'To complete' },
    { id: 'banners', label: 'Red banners' },
    { id: 'notifications', label: 'Phone notifications' },
  ];
  /* The workflow's schedules (UTC), as in .github/workflows/arche-notify.yml */
  function nextRun(min, hour, dow) {
    const t = new Date();
    for (let i = 0; i < 9; i++) {
      const d = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth(), t.getUTCDate() + i, hour, min));
      if (d > t && (dow == null || d.getUTCDay() === dow)) return d;
    }
    return null;
  }
  const paris = (d, o) => d.toLocaleString(N.LOCALE, Object.assign({ timeZone: 'Europe/Paris', hour: '2-digit', minute: '2-digit' }, o || {}));

  function pageAlerts(view, ctx) {
    C = ctx;
    const tab = ALERT_TABS.find((t) => t.id === C.sub()) ? C.sub() : 'coming-up';
    const sub = 'Deadlines written in the profiles, past ones still waiting for their result, red banners, and what reaches your phone.';
    const draw = () => {
      const { up, past } = agenda();
      const banners = (A.alerts && A.alerts.banners) || [];
      const n = { 'coming-up': up.length, 'to-complete': past.length, banners: banners.length, notifications: 4 };
      let body = '';
      if (tab !== 'notifications' && A.alertsErr) body = errBox('alerts.json');
      else if (tab === 'coming-up') {
        const groups = [['Today and this week', up.filter((x) => within(x, 7))], ['Later', up.filter((x) => x.date && !within(x, 7))], ['This month, no exact date', up.filter((x) => !x.date)]];
        body = up.length ? groups.filter((g) => g[1].length).map((g) => `<h3 class="recheck-h">${g[0]} <span class="mono" style="opacity:.6">${g[1].length}</span></h3><div class="alist">${g[1].map((x) => itemRow(x, up.indexOf(x), 'up')).join('')}</div>`).join('')
          : small(C.empty('calendar', 'Nothing coming up', `No deadline in the next ${A.alerts ? A.alerts.days : 45} days.`));
      } else if (tab === 'to-complete') {
        body = `<p class="page-sub" style="margin:0 0 8px">These deadlines are over: the site already hides them from “Coming up”. Add their result to the news of each profile, then remove the line from the profile’s deadlines (or ask Claude).</p>` +
          (past.length ? `<div class="alist">${past.map((x) => itemRow(x, past.indexOf(x), 'past')).join('')}</div>` : small(C.empty('check', 'Nothing to complete', 'Every past deadline has its result.')));
      } else if (tab === 'banners') {
        body = banners.length ? `<div class="alist">${banners.map((b, i) => `
          <div class="arow arow--banner">
            <span class="aflag" aria-hidden="true">${icon('alert')}</span>
            <div class="row-main"><b>${esc(b.name[LI])}</b><small class="wrap">${esc(b.text[LI])}</small><small>Checked ${esc(b.label[LI])}</small></div>
            <div class="arow-tags"></div>
            <div class="arow-acts">${siteBtns(b)}${postBtn(i, 'banner')}</div>
          </div>`).join('')}</div>` : small(C.empty('check', 'No red banner', 'No profile carries an alert banner.'));
      } else {
        const today = parisDay();
        const ups = up.filter((x) => x.date && x.date >= today && daysFrom(x.date) <= 1);
        const ps = checks();
        const sunday = ps.filter((p) => p.age + Math.max(0, (7 - new Date().getDay()) % 7) >= SOON);
        const runs = [
          { ic: 'globe', t: 'World political news', when: 'Every 30 minutes', next: nextRun(new Date().getUTCMinutes() < 7 ? 7 : new Date().getUTCMinutes() < 37 ? 37 : 7, new Date().getUTCMinutes() < 37 ? new Date().getUTCHours() : new Date().getUTCHours() + 1), what: 'Elections, governments and agreements from Wikipedia’s current events, with a link to the matching Archè profile when there is one.' },
          { ic: 'calendar', t: 'Daily agenda', when: 'Every day, 7:03 (Paris, winter time)', next: nextRun(3, 6), what: 'The deadlines of the day and of tomorrow, then the deadlines that ended yesterday and still need their result.', preview: ups.length ? `Today and tomorrow: ${ups.map((x) => `${x.name[LI]} (${x.h[LI]})`).slice(0, 4).join(', ')}${ups.length > 4 ? '…' : ''}` : 'Nothing today or tomorrow for now.' },
          { ic: 'clock', t: 'Sunday check', when: 'Sundays, 8:41 (Paris, winter time)', next: nextRun(41, 7, 0), what: `The profiles to check that day (checked ${SOON} to ${MAX_AGE} days earlier) and those already overdue.`, preview: A.pagesErr ? '' : `Next Sunday: ${plural(sunday.length, 'profile')} to check.` },
          { ic: 'edit', t: 'Readers’ suggestions', when: 'As soon as one is sent', next: null, what: 'Sent by Supabase when a reader uses “Suggest an edit” on a profile. Opens the Suggestions page here.' },
        ];
        body = `<p class="page-sub" style="margin:0 0 12px">Notifications reach your phone through the ntfy app. The subscription name is a secret stored in GitHub (Settings → Secrets → NTFY_TOPIC): it is never shown here. GitHub can start scheduled runs a few minutes late.</p>
          <div class="agrid">${runs.map((r) => `
            <div class="acard">
              <div class="acard-top">${icon(r.ic)}<b>${esc(r.t)}</b></div>
              <p class="acard-when mono">${esc(r.when)}</p>
              <p>${esc(r.what)}</p>
              ${r.preview ? `<p class="sugg-note">${icon('eye')}${esc(r.preview)}</p>` : ''}
              ${r.next ? `<small class="acard-next">Next run ${esc(paris(r.next, { weekday: 'short', day: 'numeric', month: 'short' }))}</small>` : ''}
            </div>`).join('')}</div>
          <div class="toolbar" style="margin:16px 0 0">
            <a class="btn" href="${REPO}/actions/workflows/arche-notify.yml" target="_blank" rel="noopener">${icon('external')}Runs on GitHub</a>
            <a class="btn" href="${REPO}/blob/main/_build/notify.py" target="_blank" rel="noopener">${icon('file')}What is sent (notify.py)</a>
          </div>`;
      }
      view.innerHTML = `
        ${C.head('Alerts', sub, refreshBtn)}
        <div class="seg arche-views" role="group" aria-label="View">${ALERT_TABS.map((t) => `<button type="button" data-tab="${t.id}" aria-pressed="${t.id === tab}">${esc(t.label)} <span class="mono" style="opacity:.6">${A.alertsErr && t.id !== 'notifications' ? '' : n[t.id]}</span></button>`).join('')}</div>
        <section class="card pad">${body}</section>`;
      clicks(view, draw, (e) => {
        const t = e.target.closest('[data-tab]');
        if (t) return C.go('alerts/' + t.dataset.tab);
        const b = e.target.closest('[data-act="post"]');
        if (!b) return;
        const i = Number(b.dataset.i), ag = agenda();
        if (b.dataset.kind === 'banner') toPost(postFromBanner(A.alerts.banners[i]));
        else toPost(postFromItem((b.dataset.kind === 'past' ? ag.past : ag.up)[i]));
      });
    };
    withData(view, 'Alerts', sub, draw);
  }

  /* ========================================================= suggestions */
  const STABS = [
    { id: 'new', label: 'To review' },
    { id: 'accepted', label: 'Accepted' },
    { id: 'published', label: 'Published' },
    { id: 'rejected', label: 'Rejected' },
    { id: '', label: 'All' },
  ];
  const STATUS = { new: 'To review', accepted: 'Accepted · to publish', published: 'Published', rejected: 'Rejected' };
  const SG = { tab: 'new', q: '' };
  const pageName = (p) => {
    const parts = String(p || '').replace(/^\/arche\//, '/').replace(/^\/|\/$/g, '').split('/');
    const lang = parts[0] === 'fr' ? 'FR' : 'EN';
    const slug = parts[0] === 'fr' ? parts.slice(1).join('/') : parts.join('/');
    const label = /^[a-z0-9]{2,4}$/.test(slug) ? slug.toUpperCase() : (slug || 'home').replace(/-/g, ' ').replace(/^./, (c) => c.toUpperCase());
    return { label, lang };
  };
  const linkOf = (r) => `${SITE}${String(r.page).replace(/^\/arche(?=\/)/, '')}${r.section ? '#' + encodeURIComponent(r.section) : ''}`;
  const stamp = (iso) => new Date(iso).toLocaleString(N.LOCALE, { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' });

  function suggActions(r) {
    const b = (act, ic, label, cls) => `<button class="btn btn-sm${cls ? ' ' + cls : ''}" type="button" data-act="${act}" data-id="${r.id}">${icon(ic)}${label}</button>`;
    const out = [];
    if (r.status === 'new') out.push(b('accepted', 'check', 'Accept', 'btn-primary'), b('rejected', 'x', 'Reject'));
    if (r.status === 'accepted') out.push(b('published', 'check', 'Mark as published', 'btn-primary'), b('new', 'refresh', 'Back to review'));
    if (r.status === 'rejected' || r.status === 'published') out.push(b('new', 'refresh', 'Back to review'));
    out.push(b('note', 'note', r.note ? 'Edit note' : 'Add note'));
    out.push(`<button class="icon-btn danger" type="button" data-act="delete" data-id="${r.id}" aria-label="Delete" title="Delete">${icon('trash')}</button>`);
    return out.join('');
  }

  function pageSuggestions(view, ctx) {
    C = ctx;
    const sub = 'Edits suggested by readers with the “Suggest an edit” button of each section. Nothing is published automatically: accept, apply in the next update, then mark as published.';
    const list = () => {
      const box = view.querySelector('#sugg-list');
      if (!box) return;
      if (A.suggMissing) { box.innerHTML = `<div class="empty">${icon('alert')}<b>Suggestions are not set up yet</b><p>Run the saas-setup/arche.sql script once in Supabase (SQL Editor → New query → Run), then reload this page. Until then, the button on Archè offers readers to send their suggestion by email.</p></div>`; return; }
      if (A.suggErr) { box.innerHTML = errBox('the suggestions'); return; }
      const rows = A.sugg.filter((r) => (!SG.tab || r.status === SG.tab) && (!SG.q || `${r.page} ${r.section_title || ''} ${r.proposal} ${r.source || ''} ${r.contact || ''} ${r.note || ''}`.toLowerCase().includes(SG.q)));
      view.querySelector('[data-tabs]').innerHTML = STABS.map((t) => `<button type="button" data-tab="${t.id}" aria-pressed="${SG.tab === t.id}">${esc(t.label)} <span class="mono" style="opacity:.6">${t.id ? A.sugg.filter((r) => r.status === t.id).length : A.sugg.length}</span></button>`).join('');
      if (!rows.length) { box.innerHTML = `<div class="empty empty--sm">${icon('edit')}<b>${SG.tab === 'new' ? 'Nothing to review' : 'No suggestions here'}</b><p>${A.sugg.length ? 'Change the filter or the search.' : 'Suggestions from Archè readers will appear here.'}</p></div>`; return; }
      box.innerHTML = rows.map((r) => {
        const p = pageName(r.page), src = N.safeUrl(r.source);
        return `
          <article class="sugg-item">
            <div class="sugg-head">
              <a href="${esc(linkOf(r))}" target="_blank" rel="noopener"><b>${esc(p.label)}</b> <span class="badge">${p.lang}</span>${r.section_title ? ` · ${esc(r.section_title)}` : ''} ${icon('arrow-up-right')}</a>
              <span class="sugg-meta mono">${esc(stamp(r.created_at))}</span>
              <span class="badge${r.status === 'new' ? ' badge--hl' : ''}">${esc(STATUS[r.status] || r.status)}</span>
            </div>
            <p class="sugg-text">${esc(r.proposal)}</p>
            <p class="sugg-meta">
              ${src ? `Source: <a href="${esc(src)}" target="_blank" rel="noopener nofollow">${esc(N.domainOf(src) || src)}</a>` : 'No source given'}
              ${r.contact ? ` · Reader: <a href="mailto:${esc(r.contact)}">${esc(r.contact)}</a>` : ''}
              ${r.updated_at ? ` · Handled ${esc(stamp(r.updated_at))}` : ''}
            </p>
            ${r.note ? `<p class="sugg-note">${icon('note')}${esc(r.note)}</p>` : ''}
            <div class="sugg-acts">${suggActions(r)}</div>
          </article>`;
      }).join('');
    };
    const draw = () => {
      view.innerHTML = `
        ${C.head('Suggestions', sub, `<button class="btn" type="button" data-act="copy">${icon('copy')}Copy accepted</button>` + refreshBtn)}
        <section class="card pad">
          <div class="toolbar">
            <label class="search">${icon('search')}<input type="search" data-search placeholder="Search suggestions" aria-label="Search suggestions" value="${esc(SG.q)}"></label>
            <div class="seg" role="group" aria-label="Status" data-tabs></div>
          </div>
          <div id="sugg-list"></div>
        </section>`;
      list();
    };
    view.oninput = (e) => { if (e.target.matches('[data-search]')) { SG.q = e.target.value.trim().toLowerCase(); list(); } };
    clicks(view, draw, async (e) => {
      const t = e.target.closest('[data-tab]');
      if (t) { SG.tab = t.dataset.tab; list(); return; }
      const b = e.target.closest('[data-act]');
      if (!b || b.dataset.act === 'refresh') return;
      const act = b.dataset.act;
      if (act === 'copy') return copyAccepted();
      const id = Number(b.dataset.id), row = A.sugg.find((r) => r.id === id);
      if (!row) return;
      try {
        if (act === 'delete') {
          const ok = await N.confirm({ title: 'Delete this suggestion?', text: 'It will be removed for good. To keep a trace, reject it instead.', submit: 'Delete' });
          if (!ok) return;
          await N.api.deleteSuggestion(id);
          A.sugg = A.sugg.filter((r) => r.id !== id);
          N.toast('Suggestion deleted');
        } else if (act === 'note') {
          const v = await N.formModal({ title: 'Internal note', submit: 'Save', fields: [{ name: 'note', label: 'Note (not visible to the reader)', type: 'textarea', rows: 4 }], values: { note: row.note || '' }, onSubmit: (v) => v });
          if (!v) return;
          Object.assign(row, await N.api.setSuggestion(id, { note: (v.note || '').trim() || null }));
        } else {
          b.disabled = true;
          Object.assign(row, await N.api.setSuggestion(id, { status: act }));
          N.toast({ accepted: 'Accepted: it will go into the next update', rejected: 'Rejected', published: 'Marked as published', new: 'Back to review' }[act]);
        }
      } catch (err) { N.toast(N.humanError(err), 'error'); }
      updateCounts();
      list();
    });
    withData(view, 'Suggestions', sub, draw);
  }

  /* Copies the accepted suggestions as plain text, ready to paste when preparing the site update. */
  async function copyAccepted() {
    const rows = A.sugg.filter((r) => r.status === 'accepted');
    if (!rows.length) return N.toast('No accepted suggestion to copy.', 'error');
    const text = `Archè — accepted suggestions to apply (${rows.length})\n\n` + rows.map((r, i) =>
      `${i + 1}. ${linkOf(r)}\n   Section: ${r.section_title || r.section || '—'}\n   Suggestion: ${r.proposal.replace(/\n+/g, ' ')}\n   Source: ${r.source || 'none'}${r.note ? `\n   My note: ${r.note}` : ''}`).join('\n\n');
    try { await navigator.clipboard.writeText(text); N.toast(`${plural(rows.length, 'accepted suggestion')} copied`); }
    catch (e) { N.download(`arche-accepted-${N.isoDay()}.txt`, text, 'text/plain;charset=utf-8'); }
  }

  /* ========================================================== to re-check */
  const RC = { q: '' };
  function pageRecheck(view, ctx) {
    C = ctx;
    const sub = `Oldest first. The date is the one in each profile’s banner (“Information checked on …”); past ${MAX_AGE} days a profile is overdue. To mark a profile as checked, update its date in _build (or ask Claude), then publish.`;
    const item = (p) => {
      const badge = p.st === 'late' ? `<span class="badge badge--hl">${plural(p.age - MAX_AGE, 'day')} overdue</span>`
        : p.st === 'soon' ? `<span class="badge">Due in ${plural(Math.max(0, MAX_AGE - p.age), 'day')}</span>` : '<span class="badge">Up to date</span>';
      return `
        <div class="recheck-item">
          <div class="recheck-name"><b>${esc(p.name[LI])}${p.about ? ' · About' : ''}</b><small>${esc(p.group[LI] || '')}</small></div>
          <div class="recheck-date"><span>Checked ${esc(p.label[LI])}</span><small class="mono">${p.age <= 0 ? 'today' : p.age === 1 ? 'yesterday' : plural(p.age, 'day') + ' ago'}</small></div>
          ${badge}
          <div class="recheck-links">
            <a class="btn btn-sm" href="${esc(abs(p.fr))}" target="_blank" rel="noopener">FR</a>
            <a class="btn btn-sm" href="${esc(abs(p.en))}" target="_blank" rel="noopener">EN</a>
            <a class="btn btn-sm" href="${SITE}/fr/modifications/#${encodeURIComponent(p.k)}" target="_blank" rel="noopener" title="Latest changes to this profile">${icon('list')}Changes</a>
          </div>
        </div>`;
    };
    const list = () => {
      const box = view.querySelector('#rc-list');
      if (A.pagesErr) { box.innerHTML = errBox('the check dates (verification.json)'); return; }
      const rows = checks().filter((p) => !RC.q || `${p.name[0]} ${p.name[LI]} ${p.group[LI] || ''}`.toLowerCase().includes(RC.q));
      const block = (st, title, none) => {
        const xs = rows.filter((p) => p.st === st);
        return `<h3 class="recheck-h">${title} <span class="mono" style="opacity:.6">${xs.length}</span></h3>` + (xs.length ? `<div class="recheck">${xs.map(item).join('')}</div>` : `<p class="sugg-meta">${none}</p>`);
      };
      box.innerHTML = block('late', 'Overdue', `Nothing overdue: every profile was checked in the last ${MAX_AGE} days.`) + block('soon', 'Due soon', 'Nothing due in the next days.') + block('ok', 'Up to date', `No profile checked in the last ${SOON} days.`);
    };
    const draw = () => {
      const ps = checks();
      view.innerHTML = `
        ${C.head('To re-check', esc(sub), refreshBtn)}
        <div class="kpis">
          ${kpi('Overdue', 'alert', A.pagesErr ? '—' : ps.filter((p) => p.st === 'late').length, `Not checked for more than ${MAX_AGE} days`)}
          ${kpi('Due soon', 'clock', A.pagesErr ? '—' : ps.filter((p) => p.st === 'soon').length, `Checked ${SOON} to ${MAX_AGE} days ago`)}
          ${kpi('Profiles', 'file', A.pagesErr ? '—' : ps.length, 'Countries, organisations, About pages')}
          ${kpi('Last change to the site', 'refresh', A.last ? esc(new Date(A.last).toLocaleString(N.LOCALE, { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Paris' })) : '—', 'Paris time')}
        </div>
        <section class="card pad" style="margin-top:clamp(14px,1.6vw,20px)">
          <div class="toolbar"><label class="search">${icon('search')}<input type="search" data-search placeholder="Search a profile" aria-label="Search a profile" value="${esc(RC.q)}"></label></div>
          <div id="rc-list"></div>
        </section>`;
      list();
    };
    view.oninput = (e) => { if (e.target.matches('[data-search]')) { RC.q = e.target.value.trim().toLowerCase(); list(); } };
    clicks(view, draw);
    withData(view, 'To re-check', esc(sub), draw);
  }

  /* ============================================================ instagram */
  /* Same layout as the posts published on @archepedia: 1080×1350, navy, gold, cream. */
  const W = 1080, H = 1350, X0 = 84, X1 = 996;
  const NAVY = '#111d35', GOLD = '#C9A96E', CREAM = '#F3EFE6';
  const LOGO = [
    [CREAM, 'M291 665H443.239C443.239 665 443.125 650.38 448.313 633.853C453.502 617.326 461 608.426 461 608.426L352.53 501C352.53 501 321.448 536.637 306.224 577.279C291 617.921 291 665 291 665Z'],
    [GOLD, 'M789 665H636.761C636.761 665 636.875 650.38 631.687 633.853C626.498 617.326 619 608.426 619 608.426L727.47 501C727.47 501 758.552 536.637 773.776 577.279C789 617.921 789 665 789 665Z'],
    [CREAM, 'M557 418.007C557 418.007 591.154 417.099 636.06 435.768C680.966 454.436 705 479.534 705 479.534L598.744 588C598.744 588 589.889 580.792 578.504 575.949C567.12 571.105 557 570.24 557 570.24V418.007Z'],
    [CREAM, 'M525 415.007C525 415.007 490.615 414.099 445.406 432.768C400.197 451.436 376 476.534 376 476.534L482.974 585C482.974 585 491.889 577.792 503.35 572.949C514.812 568.105 525 567.24 525 567.24V415.007Z'],
  ];
  const BLANK = { template: 'photo', tag: '', kicker: '', title: '', sub: '', date: '', credit: '', zoom: 1, px: 0, py: 0, url: '' };
  const G = { s: Object.assign({}, BLANK), img: null, imgName: '', caption: '', captionEdited: false, fonts: null };
  const SANS = 'ArcheInter, Inter, "Helvetica Neue", Arial, sans-serif';
  const DISPLAY = 'ArcheDisplay, "Inter Display", ArcheInter, "Helvetica Neue", Arial, sans-serif';

  function fonts() {
    if (G.fonts) return G.fonts;
    const base = '/saas/assets/fonts/';
    const list = [['ArcheInter', 'Inter-Regular.woff2', '400'], ['ArcheInter', 'Inter-SemiBold.woff2', '600'], ['ArcheInter', 'Inter-Bold.woff2', '700'], ['ArcheDisplay', 'InterDisplay-ExtraBold.woff2', '800']];
    G.fonts = Promise.all(list.map(([f, file, w]) => new FontFace(f, `url(${base}${file}) format("woff2")`, { weight: w }).load().then((ff) => document.fonts.add(ff)).catch(() => null)));
    return G.fonts;
  }

  const fontOf = (w, size, display) => `${w} ${size}px ${display ? DISPLAY : SANS}`;
  function spacing(ctx, px) { if ('letterSpacing' in ctx) ctx.letterSpacing = px + 'px'; }

  /* Splits "*gold* words" into words, each with its colour; "\n" forces a new line. */
  function words(text) {
    const out = [];
    String(text || '').split(/(\*[^*]+\*)/).forEach((seg) => {
      const gold = /^\*[^*]+\*$/.test(seg);
      const t = gold ? seg.slice(1, -1) : seg;
      t.split(/(\n)/).forEach((part) => {
        if (part === '\n') out.push({ br: true });
        else part.split(/ +/).filter(Boolean).forEach((w) => out.push({ w, gold }));
      });
    });
    return out;
  }
  function wrap(ctx, ws, max) {
    const lines = [[]];
    const space = ctx.measureText(' ').width;
    let x = 0;
    ws.forEach((t) => {
      if (t.br) { lines.push([]); x = 0; return; }
      const w = ctx.measureText(t.w).width;
      const line = lines[lines.length - 1];
      if (line.length && x + space + w > max) { lines.push([t]); x = w; } else { x += (line.length ? space : 0) + w; line.push(t); }
    });
    return lines.filter((l, i) => l.length || i < lines.length - 1);
  }
  function drawLine(ctx, line, x, y, base) {
    const space = ctx.measureText(' ').width;
    line.forEach((t) => { ctx.fillStyle = t.gold ? GOLD : base; ctx.fillText(t.w, x, y); x += ctx.measureText(t.w).width + space; });
  }

  function render(cv) {
    const s = G.s;
    const ctx = cv.getContext('2d');
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.textBaseline = 'alphabetic';
    ctx.globalAlpha = 1;
    // background
    if (s.template === 'photo') {
      ctx.fillStyle = NAVY; ctx.fillRect(0, 0, W, H);
      if (G.img) {
        const ih = 1040, r = Math.max(W / G.img.width, ih / G.img.height) * s.zoom;
        const dw = G.img.width * r, dh = G.img.height * r;
        const dx = (W - dw) / 2 + s.px * (dw - W) / 2, dy = (ih - dh) / 2 + s.py * (dh - ih) / 2;
        ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, ih); ctx.clip();
        ctx.drawImage(G.img, dx, dy, dw, dh); ctx.restore();
      } else {
        const g = ctx.createLinearGradient(0, 0, W, 1040);
        g.addColorStop(0, '#2e4a73'); g.addColorStop(1, '#152542');
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, 1040);
      }
      const o = ctx.createLinearGradient(0, 0, 0, H);
      o.addColorStop(0, 'rgba(17,29,53,.55)'); o.addColorStop(0.16, 'rgba(17,29,53,0)'); o.addColorStop(0.4, 'rgba(17,29,53,0)');
      o.addColorStop(0.6, 'rgba(17,29,53,.85)'); o.addColorStop(0.72, 'rgba(17,29,53,1)'); o.addColorStop(1, 'rgba(17,29,53,1)');
      ctx.fillStyle = o; ctx.fillRect(0, 0, W, H);
    } else {
      const g = ctx.createRadialGradient(W * 0.5, H * 0.3, 0, W * 0.5, H * 0.3, H);
      g.addColorStop(0, '#2e4a73'); g.addColorStop(0.6, '#1f3657'); g.addColorStop(1, '#152542');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
    // brand
    ctx.save(); ctx.translate(84, 87.55); ctx.scale(66 / 498, 66 / 498); ctx.translate(-291, -415);
    LOGO.forEach(([c, d]) => { ctx.fillStyle = c; ctx.fill(new Path2D(d)); });
    ctx.restore();
    ctx.font = fontOf(700, 36); spacing(ctx, 0);
    ctx.fillStyle = CREAM; ctx.fillText('Arch', 166, 117.2);
    ctx.fillStyle = GOLD; ctx.fillText('è', 166 + ctx.measureText('Arch').width, 117.2);
    // tag pill
    if (s.tag.trim()) {
      const tag = s.tag.trim().toUpperCase();
      ctx.font = fontOf(600, 25); spacing(ctx, 5);
      const tw = ctx.measureText(tag).width - 5, w = tw + 54, h = 55.3, x = X1 - w, y = 76;
      ctx.beginPath(); ctx.roundRect ? ctx.roundRect(x, y, w, h, h / 2) : ctx.rect(x, y, w, h);
      ctx.fillStyle = 'rgba(17,29,53,.8)'; ctx.fill();
      ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(201,169,110,.45)'; ctx.stroke();
      ctx.fillStyle = GOLD; ctx.fillText(tag, x + 27, y + h / 2 + 9);
    }
    // title (shrinks past 4 lines), subtitle, kicker — laid out from the bottom (y = 1200)
    let size = 82, lines;
    ctx.font = fontOf(800, size, true); spacing(ctx, -0.04 * size);
    const tw = words(s.title || 'Votre titre, avec des *mots en or*');
    for (;;) {
      ctx.font = fontOf(800, size, true); spacing(ctx, -0.04 * size);
      lines = wrap(ctx, tw, X1 - X0);
      if (lines.length <= 4 || size <= 56) break;
      size -= 4;
    }
    const lh = size * 1.06;
    ctx.font = fontOf(400, 31); spacing(ctx, 0);
    const subLines = s.sub.trim() ? wrap(ctx, words(s.sub), X1 - X0) : [];
    let y = 1200 - subLines.length * 43.4 - (subLines.length ? 34 : 0);
    const titleTop = y - lines.length * lh;
    ctx.font = fontOf(800, size, true); spacing(ctx, -0.04 * size);
    lines.forEach((l, i) => drawLine(ctx, l, X0, titleTop + i * lh + size * 0.893, CREAM));
    ctx.font = fontOf(400, 31); spacing(ctx, 0); ctx.globalAlpha = 0.85;
    subLines.forEach((l, i) => drawLine(ctx, l, X0, y + 34 + i * 43.4 + 32.96, CREAM));
    ctx.globalAlpha = 1;
    if (s.kicker.trim()) {
      ctx.font = fontOf(800, 40, true); spacing(ctx, -0.8);
      ctx.fillStyle = GOLD; ctx.fillText(s.kicker.trim(), X0, titleTop - 22 - 48.4 + 38.75);
    }
    // footer
    ctx.font = fontOf(400, 25); spacing(ctx, 0); ctx.globalAlpha = 0.75; ctx.fillStyle = CREAM;
    ctx.fillText(`archepedia.eu${s.date.trim() ? ' · ' + s.date.trim() : ''}`, X0, 1277.9);
    if (s.credit.trim()) {
      ctx.font = fontOf(400, 18); ctx.textAlign = 'right';
      let c = s.credit.trim();
      while (c.length > 4 && ctx.measureText(c).width > 520) c = c.slice(0, -2);
      ctx.fillText(c === s.credit.trim() ? c : c + '…', X1, 1277.9);
      ctx.textAlign = 'left';
    }
    ctx.globalAlpha = 1;
    return lines.length;
  }

  function autoCaption() {
    const s = G.s;
    const plain = (t) => String(t || '').replace(/\*/g, '').replace(/\s*\n\s*/g, ' ').trim();
    const tag = s.tag.trim();
    const hash = tag ? '#' + tag.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]/g, '') : '';
    const parts = [];
    if (s.kicker.trim()) parts.push(`${plain(s.kicker)} · ${plain(s.title)}`); else parts.push(plain(s.title));
    if (s.sub.trim()) parts.push(plain(s.sub));
    parts.push(`Tout comprendre${tag ? ` sur ${tag}` : ''} : qui gouverne, les prochaines dates et les sources, sur archepedia.eu (lien en bio).`);
    if (s.credit.trim()) parts.push(`📷 ${plain(s.credit)}`);
    parts.push(['#Archè', '#politique', '#actualité', hash, '#géopolitique'].filter(Boolean).join(' '));
    return parts.filter(Boolean).join('\n\n');
  }

  const DRAFTS = 'nova-arche-ig-drafts';
  const drafts = () => { try { return JSON.parse(localStorage.getItem(DRAFTS) || '[]'); } catch (e) { return []; } };
  const saveDrafts = (d) => { try { localStorage.setItem(DRAFTS, JSON.stringify(d.slice(0, 30))); } catch (e) { N.toast('Could not save the draft in this browser.', 'error'); } };

  function loadImage(src, isUrl) {
    return new Promise((ok, ko) => {
      const im = new Image();
      if (isUrl) im.crossOrigin = 'anonymous';
      im.onload = () => ok(im); im.onerror = ko; im.src = src;
    });
  }

  function pageInstagram(view, ctx) {
    C = ctx;
    try {
      const pre = JSON.parse(sessionStorage.getItem('arche-ig-prefill') || 'null');
      if (pre) { sessionStorage.removeItem('arche-ig-prefill'); G.s = Object.assign({}, BLANK, pre); G.img = null; G.imgName = ''; G.captionEdited = false; }
    } catch (e) { /* ignore */ }
    if (!G.s.date) G.s.date = frDate();
    const s = G.s;
    const names = Array.from(new Set((A.pages || []).map((p) => p.name[0]))).sort((a, b) => a.localeCompare(b, 'fr'));
    if (!A.pages) load().then(() => { const dl = view.querySelector('#ig-tags'); if (dl && A.pages) dl.innerHTML = Array.from(new Set(A.pages.map((p) => p.name[0]))).sort((a, b) => a.localeCompare(b, 'fr')).map((n) => `<option value="${esc(n)}">`).join(''); });
    const f = (key, label, type, extra) => `<label class="field"><span class="label">${label}</span>${type === 'area' ? `<textarea data-k="${key}" rows="${extra || 3}">${esc(s[key])}</textarea>` : `<input data-k="${key}" type="text" value="${esc(s[key])}"${extra || ''}>`}</label>`;
    const ds = drafts();
    view.innerHTML = `
      ${C.head('Instagram', 'Posts in the Archè style (1080×1350). Put words between *stars* to colour them gold. Only use free photos (Wikimedia Commons…) and always give the credit.',
        `<button class="btn" type="button" data-act="new">${icon('plus')}New post</button><button class="btn" type="button" data-act="save">${icon('star')}Save draft</button><button class="btn btn-primary" type="button" data-act="png">${icon('download')}Download PNG</button>`)}
      <div class="ig">
        <div class="stack">
          <section class="card pad ig-form">
            <div class="seg" role="group" aria-label="Template">
              <button type="button" data-tpl="photo" aria-pressed="${s.template === 'photo'}">${icon('image')}With a photo</button>
              <button type="button" data-tpl="plain" aria-pressed="${s.template === 'plain'}">${icon('note')}Text only</button>
            </div>
            ${f('tag', 'Tag (top right)', 'text', ' list="ig-tags" placeholder="Israël"')}
            <datalist id="ig-tags">${names.map((n) => `<option value="${esc(n)}">`).join('')}</datalist>
            ${f('kicker', 'Kicker (gold, above the title)', 'text', ' placeholder="10 décembre 2026"')}
            ${f('title', 'Title', 'area', 3)}
            <p class="hint" data-title-hint></p>
            ${f('sub', 'Subtitle', 'area', 3)}
            <div class="ig-two">${f('date', 'Date (footer)', 'text')}${f('credit', 'Photo credit', 'text', ' placeholder="Photo : Nom, CC BY-SA 4.0"')}</div>
            <div class="ig-photo" ${s.template === 'photo' ? '' : 'hidden'}>
              <div class="ig-two">
                <label class="field"><span class="label">Photo from this device</span><input type="file" accept="image/*" data-file></label>
                <label class="field"><span class="label">…or image address (Wikimedia)</span><input type="url" data-k="url" value="${esc(s.url)}" placeholder="https://upload.wikimedia.org/…"></label>
              </div>
              <p class="hint">${G.imgName ? `Photo: ${esc(G.imgName)}` : 'No photo yet: a navy background is used.'}</p>
              <div class="ig-three">
                <label class="field"><span class="label">Zoom</span><input type="range" min="1" max="3" step="0.01" data-k="zoom" value="${s.zoom}"></label>
                <label class="field"><span class="label">Left / right</span><input type="range" min="-1" max="1" step="0.01" data-k="px" value="${s.px}"></label>
                <label class="field"><span class="label">Up / down</span><input type="range" min="-1" max="1" step="0.01" data-k="py" value="${s.py}"></label>
              </div>
            </div>
          </section>
          <section class="card pad">
            <div class="card-head"><h2 class="card-title">Caption</h2><span class="grow"></span><button class="btn btn-sm" type="button" data-act="regen">${icon('refresh')}Rewrite</button><button class="btn btn-sm" type="button" data-act="copycap">${icon('copy')}Copy</button></div>
            <label class="field"><textarea data-caption rows="9" aria-label="Caption"></textarea></label>
            <p class="hint">Archè stays neutral: describe the facts, no opinion, and cite the source in the caption when the figures come from one.</p>
          </section>
          <section class="card pad">
            <div class="card-head"><h2 class="card-title">Drafts <span class="badge">${ds.length}</span></h2></div>
            ${ds.length ? `<div class="rows">${ds.map((d, i) => `<div class="row"><span class="ftype">${icon('image')}</span><div class="row-main"><b>${esc(String(d.title || 'Untitled').replace(/\*/g, ''))}</b><small>${esc(d.tag || '—')} · saved ${esc(N.ago(d.saved))}</small></div><div class="row-actions"><button class="btn btn-sm" type="button" data-act="open" data-i="${i}">Open</button><button class="icon-btn danger" type="button" data-act="drop" data-i="${i}" title="Delete" aria-label="Delete">${icon('trash')}</button></div></div>`).join('')}</div>`
              : '<p class="sugg-meta">Saved drafts stay in this browser. Photos from the device are not kept: add them again.</p>'}
          </section>
        </div>
        <div class="ig-preview">
          <canvas width="${W}" height="${H}" aria-label="Preview of the post"></canvas>
          <p class="hint">Preview at the exact size of the PNG. Ideas: <a href="#alerts">today’s alerts</a>.</p>
        </div>
      </div>`;
    const cv = view.querySelector('canvas');
    const cap = view.querySelector('[data-caption]');
    const hint = view.querySelector('[data-title-hint]');
    const paint = () => {
      const n = render(cv);
      hint.textContent = n > 4 ? 'Long title: it was made smaller. Aim for 4 lines at most.' : 'Example: Netanyahu *perd le pouvoir*';
      if (!G.captionEdited) { G.caption = autoCaption(); cap.value = G.caption; }
    };
    cap.value = G.caption || autoCaption();
    fonts().then(paint);
    paint();

    let urlTimer = null;
    view.oninput = (e) => {
      const k = e.target.dataset.k;
      if (e.target === cap) { G.caption = cap.value; G.captionEdited = true; return; }
      if (!k) return;
      s[k] = e.target.type === 'range' ? Number(e.target.value) : e.target.value;
      if (k === 'url') {
        clearTimeout(urlTimer);
        urlTimer = setTimeout(() => {
          const u = s.url.trim();
          if (!/^https:\/\//.test(u)) return;
          loadImage(u, true).then((im) => { G.img = im; G.imgName = u.split('/').pop(); paint(); })
            .catch(() => N.toast('This image cannot be used (address wrong, or the site refuses it). Download it, then choose it from this device.', 'error'));
        }, 500);
        return;
      }
      paint();
    };
    view.onchange = (e) => {
      if (!e.target.matches('[data-file]')) return;
      const file = e.target.files[0];
      if (!file) return;
      const url = URL.createObjectURL(file);
      loadImage(url).then((im) => { G.img = im; G.imgName = file.name; s.url = ''; s.zoom = 1; s.px = 0; s.py = 0; pageInstagram(view, ctx); })
        .catch(() => N.toast('This file is not an image the browser can read.', 'error'));
    };
    view.onclick = async (e) => {
      const tpl = e.target.closest('[data-tpl]');
      if (tpl) { s.template = tpl.dataset.tpl; pageInstagram(view, ctx); return; }
      const b = e.target.closest('[data-act]');
      if (!b) return;
      const act = b.dataset.act;
      if (act === 'png') {
        await fonts(); render(cv);
        try {
          cv.toBlob((blob) => {
            if (!blob) return N.toast('Could not export the image.', 'error');
            const slug = (s.tag || 'post').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
            const a = document.createElement('a');
            a.href = URL.createObjectURL(blob); a.download = `arche-${slug || 'post'}-${N.isoDay()}.png`;
            document.body.appendChild(a); a.click();
            setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 800);
          }, 'image/png');
        } catch (err) { N.toast('The photo blocks the export: download it, then choose it from this device.', 'error'); }
      } else if (act === 'copycap') {
        try { await navigator.clipboard.writeText(cap.value); N.toast('Caption copied'); } catch (err) { cap.select(); document.execCommand('copy'); N.toast('Caption copied'); }
      } else if (act === 'regen') {
        G.captionEdited = false; paint();
      } else if (act === 'save') {
        const d = drafts();
        d.unshift(Object.assign({}, s, { caption: cap.value, saved: new Date().toISOString() }));
        saveDrafts(d); N.toast('Draft saved in this browser'); pageInstagram(view, ctx);
      } else if (act === 'open') {
        const d = drafts()[Number(b.dataset.i)];
        if (!d) return;
        G.s = Object.assign({}, BLANK, d); G.caption = d.caption || ''; G.captionEdited = !!d.caption; G.img = null; G.imgName = '';
        pageInstagram(view, ctx);
        if (G.s.url) view.querySelector('[data-k="url"]').dispatchEvent(new Event('input', { bubbles: true }));
      } else if (act === 'drop') {
        const d = drafts(); d.splice(Number(b.dataset.i), 1); saveDrafts(d); pageInstagram(view, ctx);
      } else if (act === 'new') {
        G.s = Object.assign({}, BLANK, { date: frDate() }); G.img = null; G.imgName = ''; G.captionEdited = false;
        pageInstagram(view, ctx);
      }
    };
  }

  /* --------------------------------------------------------- registration */
  const X = window.NovaExtraPages = window.NovaExtraPages || {};
  X.overview = { meta: { slug: 'overview', label: 'Overview', icon: 'grid', group: 'Workspace' }, render: pageOverview };
  X.alerts = { meta: { slug: 'alerts', label: 'Alerts', icon: 'bell', group: 'Archè' }, render: pageAlerts, count: () => agenda().past.length };
  X.suggestions = { meta: { slug: 'suggestions', label: 'Suggestions', icon: 'edit', group: 'Archè', admin: true }, render: pageSuggestions, count: () => A.sugg.filter((r) => r.status === 'new').length };
  X.recheck = { meta: { slug: 'to-recheck', label: 'To re-check', icon: 'clock', group: 'Archè' }, render: pageRecheck, count: () => checks().filter((p) => p.st === 'late').length };
  X.instagram = { meta: { slug: 'instagram', label: 'Instagram posts', short: 'Instagram', icon: 'image', group: 'Publishing' }, render: pageInstagram };

  /* Counts in the sidebar, as soon as the workspace is drawn. */
  window.NovaExtraInit = (ctx) => { C = ctx; load(); };
})();
