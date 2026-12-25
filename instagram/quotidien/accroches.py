"""Choisit l'accroche d'une publication selon son sujet. Jamais deux fois la meme phrase en 30 jours, ni le meme levier deux fois de suite.
python3 accroches.py plage soir --langue fr -n 5      propose sans rien enregistrer"""
import argparse, hashlib, json
from datetime import date, timedelta
from pathlib import Path
ICI = Path(__file__).parent; JOURNAL = ICI / "donnees" / "accroches-utilisees.json"
SUJETS = {"meteo": ["meteo"], "vols-arrivees": ["vols"], "vols-departs": ["vols"], "pharmacies": [], "restaurant": ["table"], "hotel": ["hotel"], "excursion": ["sortie"], "activite": ["mer", "sortie"], "spot": ["spot"]}
def banque():
    return [dict(zip(("sujet", "levier", "langue", "texte"), l.split("|", 3))) for l in (ICI / "accroches.txt").read_text("utf-8").splitlines() if l and l[0] != "#"]
def journal(): return json.loads(JOURNAL.read_text("utf-8")) if JOURNAL.exists() else []
def choisir(sujets, jour, langue="fr", cle="", n=1, hist=None):
    if not sujets: return []
    hist = journal() if hist is None else hist
    # Rejouer une meme publication doit redonner la meme phrase.
    deja = [h["texte"] for h in hist if h["jour"] == jour.isoformat() and h["cle"] == cle and cle]
    if deja: return deja[:n]
    prises = {h["texte"] for h in hist if abs((jour - date.fromisoformat(h["jour"])).days) < 30}
    dernier = hist[-1]["levier"] if hist else None
    L = [a for a in banque() if a["langue"] == langue and a["texte"] not in prises and a["sujet"] in [*sujets, "tout"]]
    L.sort(key=lambda a: (a["sujet"] == "tout", a["levier"] == dernier, hashlib.md5(f"{jour}{cle}{a['texte']}".encode()).hexdigest()))
    return [a["texte"] for a in L[:n]]
def noter(jour, cle, texte):
    H = journal()
    if not any(h["jour"] == jour.isoformat() and h["cle"] == cle for h in H):
        H.append(dict(jour=jour.isoformat(), cle=cle, texte=texte, levier=next((a["levier"] for a in banque() if a["texte"] == texte), "")))
        JOURNAL.write_text(json.dumps(H, ensure_ascii=False, indent=1), "utf-8")
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("sujets", nargs="+"); a.add_argument("--langue", default="fr"); a.add_argument("-n", type=int, default=5); a = a.parse_args()
    print("\n".join(choisir(a.sujets, date.today(), a.langue, n=a.n)))
