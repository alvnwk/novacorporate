#!/usr/bin/env python3
"""Archè : notifications sur téléphone (appli ntfy), lancées par .github/workflows/arche-notify.yml.

  python3 arche/_build/notify.py news      actualité politique mondiale (Wikipédia, « Current events »)
  python3 arche/_build/notify.py agenda    rappels du calendrier : échéances d'aujourd'hui et de demain
  python3 arche/_build/notify.py verify    le dimanche : fiches à revérifier (arche/verification.json)
  ajouter --dry pour tout afficher sans rien envoyer.

Le sujet ntfy privé est lu dans la variable d'environnement NTFY_TOPIC (secret GitHub).
Les propositions des lecteurs sont notifiées à part, directement par Supabase (saas-setup/arche-notifications.sql).
Rien de personnel n'est envoyé : seulement de l'actualité publique et les échéances des fiches.
"""
import datetime as dt
import hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402
import countries as C  # noqa: E402

UA = {"User-Agent": "arche-notify/1.0 (https://novacorporate.eu/arche/)"}
SITE = "https://novacorporate.eu"
STATE = Path(os.environ.get("NOTIFY_STATE", HERE / ".notify-state.json"))
DRY = "--dry" in sys.argv
# Rubriques de « Current events » qui relèvent de la vie politique
POLITICAL = {"Politics and elections": "🗳️", "International relations": "🤝", "Armed conflicts and attacks": "⚔️", "Law and crime": "⚖️"}
MAX_PER_RUN = 12


def get_json(url):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))
        except urllib.error.HTTPError as x:
            if x.code not in (429, 503):
                raise
            time.sleep(10 * (i + 1))
    raise SystemExit("Wikipédia indisponible")


def send(title, message, click=None, tags=(), priority=3, actions=None):
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if DRY or not topic:
        print(f"[{'essai' if DRY else 'pas de NTFY_TOPIC'}] {title}\n    {message}\n    {click or ''}")
        return
    body = {"topic": topic, "title": title, "message": message[:3800], "tags": list(tags), "priority": priority}
    if click:
        body["click"] = click
    if actions:
        body["actions"] = actions
    req = urllib.request.Request("https://ntfy.sh/", data=json.dumps(body).encode(), headers={"Content-Type": "application/json", **UA})
    urllib.request.urlopen(req, timeout=30).read()
    time.sleep(0.6)


# --- qui est sur Archè : pays, organisations, dirigeants renseignés dans les fiches ---------------
def watchlist():
    r = B.R("fr")
    names = {}
    def add(word, key):
        if word and len(word) > 2:
            names.setdefault(word, key)
    keys = ["france"] + [k for k in C.COUNTRIES]
    for k in keys:
        d = C.FRANCE_EN if k == "france" else C.COUNTRIES[k]
        add(d["name"][1], k)
        for p in (d.get("gov") or {}).get("people", []):
            add(p.get("name"), k)
    extra = {"usa": ["United States", "U.S.", "American"], "uk": ["United Kingdom", "British", "U.K."], "russia": ["Russian", "Kremlin"],
             "ukraine": ["Ukrainian", "Kyiv"], "china": ["Chinese", "Beijing"], "japan": ["Japanese"], "germany": ["German", "Bundestag"],
             "france": ["French", "Élysée"], "israel": ["Israeli", "Knesset", "Gaza"], "turkey": ["Turkish", "Türkiye"], "italy": ["Italian"],
             "spain": ["Spanish"], "poland": ["Polish"], "canada": ["Canadian"], "mexico": ["Mexican"], "algeria": ["Algerian"],
             "morocco": ["Moroccan"], "eu": ["European Union", "European Commission", "European Parliament"], "un": ["United Nations", "Security Council"],
             "nato": ["NATO"], "icc": ["International Criminal Court", "ICC"], "imf": ["IMF", "International Monetary Fund"], "wb": ["World Bank"],
             "wto": ["WTO", "World Trade Organization"], "oecd": ["OECD"], "osce": ["OSCE"], "coe": ["Council of Europe", "European Court of Human Rights"],
             "g7": ["G7"], "g20": ["G20"], "serbia": ["Serbian"], "hungary": ["Hungarian"], "romania": ["Romanian"], "greece": ["Greek"],
             "netherlands": ["Dutch"], "belgium": ["Belgian"], "sweden": ["Swedish"], "norway": ["Norwegian"], "finland": ["Finnish"],
             "denmark": ["Danish", "Greenland"], "ireland": ["Irish"], "portugal": ["Portuguese"], "austria": ["Austrian"], "switzerland": ["Swiss"],
             "georgia": ["Georgian"], "armenia": ["Armenian"], "azerbaijan": ["Azerbaijani"], "belarus": ["Belarusian"], "moldova": ["Moldovan"]}
    for k, ws in extra.items():
        for w in ws:
            add(w, k)
    pat = re.compile(r"(?<![\w-])(" + "|".join(re.escape(w) for w in sorted(names, key=len, reverse=True)) + r")(?![\w-])")
    label = lambda k: r.t(C.CMP[k]["name"]) if k in C.CMP else r.t((C.FRANCE_EN if k == "france" else C.COUNTRIES[k])["name"])
    return pat, names, label, r


