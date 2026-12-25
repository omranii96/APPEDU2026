"""Produit l'annee : images et Reels, a partir de 2027.txt, plans.json et des medias (hors depot).
python3 produire.py images|reels --pool pool.json --videos DOSSIER_COMPTE,DOSSIER_DEPART --dest DOSSIER [--son sons.json] [ID ou MOIS ...]"""
import argparse, json, subprocess, sys
from pathlib import Path
from lire import fiches
ICI = Path(__file__).resolve().parent; V3 = ICI.parent; sys.path.insert(0, str(V3 / "gabarits")); sys.path.insert(0, str(V3 / "montage"))
POS = json.loads((ICI / "cadrages.json").read_text()) if (ICI / "cadrages.json").exists() else {}   # sujet decentre : position de la photo
TERRE = {*range(8, 14), *range(16, 22), 24, 41, *range(72, 81), *range(90, 97), *range(157, 165), 169, 170, *range(187, 205), *range(225, 244), *range(259, 274), 279, 280, *range(312, 318)}   # pas de bruit de mer sur ces plans
ZOOM = {203: dict(boomerang=1), 59: dict(haut=.2, bas=1), 176: dict(haut=.42, bas=.86, x=.12)}
def video(k, V): return str(V[0] / k[1:]) if k[0] == "V" and k[1:].isdigit() else str(V[1] / k)
def reel(f, V, sons):
    P = json.loads((ICI / "plans.json").read_text()); L = []
    for i, s in f["plans"]:
        k, a, b, h, bb = P[i]; o = dict(haut=h, bas=bb) | ZOOM.get(i, {}); d = min(s or 99, b - a); L.append([video(k, V), a, round(a + d, 2), o])
    d = sum(p[2] - p[1] for p in L); m = f["mots"]; w = m.split(" "); mil = (len(w) + 1) // 2
    if len(m) > 13 and len(w) > 2: m = " ".join(w[:mil]) + "<br>" + " ".join(w[mil:]) if len(m) < 27 else "<br>".join(__import__("textwrap").wrap(m, 15, break_long_words=False))
    fin = round(min(d - .1, 3.2), 2); r = dict(id=f["id"], plans=L, cadre=f["cadre"], fond=f["fond"], textes=[["phrase" if f["cadre"] else "titre", m, .15, fin]] if m else [])
    a = sons.get(f["id"]) or (None if TERRE & {i for i, _ in f["plans"]} else sons.get("mer"))
    return r | (dict(ambiance=a, depart=int(f["id"][:4]) * 7 % 24) if a else {})
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("quoi", choices=["images", "reels"]); A.add_argument("ids", nargs="*"); A.add_argument("--pool", required=True); A.add_argument("--videos", default=","); A.add_argument("--dest", required=True); A.add_argument("--son"); A.add_argument("--seule", action="store_true", help="premiere image seulement"); a = A.parse_args()
    F = [f for f in fiches() if not a.ids or any(f["id"].startswith(i) for i in a.ids)]; D = Path(a.dest).resolve(); D.mkdir(parents=True, exist_ok=True)
    if a.quoi == "images":
        pool = json.loads(Path(a.pool).read_text()); L = []
        for f in F:
            if "slides" not in f: continue
            f["slides"] = [s | dict(photo=pool.get(s["photo"], s["photo"])) | (dict(pos=POS[s["photo"]]) if s["photo"] in POS else {}) for s in f["slides"]]; L.append(f)
        j = D / f"_{'-'.join(a.ids) or 'tout'}.json"; j.write_text(json.dumps(L, ensure_ascii=False)); subprocess.run([sys.executable, str(V3 / "gabarits/cadres.py"), str(j), "--photos", str(Path(pool["155"]).parent), "--dest", str(D)], check=True); j.unlink()
    else:
        import montage as M; from concurrent.futures import ThreadPoolExecutor
        V = [Path(x) for x in a.videos.split(",")]; sons = json.loads(Path(a.son).read_text()) if a.son else {}
        L = [reel(f, V, sons) for f in F if "plans" in f]; d = D / f"_t{'-'.join(a.ids)}"; d.mkdir(exist_ok=True); M.textes(L, d)
        with ThreadPoolExecutor(2) as x: list(x.map(lambda m: M.monter(m, Path("/"), D, d), L))
