#!/usr/bin/env python3
"""Archè : génère les fiches pays (français et anglais), la page « Comparer » et les accueils.

Le contenu est dans countries.py (un dictionnaire par pays, chaque texte en (français, anglais)).
La fiche France en français est écrite à la main (arche/france/index.html) ; sa version anglaise
est générée ici à partir de countries.FRANCE_EN.
Usage : python3 arche/_build/build.py
"""
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import countries as C  # noqa: E402

V = "28"


def norm(t):
    import unicodedata
    t = unicodedata.normalize("NFD", t)
    return "".join(c for c in t if unicodedata.category(c) != "Mn").lower()


HOME_JS = ("(function(){var N=4,q=document.getElementById('q'),gs=[].slice.call(document.querySelectorAll('.grp')),em=document.querySelector('.empty');"
           "function nz(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}"
           "function lab(g){var n=g.querySelectorAll('.country').length-N,b=g.querySelector('.more');b.textContent=g.classList.contains('open')?b.dataset.less:b.dataset.more.replace('%n',n)}"
           "gs.forEach(function(g){var b=g.querySelector('.more');b.addEventListener('click',function(){g.classList.toggle('open');lab(g);u()});lab(g)});"
           "function u(){var v=nz(q.value.trim()),any=0;gs.forEach(function(g){var t=[].slice.call(g.querySelectorAll('.country')),c=0;"
           "t.forEach(function(x,i){var m=v?x.dataset.q.indexOf(v)>-1:(g.classList.contains('open')||i<N);x.hidden=!m;if(m)c++});"
           "g.hidden=!!v&&!c;g.querySelector('.more').hidden=!!v||t.length<=N;any+=c});em.hidden=any>0}"
           "q.addEventListener('input',u);q.addEventListener('keydown',function(ev){if(ev.key==='Enter'){var s=[].filter.call(document.querySelectorAll('.grp .country'),function(x){return !x.hidden});if(s.length===1)location.href=s[0].href}});u()})()")
PHOTOS = json.loads((HERE / "photos.json").read_text(encoding="utf-8"))


def e(x):
    return html.escape(str(x), quote=True)


class R:
    """Rendu dans une langue donnée."""

    def __init__(self, lang):
        self.lang = lang
        self.i = 0 if lang == "fr" else 1

    def t(self, x):
        if isinstance(x, tuple):
            return x[self.i]
        return x

    def url(self, slug):
        if slug == "france":
            return "/arche/fr/france/" if self.lang == "fr" else "/arche/france/"
        s = C.SLUGS[slug][self.i]
        return f"/arche/fr/{s}/" if self.lang == "fr" else f"/arche/{s}/"

    def other(self, slug):
        r = R("en" if self.lang == "fr" else "fr")
        return r.url(slug)


UI = {
    "notice": ("<b>La vie politique change vite.</b> Informations vérifiées le {d} ; chaque bloc indique sa source. Un doute ? Vérifiez la source avant de vous y fier.",
               "<b>Politics moves fast.</b> Information checked on {d}; each section names its source. In doubt? Check the source before relying on it."),
    "back": ("Retour sur Nova", "Back to Nova"),
    "nova": ("/fr/", "/"),
    "agenda": ("Prochaines dates et actualité", "Upcoming dates and news"),
    "agenda_i": ("Ce qui arrive, et ce qui s'est passé ces derniers mois.", "What is coming up, and what happened in recent months."),
    "next": ("À venir", "Coming up"), "next_h": ("Les prochaines échéances", "Key dates ahead"),
    "regime": ("Le régime en clair", "The system, plainly"),
    "gov": ("Qui gouverne", "Who governs"),
    "parl": ("Le Parlement", "Parliament"),
    "parl_i": ("Chaque point est un siège. Survolez-le (ou touchez-le sur téléphone) pour voir le groupe et son nombre de sièges. Les groupes sont placés de gauche à droite à titre indicatif.",
               "Each dot is a seat. Hover over it (or tap it on a phone) to see the group and its number of seats. Groups are placed from left to right as a rough guide."),
    "parties": ("Les partis politiques", "Political parties"),
    "elections": ("Les dernières élections", "Recent elections"),
    "issues": ("Les enjeux et tensions", "Issues and tensions"),
    "history": ("Repères historiques", "Historical landmarks"),
    "sources": ("Sources", "Sources"),
    "sources_i": ("Toutes consultées le {d}. Une erreur ou un changement ? Utilisez le bouton « Proposer une modification » en bas de chaque section, ou écrivez à contact@novacorporate.eu.",
                  "All checked on {d}. Spotted an error or a change? Use the “Suggest an edit” button at the end of each section, or write to contact@novacorporate.eu."),
    "photos": ("Photos : Wikimedia Commons, sous licences libres (crédits sous chaque photo).", "Photos: Wikimedia Commons, under free licences (credits under each photo)."),
    "photo": ("Photo", "Photo"),
    "print": ("Imprimer ou enregistrer en PDF", "Print or save as PDF"),
    "compare": ("Comparer avec d'autres pays", "Compare with other countries"),
    "print_note": ("Version imprimée de novacorporate.eu{u}, vérifiée le {d}. La vie politique change vite : consultez la version en ligne pour les dernières informations.",
                   "Printed from novacorporate.eu{u}, checked on {d}. Politics moves fast: see the online version for the latest information."),
    "all": ("Tous les pays", "All countries"),
    "ft": ("Archè, une création Nova Civic, le pôle droit et diplomatie de Nova Corporate.", "Archè, a Nova Civic creation, the law and diplomacy arm of Nova Corporate."),
    "projects": ("Projets", "Ventures"), "home": ("Accueil", "Home"), "top": ("Haut de page", "Back to top"),
    "seats": ("sièges", "seats"),
    "maj": ("Majorité absolue : {n} sièges.", "Absolute majority: {n} seats."),
    "hint": ("Survolez un siège pour voir le groupe et son nombre de sièges.", "Hover over a seat to see the group and its number of seats."),
    "ministers": ("Le gouvernement", "The government"),
    "europe": ("Europe", "Europe"),
}


def ui(r, k, **kw):
    s = r.t(UI[k])
    return s.format(**kw) if kw else s


def upd_btn(r, anchor):
    """Bouton de la barre d'outils, à côté d'« Imprimer » : la page « Dernières modifications », ouverte sur la fiche."""
    return f'<a class="btn" href="{r.url("updates")}#{anchor}">{r.t(("Dernières modifications", "Latest changes"))}</a>'

def upd_link(r, anchor):
    """Lien du bandeau vers la page « Dernières modifications », ouverte sur la page en cours."""
    return f' <a href="{r.url("updates")}#{anchor}">{r.t(("Voir les dernières modifications", "See the latest changes"))}</a>'


HAND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3v10.5l-1.8-1.8a1.6 1.6 0 0 0-2.3 2.3l4.6 4.6c.9.9 2 1.4 3.3 1.4H15a5 5 0 0 0 5-5v-3.5a1.5 1.5 0 0 0-3 0V11a1.5 1.5 0 0 0-3 0v-.5a1.5 1.5 0 0 0-3 0V3a1 1 0 0 0-2 0z"/></svg>'
ARCHE_MARK = '<svg class="mk" viewBox="291 415 498 250" aria-hidden="true"><path fill="#F3EFE6" d="M291 665H443.239C443.239 665 443.125 650.38 448.313 633.853C453.502 617.326 461 608.426 461 608.426L352.53 501C352.53 501 321.448 536.637 306.224 577.279C291 617.921 291 665 291 665Z"/><path fill="#C9A96E" d="M789 665H636.761C636.761 665 636.875 650.38 631.687 633.853C626.498 617.326 619 608.426 619 608.426L727.47 501C727.47 501 758.552 536.637 773.776 577.279C789 617.921 789 665 789 665Z"/><path fill="#F3EFE6" d="M557 418.007C557 418.007 591.154 417.099 636.06 435.768C680.966 454.436 705 479.534 705 479.534L598.744 588C598.744 588 589.889 580.792 578.504 575.949C567.12 571.105 557 570.24 557 570.24V418.007Z"/><path fill="#F3EFE6" d="M525 415.007C525 415.007 490.615 414.099 445.406 432.768C400.197 451.436 376 476.534 376 476.534L482.974 585C482.974 585 491.889 577.792 503.35 572.949C514.812 568.105 525 567.24 525 567.24V415.007Z"/></svg>'
LOGO = '<svg viewBox="-196 0 392 281" aria-hidden="true"><path d="M0 0 196 196 111 281 0 170-111 281-196 196Z"/></svg>'


def head(r, title, desc, path, alt_path, og=None):
    og = og or ("arche-og-en.jpg" if r.lang == "en" else "arche-og.jpg")
    fr, en = (path, alt_path) if r.lang == "fr" else (alt_path, path)
    return f"""<!DOCTYPE html>
<html lang="{r.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://novacorporate.eu{path}">
<link rel="alternate" hreflang="fr" href="https://novacorporate.eu{fr}">
<link rel="alternate" hreflang="en" href="https://novacorporate.eu{en}">
<link rel="alternate" hreflang="x-default" href="https://novacorporate.eu{en}">
<script src="/js/lang.js"></script>
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://novacorporate.eu/img/og/{og}">
<meta property="og:url" content="https://novacorporate.eu{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/arche/arche.css?v={V}">
</head>
<body>
"""


def header(r, crumbs_current, alt_path, here_label):
    home = "/arche/fr/home/" if r.lang == "fr" else "/arche/home/"
    other = "EN" if r.lang == "fr" else "FR"
    olang = "en" if r.lang == "fr" else "fr"
    cur = f'\n    <a href="./" aria-current="page">{e(here_label)}</a>' if here_label else ""
    return f"""<header class="hd">
  <a class="hd-brand" href="{ui(r, 'nova')}" aria-label="Nova Corporate">{LOGO}<span>Nova Corporate <i>/ Nova Civic</i></span></a>
  <nav class="hd-nav" aria-label="Archè">
    <a href="{home}" class="{'hide' if here_label else ''}"{'' if here_label else ' aria-current="page"'}>Archè</a>{cur}
    <a href="{alt_path}" class="lang" hreflang="{olang}" lang="{olang}" data-lang="{olang}">{other}</a>
    <a href="{ui(r, 'nova')}" class="back">{ui(r, 'back')}</a>
  </nav>
</header>
"""


