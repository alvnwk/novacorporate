#!/usr/bin/env python3
"""Archè : relève la date de dernière modification de chaque page dans l'historique git.

Écrit arche/updates.json : {"pages": {"/arche/fr/allemagne/": "2026-12-06T19:50:03+01:00", ...}}.
Une page, c'est un dossier qui contient un index.html ; ses fichiers comptent (index.html, données .js,
.json…), sauf ceux des sous-dossiers qui sont eux-mêmes des pages (par exemple about/).
Une simple montée de version des feuilles de style et scripts (?v=18 → ?v=19), refaite sur toutes les pages
à chaque reconstruction, ne compte pas comme une modification : seul le contenu compte.
La page « Dernières modifications » lit ce fichier. Lancé par le workflow arche-updates.yml après chaque envoi.
Usage : python3 arche/_build/updates.py
"""
import json, re, subprocess
from pathlib import Path

ARCHE = Path(__file__).resolve().parent.parent
REPO = ARCHE.parent
OUT = ARCHE / "updates.json"
SKIP = {"arche/updates.json"}
VER = re.compile(r"\?v=[\w.-]+")


def page_of(rel, pages):
    """Le dossier-page le plus proche qui contient ce fichier (rel : chemin depuis la racine du dépôt)."""
    p = Path(rel).parent
    while str(p) not in (".", ""):
        if str(p) in pages:
            return str(p)
        p = p.parent
    return None


def main():
    pages = {str(f.parent.relative_to(REPO)) for f in ARCHE.rglob("index.html") if "_build" not in f.parts}
    log = subprocess.run(["git", "log", "-p", "--unified=0", "--format=@%cI", "--no-renames", "--no-color", "--", "arche"],
                         cwd=REPO, capture_output=True, text=True, errors="replace", check=True).stdout
    seen, date, cur, plus, minus = {}, None, None, [], []

    def close():
        # un fichier compte s'il a changé autrement que par ?v=, ou s'il est binaire / créé / supprimé sans ligne lisible
        if cur and cur not in SKIP:
            pg = page_of(cur, pages)
            if pg and pg not in seen and (sorted(VER.sub("", x) for x in plus) != sorted(VER.sub("", x) for x in minus) or not (plus or minus)):
                seen[pg] = date  # git log va du plus récent au plus ancien

    for line in log.splitlines():
        if line.startswith("@") and not line.startswith("@@"):
            close(); cur, plus, minus = None, [], []
            date = line[1:]
        elif line.startswith("diff --git "):
            close(); plus, minus = [], []
            cur = line.split(" b/", 1)[1] if " b/" in line else None
        elif line.startswith(("+++ b/", "--- a/", "+++ /dev/null", "--- /dev/null")):
            continue
        elif line.startswith("+"):
            plus.append(line[1:])
        elif line.startswith("-"):
            minus.append(line[1:])
    close()
    out = {"pages": {f"/{k}/": v for k, v in sorted(seen.items())}}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"écrit {OUT.relative_to(REPO)} : {len(seen)} pages")


if __name__ == "__main__":
    main()
