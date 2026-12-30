/* One form on the team page, for contributors and beta testers. Table: beta_applications (insert only).
   The message starts with "Contributeur · project" or "Bêta-testeur · project". */
(() => {
  const form = document.getElementById('beta-form');
  if (!form) return;
  const URL = 'https://xshaiasakylgyzqqhqmk.supabase.co/rest/v1/beta_applications';
  const KEY = 'sb_publishable_OuxUyaXxQEuNl9UyX8o_iA_Dil0eEQe'; // public key
  const status = form.querySelector('.b-status');
  const button = form.querySelector('button');
  // the example card follows the choice
  const example = document.getElementById('example-role');
  const follow = () => {
    const picked = form.querySelector('[name="role"]:checked');
    if (example && picked) example.textContent = picked.dataset.example;
  };
  form.addEventListener('change', follow);
  form.addEventListener('reset', () => setTimeout(follow));
  follow();

  const flight = matchMedia('(prefers-reduced-motion: reduce)').matches ? still(button) : plane(button);
  let busy = false;
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (busy) return; // one application at a time
    const { website, role, project, ...data } = Object.fromEntries(new FormData(form));
    if (website) return; // honeypot
    if (role) data.message = `${role} · ${project}\n\n${data.message}`.trim();
    data.lang = document.documentElement.lang === 'fr' ? 'fr' : 'en';
    busy = true;
    form.setAttribute('aria-busy', 'true');
    status.textContent = '';
    const answer = fetch(URL, {
      method: 'POST',
      headers: { apikey: KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify(data),
    }).then((res) => res.ok, () => false);
    await flight.start();
    const ok = await answer;
    await flight.done(ok, () => { // told as the plane leaves, or falls
      if (ok) form.reset();
      status.textContent = ok ? form.dataset.ok : form.dataset.error;
      form.setAttribute('aria-busy', 'false');
    });
    busy = false;
  });

  /* ---------------------------------------------- the button becomes a plane */
  function mix(a, b, t) { return a + (b - a) * t; }
  function out(t) { return 1 - (1 - t) ** 3; }
  function inOut(t) { return t < 0.5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2; }
  function run(ms, step, ease = out) {
    return new Promise((done) => {
      let start;
      const frame = (now) => {
        start ??= now;
        const k = Math.min(1, (now - start) / ms);
        step(ease(k), k);
        if (k < 1) requestAnimationFrame(frame); else done();
      };
      requestAnimationFrame(frame);
    });
  }
  function rest(ms) { return new Promise((r) => setTimeout(r, ms)); }

  // reduced motion: no flight, the button only changes its words
  function still(btn) {
    return {
      async start() { btn.dataset.mode = 'wait'; },
      async done(ok, tell) { tell(); if (ok) { btn.dataset.mode = 'sent'; await rest(2600); } btn.dataset.mode = ''; },
    };
  }

  function plane(btn) {
    const el = (name, attrs, parent) => {
      const node = document.createElementNS('http://www.w3.org/2000/svg', name);
      for (const k in attrs) node.setAttribute(k, attrs[k]);
      parent?.append(node);
      return node;
    };
    const air = el('svg', { class: 'b-air', 'aria-hidden': 'true' });
    const trail = el('path', { fill: 'none', stroke: '#f4f3ef', 'stroke-width': 1.3 }, air);
    const body = el('g', {}, air);
    const far = el('polygon', { 'stroke-width': 0.6, 'stroke-linejoin': 'round' }, body);
    const keel = el('polygon', { fill: '#8f8d87' }, body);
    const near = el('polygon', { fill: '#f4f3ef', stroke: '#f4f3ef', 'stroke-width': 0.6, 'stroke-linejoin': 'round' }, body);
    const s = {}; // fold (0 sheet, 3 plane), x, y, angle, size
    let folds, answer, waiting;

    const measure = () => {
      const w = btn.offsetWidth / 2, h = btn.offsetHeight / 2, nose = [37, 0];
      const edge = (tail) => [tail, ...[0.35, 0.7].map((t) => [mix(tail[0], nose[0], t), mix(tail[1], nose[1], t)]), nose];
      const flat = [[w, 0], [-w, 0], [-w, 0]];
      folds = [ // each: far half, near half, keel
        [[[-w, -h], [w, -h], [w, -h], [w, 0], [-w, 0]], [[-w, h], [w, h], [w, h], [w, 0], [-w, 0]], flat], // the sheet
        [[[-w, -h], [w - h, -h], [w - h / 2, -h / 2], [w, 0], [-w, 0]], [[-w, h], [w - h, h], [w - h / 2, h / 2], [w, 0], [-w, 0]], flat], // front corners in
        [[...edge([-34, -23]), [-26, 0]], [...edge([-34, 23]), [-26, 0]], [nose, [-26, 0], [-26, 0]]], // the dart
        [[...edge([-31, -21]), [-19, -3]], [...edge([-37, 14]), [-14, 1]], [nose, [-19, -3], [-19, 21]]], // seen from the side
      ];
    };
    const draw = () => {
      if (!btn.isConnected) { air.remove(); return; } // the visitor went to another page
      const box = btn.getBoundingClientRect(), cx = box.left + box.width / 2, cy = box.top + box.height / 2;
      const i = Math.min(2, Math.floor(s.fold)), t = s.fold - i;
      [far, near, keel].forEach((part, n) => part.setAttribute('points', folds[i][n].map(([x, y], j) => `${mix(x, folds[i + 1][n][j][0], t).toFixed(2)},${mix(y, folds[i + 1][n][j][1], t).toFixed(2)}`).join(' ')));
      const shade = Math.min(1, s.fold / 1.4), tone = `rgb(${[[244, 206], [243, 204], [239, 197]].map(([a, b]) => Math.round(mix(a, b, shade))).join()})`;
      far.setAttribute('fill', tone);
      far.setAttribute('stroke', tone);
      body.setAttribute('transform', `translate(${cx + s.x} ${cy + s.y}) rotate(${s.angle}) scale(${s.size})`);
      trail.setAttribute('transform', `translate(${cx} ${cy})`);
    };
    const to = (goal, ms, ease) => {
      const from = { ...s };
      return run(ms, (t) => { for (const k in goal) s[k] = mix(from[k], goal[k], t); draw(); }, ease);
    };
    const mode = (m) => { btn.dataset.mode = m; };

    return {
      async start() {
        answer = null;
        measure();
        Object.assign(s, { fold: 0, x: 0, y: 0, angle: 0, size: 1 });
        trail.setAttribute('d', '');
        mode('sheet');
        await rest(170);
        document.body.append(air);
        draw();
        mode('gone');
        await to({ fold: 1 }, 210, inOut);
        await to({ fold: 2 }, 260, inOut);
        await to({ fold: 3, angle: -14, y: -6 }, 260);
        waiting = (async () => { // floats until the answer comes
          for (let n = 0; answer === null && btn.isConnected; n++) {
            await run(420, (t) => { s.y = -6 - Math.sin((n + t) * Math.PI) * 5; s.angle = -17 + Math.cos((n + t) * Math.PI) * 3; draw(); }, (t) => t);
          }
        })();
      },
      async done(ok, tell) {
        answer = ok;
        await waiting;
        if (!ok) { // loses height, then unfolds
          await to({ angle: 38, y: 20, x: 8 }, 380, inOut);
          tell();
          await rest(160);
          await to({ angle: 0, y: 0, x: 0, fold: 2 }, 300, inOut);
          await to({ fold: 0 }, 340, inOut);
          mode('sheet');
          air.remove();
          await rest(30);
          mode('');
          btn.animate([0, -6, 5, -3, 0].map((x) => ({ translate: `${x}px` })), 300);
          return;
        }
        await to({ x: -16, y: 2, angle: -20 }, 260, inOut); // gathers itself
        const box = btn.getBoundingClientRect(), k = 0.75 + 0.4 * Math.min(1, innerWidth / 900);
        const endX = innerWidth - box.left - box.width / 2 + 90, endY = -(box.top + box.height / 2) - 90;
        const loop = [[50, -6, 165, -10, 172, -92], [176, -160, 88, -160, 92, -96], [96, -34, 190, -44, 240, -90]];
        trail.setAttribute('d', `M${s.x} ${s.y}${loop.map((c) => `C${c.map((v) => (v * k).toFixed(1)).join(' ')}`).join('')}S${mix(240 * k, endX, 0.7)} ${mix(-90 * k, endY, 0.55)} ${endX} ${endY}`);
        const length = trail.getTotalLength(), before = s.angle;
        mode('empty');
        tell();
        await run(1500, (t, now) => {
          const at = t * length, p = trail.getPointAtLength(at), a = trail.getPointAtLength(Math.max(0, at - 2)), b = trail.getPointAtLength(Math.min(length, at + 2));
          const heading = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI, tail = Math.min(at, 210) * (1 - now * 0.3);
          Object.assign(s, { x: p.x, y: p.y, angle: now < 0.12 ? mix(before, heading, now / 0.12) : heading, size: mix(1, 0.6, t) });
          draw();
          trail.setAttribute('stroke-dasharray', `0 ${Math.max(0, at - tail)} ${tail} ${length}`);
          trail.style.opacity = 0.45 * (1 - now ** 4);
          if (now > 0.4 && btn.dataset.mode === 'empty') mode('sent');
        }, (t) => t ** 1.7);
        air.remove();
        await rest(2000);
        mode('');
      },
    };
  }
})();