def footer(r, extra_links=""):
    home = "/arche/fr/home/" if r.lang == "fr" else "/arche/home/"
    cmp = r.url("compare")
    nova = ui(r, "nova")
    ventures = "/fr/ventures.html" if r.lang == "fr" else "/ventures.html"
    arche_nova = "/fr/arche.html" if r.lang == "fr" else "/arche/"
    return f"""<footer class="ft">
  <div class="ft-top">
    <div class="ft-brand">{LOGO}<p>{ui(r, 'ft')}</p></div>
    <div class="ft-col"><p class="eyebrow">Archè</p><a href="{home}">{ui(r, 'all')}</a><a href="{cmp}">{r.t(('Comparer', 'Compare'))}</a><a href="{r.url('calendar')}">{r.t(('Calendrier des élections', 'Election calendar'))}</a><a href="{r.url('updates')}">{r.t(('Dernières modifications', 'Latest changes'))}</a>{extra_links}<a href="{arche_nova}">{r.t(('Le projet', 'About the project'))}</a></div>
    <div class="ft-col"><p class="eyebrow">Nova</p><a href="{nova}">{ui(r, 'home')}</a><a href="{ventures}">{ui(r, 'projects')}</a><a href="{'/fr/escld.html' if r.lang == 'fr' else '/escld.html'}">ESCLD</a></div>
    <div class="ft-col"><p class="eyebrow">Contact</p><a href="mailto:contact@novacorporate.eu">contact@novacorporate.eu</a></div>
  </div>
  <div class="ft-bottom"><span>© 2026 Nova Corporate</span><a href="{nova}">{ui(r, 'back')}</a><a href="#top">{ui(r, 'top')}</a></div>
</footer>
"""


def src(r, items):
    if not items:
        return ""
    parts = []
    for it in items:
        if isinstance(it, (list, tuple)) and len(it) == 2 and isinstance(it[1], str) and it[1].startswith("http"):
            parts.append(f'<a href="{e(it[1])}" target="_blank" rel="noopener">{e(r.t(it[0]))}</a>')
        else:
            parts.append(e(r.t(it)))
    return f'<p class="src">{r.t(("Sources", "Sources"))} : {", ".join(parts)}.</p>' if r.lang == "fr" else f'<p class="src">Sources: {", ".join(parts)}.</p>'


def person(r, p, lead=False):
    ph = PHOTOS.get(p["photo"]) if p.get("photo") else None
    fig = ""
    cr = ""
    if ph and ph.get("thumb"):
        thumb = ph["thumb"].split("?")[0]
        fig = f'<figure><img src="{e(thumb)}" alt="{e(r.t(("Portrait de ", "Portrait of ")) + r.t(p["name"]))}" loading="lazy" width="{ph.get("w", 400)}" height="{ph.get("h", 500)}"></figure>'
        cr = f'<small class="cr">{ui(r, "photo")} : <a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}, via Wikimedia Commons.</small>' if r.lang == "fr" else f'<small class="cr">{ui(r, "photo")}: <a href="{e(ph["page"])}" target="_blank" rel="noopener">{e(ph.get("artist") or "Wikimedia Commons")}</a>, {e(ph.get("lic", ""))}, via Wikimedia Commons.</small>'
    dl = ""
    if p.get("facts"):
        dl = "<dl>" + "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}</dd></div>" for k, v in p["facts"]) + "</dl>"
    return f"""    <article class="person{' lead2' if lead else ''}">
      {fig}
      <div class="b"><span class="k">{e(r.t(p['role']))}</span><h3>{e(r.t(p['name']))}</h3>
        <p>{e(r.t(p['text']))}</p>{dl}
        {cr}</div>
    </article>
"""


def cards(r, items, cls="grid3", card_cls="card"):
    out = []
    for c in items:
        k = f'<span class="k">{e(r.t(c["k"]))}</span>' if c.get("k") else ""
        out.append(f'<div class="{card_cls}">{k}<h3>{e(r.t(c["h"]))}</h3><p>{e(r.t(c["p"]))}</p></div>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def bars(r, items):
    mx = max(v for _, v in items)
    scale = 100 / mx if mx > 60 else 1.0
    out = []
    for label, v in items:
        txt = (f"{v:.2f}".replace(".", ",") if r.lang == "fr" else f"{v:.2f}") + " %"
        if r.lang == "en":
            txt = txt.replace(" %", "%")
        out.append(f'<div class="bar"><span>{e(r.t(label))}</span><div class="track"><span style="width:{min(100, v * scale):.2f}%"></span></div><b>{txt}</b></div>')
    return "".join(out)


def stack(r, items, aria):
    a = ", ".join(f"{r.t(l)} {n}" for l, n, _ in items)
    s = "".join(f'<span style="flex:{n};background:{c}">{e(r.t(l))} {n}</span>' for l, n, c in items)
    lg = "".join(f'<span><i style="background:{c}"></i>{e(r.t(l))} : {n}</span>' if r.lang == "fr" else f'<span><i style="background:{c}"></i>{e(r.t(l))}: {n}</span>' for l, n, c in items)
    return f'<div class="stack" role="img" aria-label="{e(r.t(aria))} : {e(a)}">{s}</div><div class="stack-l">{lg}</div>'


def chamber(r, ch, idx):
    hid = f"h{idx}"
    groups = [[g[0], r.t(g[1]), g[2], g[3]] + ([r.t(g[4])] if len(g) > 4 and g[4] else []) for g in ch["groups"]]
    data = json.dumps({"groups": groups, "rows": ch.get("rows", 8)}, ensure_ascii=False)
    total = sum(g[2] for g in ch["groups"])
    maj = e(r.t(ch["maj_t"])) if ch.get("maj_t") else ui(r, "maj", n=ch.get("maj", total // 2 + 1))
    note = f" {e(r.t(ch['note']))}" if ch.get("note") else ""
    return f"""  <div class="card" style="padding:24px{';margin-top:16px' if idx else ''}">
    <h3>{e(r.t(ch['name']))} <span style="font-weight:400;color:var(--mute)">· {total} {ui(r, 'seats')} · {e(r.t(ch['meta']))}</span></h3>
    <p class="seat-hint">{HAND}{ui(r, 'hint')}</p>
    <div class="hemi"><div id="{hid}" role="img" aria-label="{e(r.t(ch['name']))}" data-hemi='{e(data)}'></div><ul class="clean legend" id="{hid}-l"></ul></div>
    <span class="maj">{maj}{note}</span>
    {cards(r, ch['blocks'], 'grid3') if ch.get('blocks') else ''}
    {src(r, ch.get('src'))}
  </div>
"""


def election(r, el):
    body = ""
    if el.get("bars"):
        body += bars(r, el["bars"])
    if el.get("stack"):
        body += stack(r, el["stack"], el.get("aria", ("Sièges", "Seats")))
    after = f'<p style="margin-top:14px">{e(r.t(el["after"]))}</p>' if el.get("after") else ""
    return f"""<div class="card" style="padding:24px">
      <span class="k">{e(r.t(el['k']))}</span>
      <h3>{e(r.t(el['h']))}</h3>
      <p>{e(r.t(el['p']))}</p>
      {body}{after}
      {src(r, el.get('src'))}
    </div>"""


# ---------------------------------------------------------------------------
# Liens entre institutions de l'UE, tableaux, et pages « about » (/<fiche>/about/)
# ---------------------------------------------------------------------------
EU_FAMILY = ["eu", "euco", "council", "commission", "ep"]
ABOUT_LABEL = ("À propos : histoire et rôle réel", "About: history and real role")


def about_url(r, slug):
    return r.url(slug) + "about/"


WHO = {
    "euco": (("Les 27 chefs d'État ou de gouvernement", "The 27 heads of state or government"), ("Fixe le cap et tranche les crises. Ne vote pas les lois.", "Sets the course and settles crises. Does not pass laws.")),
    "council": (("Un ministre par pays, selon le sujet", "One minister per country, by subject"), ("Vote les lois et le budget avec le Parlement.", "Passes laws and the budget with Parliament.")),
    "commission": (("27 commissaires indépendants des États", "27 commissioners independent of the states"), ("Propose les lois, gère le budget, fait respecter le droit.", "Proposes laws, runs the budget, enforces the law.")),
    "ep": (("720 députés élus par les citoyens", "720 members elected by citizens"), ("Vote les lois et le budget avec le Conseil, contrôle la Commission.", "Passes laws and the budget with the Council, oversees the Commission.")),
}


def related(r, slug):
    """Bloc « Qui fait quoi dans l'UE ? » : les quatre institutions côte à côte, la page en cours signalée."""
    if slug not in EU_FAMILY:
        return ""
    out = []
    for k, (who, does) in WHO.items():
        here = k == slug
        tag = f'<span class="here">{r.t(("Vous êtes ici", "You are here"))}</span>' if here else ""
        inner = f'{tag}<b>{e(r.t(C.COUNTRIES[k]["name"]))}</b><span class="w1">{e(r.t(who))}</span><span class="w2">{e(r.t(does))}</span>'
        out.append(f'<div class="cmp4i on">{inner}</div>' if here else f'<a class="cmp4i" href="{r.url(k)}">{inner}</a>')
    eu = f'<a href="{r.url("eu")}">{r.t(("Voir la fiche Union européenne", "See the European Union profile"))}</a>' if slug != "eu" else ""
    return (f'<div class="cmp4w"><h3 class="sub">{r.t(("Qui fait quoi dans l'UE ?", "Who does what in the EU?"))}</h3>'
            f'<p class="cmp4n">{r.t(("Quatre institutions aux noms proches, quatre rôles différents.", "Four institutions with similar names, four different roles."))} {eu}</p>'
            f'<div class="cmp4">{"".join(out)}</div></div>')


def table_html(r, t):
    if not t:
        return ""
    th = "".join(f"<th>{e(r.t(x))}</th>" for x in t["head"])
    rows = "".join("<tr>" + "".join(f"<td>{e(r.t(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
    return f'<h3 class="sub">{e(r.t(t["h"]))}</h3><div class="tblw"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'


def about_page(slug, lang):
    r = R(lang)
    a = C.ABOUT[slug]
    d = C.COUNTRIES[slug]
    path = about_url(r, slug)
    alt = about_url(R("en" if lang == "fr" else "fr"), slug)
    name = r.t(d["name"])
    date = r.t(a.get("date", C.DATE))
    title = r.t(("{n} : histoire et rôle réel · Archè", "{n}: history and real role · Archè")).format(n=name)
    desc = r.t(a["lead"])
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=date)}{upd_link(r, slug + "-about")}</p>\n\n')
    o.append(header(r, name, alt, r.t(("À propos", "About"))))
    home = "/arche/fr/home/" if lang == "fr" else "/arche/home/"
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"])
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in a["facts"])
    secs = [(s["id"], s["t"]) for s in a["sections"]] + [("idees-recues", ("Idées reçues", "Misconceptions")), ("sources", ("Sources", "Sources"))]
    nav = "".join(f'<a href="#{k}">{e(r.t(v))}</a>' for k, v in secs)
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(r.t(d.get('region', UI['europe'])))} / <a href="{r.url(slug)}">{e(name)}</a> / {r.t(('À propos', 'About'))}</p>
    <div class="flag" aria-hidden="true">{flag}</div>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{e(r.t(a['lead']))}</p>
    <dl class="facts">{facts}</dl>
    <div class="tools"><a class="btn w" href="{r.url(slug)}">{r.t(('La fiche : fonctionnement et membres', 'The profile: how it works and who sits'))}</a>{upd_btn(r, slug + "-about")}<button class="btn" type="button" data-print>{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=date)}</p>
  </div>
