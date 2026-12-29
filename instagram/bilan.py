"""Bilan du compte : python3 bilan.py [--ecrire]   chaque lundi. Ajoute une ligne par publication recente a bilan.csv et dit quoi repeter, quoi arreter.
Seuls les « j'aime » et commentaires sont lisibles. Ceux des stories reviennent toujours a 0 alors qu'il y en a (proprietaire, 29/12/2026) : ne jamais juger une story avec ce fichier.
Regles : une publication a au moins deux fois la mediane de son format est a decliner sous 10 jours ; un format dont les 5 dernieres sont sous la mediane du compte s'arrete ;
moins de 5 publications = pas de conclusion. Les Reels d'essai sont vus par des non-abonnes : compares entre eux seulement."""
import csv, json, statistics as S, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from publier import ICI, TUNIS, journal
from publish import ACCOUNT, call
DEBUT = datetime(2026, 12, 26, tzinfo=timezone.utc)
def score(l, c): return l + 3 * c   # un commentaire demande plus d'effort qu'un j'aime
def famille(i, produit):
    if i.startswith("guide-"): return "guide"
    if i.startswith("midi-"): return "infos du jour"
    if i.startswith("fete-"): return "fete"
    if produit == "REELS": return "reel d'essai"
    return {"S": "infographie", "Q": "participatif", "I": "idee", "C": "carrousel photo", "P": "photo"}.get(i[-1:], "autre") if i else "hors calendrier"
def lire(now):
    J = {str(v.get("media")): k for k, v in journal().items()}; R, suite = [], {}
    while True:
        r = call(f"{ACCOUNT}/media", fields="id,timestamp,permalink,media_product_type,like_count,comments_count", limit=50, **suite)
        for m in r["data"]:
            t = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            if t < max(DEBUT, now - timedelta(days=90)): return R
            i = J.get(m["id"], ""); l, c = m.get("like_count", 0), m.get("comments_count", 0); t = t.astimezone(TUNIS)
            R.append(dict(date=f"{t:%Y-%m-%d}", heure=f"{t:%H:%M}", id=i, famille=famille(i, m.get("media_product_type")), jaime=l, commentaires=c, score=score(l, c), age=(now - t).days, lien=m["permalink"]))
        a = r.get("paging", {}).get("cursors", {}).get("after")
        if not a or not r["paging"].get("next"): return R
        suite = {"after": a}
def conseils(R):
    """Publications d'au moins 2 jours seulement : avant, elles n'ont pas fini de vivre."""
    M = [r for r in R if r["age"] >= 2]; F = [r for r in M if r["famille"] != "reel d'essai"]; X = {"mediane": S.median([r["score"] for r in F]) if F else None, "familles": {}, "repeter": [], "arreter": [], "heures": {}}
    for f in sorted({r["famille"] for r in M}):
        G = sorted((r for r in M if r["famille"] == f), key=lambda r: (r["date"], r["heure"])); m = S.median([r["score"] for r in G]); X["familles"][f] = (len(G), m)
        if len(G) < 5: continue
        X["repeter"] += [r["id"] or r["lien"] for r in G if m and r["score"] >= 2 * m]
        if f != "reel d'essai" and all(r["score"] < X["mediane"] for r in G[-5:]): X["arreter"].append(f)
    for h in ("15", "21"):   # essai d'heure du 12 janvier au 31 mars 2027
        G = [r["score"] for r in F if "2027-01-12" <= r["date"] <= "2027-03-31" and h == {"14": "15", "20": "21"}.get(r["heure"][:2], r["heure"][:2]) and datetime.fromisoformat(r["date"]).weekday() not in (4, 6)]
        X["heures"][h] = (len(G), S.median(G) if G else None)
    return X
def main():
    now = datetime.now(TUNIS); R = lire(now); X = conseils(R)
    if "--ecrire" in sys.argv:
        C = "date heure id famille jaime commentaires score lien".split(); f = ICI / "bilan.csv"; V = {r["lien"]: r for r in csv.DictReader(f.open(encoding="utf-8"), delimiter=";")} if f.exists() else {}
        V |= {r["lien"]: {k: r[k] for k in C} for r in R}
        with f.open("w", encoding="utf-8", newline="") as o: w = csv.DictWriter(o, C, delimiter=";", lineterminator="\n"); w.writeheader(); w.writerows(sorted(V.values(), key=lambda r: (r["date"], r["heure"])))
    A = [l.split(";") for l in (ICI / "suivi.csv").read_text("utf-8").split()[1:]]
    if len(A) > 1: print("Abonnés :", A[-1][1], "| écart sur", len(A[-8:]) - 1, "jours :", int(A[-1][1]) - int(A[-8:][0][1]))
    print("Médiane du compte :", X["mediane"])
    for f, (n, m) in sorted(X["familles"].items(), key=lambda a: -a[1][1]): print(f"  {f} : {n} publication(s), médiane {m}" + ("" if n >= 5 else " (trop peu pour conclure)"))
    print("À décliner :", ", ".join(X["repeter"]) or "rien"); print("À arrêter :", ", ".join(X["arreter"]) or "rien"); print("Essai 15 h / 21 h :", X["heures"])
if __name__ == "__main__": main()
