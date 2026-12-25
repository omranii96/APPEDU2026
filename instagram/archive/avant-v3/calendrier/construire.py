"""Construit le calendrier du 27 decembre 2026 au 31 decembre 2028 : mardi carrousel, jeudi Reel, dimanche post.
python3 construire.py   ->  calendrier.json et calendrier-2026-2028.xlsx. Ne publie rien."""
import json, random, re, sys
from collections import Counter
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path
ICI = Path(__file__).parent; sys.path.insert(0, str(ICI.parent / "quotidien"))
import publications as B, redaction as RD
DEB, FIN = date(2026, 12, 27), date(2028, 12, 31); NOM = {"C": "Carrousel", "R": "Reel", "P": "Post"}; JOUR = {"C": 1, "R": 3, "P": 6}
RAMADAN = [(date(2027, 2, 8), date(2027, 3, 9)), (date(2028, 1, 28), date(2028, 2, 25))]
PRETS = {"C": "ajim grands-parents vrai-faux sous-terre pluie jarres premiere-fois potiers djerbahood lexique defi avion journee devine".split(), "P": "hiver-tn marche gratuit bientot".split(), "R": []}
# Titres qui parlent d'un moment precis : mois ou ils ont du sens.
MOIS = {"En septembre, on": {9}, "La mer en janvier": {1}, "Djerba en janvier": {12, 1}, "Septembre à Djerba": {9}, "Octobre :": {10}, "La mer est à qui en octobre": {10}, "Le pont de mai": {4},
    "Tu poses quels jours en mai": {3, 4}, "Ce qui pousse dans un jardin djerbien en avril": {4}, "Tu réserves l’été": {3, 4, 5}, "La rentrée à l’école": {9}, "Novembre à Djerba": {10, 11}, "Il ferme son parasol": {10, 11},
    "La Toussaint": {9, 10}, "Les dattes": {10, 11}, "Dattes au petit": {10, 11}, "Première soupe": {10, 11}, "On remet un pull": {10, 11}, "La mer est plus froide": {10, 11}, "Le retour au calme": {9, 10}, "La récolte des olives": {11, 12},
    "Un kilo de clém": {12, 1}, "Le citron, l’orange": {12, 1}, "Premier coup de soleil": {4, 5}, "Tout le monde est reparti": {9}, "La valise d’été": {6, 7}, "Les figues de Barbarie": {7, 8}, "Quand la famille de France": {7}}
def mois(t): return next((m for d, m in MOIS.items() if t.startswith(d)), None)
def ranger(L):
    """Echange les idees tombees au mauvais mois avec une idee libre du meme format."""
    for x in L:
        m = mois(x["titre"])
        if not m or int(x["date"][5:7]) in m or x["etat"] != "À tourner" or x.get("rdv"): continue
        V = [y for y in L if y["format"] == x["format"] and int(y["date"][5:7]) in m and y["etat"] == "À tourner" and not y.get("rdv") and not mois(y["titre"]) and (y["s"] == "." or y["s"] == saison(date.fromisoformat(x["date"]))) and (y["date"] > "2027-03" )]
        if not V: print("  pas de place :", x["titre"]); continue
        y = min(V, key=lambda v: abs(date.fromisoformat(v["date"]) - date.fromisoformat(x["date"]))); x["date"], y["date"] = y["date"], x["date"]
    return sorted(L, key=lambda x: x["date"])
def lignes(f): return [l.split("|") for l in (ICI / f).read_text("utf-8").splitlines() if l.strip()]
def saison(d):
    if any(a <= d <= b for a, b in RAMADAN): return "r"
    return "hhpppeeeaaah"[d.month - 1]
def melange(L, graine):
    """Ordre stable, sans deux idees de la meme famille proches ; les episodes d'une serie restent dans l'ordre."""
    random.Random(graine).shuffle(L); R = []; fam = lambda x: " ".join(RD.norme(x["titre"]).split()[:2])
    while L:
        rec = [fam(r) for r in R[-9:]]; k = next((i for i, x in enumerate(L) if fam(x) not in rec), 0); R.append(L.pop(k))
    for debut in ("« Mon Djerba", "Commentaire du mois", "Photo mystère", "Le mot du jour", "La photo d"):
        ix = [i for i, x in enumerate(R) if x["titre"].startswith(debut)]
        for i, x in zip(ix, sorted((R[i] for i in ix), key=lambda x: x["rang"])): R[i] = x
    fin = [x for x in R if x["titre"].startswith("Un an ici")]; return [x for x in R if x not in fin] + fin