</div>

<nav class="secnav" aria-label="Sections">
  <div class="wrap">{nav}</div>
</nav>

<main>
""")
    for s in a["sections"]:
        body = ""
        if s.get("intro"):
            body += f'<p class="intro">{e(r.t(s["intro"]))}</p>'
        prose = '<div class="prose">' + "".join(f"<p>{e(r.t(x))}</p>" for x in s["prose"]) + "</div>" if s.get("prose") else ""
        tl = (f'<div><h3 class="sub">{r.t(("Les dates", "Key dates"))}</h3><ul class="tl">' + "".join(f'<li><b>{e(r.t(y))}</b><span>{e(r.t(t))}</span></li>' for y, t in s["tl"]) + "</ul></div>") if s.get("tl") else ""
        if prose and tl:
            # sur ordinateur : les dates à gauche, le récit à droite
            body += f'<div class="split dates">{tl}{prose}</div>'
        elif prose and s.get("cards"):
            # sur ordinateur : le texte à gauche, les encadrés à droite
            body += f'<div class="split side">{prose}{cards(r, s["cards"], "stackc")}</div>'
        else:
            body += prose + tl
            if s.get("cards"):
                body += cards(r, s["cards"])
        if s.get("treaties"):
            body += '<div class="trt">' + "".join(f'<div class="card"><span class="k">{e(r.t(y))}</span><h3>{e(r.t(n))}</h3><p>{e(r.t(t))}</p></div>' for y, n, t in s["treaties"]) + "</div>"
        if s.get("issues"):
            body += '<div class="grid2">' + "".join(f'<div class="card issue"><h3>{e(r.t(x[0]))}</h3><p>{e(r.t(x[1]))}</p></div>' for x in s["issues"]) + "</div>"
        if s.get("callout"):
            body += f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(s["callout"]))}</div>'
        body += src(r, s.get("src"))
        o.append(f'<section class="s" id="{s["id"]}"><div class="wrap">\n  <h2 class="t">{e(r.t(s["t"]))}</h2>\n  {body}\n</div></section>\n')
    myths = "".join(f'<div class="card myth"><span class="k">{r.t(("Idée reçue", "Misconception"))}</span><h3>{e(r.t(m))}</h3><p><b>{r.t(("En réalité.", "In fact."))}</b> {e(r.t(t))}</p></div>' for m, t in a["myths"])
    o.append(f'<section class="s" id="idees-recues"><div class="wrap">\n  <h2 class="t">{r.t(("Idées reçues", "Misconceptions"))}</h2>\n  <div class="grid3">{myths}</div>\n  {related(r, slug)}\n</div></section>\n')
    sl = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a></li>' for t, u in a["sources"])
    o.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">{ui(r, 'sources')}</h2>
  <p class="intro">{ui(r, 'sources_i', d=date)}</p>
  <ul class="clean sources">{sl}</ul>
</div></section>
</main>

""")
    o.append(footer(r, f'<a href="{r.url(slug)}">{e(name)}</a>'))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


def country_page(slug, d, lang):
    r = R(lang)
    path = r.url(slug)
    alt = r.other(slug)
    name = r.t(d["name"])
    date = r.t(d.get("date", C.DATE))
    title = r.t(("{n} : la vie politique expliquée · Archè", "{n}: politics explained · Archè")).format(n=name)
    o = [head(r, title, r.t(d["desc"]), path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=date)}{upd_link(r, slug)}</p>\n\n')
    if slug in C.ALERTS:
        al = C.ALERTS[slug]
        o.append(f'<p class="alert" role="note"><span aria-hidden="true">⚠</span> {r.t(al["t"])} <span class="ad">{r.t(("Avertissement vérifié le ", "Warning checked on "))}{r.t(al["d"])}.</span></p>\n\n')
    o.append(header(r, name, alt, name))
    flag = "".join(f'<span style="background:{c}"></span>' for c in d["flag"])
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in d["facts"])
    home = "/arche/fr/home/" if lang == "fr" else "/arche/home/"
    secs = d["sections"]
    SL = dict(secs)
    def L(key, uik):
        return e(r.t(SL[key])) if key in SL and d.get("own_titles") else ui(r, uik)
    nav = "".join(f'<a href="#{k}">{e(r.t(v))}</a>' for k, v in secs)
    extra_tools = ""
    cmp_btn = f'<a class="btn" href="{r.url("compare")}">{ui(r, "compare")}</a>' if slug in C.CMP or slug == "france" else ""
    if d.get("interactive"):
        extra_tools = f'<a class="btn" href="#trouver">{r.t(("Trouver mes élus", "Find my representatives"))}</a><a class="btn" href="#grands-votes">{r.t(("Les grands votes", "Key votes"))}</a>'
    about_btn = f'<a class="btn w" href="{about_url(r, slug)}">{r.t(ABOUT_LABEL)}</a>' if slug in C.ABOUT else ""
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {e(r.t(d.get('region', UI['europe'])))} / {e(name)}</p>
    <div class="flag" aria-hidden="true">{flag}</div>
    <h1 class="t">{e(name)}</h1>
    <p class="lead">{e(r.t(d['lead']))}</p>
    <dl class="facts">{facts}</dl>
    <div class="tools">{extra_tools}{cmp_btn}{about_btn}{upd_btn(r, slug)}<button class="btn" type="button" data-print>{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=date)}</p>
  </div>
</div>

<nav class="secnav" aria-label="Sections">
  <div class="wrap">{nav}</div>
</nav>

<main>
""")
    # Agenda
    a = d["agenda"]
    nxt = "".join(f'<li{" class=\"hot\"" if x.get("hot") else ""}><b>{e(r.t(x["d"]))}</b><span><strong>{e(r.t(x["h"]))}</strong>{e(r.t(x["p"]))}</span></li>' for x in a["next"])
    news = "".join(f'<div class="card"><time>{e(r.t(x["d"]))}</time><h3>{e(r.t(x["h"]))}</h3><p>{e(r.t(x["p"]))}</p></div>' for x in by_recent(a["news"]))
    o.append(f"""<section class="s" id="agenda"><div class="wrap">
  <h2 class="t">{L('agenda', 'agenda')}</h2>
  <p class="intro">{ui(r, 'agenda_i')}</p>
  <div class="now">
    <div class="next">
      <span class="k">{ui(r, 'next')}</span>
      <h3>{ui(r, 'next_h')}</h3>
      <ol>{nxt}</ol>
      {src(r, a.get('next_src')).replace('class="src"', 'class="src" style="color:#9aa6b8"')}
    </div>
    <div class="news">{news}</div>
  </div>
  {src(r, a.get('src'))}
</div></section>
""")
    # Regime
    g = d["regime"]
    o.append(f"""<section class="s" id="regime"><div class="wrap">
  <h2 class="t">{L('regime', 'regime')}</h2>
  <p class="intro">{e(r.t(g['intro']))}</p>
  {cards(r, g['cards'])}
  {f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(g["callout"]))}</div>' if g.get('callout') else ''}
  {related(r, slug)}
  {src(r, g.get('src'))}
</div></section>
""")
    # Who governs
    w = d["gov"]
    people = "".join(person(r, p, lead=i < 2) for i, p in enumerate(w["people"]))
    extra = "".join(f'<div class="card{" wide" if x.get("wide") else ""}"><span class="k">{e(r.t(x["k"]))}</span><b style="font-size:20px;letter-spacing:-.025em">{e(r.t(x["name"]))}</b><p style="margin-top:6px">{e(r.t(x["p"]))}</p></div>' for x in w.get("extra", []))
    govlist = ""
    if w.get("list"):
        items = "".join(f'<div class="g"><b>{e(r.t(n))}</b><span>{e(r.t(role))}{(" · " + e(r.t(pt))) if pt else ""}</span></div>' for n, role, pt in w["list"])
        govlist = f'<h3 class="sub">{e(r.t(w.get("list_h", UI["ministers"])))}</h3><p style="color:var(--soft);margin:-6px 0 8px">{e(r.t(w.get("list_i", "")))}</p><div class="gov">{items}</div>'
    tbl = table_html(r, w.get("table"))
    o.append(f"""<section class="s" id="gouvernent"><div class="wrap">
  <h2 class="t">{L('gouvernent', 'gov')}</h2>
  <p class="intro">{e(r.t(w['intro']))}</p>
  <div class="people">
{people}{extra}
  </div>
  {f'<div class="callout"><b>{r.t(("À retenir.", "Key point."))}</b> {e(r.t(w["callout"]))}</div>' if w.get('callout') else ''}
  {govlist}
  {tbl}
  {src(r, w.get('src'))}
