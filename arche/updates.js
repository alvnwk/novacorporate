/* Archè : page « Dernières modifications ».
   - remplit la date et l'heure (heure de Paris) de chaque page depuis /arche/updates.json ;
   - à l'ouverture d'un menu, affiche les dernières modifications de la page depuis /arche/updates-diff.json :
     lignes retirées en rouge, ajoutées en vert, avec leurs numéros et le passage modifié surligné. */
(function () {
  var FR = document.documentElement.lang === "fr", L = FR ? "fr-FR" : "en-GB";
  var D = new Intl.DateTimeFormat(L, { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Paris" });
  var H = new Intl.DateTimeFormat(L, { hour: "2-digit", minute: "2-digit", timeZone: "Europe/Paris" });
  var T = FR ? { fr: "Version française", en: "Version anglaise", at: " à ", load: "Chargement…", fail: "Impossible de charger les modifications.",
                 none: "Aucune modification de contenu à afficher.", cut: function (n) { return n + " ligne" + (n > 1 ? "s" : "") + " de plus non affichée" + (n > 1 ? "s" : "") + "."; },
                 bin: "Fichier binaire modifié" }
             : { fr: "French version", en: "English version", at: " at ", load: "Loading…", fail: "Could not load the changes.",
                 none: "No content change to show.", cut: function (n) { return n + " more line" + (n > 1 ? "s" : "") + " not shown."; },
                 bin: "Binary file changed" };
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function hh(d) { var t = H.format(d); return FR ? t.replace(":", " h ") : t; }
  function el(tag, cls, txt) { var x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; }

  // 1. Dates
  fetch("/arche/updates.json?t=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (j) {
    var P = j.pages || {}, top = 0;
    [].forEach.call(document.querySelectorAll("[data-p]"), function (x) {
      var m = 0;
      x.dataset.p.split(" ").forEach(function (p) { var v = P[p] ? Date.parse(P[p]) : 0; if (v > m) m = v; });
      if (!m) return;
      var d = new Date(m), t = x.querySelector("time");
      t.setAttribute("datetime", d.toISOString());
      t.querySelector(".ud").textContent = cap(D.format(d));
      t.querySelector(".uh").textContent = hh(d);
      if (m > top) top = m;
    });
    var g = document.getElementById("upd-last");
    if (g && top) { var d = new Date(top); g.textContent = D.format(d) + T.at + hh(d); }
  }).catch(function () {});

  // 2. Diffs, chargés une seule fois, à la première ouverture d'un menu
  var diffs = null;
  function getDiffs() {
    if (!diffs) diffs = fetch("/arche/updates-diff.json?t=" + Date.now(), { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.json(); });
    return diffs;
  }

  // Surligne la partie qui change entre une ligne retirée et la ligne ajoutée correspondante
  function marked(cell, s, other) {
    if (other == null) { cell.textContent = s; return; }
    var a = 0, n = Math.min(s.length, other.length);
    while (a < n && s[a] === other[a]) a++;
    var b = 0;
    while (b < n - a && s[s.length - 1 - b] === other[other.length - 1 - b]) b++;
    cell.appendChild(document.createTextNode(s.slice(0, a)));
    if (s.length - b > a) cell.appendChild(el("mark", null, s.slice(a, s.length - b)));
    cell.appendChild(document.createTextNode(s.slice(s.length - b)));
  }

  function hunk(tb, lines) {
    var m = /@@ -(\d+)(?:,\d+)? \+(\d+)/.exec(lines[0]);
    if (!m) { var r0 = el("tr", "bin"); r0.appendChild(el("td", "n")); r0.appendChild(el("td", "n")); r0.appendChild(el("td", "c", T.bin)); tb.appendChild(r0); return; }
    var hr = el("tr", "hk"); hr.appendChild(el("td", "n")); hr.appendChild(el("td", "n")); hr.appendChild(el("td", "c", lines[0])); tb.appendChild(hr);
    var o = +m[1], nw = +m[2], body = lines.slice(1);
    var minus = body.filter(function (x) { return x[0] === "-"; }), plus = body.filter(function (x) { return x[0] === "+"; });
    var im = 0, ip = 0;
    body.forEach(function (x) {
      var k = x[0], s = x.slice(1), tr = el("tr", k === "-" ? "del" : k === "+" ? "add" : ""), c = el("td", "c");
      var pre = el("span", "sg", k === " " ? " " : k);
      c.appendChild(pre);
      var code = el("span");
      if (k === "-") { marked(code, s, plus[im] != null ? plus[im].slice(1) : null); im++; tr.appendChild(el("td", "n", o++)); tr.appendChild(el("td", "n")); }
      else if (k === "+") { marked(code, s, minus[ip] != null ? minus[ip].slice(1) : null); ip++; tr.appendChild(el("td", "n")); tr.appendChild(el("td", "n", nw++)); }
      else { code.textContent = s; tr.appendChild(el("td", "n", o++)); tr.appendChild(el("td", "n", nw++)); }
      c.appendChild(code); tr.appendChild(c); tb.appendChild(tr);
    });
  }

  function render(box, paths, all) {
    box.textContent = "";
    paths.forEach(function (p) {
      var x = all[p];
      if (!x) return;
      var sec = el("section", "dv"), d = new Date(x.d);
      var hd = el("div", "dv-h");
      hd.appendChild(el("b", null, paths.length > 1 ? (p.indexOf("/arche/fr/") === 0 ? T.fr : T.en) : ""));
      hd.appendChild(el("span", "dv-t", cap(D.format(d)) + T.at + hh(d)));
      sec.appendChild(hd);
      // le message de la modification est écrit en français : il n'est affiché que sur la version française
      if (x.m && FR) sec.appendChild(el("p", "dv-m", x.m));
      if (!x.f.length) sec.appendChild(el("p", "dv-m", T.none));
      x.f.forEach(function (f) {
        var w = el("div", "df");
        w.appendChild(el("p", "df-p", f.p));
        var sc = el("div", "df-s"), tb = el("table");
        f.h.forEach(function (h) { hunk(tb, h); });
        sc.appendChild(tb); w.appendChild(sc); sec.appendChild(w);
      });
      if (x.cut) sec.appendChild(el("p", "dv-m", T.cut(x.cut)));
      box.appendChild(sec);
    });
    if (!box.firstChild) box.appendChild(el("p", "dv-m", T.none));
  }

  [].forEach.call(document.querySelectorAll("details.upd"), function (det) {
    det.addEventListener("toggle", function () {
      if (!det.open || det.dataset.done) return;
      var box = det.querySelector(".upd-d");
      box.textContent = T.load;
      getDiffs().then(function (all) {
        // la version la plus récente d'abord
        var ps = det.dataset.p.split(" ").filter(function (p) { return all[p]; })
          .sort(function (a, b) { return Date.parse(all[b].d) - Date.parse(all[a].d); });
        render(box, ps, all);
        det.dataset.done = 1;
      }).catch(function () { box.textContent = T.fail; diffs = null; });
    });
  });

  // Arrivée depuis le bandeau d'une page (#germany, #home…) : ouvrir son menu et le montrer
  function fromHash() {
    var id = decodeURIComponent(location.hash.slice(1)), det = id && document.getElementById(id);
    if (!det || det.tagName !== "DETAILS") return;
    det.open = true;
    det.scrollIntoView({ block: "start" });
  }
  fromHash();
  addEventListener("hashchange", fromHash);
  // certains navigateurs (Safari sur iPhone) replacent la page après le chargement : on recadre une fois tout chargé
  addEventListener("load", function () { setTimeout(fromHash, 50); });
  addEventListener("pageshow", function (ev) { if (ev.persisted) fromHash(); });
})();
