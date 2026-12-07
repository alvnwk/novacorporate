#!/usr/bin/env python3
"""Archè : relève la date de dernière modification de chaque page dans l'historique git.

Écrit arche/updates.json : {"pages": {"/arche/fr/allemagne/": "2026-12-06T19:50:03+01:00", ...}}.
Une page, c'est un dossier qui contient un index.html ; ses fichiers comptent (index.html, données .js,
.json…), sauf ceux des sous-dossiers qui sont eux-mêmes des pages (par exemple about/).
Une simple montée de version des feuilles de style et scripts (?v=18 → ?v=19), refaite sur toutes les pages
à chaque reconstruction, ne compte pas comme une modification : seul le contenu compte.
Écrit aussi arche/updates-diff.json : pour chaque page, le commit de sa dernière modification et le diff
de ses fichiers (lignes retirées en rouge, ajoutées en vert sur la page), limité à MAXL lignes.
La page « Dernières modifications » lit ces fichiers. Lancé par le workflow arche-updates.yml après chaque envoi.
Usage : python3 arche/_build/updates.py
"""
import json, re, subprocess
from pathlib import Path

ARCHE = Path(__file__).resolve().parent.parent
REPO = ARCHE.parent
OUT = ARCHE / "updates.json"
OUT_DIFF = ARCHE / "updates-diff.json"
SKIP = {"arche/updates.json", "arche/updates-diff.json"}
MAXL, MAXC = 200, 600  # lignes de diff par page, caractères par ligne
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
    log = subprocess.run(["git", "log", "-p", "--unified=0", "--format=\x01%H %cI %s", "--no-renames", "--no-color", "--", "arche"],
                         cwd=REPO, capture_output=True, text=True, errors="replace", check=True).stdout
    seen, files = {}, {}  # page -> (sha, date, sujet) ; page -> fichiers modifiés dans ce commit
    commit, cur, plus, minus = None, None, [], []

    def close():
        # un fichier compte s'il a changé autrement que par ?v=, ou s'il est binaire / créé / supprimé sans ligne lisible
        if not cur or cur in SKIP:
            return
        pg = page_of(cur, pages)
        if not pg or (pg in seen and seen[pg][0] != commit[0]):
            return
        if sorted(VER.sub("", x) for x in plus) != sorted(VER.sub("", x) for x in minus) or not (plus or minus):
            seen.setdefault(pg, commit)  # git log va du plus récent au plus ancien
            files.setdefault(pg, []).append(cur)

    for line in log.splitlines():
        if line.startswith("\x01"):
            close(); cur, plus, minus = None, [], []
            sha, date, *subj = line[1:].split(" ", 2)
            commit = (sha, date, subj[0] if subj else "")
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

    out = {"pages": {f"/{k}/": v[1] for k, v in sorted(seen.items())}}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"écrit {OUT.relative_to(REPO)} : {len(seen)} pages")

    diffs = {}
    for pg, (sha, date, subj) in sorted(seen.items()):
        show = subprocess.run(["git", "show", "--format=", "--unified=0", "--no-renames", "--no-color", sha, "--", *files[pg]],
                              cwd=REPO, capture_output=True, text=True, errors="replace", check=True).stdout
        # seules les lignes modifiées, par blocs (@@) ; un bloc qui ne change que ?v= est écarté
        fl, hunk = [], None
        for line in show.splitlines():
            if line.startswith("diff --git "):
                fl.append({"p": line.split(" b/", 1)[1], "h": []})
            elif not fl or line.startswith(("index ", "--- ", "+++ ", "new file", "deleted file", "similarity", "old mode", "new mode", "\\")):
                continue
            elif line.startswith("@@"):
                hunk = [line.split(" @@")[0] + " @@"]
                fl[-1]["h"].append(hunk)
            elif hunk is not None:
                hunk.append(line)
            else:
                fl[-1]["h"].append([line])  # fichier binaire
        n, cut, keep = 0, 0, []
        for f in fl:
            hs = []
            for h in f["h"]:
                body = h[1:]
                if body and sorted(VER.sub("", x[1:]) for x in body if x[:1] == "-") == sorted(VER.sub("", x[1:]) for x in body if x[:1] == "+"):
                    continue
                if n >= MAXL:
                    cut += len(body)
                    continue
                room = MAXL - n
                cut += max(0, len(body) - room)
                hs.append([x if len(x) <= MAXC else x[:MAXC] + " …" for x in h[:1 + room]])
                n += min(len(body), room)
            if hs:
                keep.append({"p": f["p"], "h": hs})
        fl = keep
        diffs[f"/{pg}/"] = {"c": sha, "d": date, "m": subj, "f": fl, "cut": cut}
    OUT_DIFF.write_text(json.dumps(diffs, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"écrit {OUT_DIFF.relative_to(REPO)} : {OUT_DIFF.stat().st_size // 1024} Ko")

if __name__ == "__main__":
    main()