</div></section>
""")
    # Parliament
    p = d.get("parl")
    if not p:
        pass
    elif d.get("interactive"):
        o.append(france_parl_en(r))
    else:
        chs = "".join(chamber(r, ch, i) for i, ch in enumerate(p["chambers"]))
        o.append(f"""<section class="s" id="parlement"><div class="wrap">
  <h2 class="t">{L('parlement', 'parl')}</h2>
  <p class="intro">{e(r.t(p.get('intro', UI['parl_i'])))}</p>
{chs}
  {table_html(r, p.get('table'))}
  {cards(r, p['cards']) if p.get('cards') else ''}
</div></section>
""")
    # Parties
    pa = d.get("parties")
    if pa:
      pc = "".join(f'<div class="card party"><span class="pos">{e(r.t(x[2]))}</span><h3>{e(r.t(x[0]))} <span style="font-weight:400;color:var(--mute)">{e(r.t(x[1]))}</span></h3><p>{e(r.t(x[3]))}</p></div>' for x in pa["list"])
      o.append(f"""<section class="s" id="partis"><div class="wrap">
  <h2 class="t">{L('partis', 'parties')}</h2>
  <p class="intro">{e(r.t(pa['intro']))}</p>
  <div class="parties">{pc}</div>
  {src(r, pa.get('src'))}
</div></section>
""")
    # Elections
    el = d.get("elections")
    if el:
      blocks = "".join(f'<div style="margin-top:{0 if i == 0 else 16}px">{election(r, x)}</div>' for i, x in enumerate(el["list"]))
      sys_ = f'<h3 class="sub">{r.t(("Les modes de scrutin", "Voting systems"))}</h3>' + cards(r, el["systems"]) if el.get("systems") else ""
      o.append(f"""<section class="s" id="elections"><div class="wrap">
  <h2 class="t">{L('elections', 'elections')}</h2>
  <p class="intro">{e(r.t(el['intro']))}</p>
  {blocks}
  {sys_}
</div></section>
""")
    # Issues
    iss = d["issues"]
    ic = "".join(f'<div class="card issue"><h3>{e(r.t(x[0]))}</h3><p>{e(r.t(x[1]))}</p></div>' for x in iss["list"])
    o.append(f"""<section class="s" id="enjeux"><div class="wrap">
  <h2 class="t">{L('enjeux', 'issues')}</h2>
  <p class="intro">{e(r.t(iss['intro']))}</p>
  <div class="grid2">{ic}</div>
  {src(r, iss.get('src'))}
</div></section>
""")
    # History
    tl = "".join(f'<li><b>{e(r.t(y))}</b><span>{e(r.t(t))}</span></li>' for y, t in d["history"])
    o.append(f"""<section class="s" id="histoire"><div class="wrap">
  <h2 class="t">{L('histoire', 'history')}</h2>
  <ul class="tl">{tl}</ul>
</div></section>
""")
    # Lexicon
    if d.get("lexicon"):
        lx = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}</dd></div>" for k, v in d["lexicon"])
        o.append(f"""<section class="s" id="lexique"><div class="wrap">
  <h2 class="t">{r.t(('Lexique', 'Glossary'))}</h2>
  <dl class="lex">{lx}</dl>
</div></section>
""")
    # Sources
    sl = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(r.t(t))}</a></li>' for t, u in d["sources"])
    o.append(f"""<section class="s" id="sources"><div class="wrap">
  <h2 class="t">{L('sources', 'sources')}</h2>
  <p class="intro">{ui(r, 'sources_i', d=date)}</p>
  <ul class="clean sources">{sl}<li>{ui(r, 'photos')}</li></ul>
</div></section>
</main>

""")
    o.append(footer(r, f'<a href="./">{e(name)}</a>'))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n')
    if d.get("interactive"):
        o.append('<script src="/arche/france/elus.js?v=3"></script>\n<script src="/arche/france/votes.js?v=2"></script>\n<script src="/arche/france/france.js?v=2"></script>\n')
    o.append("</body>\n</html>\n")
    return path, "".join(o)


def france_parl_en(r):
    return f"""<section class="s" id="parlement"><div class="wrap">
  <h2 class="t">Parliament</h2>
  <p class="intro">Each dot is a member. Hover over it to see their name, group and party; click to open their official page. On a phone, tap once to see the member, then tap the button to open their page. Groups are placed from left to right as a rough guide.</p>
  <div class="finder" id="trouver">
    <span class="k">Find my representatives</span>
    <h3>Who are your deputy and your senators?</h3>
    <p style="color:#c9d0db;margin:0;font-size:15px">Enter your French postcode or town. The search uses the official French towns API (geo.api.gouv.fr) and the constituency map published by the Ministry of the Interior.</p>
    <div id="finder"></div>
  </div>
  <div class="card" style="padding:24px;margin-top:16px">
    <h3>National Assembly <span style="font-weight:400;color:var(--mute)">· 577 seats · 17th legislature, elected in July 2024</span></h3>
    <p class="seat-hint">{HAND}Hover over a seat to see the member, click to open their page on assemblee-nationale.fr</p>
    <div class="hctl" id="an-ctl"></div>
    <p class="vnote" id="an-vnote" hidden>Only current deputies are shown; those who have since left the Assembly are not. For an older vote, “not yet in office” marks deputies who arrived after the vote.</p>
    <div class="hemi"><div id="an" role="img" aria-label="National Assembly hemicycle"></div><ul class="clean legend" id="an-l"></ul></div>
    <span class="maj">Absolute majority: 289 seats. The largest group, the National Rally, has <span data-count="an:RN">120</span>.</span>
    <p class="src">Sources: <a href="https://data.assemblee-nationale.fr/" target="_blank" rel="noopener">National Assembly open data</a>, updated every week.</p>
  </div>
  <div class="card" style="padding:24px;margin-top:16px">
    <h3>Senate <span style="font-weight:400;color:var(--mute)">· 348 seats · half renewed on 27 September 2026</span></h3>
    <p class="seat-hint">{HAND}Hover over a seat to see the senator, click to open their page on senat.fr</p>
    <div class="hctl" id="se-ctl"></div>
    <div class="hemi"><div id="se" role="img" aria-label="Senate hemicycle"></div><ul class="clean legend" id="se-l"></ul></div>
    <span class="maj">Absolute majority: 175 seats. The Republicans and the Centrist Union hold 187 between them.</span>
    <p class="src">Sources: <a href="https://data.senat.fr/" target="_blank" rel="noopener">Senate open data</a>; parties from the senators' affiliation declarations (senat.fr).</p>
  </div>
  <h3 class="sub" id="grands-votes">Key votes of this legislature</h3>
  <p style="color:var(--soft);margin:-6px 0 12px">The votes that brought down, or nearly brought down, a government, and the vote on suspending the pension reform. Click “Show on the hemicycle” to colour each deputy by how they voted.</p>
  <div class="votes" id="votes"></div>
  <p class="src">Source: <a href="https://data.assemblee-nationale.fr/travaux-parlementaires/votes" target="_blank" rel="noopener">National Assembly, public votes (open data)</a>. For a censure motion, only votes in favour are counted.</p>
  <div class="grid3" style="margin-top:16px">
    <div class="card"><span class="k">Deputies</span><h3>Elected for 5 years</h3><p>By two-round majority vote in 577 constituencies, including 27 overseas and 11 for French citizens living abroad.</p></div>
    <div class="card"><span class="k">Senators</span><h3>Elected for 6 years</h3><p>By about 160,000 local elected officials; half the Senate is renewed every three years (2023, 2026, 2029).</p></div>
    <div class="card"><span class="k">Congress</span><h3>Both houses together</h3><p>Meets in Versailles to amend the Constitution or hear a statement by the President.</p></div>
  </div>