# --- lecture de « Portal:Current events/AAAA Mois J » ----------------------------------------------
class CE(HTMLParser):
    """Relève les faits (les <li> les plus profonds) avec leur rubrique et leur sujet."""

    def __init__(self):
        super().__init__()
        self.on = 0; self.cat = ""; self.in_b = False; self.stack = []; self.items = []; self.depth = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "div" and "current-events-content" in (a.get("class") or ""):
            self.on = 1; self.depth = 0
            return
        if not self.on:
            return
        if tag == "div":
            self.depth += 1
        if tag == "b" and not self.stack:
            self.in_b = True; self.cat = ""
        if tag == "li":
            self.stack.append({"text": "", "kids": 0, "src": ""})
        if tag == "ul" and self.stack:
            self.stack[-1]["kids"] += 1
        if tag == "a" and self.stack and "external" in (a.get("class") or ""):
            self.stack[-1]["src"] = a.get("href", "")

    def handle_endtag(self, tag):
        if not self.on:
            return
        if tag == "div":
            if self.depth == 0:
                self.on = 0
            else:
                self.depth -= 1
        if tag == "b":
            self.in_b = False
        if tag == "li" and self.stack:
            li = self.stack.pop()
            txt = re.sub(r"\s+", " ", li["text"]).strip()
            if not li["kids"]:
                topics = [re.sub(r"\s+", " ", x["text"]).strip() for x in self.stack]
                self.items.append({"cat": self.cat.strip(), "topics": topics, "text": txt, "src": li["src"]})

    def handle_data(self, data):
        if not self.on:
            return
        if self.in_b and not self.stack:
            self.cat += data
        elif self.stack:
            li = self.stack[-1]
            if not li["kids"]:
                li["text"] += data


def day_items(day):
    t = f"Portal:Current events/{day.year} {day.strftime('%B')} {day.day}"
    d = get_json("https://en.wikipedia.org/w/api.php?format=json&action=parse&prop=text&page=" + urllib.parse.quote(t))
    if "parse" not in d:
        return []
    p = CE()
    p.feed(d["parse"]["text"]["*"])
    for it in p.items:
        it["day"] = day.isoformat()
        it["page"] = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
    return p.items


def load_state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return None


def save_state(s):
    STATE.write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")


def news():
    pat, names, label, r = watchlist()
    today = dt.datetime.now(dt.timezone.utc).date()
    items = day_items(today - dt.timedelta(days=1)) + day_items(today)
    state = load_state()
    first = state is None
    state = state or {"seen": {}}
    keep_after = (today - dt.timedelta(days=4)).isoformat()
    state["seen"] = {h: d for h, d in state["seen"].items() if d >= keep_after}
    new = []
    for it in items:
        if it["cat"] not in POLITICAL or not it["text"]:
            continue
        h = hashlib.sha1((it["day"] + it["text"][:160]).encode()).hexdigest()[:16]
        if h in state["seen"]:
            continue
        state["seen"][h] = it["day"]
        new.append(it)
    if first and not DRY:
        save_state(state)
        print(f"Premier passage : {len(new)} faits mémorisés, aucune notification (pour ne pas tout envoyer d'un coup).")
        return
    print(f"{len(new)} nouveaux faits politiques.")
    if len(new) > MAX_PER_RUN:
        strip_src = lambda t: re.sub(r" \([^)]*\)$", "", t)
        lines = ["• " + strip_src(x["text"])[:160] for x in new]
        send(f"Archè · {len(new)} nouvelles de politique mondiale", "\n".join(lines)[:3800], click=new[0]["page"], tags=["globe_with_meridians"], priority=3)
    else:
        for it in new:
            text = it["text"]
            hits = []
            for m in pat.finditer(" ".join(it["topics"]) + " " + text):
                k = names[m.group(1)]
                if k not in hits:
                    hits.append(k)
            where = ", ".join(label(k) for k in hits[:3]) or "Monde"
            topic = it["topics"][-1] if it["topics"] else ""
            body = (f"{topic}\n" if topic else "") + text
            click = SITE + r.url(hits[0]) + "#agenda" if hits else (it["src"] or it["page"])
            acts = [{"action": "view", "label": "Source", "url": it["src"] or it["page"]}]
            if hits:
                acts.append({"action": "view", "label": "Fiche Archè", "url": SITE + r.url(hits[0])})
            send(f"{POLITICAL[it['cat']]} {where}", body, click=click, tags=[], priority=3 if hits else 2, actions=acts)
    if not DRY:
        save_state(state)


