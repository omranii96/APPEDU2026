"""Ecrit cartes.json : traces Natural Earth (domaine public) deja projetes, pour les cartes de idees.py.
python3 cartes.py countries-50m.json countries-10m.json     (paquet npm world-atlas)"""
import json, math, sys
from pathlib import Path
def pays(f):
    T = json.loads(Path(f).read_text()); (sx, sy), (tx, ty) = T["transform"]["scale"], T["transform"]["translate"]; A = []
    for a in T["arcs"]:
        x = y = 0; L = []
        for dx, dy in a: x += dx; y += dy; L.append((x * sx + tx, y * sy + ty))
        A.append(L)
    def anneau(ids):
        L = []
        for i in ids: L += (A[i] if i >= 0 else A[~i][::-1])[bool(L):]
        return L
    return {g["properties"]["name"]: [anneau(r) for p in (g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]) for r in p[:1]] for g in T["objects"]["countries"]["geometries"] if g.get("type")}
def merc(lon, lat): return lon, math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))
def projeter(x0, y0, x1, w):
    a, h = merc(x0, y0); k = w / (x1 - x0); return lambda lon, lat: (round((merc(lon, lat)[0] - a) * k, 1), round((h - merc(lon, lat)[1]) * k, 1))
EUROPE, TUNISIE = (-8.5, 52.6, 19.5, 1080), (7.0, 37.6, 12.3, 560)   # ouest, nord, est, largeur en pixels
def trace(P, q, marge=9e9):
    o = ""
    for r in P:
        L = [q(*p) for p in r]
        if max(x for x, _ in L) < -20 or min(x for x, _ in L) > 1100 or max(y for _, y in L) < -20 or min(y for _, y in L) > marge or len(L) < 4: continue
        o += "M" + "L".join(f"{x:g} {y:g}" for x, y in L) + "Z"
    return o
if __name__ == "__main__":
    W, X = pays(sys.argv[1]), pays(sys.argv[2]); q = projeter(*EUROPE); r = projeter(*TUNISIE)
    J = dict(europe={n: t for n, P in W.items() if n not in ("Russia", "Antarctica", "Fiji") and (t := trace(P, q, 1250))}, tunisie=trace(X["Tunisia"], r))
    J["europe"]["Tunisia"] = trace(X["Tunisia"], q, 1250)
    Path(__file__).with_name("cartes.json").write_text(json.dumps(J, ensure_ascii=False), "utf-8"); print(len(J["europe"]), "pays")
