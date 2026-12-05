#!/usr/bin/env python3
"""Archè : régénère arche/france/elus.js à partir de l'open data officiel.

- Députés : data.assemblee-nationale.fr (liste des députés en exercice + acteurs/organes
  pour le parti de rattachement, le sexe et l'année de naissance).
- Sénateurs : data.senat.fr (ODSEN_GENERAL.csv). Partis : déclarations de rattachement
  publiées par le Sénat, recopiées dans _build/senat_partis.json (à mettre à jour chaque année).

Bibliothèque standard uniquement. Lancé chaque semaine par .github/workflows/arche-elus.yml.
Usage : python3 arche/_build/update_elus.py
"""
import csv, io, json, re, sys, unicodedata, urllib.request, zipfile, datetime, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "france" / "elus.js"
UA = {"User-Agent": "ArcheNovaCivic/1.0 (+https://novacorporate.eu/arche/)"}
AN_CSV = "https://data.assemblee-nationale.fr/static/openData/repository/17/amo/deputes_actifs_csv_opendata/liste_deputes_libre_office.csv"
AN_AMO = "https://data.assemblee-nationale.fr/static/openData/repository/17/amo/deputes_actifs_mandats_actifs_organes/AMO10_deputes_actifs_mandats_actifs_organes.json.zip"
SE_CSV = "https://data.senat.fr/data/senateurs/ODSEN_GENERAL.csv"
SE_GROUPS = {"Les Républicains": "LR", "UCI": "UC", "Les Indépendants": "RTLI"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def slug(x):
    x = unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", x).strip("_")


def year(s):
    m = re.search(r"(\d{4})", s or "")
    return int(m.group(1)) if m else None


def deputes():
    rows = list(csv.DictReader(io.StringIO(get(AN_CSV).decode("utf-8"))))
    z = zipfile.ZipFile(io.BytesIO(get(AN_AMO)))
    org, info = {}, {}
    for n in z.namelist():
        if n.startswith("json/organe/") and n.endswith(".json"):
            o = json.loads(z.read(n))["organe"]; org[o["uid"]] = o.get("libelle", "")
    for n in z.namelist():
        if n.startswith("json/acteur/") and n.endswith(".json"):
            a = json.loads(z.read(n))["acteur"]; uid = a["uid"]["#text"][2:]
            ec = a.get("etatCivil", {})
            civ = (ec.get("ident") or {}).get("civ", "")
            born = year((ec.get("infoNaissance") or {}).get("dateNais"))
            ms = a["mandats"]["mandat"]; ms = ms if isinstance(ms, list) else [ms]
            par = [m for m in ms if m.get("typeOrgane") == "PARPOL" and not m.get("dateFin")]
            party = org.get(par[0]["organes"]["organeRef"], "") if par else ""
            if party == "Non rattaché(s)": party = "Aucun parti"
            dep = [m for m in ms if m.get("typeOrgane") == "ASSEMBLEE" and not m.get("dateFin")]
            since = (dep[0].get("mandature") or {}).get("datePriseFonction") or dep[0].get("dateDebut") if dep else None
            info[uid] = (party, "F" if civ.startswith("Mme") else "M", born, since)
    an = collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: (r["Nom"].lower(), r["Prénom"])):
        g = r["Groupe politique (abrégé)"].replace("Dem", "DEM")
        party, sex, born, since = info.get(r["identifiant"], ("", "", None, None))
        an[g].append([f'{r["Prénom"]} {r["Nom"]}', r["Département"], int(r["Numéro de circonscription"] or 0),
                      r["identifiant"], party, sex, born, since])
    return an, sum(len(v) for v in an.values())


def senateurs():
    raw = get(SE_CSV).decode("latin-1")
    lines = [l for l in raw.splitlines() if not l.startswith("%")]
    rows = [r for r in csv.DictReader(io.StringIO("\n".join(lines))) if r["État"] == "ACTIF"]
    partis = json.loads((Path(__file__).parent / "senat_partis.json").read_text(encoding="utf-8"))
    se = collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: (r["Nom usuel"].lower(), r["Prénom usuel"])):
        s = f'{slug(r["Nom usuel"])}_{slug(r["Prénom usuel"])}{r["Matricule"].lower()}'
        se[SE_GROUPS.get(r["Groupe politique"], r["Groupe politique"])].append(
            [f'{r["Prénom usuel"]} {r["Nom usuel"]}', r["Circonscription"], s, partis.get(s, ""),
             "F" if r["Qualité"].startswith("Mme") else "M", year(r["Date naissance"])])
    return se, sum(len(v) for v in se.values())


def main():
    an, nan = deputes()
    se, nse = senateurs()
    if nan < 500 or nse < 300:
        sys.exit(f"Données incomplètes ({nan} députés, {nse} sénateurs) : fichier non modifié.")
    today = datetime.date.today().isoformat()
    js = ("/* Archè : élus en fonction. Généré par arche/_build/update_elus.py le " + today + ".\n"
          "   Députés : data.assemblee-nationale.fr. Sénateurs : data.senat.fr ; partis : déclarations de rattachement (senat.fr).\n"
          "   Députés : [nom, département, circonscription, identifiant, parti, sexe, année de naissance, début du mandat].\n"
          "   Sénateurs : [nom, circonscription, fiche, parti, sexe, année de naissance]. */\n"
          "window.ELUS=" + json.dumps({"date": today, "an": an, "se": se}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    strip = lambda t: re.sub(r'(le \d{4}-\d{2}-\d{2}|"date":"[^"]+")', "", t)
    if strip(old) == strip(js):
        print("Aucun changement."); return
    OUT.write_text(js, encoding="utf-8")
    print(f"elus.js mis à jour : {nan} députés, {nse} sénateurs.")


if __name__ == "__main__":
    main()
