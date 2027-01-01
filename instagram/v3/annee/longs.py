"""Reels longs (propriétaire, 30/12/2026 : « les reels sont TROP courts.. ça passe en story mais jamais en réel »).
Chaque plan dure un nombre entier de temps de la chanson : la coupe tombe toujours sur le rythme.
  python3 longs.py --rushes DOSSIER_DES_VIDEOS --dest DOSSIER [ID ...]
longs.json : plans [video, debut, temps, {haut, bas, x, lent}] ; textes [mots, premier plan, plan de fin] ; temps = secondes de chaque temps de la chanson (musiques.csv)."""
import argparse, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "montage")); import montage as M
COURT, LONG = 30, 180   # secondes : moins de 30, c est une story (propriétaire, 30/12/2026)
def preparer(r):
    P, bornes, n = [], [0], 0
    for v, a, k, *o in r["plans"]:
        n += k; fin = r["temps"][n]; P.append([v, a, round(a + fin - bornes[-1], 3), o[0] if o else {}]); bornes.append(fin)
    if not COURT <= bornes[-1] <= LONG: raise SystemExit(f"{r['id']} : {bornes[-1]:.1f} s, un Reel dure de {COURT} à {LONG} s")
    return dict(id=r["id"], plans=P, textes=[["titre", t, round(bornes[i] + .15, 2), round(bornes[j] - .05, 2)] for t, i, j in r["textes"]])
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--rushes", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    L = [preparer(r) for r in json.loads((ICI / "longs.json").read_text("utf-8")) if not a.ids or r["id"] in a.ids]; D = Path(a.dest).resolve(); d = D / "textes"; d.mkdir(parents=True, exist_ok=True); M.textes(L, d)
    with ThreadPoolExecutor(2) as x: list(x.map(lambda m: M.monter(m, Path(a.rushes).resolve(), D, d), L))