def construire():
    PUB = {p["id"]: p for p in B.lire()}; reels = json.loads((ICI.parent / "video" / "reels.json").read_text("utf-8")) if (ICI.parent / "video" / "reels.json").exists() else []
    cal, fixes = {}, lignes("dates.txt")
    hors = lambda x: date.fromisoformat(x[0]).weekday() != JOUR[x[1]]; fixes.sort(key=hors)  # les dates deja sur le bon jour d'abord
    slots = {k: [DEB + timedelta(n) for n in range((FIN - DEB).days + 1) if (DEB + timedelta(n)).weekday() == j] for k, j in JOUR.items()}
    def pose(d, k, **x): cal.setdefault(d, []).append(dict(date=str(d), format=NOM[k], **x))
    for ds, k, t, c, b, n in fixes:
        d = date.fromisoformat(ds); s = min(slots[k], key=lambda x: abs(x - d)); assert abs((s - d).days) < 7, ds; slots[k].remove(s)
        pose(d, k, titre=t, contenu=c, besoin=b, etat="À tourner", note=n, rdv=True)
    d = date(2027, 4, 25); slots["P"].remove(d); pose(d, "P", titre=PUB["semaine"]["slides"][0]["t"], contenu=PUB["semaine"]["concept"], besoin="Rien, c’est prêt", etat="Prêt, à valider", note="", ref="semaine")
    for k, f in (("C", "idees-carrousels.txt"), ("R", "idees-reels.txt"), ("P", "idees-posts.txt")):
        pool = {}
        for i, (s, t, c, b) in enumerate(lignes(f)): pool.setdefault(s[-1], []).append(dict(titre=t, contenu=c, besoin=b, rang=i, s=s[-1], note="Fait à sourcer avant de publier" if s[0] == "!" else ""))
        pool = {s: melange(L, i + 7) for i, (s, L) in enumerate(pool.items())}
        pr = [dict(titre=next((s["t"] for s in PUB[i]["slides"] if s.get("t")), PUB[i]["legende"].split("\n")[0]), contenu=PUB[i]["concept"], besoin="Rien, c’est prêt", etat="Prêt, à valider", note="", ref=i) for i in PRETS[k]]
        if k == "R": pr = [dict(titre=r["titre"], contenu=r["resume"], besoin="Musique à choisir dans Instagram", etat="Prêt, à valider", note="", ref=r["id"]) for r in reels]
        q = {s: Counter() for s in pool}; nb = {s: 2 if s != "h" else 3 for s in pool}; tot = {s: len(L) for s, L in pool.items()}; alt = 0
        for d in slots[k]:
            if pr: pose(d, k, **pr.pop(0)); continue
            s = saison(d); inst = (d.year, s) if s != "h" else (d.year + (d.month == 12), s); alt += 1
            if pool.get(s) and s != "." and (d.year == 2028 and s != "h" or q[s][inst] < -(-tot[s] // nb[s])) and (s == "r" or alt % 2): x = pool[s].pop(0); q[s][inst] += 1
            elif pool["."]: x = pool["."].pop(0)
            else: x = next((pool[z].pop(0) for z in (s,) if pool.get(z)), None)
            if not x: print("manque", k, d); continue
            pose(d, k, etat="À tourner", **{a: b for a, b in x.items() if a != "rang"})
        rest = {s: len(L) for s, L in pool.items() if L}
        if rest: print("idées en réserve", NOM[k], rest, [x["titre"] for L in pool.values() for x in L])
    return ranger([x for d in sorted(cal) for x in cal[d]])
def controler(C):
    E = []; N = [RD.norme(x["titre"]) or x["titre"] for x in C]
    for i, x in enumerate(C):
        for r in RD.REFUSEES:
            if SequenceMatcher(None, N[i], RD.norme(r)).ratio() > .72: E.append(f"proche d’une phrase refusée : {x['titre']}")
        for m, nom in RD.MOTIFS:
            if re.search(m, x["titre"], re.I): E.append(f"{nom} : {x['titre']}")
        for j in range(i):
            if C[j]["format"] == x["format"] or N[j] == N[i]:
                if SequenceMatcher(None, N[i], N[j]).ratio() > .88 and not x.get("ref"): E.append(f"trop proches : {x['titre']} / {C[j]['titre']}")
    for x in C:
        m = mois(x["titre"])
        if m and int(x["date"][5:7]) not in m: E.append(f"mauvais mois : {x['date']} {x['titre']}")
        if x.get("s") not in (None, ".") and x["s"] != saison(date.fromisoformat(x["date"])): E.append(f"hors saison : {x['date']} {x['titre']}")
    if any(date.fromisoformat(b["date"]) - date.fromisoformat(a["date"]) > timedelta(5) for a, b in zip(C, C[1:])): E.append("trou de plus de 5 jours")
    return E
if __name__ == "__main__":
    C = construire(); E = controler(C); (ICI / "calendrier.json").write_text(json.dumps(C, ensure_ascii=False, indent=0), "utf-8")
    print(len(C), Counter(x["format"] for x in C), Counter(x["etat"] for x in C)); print("\n".join(E) or "contrôle : rien à signaler"); sys.exit(bool(E))