</div></section>
"""


def compare_page(lang):
    r = R(lang)
    path = r.url("compare")
    alt = r.other("compare")
    title = r.t(("Comparer les pays · Archè", "Compare countries · Archè"))
    desc = r.t(("Régime, chef de l'État, gouvernement, parlement et prochaines élections, côte à côte, pour tous les pays d'Archè.",
                "System, head of state, government, parliament and next elections, side by side, for every country in Archè."))
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(C.DATE))}{upd_link(r, "compare")}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Comparer", "Compare"))))
    keys = [k for k in C.ORDER if k in C.CMP]
    home = "/arche/fr/home/" if lang == "fr" else "/arche/home/"
    th = "".join(f'<th data-k="{k}"><a href="{r.url(k)}">{e(r.t(C.CMP[k]["name"]))}</a></th>' for k in keys)
    chips = "".join(f'<button type="button" class="chip" data-k="{k}" data-q="{e(norm(C.CMP[k]["name"][0] + " " + C.CMP[k]["name"][1]))}" aria-pressed="{"true" if k in C.CMP_DEFAULT else "false"}">{e(r.t(C.CMP[k]["name"]))}</button>' for k in sorted(keys, key=lambda k: r.t(C.CMP[k]["name"]).replace("É", "E")))
    rows = ""
    for rk, rl in C.CMP_ROWS:
        cells = ""
        for k in keys:
            v = C.CMP[k].get(rk, ("", ""))
            main, sub = (v if isinstance(v, list) else [v, ""])
            cells += f"<td data-k=\"{k}\">{e(r.t(main))}{f'<small>{e(r.t(sub))}</small>' if sub else ''}</td>"
        rows += f"<tr><th scope=\"row\">{e(r.t(rl))}</th>{cells}</tr>"
    minis = ""
    for k in keys:
        m = C.CMP[k]["stack"]
        tot = sum(n for _, n, _ in m["items"])
        s = "".join(f'<span style="flex:{n};background:{c}" title="{e(r.t(l))} {n}"></span>' for l, n, c in m["items"])
        lg = ", ".join(f"{r.t(l)} {n}" for l, n, _ in m["items"][:4])
        minis += f'<div class="mini"><h4><a href="{r.url(k)}" style="color:inherit">{e(r.t(C.CMP[k]["name"]))}</a></h4><p>{e(r.t(m["h"]))} · {tot} {ui(r, "seats")}</p><div class="stack" role="img" aria-label="{e(lg)}">{s}</div><p>{e(lg)}…</p></div>'
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Comparer', 'Compare'))}</p>
    <h1 class="t">{r.t(('Comparer les pays', 'Compare countries'))}</h1>
    <p class="lead">{r.t(("Les mêmes questions, posées à chaque pays : qui est le chef de l'État, qui gouverne, comment le parlement est composé, quand on vote. Cliquez sur un pays pour lire sa fiche complète.", "The same questions, asked of each country: who is head of state, who governs, how parliament is made up, when people vote next. Click a country to read its full profile."))}</p>
    <div class="tools"><button class="btn" type="button" data-print>{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=r.t(C.DATE))}</p>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('Côte à côte', 'Side by side'))}</h2>
  <p class="intro">{r.t(("Choisissez les pays à afficher. Faites défiler le tableau horizontalement sur téléphone.", "Pick the countries to show. Scroll the table sideways on a phone."))}</p>
  <div class="seek"><label for="cq" class="vh">{r.t(("Filtrer la liste des pays", "Filter the list of countries"))}</label><input type="search" id="cq" autocomplete="off" placeholder="{r.t(("Filtrer les pays…", "Filter countries…"))}"></div>
  <div class="chips" role="group" aria-label="{r.t(("Pays affichés", "Countries shown"))}">{chips}</div>
  <div class="tblw"><table class="cmp"><thead><tr><th></th>{th}</tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('La chambre basse en un coup d’œil', 'The lower house at a glance'))}</h2>
  <p class="intro">{r.t(("Composition actuelle de la chambre élue directement (pour l'UE : le Parlement européen), par groupe, de gauche à droite à titre indicatif.", "Current make-up of the directly elected chamber (for the EU: the European Parliament), by group, from left to right as a rough guide."))}</p>
  <div class="minis">{minis}</div>
  <p class="src">{r.t(("Sources : les fiches de chaque pays, où chaque chiffre est sourcé.", "Sources: each country profile, where every figure is sourced."))}</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n<script>(function(){{var b=[].slice.call(document.querySelectorAll(".chip"));function u(){{var on={{}};b.forEach(function(x){{on[x.dataset.k]=x.getAttribute("aria-pressed")==="true"}});[].forEach.call(document.querySelectorAll(".cmp [data-k]"),function(c){{c.hidden=!on[c.dataset.k]}})}}b.forEach(function(x){{x.addEventListener("click",function(){{x.setAttribute("aria-pressed",x.getAttribute("aria-pressed")==="true"?"false":"true");u()}})}});var cq=document.getElementById("cq");function f(){{var v=cq.value.trim().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();b.forEach(function(x){{x.hidden=!!v&&x.dataset.q.indexOf(v)<0&&x.getAttribute("aria-pressed")!=="true"}})}}cq.addEventListener("input",f);u()}})()</script>\n</body>\n</html>\n')
    return path, "".join(o)


def news_block(r):
    """Accueil : actualités récentes et à venir, reprises des fiches (C.HOME_NEWS)."""
    N = getattr(C, "HOME_NEWS", None)
    if not N:
        return ""
    def item(key, title, kind):
        d = C.COUNTRIES.get(key) or {}
        lst = (d.get("agenda") or {}).get("news" if kind == "recent" else "next", [])
        it = next((x for x in lst if x["h"][1] == title), None)
        if not it:
            raise SystemExit(f"HOME_NEWS : introuvable dans {key} : {title}")
        txt = r.t(it.get("p", ("", "")))
        first = txt.split(". ")[0].rstrip(".") + "." if txt else ""
        return (f'<li><a href="{r.url(key)}#agenda"><span class="nd">{e(r.t(it["d"]))}</span>'
                f'<span class="nc">{e(r.t(d["name"]))}</span><b>{e(r.t(it["h"]))}</b>'
                f'{f"<small>{e(first)}</small>" if first else ""}</a></li>')
    def recent_key(kt):
        d = C.COUNTRIES[kt[0]]["agenda"]["news"]
        it = next((x for x in d if x["h"][1] == kt[1]), None)
        return news_key(it["d"]) if it else (0, 0, 0)
    rec = "".join(item(k, t, "recent") for k, t in sorted(N["recent"], key=recent_key, reverse=True))
    nxt = "".join(item(k, t, "next") for k, t in N["next"])
    return f"""<section class="s" id="actualites"><div class="wrap">
  <h2 class="t">{r.t(('Actualités récentes et à venir', 'Recent and upcoming news'))}</h2>
  <p class="intro">{r.t(('Une sélection tirée des fiches, où chaque fait est sourcé. Mise à jour le ', 'A selection from the profiles, where every fact is sourced. Updated on '))}{e(r.t(N['updated']))}.</p>
  <div class="news">
    <div><h3 class="sub">{r.t(('Récemment', 'Recently'))}</h3><ul class="clean nl">{rec}</ul></div>
    <div><h3 class="sub">{r.t(('À venir', 'Coming up'))}</h3><ul class="clean nl">{nxt}</ul></div>
  </div>
