"""Ajoute les guides de ../fetes/guides a ceux de ce dossier. Ne publie rien, n'envoie rien.
python3 ../fetes/guides/fabriquer.py PHOTOS SORTIE   puis   python3 fusion.py SORTIE MOT [MOT ...]     copie le PDF et les images de ces mots seulement (ceux que le proprietaire a valides), met guides.json a jour avec les dates de programme.csv.
AUSSI : un autre mot qui recoit le meme guide"""
import importlib.util, json, re, shutil, sys
from pathlib import Path
from PIL import Image
from fabrique import ICI, ecrire
def leger(a, b):   # moins de 350 Ko, comme les autres
    im = Image.open(a); q = 88
    while q == 88 or b.stat().st_size >= 350_000: im.save(b, quality=q, optimize=True); q -= 4
def envie(m, s):   # publications validees le 27/12/2026 (« Valider les cinq ») : textes de conversion.txt, images MOT-envie-1..6
    B = {b.split("\n", 1)[0].strip(): b for b in (ICI.parent / "fetes/guides/conversion.txt").read_text("utf-8").split("\n== ")[1:]}
    if m not in B: return {}
    t = B[m].split("\nLégende\n", 1)[1].split("\nCommentaire à épingler\n"); F = [f"{m}-envie-{i}.jpg" for i in range(1, 7)]; assert re.search(rf"Commente {m}$", t[0], re.M) and "emoji" not in B[m] and all((s / "envie" / f).exists() for f in F), m
    return dict(post=F, legende=t[0].strip(), epingle=t[1].strip())
AUSSI = {"FAMILLE": ["ENFANTS"]}   # le guide FAMILLE remplace ENFANTS (proprietaire, 27/12/2026)
def main(sortie, mots):
    s = Path(sortie); f = ICI.parent / "fetes/guides"; sp = importlib.util.spec_from_file_location("contenu_fetes", f / "contenu.py"); T = importlib.util.module_from_spec(sp); sp.loader.exec_module(T)
    X = {g["mot"]: g for g in T.L}; N = json.loads((f / "guides.json").read_text("utf-8")); assert {g["mot"] for g in N} == set(X) and set(mots) <= set(X); N = [g for g in N if g["mot"] in mots]; pris = set(mots) | {a for m in mots for a in AUSSI.get(m, [])}
    for g in N:
        x = X[g["mot"]]; g |= dict(public=x["sous"], lien="", pages=[], origine="fetes", alt=f'{g["titre"]}. {x["sous"]}. Guide Visit Djerba à recevoir en commentant {g["mot"]}.') | ({"aussi": AUSSI[g["mot"]]} if g["mot"] in AUSSI else {}) | envie(g["mot"], s)
        shutil.copy(s / g["pdf"], ICI / "pdf" / g["pdf"]); [leger(s / ("envie" if "-envie-" in i else ".") / i, ICI / "images" / i) for i in g["post"]]
    A = [g for g in json.loads((ICI / "guides.json").read_text("utf-8")) if g["mot"] not in pris]; print(len(ecrire(A + N)), "guides")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2:]) if len(sys.argv) > 2 else sys.exit(__doc__)
