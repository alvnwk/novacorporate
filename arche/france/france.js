/* Archè · France : hémicycles reliés aux fiches officielles, filtres, grands votes et « Trouver mes élus ».
   Données : elus.js (généré chaque semaine), votes.js, circo/*.json. Fonctionne en français et en anglais. */
(function () {
  const { hemi, esc, EN } = window.Arche;
  const E = window.ELUS || { an: {}, se: {} };
  const base = document.currentScript.src.replace(/france\.js.*$/, "");
  const L = EN ? {
    an: { "GDR": "Democratic and Republican Left", "LFI-NFP": "France Unbowed (NFP)", "EcoS": "Ecologist and Social", "SOC": "Socialists and allies", "LIOT": "Liberties, Independents, Overseas and Territories", "EPR": "Together for the Republic", "DEM": "The Democrats", "HOR": "Horizons and Independents", "DR": "Republican Right", "UDR": "Union of the Right for the Republic", "RN": "National Rally", "NI": "Non-attached", "—": "Vacant seats" },
    se: { "CRCE-K": "Communist, Republican, Citizen and Ecologist (Kanaky)", "GEST": "Ecologist (Solidarity and Territories)", "SER": "Socialist, Ecologist and Republican", "RDSE": "European Democratic and Social Rally", "RDPI": "Rally of Democrats, Progressives and Independents", "UC": "Centrist Union", "RTLI": "The Independents (Republic and Territories)", "LR": "The Republicans", "UNT": "National Union for the Territories (RN and UDR)", "NI": "Non-attached" },
    circ: (d, n) => `${d}, constituency ${n}`, npAN: "not given", npSE: "declaration not yet published (elected or re-elected in 2026)",
    color: "Colour by", modes: { group: "Groups", sex: "Women and men", age: "Age", vote: "A key vote" }, dep: "Department", all: "All of France",
    hl: n => `${n} member${n > 1 ? "s" : ""} highlighted`, pick: "Choose a vote",
    fPh: "Postcode or town, e.g. 69003 or Lyon", fGo: "Find", fLoad: "Searching…", fNone: "No town found. Check the spelling or try the postcode.",
    fMany: "Several towns match. Choose yours:", fErr: "The address service is not responding. Try again in a moment.",
    yourDep: (c, d) => `${c} (${d})`, depAll: "Your town is not in the 2017 constituency table (it may have merged since): here are all the deputies of the département.",
    dep1: "Your deputy", depN: "Your possible deputies", depNote: "Your town is split between several constituencies: your address decides which one is yours.",
    sen: "Your senators", group: "Group", party: "Party", none: "none", open: "Official page ↗", show: "Show on the hemicycles", clear: "Clear",
    res: { "adopté": "adopted", "rejeté": "rejected" }, req: n => `Majority needed: ${n}`, see: "Show on the hemicycle", scr: "Full vote ↗",
    cnt: (p, c, a) => `${p} for · ${c} against · ${a} abstentions`, cntC: p => `${p} votes for the motion`,
    kind: { censure: "No-confidence motion", vote: "Vote" }, cur: "Current deputies only: those who have left the Assembly are not shown."
  } : {
    an: { "GDR": "Gauche démocrate et républicaine", "LFI-NFP": "La France insoumise - NFP", "EcoS": "Écologiste et social", "SOC": "Socialistes et apparentés", "LIOT": "Libertés, indépendants, outre-mer et territoires", "EPR": "Ensemble pour la République", "DEM": "Les Démocrates", "HOR": "Horizons et indépendants", "DR": "Droite républicaine", "UDR": "Union des droites pour la République", "RN": "Rassemblement national", "NI": "Non-inscrits", "—": "Sièges vacants" },
    se: { "CRCE-K": "Communiste républicain citoyen et écologiste - Kanaky", "GEST": "Écologiste - Solidarité et territoires", "SER": "Socialiste, écologiste et républicain", "RDSE": "Rassemblement démocratique et social européen", "RDPI": "Rassemblement des démocrates, progressistes et indépendants", "UC": "Union centriste et indépendants", "RTLI": "Les Indépendants - République et territoires", "LR": "Les Républicains", "UNT": "Union nationale pour les territoires (RN et UDR)", "NI": "Non-inscrits" },
    circ: (d, n) => `${d}, ${n}${n === 1 ? "re" : "e"} circonscription`, npAN: "non renseigné", npSE: "déclaration pas encore publiée (élu ou réélu en 2026)",
    color: "Colorer par", modes: { group: "Groupes", sex: "Femmes et hommes", age: "Âge", vote: "Un grand vote" }, dep: "Département", all: "Toute la France",
    hl: n => `${n} élu${n > 1 ? "s" : ""} mis en évidence`, pick: "Choisir un vote",
    fPh: "Code postal ou commune, ex. 69003 ou Lyon", fGo: "Trouver", fLoad: "Recherche…", fNone: "Aucune commune trouvée. Vérifiez l'orthographe ou essayez le code postal.",
    fMany: "Plusieurs communes correspondent. Choisissez la vôtre :", fErr: "Le service d'adresses ne répond pas. Réessayez dans un instant.",
    yourDep: (c, d) => `${c} (${d})`, depAll: "Votre commune n'est pas dans la table des circonscriptions de 2017 (elle a peut-être fusionné depuis) : voici tous les députés du département.",
    dep1: "Votre député", depN: "Vos députés possibles", depNote: "Votre commune est partagée entre plusieurs circonscriptions : c'est votre adresse qui détermine la vôtre.",
    sen: "Vos sénateurs", group: "Groupe", party: "Parti", none: "aucun", open: "Fiche officielle ↗", show: "Voir sur les hémicycles", clear: "Effacer",
    res: { "adopté": "adopté", "rejeté": "rejeté" }, req: n => `Majorité requise : ${n}`, see: "Voir sur l'hémicycle", scr: "Détail du scrutin ↗",
    cnt: (p, c, a) => `${p} pour · ${c} contre · ${a} abstentions`, cntC: p => `${p} voix pour la motion`,
    kind: { censure: "Motion de censure", vote: "Vote" }, cur: "Seuls les députés en fonction aujourd'hui apparaissent : ceux qui ont quitté l'Assemblée ne sont pas affichés."
  };
  const AN = [["GDR", "#b71c1c"], ["LFI-NFP", "#d6453d"], ["EcoS", "#3fa66b"], ["SOC", "#e07a9b"], ["LIOT", "#c9a96e"], ["EPR", "#f0b429"], ["DEM", "#f28c38"], ["HOR", "#4fb3d9"], ["DR", "#3d6db5"], ["UDR", "#2a3f7a"], ["RN", "#1c2a5a"], ["NI", "#a7adb8"]];
  const SE = [["CRCE-K", "#b71c1c"], ["GEST", "#3fa66b"], ["SER", "#e07a9b"], ["RDSE", "#c9a96e"], ["RDPI", "#f0b429"], ["UC", "#4fb3d9"], ["RTLI", "#7aa0d6"], ["LR", "#3d6db5"], ["UNT", "#1c2a5a"], ["NI", "#a7adb8"]];

  const memAN = {}, memSE = {};
  AN.forEach(([g]) => memAN[g] = (E.an[g] || []).map(p => ({ n: p[0], dep: p[1], circN: p[2], l: L.circ(p[1], p[2]), id: p[3], p: p[4], sex: p[5], born: p[6], since: p[7], url: "https://www.assemblee-nationale.fr/dyn/deputes/PA" + p[3], g })));
  SE.forEach(([g]) => memSE[g] = (E.se[g] || []).map(p => ({ n: p[0], dep: p[1], l: p[1], id: p[2], p: p[3], sex: p[4], born: p[5], url: "https://www.senat.fr/senateur/" + p[2] + ".html", g })));
  const gAN = AN.map(([g, c]) => [g, L.an[g], memAN[g].length, c]);
  const vac = 577 - gAN.reduce((s, g) => s + g[2], 0);
  if (vac > 0) gAN.push(["—", L.an["—"], vac, "#e4e2dc", null, true]);
  const gSE = SE.map(([g, c]) => [g, L.se[g], memSE[g].length, c]);

  const elAN = document.getElementById("an"), elSE = document.getElementById("se");
  if (!elAN) return;
  const H = { an: hemi(elAN, { groups: gAN, rows: 12, members: memAN, np: L.npAN }), se: hemi(elSE, { groups: gSE, rows: 9, members: memSE, np: L.npSE }) };

  /* Chiffres clés recalculés depuis les données */
  document.querySelectorAll("[data-count]").forEach(x => {
    const [ch, g] = x.dataset.count.split(":"); const src = ch === "an" ? gAN : gSE;
    x.textContent = g ? (src.find(r => r[0] === g) || [, , 0])[2] : src.reduce((s, r) => s + (r[5] ? 0 : r[2]), 0);
  });

  /* Votes */
  const VOTES = (window.VOTES || []).map(v => ({ ...v, set: { p: new Set(v.v.p), c: new Set(v.v.c), a: new Set(v.v.a), n: new Set(v.v.n) }, since: true }));
  let deps = null;
  const depsP = fetch(base + "circo/_deps.json").then(r => r.json()).then(d => (deps = d)).catch(() => null);

  /* Barre de filtres */
  const state = { an: { mode: "group", vote: null }, se: { mode: "group" }, dep: "" };
  function ctl(ch) {
    const box = document.getElementById(ch + "-ctl"); if (!box) return;
    const modes = ch === "an" ? ["group", "sex", "age", "vote"] : ["group", "sex", "age"];
    box.innerHTML = `<span class="lbl">${L.color}</span><div class="seg" role="group" aria-label="${L.color}">${modes.map(m => `<button type="button" data-mode="${m}" aria-pressed="${m === "group"}">${L.modes[m]}</button>`).join("")}</div>` +
      (ch === "an" ? `<select class="vsel" aria-label="${L.pick}" hidden>${VOTES.map(v => `<option value="${v.id}">${esc(v.date.split("-").reverse().join("/"))} · ${esc(v.t[EN ? "en" : "fr"])}</option>`).join("")}</select>` : "") +
      `<label class="dl">${L.dep} <select class="dsel"><option value="">${L.all}</option></select></label><span class="hlc" aria-live="polite"></span>`;
    box.addEventListener("click", e => {
      const b = e.target.closest("button[data-mode]"); if (!b) return;
      box.querySelectorAll("button[data-mode]").forEach(x => x.setAttribute("aria-pressed", x === b));
      state[ch].mode = b.dataset.mode;
      const vs = box.querySelector(".vsel"); if (vs) vs.hidden = b.dataset.mode !== "vote";
      if (b.dataset.mode === "vote" && vs) state.an.vote = VOTES.find(v => v.id === vs.value);
      repaint(ch);
    });
    const vs = box.querySelector(".vsel");
    if (vs) vs.addEventListener("change", () => { state.an.vote = VOTES.find(v => v.id === vs.value); repaint("an"); });
    box.querySelector(".dsel").addEventListener("change", e => setDep(e.target.value));
  }
  function repaint(ch) {
    H[ch].paint(state[ch].mode, state[ch].vote);
    const note = document.getElementById("an-vnote");
    if (ch === "an" && note) note.hidden = state.an.mode !== "vote";
  }
  function setDep(code) {
    state.dep = code;
    document.querySelectorAll(".dsel").forEach(s => s.value = code);
    if (!code || !deps || !deps[code]) { ["an", "se"].forEach(ch => { H[ch].highlight(null); count(ch, null); }); return; }
    const d = deps[code];
    count("an", H.an.highlight(m => m.dep === d.an));
    count("se", H.se.highlight(m => d.se.includes(m.dep)));
  }
  function count(ch, n) { const x = document.querySelector("#" + ch + "-ctl .hlc"); if (x) x.textContent = n == null ? "" : L.hl(n); }
  ctl("an"); ctl("se");
  depsP.then(d => {
    if (!d) return;
    const opts = Object.entries(d).filter(([k]) => k !== "ZZ").sort((a, b) => a[0].localeCompare(b[0], "fr", { numeric: true }))
      .map(([k, v]) => `<option value="${k}">${k.length < 3 ? k : k} · ${esc(v.n)}</option>`).join("");
    document.querySelectorAll(".dsel").forEach(s => s.insertAdjacentHTML("beforeend", opts + (d.ZZ ? `<option value="ZZ">${esc(d.ZZ.n)}</option>` : "")));
  });

  /* Cartes des grands votes */
  const vbox = document.getElementById("votes");
  if (vbox) {
    vbox.innerHTML = VOTES.map(v => {
      const ok = v.res === "adopté";
      const n = v.kind === "censure" ? L.cntC(v.n.p) : L.cnt(v.n.p, v.n.c, v.n.a);
      return `<div class="card vote"><span class="k">${L.kind[v.kind]} · ${new Date(v.date).toLocaleDateString(EN ? "en-GB" : "fr-FR", { day: "numeric", month: "long", year: "numeric" })}</span>
        <h3>${esc(v.t[EN ? "en" : "fr"])}</h3><p><span class="res ${ok ? "ok" : "ko"}">${L.res[v.res] || v.res}</span> ${n}</p><p class="req">${L.req(v.req)}</p>
        <div class="acts"><button type="button" class="btn" data-vote="${v.id}">${L.see}</button><a href="${v.url}" target="_blank" rel="noopener">${L.scr}</a></div></div>`;
    }).join("");
    vbox.addEventListener("click", e => {
      const b = e.target.closest("[data-vote]"); if (!b) return;
      const box = document.getElementById("an-ctl"), vs = box.querySelector(".vsel");
      vs.value = b.dataset.vote; box.querySelector('button[data-mode="vote"]').click();
      document.getElementById("an").scrollIntoView({ behavior: "smooth", block: "center" });
    });
  }

  /* Trouver mes élus */
  const f = document.getElementById("finder");
  if (f) {
    f.innerHTML = `<form class="fform" role="search"><input type="search" name="q" placeholder="${L.fPh}" aria-label="${L.fPh}" autocomplete="postal-code" required><button class="btn" type="submit">${L.fGo}</button></form><div class="fout" aria-live="polite"></div>`;
    const out = f.querySelector(".fout");
    const api = q => fetch("https://geo.api.gouv.fr/communes?" + q + "&fields=nom,code,codeDepartement,codesPostaux&format=json").then(r => { if (!r.ok) throw 0; return r.json(); });
    f.querySelector("form").addEventListener("submit", async e => {
      e.preventDefault();
      const q = f.querySelector("input").value.trim(); if (!q) return;
      out.innerHTML = `<p class="muted">${L.fLoad}</p>`;
      try {
        const list = /^\d{5}$/.test(q) ? await api("codePostal=" + q) : await api("nom=" + encodeURIComponent(q) + "&boost=population&limit=6");
        if (!list.length) { out.innerHTML = `<p class="muted">${L.fNone}</p>`; return; }
        if (list.length === 1) return pick(list[0]);
        out.innerHTML = `<p class="muted">${L.fMany}</p><div class="picks">${list.map((c, i) => `<button type="button" class="chip" data-i="${i}">${esc(c.nom)} <small>${esc(c.codeDepartement)}</small></button>`).join("")}</div>`;
        out.querySelectorAll("[data-i]").forEach(b => b.addEventListener("click", () => pick(list[+b.dataset.i])));
      } catch (err) { out.innerHTML = `<p class="muted">${L.fErr}</p>`; }
    });
    async function pick(c) {
      await depsP;
      const dep = c.codeDepartement, d = deps && deps[dep];
      if (!d) { out.innerHTML = `<p class="muted">${L.fNone}</p>`; return; }
      let circs = null;
      try { const m = await fetch(base + "circo/" + dep + ".json").then(r => r.json()); circs = m[c.code] || null; } catch (e) { }
      const all = Object.values(memAN).flat().filter(m => m.dep === d.an);
      const ds = circs ? all.filter(m => circs.includes(m.circN)) : all;
      const ss = Object.values(memSE).flat().filter(m => d.se.includes(m.dep));
      const card = (m, names, np) => `<li><a href="${m.url}" target="_blank" rel="noopener"><b>${esc(m.n)}</b></a><span>${esc(m.l)}</span><span>${L.group}${EN ? ":" : " :"} ${esc(names[m.g])} · ${L.party}${EN ? ":" : " :"} ${esc(m.p || np)}</span></li>`;
      out.innerHTML = `<p class="where"><b>${esc(L.yourDep(c.nom, d.n))}</b></p>` +
        (!circs ? `<p class="muted">${L.depAll}</p>` : "") +
        `<div class="fres"><div><h4>${ds.length > 1 ? L.depN : L.dep1}</h4>${ds.length > 1 && circs ? `<p class="muted">${L.depNote}</p>` : ""}<ul class="clean">${ds.sort((a, b) => a.circN - b.circN).map(m => card(m, L.an, L.npAN)).join("")}</ul></div>` +
        `<div><h4>${L.sen}</h4><ul class="clean">${ss.map(m => card(m, L.se, L.npSE)).join("")}</ul></div></div>` +
        `<p class="acts"><button type="button" class="btn" data-show>${L.show}</button> <button type="button" class="btn ghost" data-clear>${L.clear}</button></p>`;
      const ids = new Set(ds.map(m => m.id)), sids = new Set(ss.map(m => m.id));
      out.querySelector("[data-show]").addEventListener("click", () => {
        document.querySelectorAll(".dsel").forEach(s => s.value = "");
        count("an", H.an.highlight(m => ids.has(m.id))); count("se", H.se.highlight(m => sids.has(m.id)));
        document.getElementById("an").scrollIntoView({ behavior: "smooth", block: "center" });
      });
      out.querySelector("[data-clear]").addEventListener("click", () => { setDep(""); out.innerHTML = ""; f.querySelector("input").value = ""; });
    }
  }
})();
