/* Archè : hémicycles interactifs et utilitaires communs. Une création Nova Civic.
   Arche.hemi(el, {groups:[[abrév, nom, sièges, couleur]], rows, members?, legend?}) dessine un hémicycle.
   - members : {abrév: [{n, l, p, url, sex, born, id}]}, dans l'ordre des sièges du groupe.
   - Renvoie un objet avec paint(mode, vote?) et highlight(fonction|null). */
(function () {
  const EN = (document.documentElement.lang || "fr").startsWith("en");
  const T = EN ? {
    seats: "seats", party: "Party", open: "Open their official page ↗", click: "Click to open their official page ↗",
    seatsOf: n => `${n} seat${n > 1 ? "s" : ""}`, vote: "Vote", born: "Born in", age: "age",
    F: "Women", M: "Men", unk: "Not given", ages: ["Under 40", "40 to 49", "50 to 59", "60 to 69", "70 and over"],
    v: { p: "For", c: "Against", a: "Abstained", n: "Did not vote", x: "Absent or not voting", z: "Not yet in office" }
  } : {
    seats: "sièges", party: "Parti", open: "Ouvrir sa fiche officielle ↗", click: "Cliquer pour ouvrir sa fiche officielle ↗",
    seatsOf: n => `${n} siège${n > 1 ? "s" : ""}`, vote: "Vote", born: "Né(e) en", age: "ans",
    F: "Femmes", M: "Hommes", unk: "Non renseigné", ages: ["Moins de 40 ans", "40 à 49 ans", "50 à 59 ans", "60 à 69 ans", "70 ans et plus"],
    v: { p: "Pour", c: "Contre", a: "Abstention", n: "Non-votant", x: "Absent ou n'a pas pris part au vote", z: "Pas encore élu à cette date" }
  };
  const COL = {
    F: "#8a5cd6", M: "#2f8f83", unk: "#c9ccd2",
    ages: ["#cfe3f6", "#8fbde6", "#4f8fcc", "#24609f", "#0f3463"],
    v: { p: "#2f9e5b", c: "#d6453d", a: "#f0b429", n: "#8a93a3", x: "#d7d9de", z: "#efeee9" }
  };
  const YEAR = 2026;
  const esc = t => String(t == null ? "" : t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");

  const tip = document.createElement("div");
  tip.className = "seat-tip"; tip.setAttribute("role", "tooltip"); tip.hidden = true;
  document.addEventListener("DOMContentLoaded", () => document.body.appendChild(tip));
  if (document.body) document.body.appendChild(tip);
  let tapped = null, lastPtr = matchMedia("(hover: none)").matches ? "touch" : "mouse";
  addEventListener("pointerdown", e => { lastPtr = e.pointerType || lastPtr; }, { capture: true, passive: true });
  addEventListener("touchstart", () => { lastPtr = "touch"; }, { capture: true, passive: true });

  function place(x, y) {
    const w = tip.offsetWidth, h = tip.offsetHeight, vw = document.documentElement.clientWidth;
    const left = Math.min(Math.max(8, x - w / 2), vw - w - 8);
    let top = y - h - 16; if (top < 80) top = y + 18;
    tip.style.left = left + "px"; tip.style.top = (top + scrollY) + "px";
  }
  function show(seat, touch) {
    const s = seat.__s, m = s.m, r = seat.getBoundingClientRect();
    let h;
    if (m) {
      h = `<b>${esc(m.n)}</b><span class="r"><i style="background:${s.g[3]}"></i>${esc(s.g[1])} <em>${esc(s.g[0])}</em></span>`;
      if (m.p !== undefined) h += `<span class="r p">${T.party} : ${m.p ? esc(m.p) : `<em>${esc(s.np || T.unk)}</em>`}</span>`;
      if (s.extra) h += `<span class="r p">${s.extra}</span>`;
      if (m.l) h += `<span class="r c">${esc(m.l)}</span>`;
      if (m.url) h += touch ? `<a class="go" href="${esc(m.url)}" target="_blank" rel="noopener">${T.open}</a>` : `<span class="go">${T.click}</span>`;
    } else {
      h = `<b>${esc(s.g[1])}</b><span class="r"><i style="background:${s.g[3]}"></i>${T.seatsOf(s.g[2])} <em>${esc(s.g[0])}</em></span>`;
      if (s.g[4]) h += `<span class="r c">${esc(s.g[4])}</span>`;
    }
    tip.innerHTML = h; tip.hidden = false; tip.classList.toggle("touch", !!touch);
    place(r.left + r.width / 2, r.top);
  }
  function hide() { tip.hidden = true; }
  document.addEventListener("click", e => {
    if (!e.target.closest(".hemi .seat") && !e.target.closest(".seat-tip")) {
      hide(); tapped = null; document.querySelectorAll(".hemi .seat.on").forEach(x => x.classList.remove("on"));
    }
  });
  addEventListener("scroll", () => { if (!tip.classList.contains("touch")) hide(); }, { passive: true });

  function hemi(el, o) {
    const groups = o.groups, rows = o.rows || 8;
    const total = groups.reduce((s, g) => s + g[2], 0), W = 600, H = 320, cx = 300, cy = 305, R0 = 110, R1 = 290;
    const radii = [...Array(rows)].map((_, i) => R0 + (R1 - R0) * i / (rows - 1));
    const sum = radii.reduce((a, b) => a + b, 0);
    const per = radii.map(r => Math.round(total * r / sum));
    per[per.length - 1] += total - per.reduce((a, b) => a + b, 0);
    const pos = [];
    radii.forEach((r, i) => { const n = per[i]; for (let k = 0; k < n; k++) { const a = Math.PI * (1 - (n === 1 ? .5 : k / (n - 1))); pos.push({ a, x: cx + r * Math.cos(a), y: cy - r * Math.sin(a) }); } });
    pos.sort((p, q) => q.a - p.a);
    const pitch = Math.min((R1 - R0) / (rows - 1), Math.PI * sum / total);
    const rad = Math.min(total < 120 ? 10 : 7, pitch * 0.36);
    const NS = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(NS, "svg"); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    const seats = []; let i = 0;
    groups.forEach(g => {
      const mem = (o.members || {})[g[0]] || [];
      for (let k = 0; k < g[2]; k++, i++) {
        const p = pos[i], m = mem[k];
        const node = document.createElementNS(NS, m && m.url ? "a" : "g");
        node.setAttribute("class", "seat" + (g[5] ? " vac" : ""));
        if (m && m.url) { node.setAttribute("href", m.url); node.setAttribute("target", "_blank"); node.setAttribute("rel", "noopener"); node.setAttribute("aria-label", `${m.n}, ${g[1]}`); }
        else { node.setAttribute("tabindex", "0"); node.setAttribute("aria-label", m ? `${m.n}, ${g[1]}` : `${g[1]}, ${T.seatsOf(g[2])}`); }
        const c = document.createElementNS(NS, "circle");
        c.setAttribute("cx", p.x.toFixed(1)); c.setAttribute("cy", p.y.toFixed(1)); c.setAttribute("r", rad.toFixed(1)); c.setAttribute("fill", g[3]);
        node.appendChild(c); svg.appendChild(node);
        node.__s = { g, m, np: o.np, c };
        seats.push(node);
      }
    });
    const t1 = document.createElementNS(NS, "text");
    Object.entries({ x: cx, y: cy - 30, "text-anchor": "middle", "font-size": 44, "font-weight": 700, "letter-spacing": -1.5, fill: "#0e0e0e", "font-family": "Helvetica Neue,Helvetica,Arial,sans-serif" }).forEach(([k, v]) => t1.setAttribute(k, v));
    t1.textContent = o.total || total;
    const t2 = document.createElementNS(NS, "text");
    Object.entries({ x: cx, y: cy - 6, "text-anchor": "middle", "font-size": 14, fill: "#6b7383", "font-family": "Helvetica Neue,Helvetica,Arial,sans-serif" }).forEach(([k, v]) => t2.setAttribute(k, v));
    t2.textContent = T.seats;
    svg.append(t1, t2);
    el.innerHTML = ""; el.appendChild(svg);
    const leg = o.legend || document.getElementById(el.id + "-l");
    const groupLegend = () => groups.map(g => `<li><i style="background:${g[3]}"></i><span>${esc(g[1])} <small>${esc(g[0])}</small></span><b>${g[2]}</b></li>`).join("");
    if (leg) leg.innerHTML = groupLegend();

    const at = e => e.target.closest && e.target.closest(".seat");
    el.addEventListener("pointerover", e => { const s = at(e); if (s && e.pointerType === "mouse") show(s); });
    el.addEventListener("pointerout", e => { if (e.pointerType === "mouse" && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest("#" + el.id + " .seat"))) hide(); });
    el.addEventListener("focusin", e => { const s = at(e); if (s) show(s); });
    el.addEventListener("focusout", hide);
    el.addEventListener("click", e => {
      const s = at(e); if (!s) return;
      const touch = (e.pointerType && e.pointerType !== "mouse") || lastPtr === "touch" || lastPtr === "pen";
      if (!touch) return;
      e.preventDefault(); tapped = s;
      el.querySelectorAll(".seat.on").forEach(x => x.classList.remove("on")); s.classList.add("on"); show(s, true);
    });

    const api = {
      seats, groups,
      paint(mode, vote) {
        const counts = {};
        const add = (k, col, label) => { (counts[k] = counts[k] || { col, label, n: 0 }).n++; };
        seats.forEach(node => {
          const s = node.__s, m = s.m || {}; let col = s.g[3]; s.extra = "";
          if (s.g[5]) { s.c.setAttribute("fill", s.g[3]); return; }
          if (mode === "sex") {
            const k = m.sex === "F" ? "F" : m.sex === "M" ? "M" : "unk"; col = COL[k]; add(k, col, T[k]);
          } else if (mode === "age") {
            if (m.born) {
              const a = YEAR - m.born, b = a < 40 ? 0 : a < 50 ? 1 : a < 60 ? 2 : a < 70 ? 3 : 4;
              col = COL.ages[b]; add("a" + b, col, T.ages[b]); s.extra = `${T.born} ${m.born} (${a} ${T.age})`;
            } else { col = COL.unk; add("unk", col, T.unk); }
          } else if (mode === "vote" && vote) {
            const id = m.id; let k = "x";
            if (id && vote.since && m.since && m.since > vote.date) k = "z";
            for (const kk of ["p", "c", "a", "n"]) if (vote.set[kk].has(id)) k = kk;
            col = COL.v[k]; add(k, col, T.v[k]); s.extra = `${T.vote} : ${T.v[k].toLowerCase()}`;
          }
          s.c.setAttribute("fill", col);
        });
        if (leg) {
          if (mode === "group" || !mode) leg.innerHTML = groupLegend();
          else {
            const order = mode === "vote" ? ["p", "c", "a", "n", "x", "z"] : mode === "age" ? ["a0", "a1", "a2", "a3", "a4", "unk"] : ["F", "M", "unk"];
            leg.innerHTML = order.filter(k => counts[k]).map(k => `<li><i style="background:${counts[k].col}"></i><span>${counts[k].label}</span><b>${counts[k].n}</b></li>`).join("");
          }
        }
        return counts;
      },
      highlight(fn) {
        el.classList.toggle("hl", !!fn); let n = 0;
        seats.forEach(node => { const hit = !!fn && !!node.__s.m && fn(node.__s.m, node.__s.g); node.classList.toggle("hit", hit); if (hit) n++; });
        return n;
      }
    };
    return api;
  }

  /* Bouton « Imprimer / PDF » */
  document.addEventListener("click", e => { if (e.target.closest("[data-print]")) { e.preventDefault(); print(); } });

  /* Hémicycles déclarés dans la page : <div data-hemi='{"groups":[...],"rows":8}'> */
  document.querySelectorAll("[data-hemi]").forEach(el => { try { hemi(el, JSON.parse(el.dataset.hemi)); } catch (err) { } });

  window.Arche = { hemi, esc, EN, T };
})();