def agenda():
    r = B.R("fr")
    paris = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)
    today = paris.date()
    tomorrow = today + dt.timedelta(days=1)
    items = B.calendar_items(r)
    def is_day(x, d):
        return x["key"] == (d.year, d.month, d.day)
    out = []
    for x in items:
        when = "Aujourd'hui" if is_day(x, today) else "Demain" if is_day(x, tomorrow) else None
        if not when and today.day == 1 and x["key"][:2] == (today.year, today.month) and x["key"][2] == 0:
            when = "Ce mois-ci"
        if when:
            out.append((when, x))
    print(f"{len(out)} rappels.")
    for when, x in out:
        first = x["p"].split(". ")[0].rstrip(".") + "." if x["p"] else ""
        send(f"{'🗳️' if x['el'] else '📅'} {when} · {x['name']}", f"{x['h']} ({x['d']})\n{first}".strip(),
             click=SITE + r.url(x["k"]) + "#agenda", priority=4 if (x["el"] or x["hot"]) else 3)


def verify():
    """Le dimanche, jour de vérification : fiches vérifiées il y a 5 à 7 jours (à faire aujourd'hui)
    et fiches de plus de 7 jours (en retard, oubliées le dimanche précédent).
    Mêmes règles que l'onglet « To re-check » de l'espace Archè du SaaS (saas/assets/arche-admin.js)."""
    pages = json.loads((HERE.parent / "verification.json").read_text(encoding="utf-8"))["pages"]
    today = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).date()
    late, soon = [], []
    for p in pages:
        age = (today - dt.date.fromisoformat(p["date"])).days
        name = p["name"][0] + (" (à propos)" if p.get("about") else "")
        if age > 7:
            late.append((age, name))
        elif age >= 5:
            soon.append((age, name))
    late.sort(key=lambda x: (-x[0], B.norm(x[1]))); soon.sort(key=lambda x: (-x[0], B.norm(x[1])))
    click = SITE + "/saas/arche/#recheck"
    if not late and not soon:
        send("✅ Archè · tout est à jour", f"Les {len(pages)} fiches ont été vérifiées il y a moins de 5 jours.", click=click, tags=["white_check_mark"], priority=2)
        return
    def lines(xs, n=12):
        out = [f"• {name} : vérifiée il y a {age} jours" for age, name in xs[:n]]
        return out + ([f"… et {len(xs) - n} autres"] if len(xs) > n else [])
    msg = []
    if late:
        msg += [f"En retard ({len(late)}) :"] + lines(late)
    if soon:
        msg += ([""] if msg else []) + [f"À vérifier aujourd'hui ({len(soon)}) :"] + lines(soon, 8)
    n = len(late) + len(soon)
    title = f"🔎 Archè · {n} fiche{'s' if n > 1 else ''} à vérifier aujourd'hui" + (f", dont {len(late)} en retard" if late else "")
    print(f"{len(late)} en retard, {len(soon)} bientôt.")
    send(title, "\n".join(msg), click=click, tags=["mag"], priority=4 if late else 3)


if __name__ == "__main__":
    mode = next((a for a in sys.argv[1:] if not a.startswith("--")), "news")
    {"news": news, "agenda": agenda, "verify": verify}[mode]()
