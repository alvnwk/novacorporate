#!/usr/bin/env python3
"""Archè : prépare le fond de carte du monde (worldmap.json) à partir de world-atlas.

Source : world-atlas 2.0.2, countries-50m.json (Natural Earth, domaine public).
Usage : python3 arche/_build/mapgen.py chemin/vers/countries-50m.json
Le résultat (worldmap.json, à côté de ce script) est lu par build.py : projection Equal Earth,
contours simplifiés, Antarctique retirée. À relancer seulement si l'on change de fond de carte.
"""
import json, math, sys
from pathlib import Path

W = 1000.0
LAT_MIN = -58.0  # sous la Terre de Feu : l'Antarctique est retirée


def equal_earth(lon, lat):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    M = math.sqrt(3) / 2
    p = math.asin(M * math.sin(math.radians(lat)))
    p2 = p * p
    p6 = p2 * p2 * p2
    x = math.radians(lon) * math.cos(p) / (M * (A1 + 3 * A2 * p2 + p6 * (7 * A3 + 9 * A4 * p2)))
    y = p * (A1 + A2 * p2 + p6 * (A3 + A4 * p2))
    return x, y


XMAX = equal_earth(180, 0)[0]
YMAX = equal_earth(0, 90)[1]
S = (W / 2) / XMAX
TOP = equal_earth(0, 84)[1]
BOT = equal_earth(0, LAT_MIN)[1]
H = round((TOP - BOT) * S, 1)


def proj(lon, lat):
    x, y = equal_earth(lon, lat)
    return (x + XMAX) * S, (TOP - y) * S


def dp(pts, tol):
    """Douglas-Peucker."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dx * (ay - py) - dy * (ax - px)) / n if (dx or dy) else math.hypot(px - ax, py - ay)
            if d > best:
                best, bi = d, i
        if best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


def main(src):
    topo = json.loads(Path(src).read_text(encoding="utf-8"))
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx; y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(idx):
        out = []
        for i in idx:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out += a if not out else a[1:]
        return out

    def inside(pt, r):
        x, y = pt; c = False
        for i in range(len(r)):
            x1, y1 = r[i]; x2, y2 = r[i - 1]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c

    def merge(rings):
        """Fusionne des anneaux d'arcs : les arcs communs disparaissent, le reste est recousu."""
        refs = [i for r in rings for i in r]
        cnt = {}
        for i in refs:
            k = i if i >= 0 else ~i
            cnt[k] = cnt.get(k, 0) + 1
        left = [i for i in refs if cnt[i if i >= 0 else ~i] == 1]
        def ends(i):
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            return a[0], a[-1]
        out, used = [], set()
        for j, i in enumerate(left):
            if j in used:
                continue
            cur, used = [i], used | {j}
            start, end = ends(i)
            while end != start:
                nxt = next((m for m, k in enumerate(left) if m not in used and ends(k)[0] == end), None)
                if nxt is None:
                    break
                used.add(nxt); cur.append(left[nxt]); end = ends(left[nxt])[1]
            out.append(cur)
        return out

    geoms = {}
    for g in topo["objects"]["countries"]["geometries"]:
        name = g.get("properties", {}).get("name", "")
        polys = g["arcs"] if g["type"] == "MultiPolygon" else ([g["arcs"]] if g["type"] == "Polygon" else [])
        geoms[name] = {"id": g.get("id"), "rings": [r for poly in polys for r in poly], "polys": polys}
    # Frontières internationalement reconnues (ONU) : la Crimée avec l'Ukraine,
    # Chypre du Nord avec Chypre, le Somaliland avec la Somalie.
    ru = geoms["Russia"]
    crimea = [poly for poly in ru["polys"] if inside((34.1, 45.0), ring(poly[0]))]
    assert len(crimea) == 1, "Crimée introuvable"
    ru["polys"] = [poly for poly in ru["polys"] if poly is not crimea[0]]
    ru["rings"] = [r for poly in ru["polys"] for r in poly]
    for into, extra in (("Ukraine", crimea[0]), ("Cyprus", geoms.pop("N. Cyprus")["rings"]), ("Somalia", geoms.pop("Somaliland")["rings"])):
        geoms[into]["rings"] = merge(geoms[into]["rings"] + list(extra))

    out = []
    for name, g in geoms.items():
        d = []
        for r in g["rings"]:
                ll = ring(r)
                if max(p[1] for p in ll) < LAT_MIN:
                    continue
                full = [proj(lon, max(lat, LAT_MIN)) for lon, lat in ll]
                # un contour qui franchit l'antiméridien est coupé au bord de la carte
                runs, cur = [], [full[0]]
                for q in full[1:]:
                    if abs(q[0] - cur[-1][0]) > W / 3:
                        runs.append(cur); cur = []
                    cur.append(q)
                runs.append(cur)
                if len(runs) > 1:
                    runs[0] = runs.pop() + runs[0]
                for pts in runs:
                    pts = dp(pts, 0.28)
                    if len(pts) < 4:
                        continue
                    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                    if (max(xs) - min(xs)) < 0.9 and (max(ys) - min(ys)) < 0.9:
                        continue
                    s = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
                    d.append(s.replace(".0 ", " ").replace(".0L", "L").replace(".0Z", "Z"))
        if d:
            out.append({"n": name, "id": g["id"], "d": "".join(d)})
    res = {"w": W, "h": H, "src": "world-atlas 2.0.2, countries-50m (Natural Earth, public domain)", "countries": out}
    (Path(__file__).resolve().parent / "worldmap.json").write_text(json.dumps(res, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(out), "pays ; hauteur", H)


def point(lon, lat):
    """Coordonnées SVG d'un point (pour les micro-États)."""
    return proj(lon, lat)


if __name__ == "__main__":
    main(sys.argv[1])