</div></section>"""


def home_page(lang):
    r = R(lang)
    path = "/arche/fr/home/" if lang == "fr" else "/arche/home/"
    alt = "/arche/home/" if lang == "fr" else "/arche/fr/home/"
    title = r.t(("Archè : la vie politique de chaque pays, expliquée · Nova Civic", "Archè: every country's politics, explained · Nova Civic"))
    desc = r.t(("Archè explique la vie politique de chaque pays : régime, institutions, partis, élections et enjeux, avec des sources officielles. Une création Nova Civic.",
                "Archè explains each country's politics: system, institutions, parties, elections and issues, with official sources. A Nova Civic creation."))
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{r.t(C.HOME["notice"])}{upd_link(r, "home")}</p>\n\n')
    o.append(header(r, "", alt, ""))
    def dname(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])
    def bothnames(k):
        n = C.CMP[k]["name"] if k in C.CMP else C.COUNTRIES[k]["name"]
        extra = C.SEARCH_ALIASES.get(k, "")
        return norm(" ".join([n[0], n[1], extra]))
    def tile(k):
        return f'<a class="country on" href="{r.url(k)}" data-q="{e(bothnames(k))}"><b>{e(dname(k))}</b><span>{'<i class="warn" title="' + e(r.t(("Situation de crise ou en évolution rapide", "Crisis or fast-moving situation"))) + '">⚠️</i> ' if k in C.ALERTS else ''}{r.t(("Lire la fiche", "Read the profile"))}</span></a>'
    groups = []
    for gname, keys in C.GROUPS:
        ks = sorted(keys, key=lambda k: dname(k).replace("É", "E").replace("Î", "I"))
        lead = [k for k in C.GROUP_LEAD.get(gname[1], []) if k in ks]
        ks = lead + [k for k in ks if k not in lead]
        more = r.t(("Voir les %n autres", "Show the %n others"))
        less = r.t(("Réduire la liste", "Show fewer"))
        groups.append(f'<div class="grp"><h3 class="sub">{e(r.t(gname))} <span style="font-weight:400;color:var(--mute)">· {len(ks)}</span></h3><div class="countries">{"".join(tile(k) for k in ks)}</div>'
                      f'<button type="button" class="more" hidden data-more="{e(more)}" data-less="{e(less)}"></button></div>')
    facts = "".join(f"<div><dt>{e(r.t(k))}</dt><dd>{e(r.t(v))}<small>{e(r.t(s))}</small></dd></div>" for k, v, s in C.HOME["facts"])
    feats = cards(r, C.HOME["features"])
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="logo"><span class="brand">{ARCHE_MARK}<b>Arch<em>è</em></b></span> {r.t(('une création Nova Civic', 'a Nova Civic creation'))}</p>
    <h1 class="t">{r.t(('Comprendre qui gouverne, et comment.', 'Understand who governs, and how.'))}</h1>
    <p class="lead">{r.t(C.HOME['lead'])}</p>
    <p class="lead">{r.t(("Nous vérifions au moins une fois par semaine qu'aucune information ne soit dépassée. Pour savoir ce qui a changé, reportez-vous à la page des ", "We check at least once a week that no information is out of date. To see what has changed, look at the "))}<a href="{r.url('updates')}">{r.t(("dernières modifications", "latest changes"))}</a>{r.t((" ou au bandeau en haut de chaque fiche.", " page or the banner at the top of each profile."))}</p>
    <dl class="facts">{facts}</dl>
    <div class="tools"><a class="btn" href="#pays">{r.t(('Choisir un pays', 'Choose a country'))}</a><a class="btn" href="{r.url('compare')}">{r.t(('Comparer les pays', 'Compare countries'))}</a><a class="btn" href="{r.url('calendar')}">{r.t(('Calendrier des élections', 'Election calendar'))}</a><a class="btn" href="{r.url('france')}#trouver">{r.t(('Trouver mes élus (France)', 'Find my representatives (France)'))}</a><a class="btn" href="{r.url('updates')}">{r.t(('Dernières modifications', 'Latest changes'))}</a></div>
  </div>
</div>

<main>
<section class="s" id="pays"><div class="wrap">
  <h2 class="t">{r.t(('Les pays', 'Countries'))}</h2>
  <p class="intro full">{r.t(C.HOME['countries_i'])}</p>
  {map_block(r)}
  <div class="seek"><label for="q" class="vh">{r.t(('Rechercher un pays ou une organisation', 'Search for a country or an organisation'))}</label><input type="search" id="q" autocomplete="off" placeholder="{r.t(('Rechercher un pays ou une organisation…', 'Search for a country or an organisation…'))}"></div>
  {''.join(groups)}
  <p class="empty" hidden>{r.t(('Aucune fiche ne correspond. Essayez un autre nom, en français ou en anglais.', 'No profile matches. Try another name, in English or French.'))}</p>
</div></section>

{news_block(r)}

<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('Ce que contient chaque fiche', 'What each profile contains'))}</h2>
  {feats}
</div></section>

<section class="s"><div class="wrap">
  <h2 class="t">{r.t(('Notre méthode', 'Our method'))}</h2>
  {cards(r, C.HOME['method'])}
</div></section>
</main>

""")
    o.append(footer(r))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n<script>{HOME_JS}</script>\n<script>{MAP_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Calendrier des élections et des grandes échéances (/arche/calendar/, /arche/fr/calendrier/)
# Il reprend les « Prochaines échéances » de chaque fiche : rien n'est saisi deux fois.
# ---------------------------------------------------------------------------
import re as _re

TODAY = (2026, 12, 6)
_MONTHS = {m: i + 1 for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"])}
_MONTHS.update({m: i + 1 for i, m in enumerate(["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"])})
_SEASON = {"early": (2, 0), "début": (2, 0), "spring": (4, 0), "printemps": (4, 0), "mid": (6, 30), "summer": (7, 0), "été": (7, 0), "second half": (9, 0),
           "second semestre": (9, 0), "autumn": (10, 0), "automne": (10, 0), "late": (11, 0), "fin": (11, 0)}
_ELEC = _re.compile(r"election|élection|referendum|référendum|primar|run-off|round|tour\b|caucus|présidentielle|législatives|européennes|sénatoriales|régionales|municipales|départementales|\bpolls\b|scrutin|vote populaire|votation|popular vote", _re.I)


def date_key(s):
    """Clé de tri (année, mois, jour) d'une date écrite en toutes lettres ; None si elle n'est pas datée."""
    t = s.lower().strip()
    if _re.match(r"^(until|every|ongoing|not set|then|to come|chaque|tous les|en cours|non fixée|ensuite|à venir|jusqu)", t):
        return None
    after = t.startswith(("après ", "after "))
    t = _re.sub(r"^(by|au plus tard (le |en )?|avant (le )?|d'ici (le |à )?|après |after )", "", t).strip()
    years = _re.findall(r"\b(20\d\d)\b", t)
    if not years:
        return None
    if "winter" in t or "hiver" in t:
        return (int(years[0]), 12, 22)
    y = int(years[0])
    day = _re.match(r"^(\d{1,2})(er)?\b", t)
    month = next((v for k, v in sorted(_MONTHS.items(), key=lambda kv: -len(kv[0])) if _re.search(r"\b" + k + r"\b", t)), None)
    if month:
        if day:
            return (y, month, int(day.group(1)))
        for k, (_, dd) in _SEASON.items():
            if t.startswith(k):
                return (y, month, 5 if k in ("early", "début") else 25 if k in ("late", "fin") else 15)
        return (y, month, 29 if after else 0)
    for k, (m, dd) in _SEASON.items():
        if t.startswith(k):
            return (y, m, dd)
    return (y, 13, 0)


def _france_items(lang):
    """La fiche France est écrite à la main : on lit ses échéances (FR) ou FRANCE_EN (EN)."""
    if lang == "en":
        return [dict(x, d=(x["d"], x["d"]), h=(x["h"], x["h"]), p=(x.get("p", ""),) * 2) for x in C.FRANCE_EN["agenda"]["next"]]
    page = (ROOT / "fr" / "france" / "index.html").read_text(encoding="utf-8")
    sec = page.split('id="agenda"', 1)[1].split("</ol>", 1)[0]
    out = []
    for hot, d, h, p in _re.findall(r'<li( class="hot")?><b>(.*?)</b><span><strong>(.*?)</strong>(.*?)</span></li>', sec):
        un = lambda s: html.unescape(_re.sub(r"<[^>]+>", "", s))
        out.append({"d": (un(d), un(d)), "h": (un(h), un(h)), "p": (un(p), un(p)), "hot": bool(hot)})
    return out


def news_key(d):
    """Clé de tri d'une actualité passée : pour une période, c'est le dernier jour qui compte."""
    s = d[1] if isinstance(d, tuple) else d
    s = _re.sub(r"(\d{1,2})(?:st|nd|rd|th|er)?\s*(?:-|–|to|and|à|au|et)\s*(\d{1,2})", r"\2", s)
    s = _re.sub(r"\b([A-Za-zéû]+)\s*(?:-|–|to|and|et|à)\s*([A-Za-zéû]+)(\s+\d{4})", r"\2\3", s)
    return date_key(s) or (0, 0, 0)


def by_recent(items):
    return sorted(items, key=lambda x: news_key(x["d"]), reverse=True)


def calendar_items(r):
    group_of = {k: g for g, ks in C.GROUPS for k in ks}
    src = [("france", C.FRANCE_EN, _france_items(r.lang))]
    src += [(k, d, (d.get("agenda") or {}).get("next", [])) for k, d in C.COUNTRIES.items() if not d.get("no_cal")]
    items = []
    for k, d, lst in src:
        for it in lst:
            key = date_key(r.t(it["d"])) or date_key(it["d"][1] if isinstance(it["d"], tuple) else it["d"])
            if not key:
                continue
            if (key[2] and key < TODAY) or (key[1] <= 12 and key[:2] < TODAY[:2]):
                continue
            txt = r.t(it.get("p", ("", ""))) or ""
            items.append({"k": k, "key": key, "d": r.t(it["d"]), "h": r.t(it["h"]), "p": txt, "hot": it.get("hot", False),
                          "el": bool(_ELEC.search(r.t(it["h"]) + " " + (it["h"][1] if isinstance(it["h"], tuple) else ""))),
                          "g": group_of.get(k, C.GROUPS[0][0]), "name": r.t(d["name"]), "flag": d.get("flag", [])})
    items.sort(key=lambda x: (x["key"], x["name"]))
    return items


CAL_JS = ("(function(){var f=document.querySelectorAll('[data-f]'),it=[].slice.call(document.querySelectorAll('.evc li')),ys=[].slice.call(document.querySelectorAll('.cal-y')),"
          "em=document.querySelector('.cal-empty'),st={t:'all',g:'all'};function u(){var n=0;it.forEach(function(x){var ok=(st.t==='all'||x.dataset.el==='1')&&(st.g==='all'||x.dataset.g===st.g);x.hidden=!ok;if(ok)n++});"
          "ys.forEach(function(y){y.hidden=!y.querySelector('li:not([hidden])')});em.hidden=n>0;document.getElementById('cal-n').textContent=n}"
          "[].forEach.call(f,function(b){b.addEventListener('click',function(){var g=b.dataset.f;[].forEach.call(document.querySelectorAll('[data-f=\"'+g+'\"]'),function(o){o.setAttribute('aria-pressed','false')});"
          "b.setAttribute('aria-pressed','true');st[g]=b.dataset.v;u()})});u()})()")


def calendar_page(lang):
    r = R(lang)
    path = r.url("calendar")
    alt = r.other("calendar")
    title = r.t(("Calendrier des élections et des grandes échéances · Archè", "Calendar of elections and key dates · Archè"))
    desc = r.t(("Toutes les élections et les grandes échéances politiques à venir dans les pays et les organisations d'Archè, par date, avec leur source.",
                "Every upcoming election and key political date in the countries and organisations covered by Archè, by date, with its source."))
    items = calendar_items(r)
    o = [head(r, title, desc, path, alt)]
    o.append(f'<p class="notice" role="note">{ui(r, "notice", d=r.t(C.HOME_NEWS["updated"]))}{upd_link(r, "calendar")}</p>\n\n')
    o.append(header(r, "", alt, r.t(("Calendrier", "Calendar"))))
    home = "/arche/fr/home/" if lang == "fr" else "/arche/home/"
    years = {}
    for x in items:
        years.setdefault(x["key"][0], []).append(x)
    blocks = []
    for y, xs in years.items():
        lis = []
        for x in xs:
            flag = "".join(f'<span style="background:{c}"></span>' for c in x["flag"][:3])
            first = x["p"].split(". ")[0].rstrip(".") + "." if x["p"] else ""
            tag = f'<em class="tg">{r.t(("Élection", "Election"))}</em>' if x["el"] else ""
            lis.append(f'<li data-el="{1 if x["el"] else 0}" data-g="{e(x["g"][1])}"{" class=hot" if x["hot"] else ""}><a href="{r.url(x["k"])}#agenda">'
                       f'<span class="cd">{e(x["d"])}</span><span class="cc"><i class="fl" aria-hidden="true">{flag}</i>{e(x["name"])}</span>'
                       f'<span class="ch"><b>{e(x["h"])}</b>{tag}{f"<small>{e(first)}</small>" if first else ""}</span></a></li>')
        blocks.append(f'<div class="cal-y"><h3 class="sub">{y}</h3><ul class="clean evc">{"".join(lis)}</ul></div>')
    gbtn = "".join(f'<button type="button" class="pill" data-f="g" data-v="{e(g[1])}" aria-pressed="false">{e(r.t(g))}</button>' for g, ks in C.GROUPS)
    n_el = sum(1 for x in items if x["el"])
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Calendrier', 'Calendar'))}</p>
    <h1 class="t">{r.t(('Calendrier des élections et des grandes échéances', 'Calendar of elections and key dates'))}</h1>
    <p class="lead">{r.t((f"{len(items)} échéances à venir, dont {n_el} élections ou référendums, réunies à partir des fiches de chaque pays et organisation. Chaque date renvoie à la fiche, où elle est sourcée.", f"{len(items)} upcoming dates, including {n_el} elections or referendums, gathered from each country and organisation profile. Each date links to the profile, where it is sourced."))}</p>
    <div class="tools"><button class="btn" type="button" data-print>{ui(r, 'print')}</button></div>
    <p class="print-note">{ui(r, 'print_note', u=path, d=r.t(C.HOME_NEWS['updated']))}</p>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  <div class="filters" role="group" aria-label="{r.t(('Filtrer le calendrier', 'Filter the calendar'))}">
    <div><button type="button" class="pill" data-f="t" data-v="all" aria-pressed="true">{r.t(('Toutes les échéances', 'All dates'))}</button><button type="button" class="pill" data-f="t" data-v="el" aria-pressed="false">{r.t(('Élections et référendums', 'Elections and referendums'))}</button></div>
    <div><button type="button" class="pill" data-f="g" data-v="all" aria-pressed="true">{r.t(('Toutes les régions', 'All regions'))}</button>{gbtn}</div>
  </div>
  <p class="cal-n" aria-live="polite"><b id="cal-n">{len(items)}</b> {r.t(('échéances affichées', 'dates shown'))}</p>
  <ul class="clean cal-lg">
    <li><i class="lg-hot" aria-hidden="true"></i>{r.t(('Liseré doré : échéance majeure, signalée comme telle dans la fiche du pays.', 'Gold edge: a major date, flagged as such in the country profile.'))}</li>
    <li><i class="lg-el" aria-hidden="true">{r.t(('Élection', 'Election'))}</i>{r.t(('Élection ou référendum.', 'Election or referendum.'))}</li>
    <li>{r.t(('Les dates approximatives (\u00ab\u00a0printemps\u00a0\u00bb, \u00ab\u00a0au plus tard\u00a0\u00bb…) sont reprises telles quelles et placées au mieux.', 'Approximate dates (“spring”, “by”…) are kept as written and placed as closely as possible.'))}</li>
  </ul>
  {''.join(blocks)}
  <p class="empty cal-empty" hidden>{r.t(('Aucune échéance pour ce filtre.', 'No date for this filter.'))}</p>
  <p class="src">{r.t(("Sources : la section « Dates et actualité » de chaque fiche, où chaque date est sourcée. Mis à jour le ", "Sources: the “Dates and news” section of each profile, where every date is sourced. Updated on "))}{e(r.t(C.HOME_NEWS['updated']))}.</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n<script>{CAL_JS}</script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Dernières modifications (/arche/updates/, /arche/fr/modifications/)
# Les dates viennent de arche/updates.json (voir updates.py et le workflow arche-updates.yml).
# Mêmes groupes que l'accueil, chaque groupe par ordre alphabétique.
# ---------------------------------------------------------------------------
C.SLUGS.setdefault("updates", ("modifications", "updates"))
_JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
_MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
_MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# Le script de la page est dans arche/updates.js (dates, menus déroulants et diffs).


def _upd_load():
    f = ROOT / "updates.json"
    return json.loads(f.read_text(encoding="utf-8")).get("pages", {}) if f.exists() else {}


def _upd_fmt(r, iso):
    """Date et heure de Paris, comme le fera le navigateur (texte de secours sans JavaScript)."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    d = datetime.fromisoformat(iso).astimezone(ZoneInfo("Europe/Paris"))
    if r.lang == "fr":
        return f"{_JOURS[d.weekday()].capitalize()} {d.day}{'er' if d.day == 1 else ''} {_MOIS[d.month - 1]} {d.year}", f"{d.hour:02d} h {d.minute:02d}"
    return f"{_DAYS[d.weekday()]} {d.day} {_MONTHS_EN[d.month - 1]} {d.year}", f"{d.hour:02d}:{d.minute:02d}"


def updates_page(lang):
    r = R(lang)
    fr, en = R("fr"), R("en")
    path = r.url("updates")
    alt = r.other("updates")
    title = r.t(("Dernières modifications · Archè", "Latest changes · Archè"))
    desc = r.t(("La date et l'heure de la dernière modification de chaque page d'Archè, classées comme sur l'accueil.",
                "The date and time each Archè page was last changed, grouped as on the home page."))
    P = _upd_load()
    home = "/arche/fr/home/" if lang == "fr" else "/arche/home/"

    def stamp(paths):
        isos = [P[p] for p in paths if p in P]
        if not isos:
            return "", "—", ""
        from datetime import datetime
        iso = max(isos, key=lambda x: datetime.fromisoformat(x))
        return (iso,) + _upd_fmt(r, iso)

    def tile(name, href, paths, note="", anchor=""):
        iso, d, h = stamp(paths)
        n = f'<i class="un">{e(note)}</i>' if note else ""
        return (f'<details class="upd"{f' id="{anchor}"' if anchor else ""} data-p="{" ".join(paths)}"><summary><span class="un-w"><b>{e(name)}</b>{n}</span>'
                f'<time datetime="{e(iso)}"><span class="ud">{e(d)}</span><span class="uh">{e(h)}</span></time><i class="chev" aria-hidden="true"></i></summary>'
                f'<div class="upd-b"><p class="upd-open"><a href="{href}">{r.t(("Ouvrir la page", "Open the page"))} →</a></p><div class="upd-d"></div></div></details>')

    def dname(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])

    about_note = r.t(("À propos : histoire et rôle réel", "About: history and real role"))
    groups = []
    for gname, keys in C.GROUPS:
        items = []
        for k in keys:
            items.append((dname(k), tile(dname(k), r.url(k), [fr.url(k), en.url(k)], anchor=k)))
            if k in C.ABOUT:
                items.append((dname(k) + " 2", tile(dname(k), about_url(r, k), [about_url(fr, k), about_url(en, k)], about_note, k + "-about")))
        items.sort(key=lambda x: norm(x[0]))
        groups.append(f'<div class="grp"><h3 class="sub">{e(r.t(gname))} <span style="font-weight:400;color:var(--mute)">· {len(items)}</span></h3>'
                      f'<div class="updl">{"".join(t for _, t in items)}</div></div>')
    gen = [(r.t(("Accueil", "Home")), home, ["/arche/fr/home/", "/arche/home/"], "", "home"),
           (r.t(("Calendrier des élections", "Election calendar")), r.url("calendar"), [fr.url("calendar"), en.url("calendar")], "", "calendar"),
           (r.t(("Comparer les pays", "Compare countries")), r.url("compare"), [fr.url("compare"), en.url("compare")], "", "compare")]
    gen.sort(key=lambda x: norm(x[0]))
    groups.insert(0, f'<div class="grp"><h3 class="sub">{r.t(("Pages générales", "General pages"))} <span style="font-weight:400;color:var(--mute)">· {len(gen)}</span></h3>'
                     f'<div class="updl">{"".join(tile(*g) for g in gen)}</div></div>')
    last = ""
    if P:
        from datetime import datetime
        iso = max(P.values(), key=lambda x: datetime.fromisoformat(x))
        d, h = _upd_fmt(r, iso)
        last = f"{d[0].lower() + d[1:] if lang == 'fr' else d}{r.t((' à ', ' at '))}{h}"
    o = [head(r, title, desc, path, alt)]
    o.append(header(r, "", alt, r.t(("Modifications", "Changes"))))
    o.append(f"""<div class="band" id="top">
  <div class="wrap">
    <p class="crumb"><a href="{home}">Archè</a> / {r.t(('Dernières modifications', 'Latest changes'))}</p>
    <h1 class="t">{r.t(('Dernières modifications', 'Latest changes'))}</h1>
    <p class="lead">{r.t(("La date et l'heure (heure de Paris) de la dernière modification de chaque page, classées comme sur l'accueil et par ordre alphabétique. Ouvrez une page pour voir ce qui a changé : en rouge ce qui a été retiré, en vert ce qui a été ajouté. Une fiche compte ses versions française et anglaise : la date est celle de la plus récente.", "The date and time (Paris time) each page was last changed, grouped as on the home page and in alphabetical order. Open a page to see what changed: removed lines in red, added lines in green. A profile covers its French and English versions: the date is that of the most recent one."))}</p>
    <dl class="facts"><div><dt>{r.t(('Dernière modification du site', 'Latest change to the site'))}</dt><dd id="upd-last">{e(last) or '—'}</dd></div></dl>
  </div>
</div>
<main>
<section class="s"><div class="wrap">
  {''.join(groups)}
  <p class="src">{r.t(("Source : l'historique des modifications du site. Une simple mise à jour technique des feuilles de style ne compte pas comme une modification.", "Source: the site's change history. A purely technical stylesheet update does not count as a change."))}</p>
</div></section>
</main>
""")
    o.append(footer(r))
    o.append(f'<script src="/arche/arche.js?v={V}"></script>\n<script src="/arche/updates.js?v={V}"></script>\n</body>\n</html>\n')
    return path, "".join(o)


# ---------------------------------------------------------------------------
# Carte du monde cliquable (accueil). Fond : worldmap.json (voir mapgen.py).
# ---------------------------------------------------------------------------
MAP_NAMES = {"France": "france", "Germany": "germany", "United Kingdom": "uk", "Spain": "spain", "Italy": "italy", "United States of America": "usa", "Israel": "israel",
             "Russia": "russia", "Netherlands": "netherlands", "Belgium": "belgium", "Poland": "poland", "Portugal": "portugal", "Sweden": "sweden", "Austria": "austria",
             "Greece": "greece", "Denmark": "denmark", "Finland": "finland", "Ireland": "ireland", "Czechia": "czechia", "Hungary": "hungary", "Romania": "romania",
             "Switzerland": "switzerland", "Norway": "norway", "Bulgaria": "bulgaria", "Croatia": "croatia", "Cyprus": "cyprus", "Estonia": "estonia", "Latvia": "latvia",
             "Lithuania": "lithuania", "Luxembourg": "luxembourg", "Slovakia": "slovakia", "Slovenia": "slovenia", "Iceland": "iceland", "Ukraine": "ukraine",
             "Moldova": "moldova", "Belarus": "belarus", "Serbia": "serbia", "Bosnia and Herz.": "bosnia", "Montenegro": "montenegro", "Macedonia": "north-macedonia",
             "Albania": "albania", "Kosovo": "kosovo", "Turkey": "turkey", "Georgia": "georgia", "Armenia": "armenia", "Azerbaijan": "azerbaijan", "Canada": "canada",
             "Mexico": "mexico", "China": "china", "Japan": "japan", "Algeria": "algeria", "Morocco": "morocco", "Madagascar": "madagascar", "Iran": "iran", "Iraq": "iraq", "Lebanon": "lebanon", "Senegal": "senegal", "Congo": "congo", "Dem. Rep. Congo": "drc", "Burkina Faso": "burkina-faso", "Australia": "australia", "Brunei": "brunei", "India": "india", "Brazil": "brazil", "Saudi Arabia": "saudi-arabia", "South Africa": "south-africa", "South Korea": "south-korea", "Argentina": "argentina", "Indonesia": "indonesia", "Syria": "syria", "Palestine": "palestine", "Sudan": "sudan", "Venezuela": "venezuela", "Mali": "mali", "Niger": "niger"}
MAP_MICRO = {"andorra": (1.52, 42.51), "monaco": (7.42, 43.74), "san-marino": (12.46, 43.94), "liechtenstein": (9.55, 47.14), "vatican": (12.45, 41.90), "malta": (14.40, 35.92)}


def map_svg():
    from mapgen import point
    M = json.loads((HERE / "worldmap.json").read_text(encoding="utf-8"))
    keys = set(MAP_NAMES.values()) | set(MAP_MICRO)
    missing = [k for k in C.ORDER if k in C.COUNTRIES or k == "france"]
    missing = [k for k in missing if not (C.COUNTRIES.get(k, {}).get("region") or ("", ""))[1].startswith(("International", "Institutions"))]
    missing = [k for k in missing if k not in keys]
    if missing:
        raise SystemExit(f"Carte : pays sans forme : {missing}")
    paths = []
    for c in M["countries"]:
        k = MAP_NAMES.get(c["n"])
        if k:
            paths.append(f'<path class="on" data-k="{k}" d="{c["d"]}"/>')
        else:
            paths.append(f'<path d="{c["d"]}"/>')
    dots = "".join(f'<circle class="on" data-k="{k}" cx="{point(*ll)[0]:.1f}" cy="{point(*ll)[1]:.1f}" r="2.2"/>' for k, ll in MAP_MICRO.items())
    x0, y1 = point(-25, 34); x1, _ = point(46, 34); _, y0 = point(10, 71.5)
    x0 = point(-25, 71.5)[0]
    eu = f"{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {M["w"]:.0f} {M["h"]}" data-world="0 0 {M["w"]:.0f} {M["h"]}" data-europe="{eu}">'
           f'<g class="land">{"".join(paths)}</g><g class="micro">{dots}</g></svg>')
    (ROOT / "map.svg").write_text(svg + "\n", encoding="utf-8")
    print("écrit arche/map.svg", round(len(svg) / 1024), "Ko")


MAP_JS = ("(function(){var b=document.querySelector('.wmap'),box=b.querySelector('.wmap-c'),tip=b.querySelector('.wmap-tip'),D=JSON.parse(document.getElementById('mapdata').textContent);"
          "fetch(box.dataset.src).then(function(r){return r.text()}).then(function(t){box.innerHTML=t;var s=box.querySelector('svg');s.setAttribute('role','img');s.setAttribute('aria-label',b.dataset.label);"
          "[].forEach.call(s.querySelectorAll('[data-k]'),function(p){if(!D[p.dataset.k]){p.removeAttribute('class');return}});"
          "function hide(){tip.hidden=true;[].forEach.call(s.querySelectorAll('.hv'),function(x){x.classList.remove('hv')})}"
          "function show(ev,k){hide();var d=D[k];if(!d)return;[].forEach.call(s.querySelectorAll('[data-k=\"'+k+'\"]'),function(x){x.classList.add('hv')});"
          "tip.innerHTML='<b></b><span></span>';tip.firstChild.textContent=d[0];tip.lastChild.textContent=b.dataset.read;tip.hidden=false;var R=b.getBoundingClientRect();"
          "tip.style.left=Math.min(ev.clientX-R.left+14,R.width-tip.offsetWidth-6)+'px';tip.style.top=(ev.clientY-R.top+14)+'px'}"
          "s.addEventListener('mousemove',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k)show(ev,k);else hide()});s.addEventListener('mouseleave',hide);"
          "s.addEventListener('click',function(ev){var k=ev.target.dataset&&ev.target.dataset.k;if(k&&D[k])location.href=D[k][1]});"
          "[].forEach.call(b.querySelectorAll('[data-view]'),function(v){v.addEventListener('click',function(){s.setAttribute('viewBox',s.dataset[v.dataset.view]);"
          "b.classList.toggle('eu',v.dataset.view==='europe');[].forEach.call(b.querySelectorAll('[data-view]'),function(o){o.setAttribute('aria-pressed',o===v?'true':'false')})})})})})()")


def map_block(r):
    keys = set(MAP_NAMES.values()) | set(MAP_MICRO)
    def nm(k):
        return r.t(C.CMP[k]["name"]) if k in C.CMP else r.t(C.COUNTRIES[k]["name"])
    data = json.dumps({k: [nm(k), r.url(k)] for k in sorted(keys)}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<div class="wmap" data-label="{e(r.t(('Carte du monde des pays couverts par Archè', 'World map of the countries covered by Archè')))}" data-read="{e(r.t(('Lire la fiche', 'Read the profile')))}">
    <div class="wmap-bar"><span class="wmap-lg"><i></i>{r.t(('Pays couverts : cliquez pour ouvrir la fiche', 'Countries covered: click to open the profile'))}</span>
      <span class="wmap-v"><button type="button" class="pill" data-view="world" aria-pressed="true">{r.t(('Monde', 'World'))}</button><button type="button" class="pill" data-view="europe" aria-pressed="false">Europe</button></span></div>
    <div class="wmap-c" data-src="/arche/map.svg?v={V}"></div>
    <div class="wmap-tip" hidden></div>
    <p class="src">{r.t(("Fond de carte : Natural Earth (domaine public), frontières internationalement reconnues par l'ONU. Le Sahara occidental, territoire au statut non réglé, est représenté à part. Les micro-États sont figurés par un point.", "Base map: Natural Earth (public domain), borders as recognised by the UN. Western Sahara, a territory whose status is unresolved, is shown separately. Microstates are shown as dots."))}</p>
    <script type="application/json" id="mapdata">{data}</script>
  </div>"""


# ---------------------------------------------------------------------------
# Dates de vérification de chaque fiche (arche/verification.json), lues par l'espace Archè du SaaS
# (/saas/arche/, onglet « To re-check ») : rien de nouveau n'y est publié, ce sont les dates des bandeaux.
# ---------------------------------------------------------------------------
def _vdate(label):
    m = _re.match(r"(\d{1,2})(?:er)?\s+([a-zéû]+)\s+(\d{4})", label.strip().lower())
    if not m or m.group(2) not in _MONTHS:
        raise SystemExit(f"Date de vérification illisible : {label}")
    return f"{int(m.group(3)):04d}-{_MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"


def verification_json():
    fr, en = R("fr"), R("en")
    group = {k: g for g, ks in C.GROUPS for k in ks}
    out = []
    def add(k, name, d, fu, eu, about=False):
        g = group.get(k, ("", ""))
        out.append({"k": k + ("-about" if about else ""), "name": list(name), "about": about, "group": list(g),
                    "date": _vdate(d[0]), "label": list(d), "fr": fu, "en": eu})
    for k, d in C.COUNTRIES.items():
        add(k, d["name"], d.get("date", C.DATE), fr.url(k), en.url(k))
    for k, a in C.ABOUT.items():
        add(k, C.COUNTRIES[k]["name"], a.get("date", C.DATE), about_url(fr, k), about_url(en, k), True)
    # France : fiche écrite à la main, la date est lue dans son bandeau
    t = (ROOT / "fr" / "france" / "index.html").read_text(encoding="utf-8")
    m = _re.search(r"Informations vérifiées le ([^;<]+)", t)
    lab = m.group(1).strip() if m else C.DATE[0]
    m = _re.search(r"Information checked on ([^;<]+)", (ROOT / "france" / "index.html").read_text(encoding="utf-8"))
    add("france", ("France", "France"), (lab, m.group(1).strip() if m else C.DATE[1]), fr.url("france"), en.url("france"))
    out.sort(key=lambda x: (x["date"], norm(x["name"][0])))
    f = ROOT / "verification.json"
    f.write_text(json.dumps({"pages": out}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print("écrit", f.relative_to(ROOT.parent))


def write(path, text):
    f = ROOT.parent / path.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")
    print("écrit", f.relative_to(ROOT.parent))


def main():
    for slug, d in C.COUNTRIES.items():
        for lang in ("fr", "en"):
            write(*country_page(slug, d, lang))
    for slug in C.ABOUT:
        for lang in ("fr", "en"):
            write(*about_page(slug, lang))
    # France (EN and FR) is hand-written: arche/france/index.html and arche/fr/france/index.html
    for lang in ("fr", "en"):
        write(*compare_page(lang))
        write(*home_page(lang))
        write(*calendar_page(lang))
        write(*updates_page(lang))
    map_svg()
    verification_json()
    def stub(src, dst, lang="en"):
        f = ROOT.parent / src.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>Archè</title><meta name="robots" content="noindex"><link rel="canonical" href="https://novacorporate.eu{dst}"><script>location.replace("{dst}"+location.hash)</script><meta http-equiv="refresh" content="0; url={dst}"></head><body><a href="{dst}">Archè</a></body></html>\n', encoding="utf-8")
    # old addresses (French at the root, English under /en/) now point to the new ones
    stub("/arche/en/", "/arche/home/")
    stub("/arche/fr/", "/arche/fr/home/", "fr")
    stub("/arche/en/home/", "/arche/home/")
    stub("/arche/en/france/", "/arche/france/")
    for k in ("germany", "uk", "spain", "italy", "eu", "compare", "usa", "russia"):
        fr, en = C.SLUGS[k]
        stub(f"/arche/en/{en}/", f"/arche/{en}/")
        if fr != en:
            stub(f"/arche/{fr}/", f"/arche/fr/{fr}/", "fr")

if __name__ == "__main__":
    main()
