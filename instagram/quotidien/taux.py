"""Cours de change du jour : devise, achat, vente. Le cours affiche est celui de la banque du milieu (mediane basse) parmi celles qui ont publie a la derniere date.
Une devise sort seulement si au moins quatre banques l'affichent, si l'achat est sous la vente et si les deux encadrent le cours de reference. Sinon sa ligne saute.
Demande du proprietaire, 29/12/2026 : il a l'accord pour reprendre ces cours ; aucune source n'est jamais citee dans les contenus publics."""
import json, re, statistics
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
import sources as Q
Absente = Q.Absente; SITE = "https://www.dinartunisien.com/fr/devise/"; AGE = timedelta(days=4)   # un week-end et un jour ferie
DEVISES = [("eur", "eu", "Euro", "Euro", 1), ("usd", "us", "Dollar américain", "US dollar", 1), ("gbp", "gb", "Livre sterling", "Pound sterling", 1), ("chf", "ch", "Franc suisse", "Swiss franc", 10), ("cad", "ca", "Dollar canadien", "Canadian dollar", 1),
    ("lyd", "ly", "Dinar libyen", "Libyan dinar", 1), ("sar", "sa", "Riyal saoudien", "Saudi riyal", 10), ("aed", "ae", "Dirham des Émirats", "UAE dirham", 10), ("qar", "qa", "Riyal du Qatar", "Qatari riyal", 10), ("kwd", "kw", "Dinar koweïtien", "Kuwaiti dinar", 1), ("sek", "se", "Couronne suédoise", "Swedish krona", 10), ("jpy", "jp", "Yen japonais", "Japanese yen", 1000)]
def cours(brut, code, unite, j):
    """Une page de devise. Rend achat, vente, jour, nombre de banques."""
    i = brut.find("chez les banques</"); r = re.search(r"(\d+)\s*" + code + r"\b.{0,400}?=.{0,300}?(\d+\.\d{3,4})\s*TND", re.sub(r"<[^>]+>|\s+", " ", brut), re.S | re.I)
    if not r or int(r[1]) != unite: raise Absente(f"{code} : unité ou référence illisible")
    ref = float(r[2]); L = []
    for x in re.findall(r"<tr\b.*?</tr>", brut, re.S):
        d = re.search(r'/fr/banque/([a-z0-9-]+)".*?badge[^>]*>\s*(\d{4})-(\d\d)-(\d\d)', x, re.S); v = re.findall(r'text-right[^>]*>\s*(\d+\.\d+)\s*<', x)
        if d and len(v) == 2: L.append((date(int(d[2]), int(d[3]), int(d[4])), d[1], float(v[0]), float(v[1])))
    L = [x for x in {x[1]: x for x in L}.values() if x[2] > 0 and x[3] > x[2]]
    if not L: raise Absente(f"{code} : aucun cours")
    J = sorted({x[0] for x in L if sum(y[0] == x[0] for y in L) >= 4})
    if not J: raise Absente(f"{code} : moins de quatre banques à la même date")
    jour = J[-1]; L = [x for x in L if x[0] == jour]
    if not timedelta(0) <= j - jour <= AGE: raise Absente(f"{code} : cours du {jour:%d/%m}")
    a, v = statistics.median_low(x[2] for x in L), statistics.median_low(x[3] for x in L)
    if not (ref * .93 <= a <= ref * 1.01 and ref * .99 <= v <= ref * 1.07 and a < v): raise Absente(f"{code} : achat {a}, vente {v} loin de la référence {ref}")
    return dict(achat=a, vente=v, jour=jour, banques=len(L))
HISTO = Path(__file__).resolve().parent / "taux-historique.csv"
def tendance(jour, achat, f=None):
    """Compare l'achat de l'euro au dernier jour releve avant celui-ci : (hausse, baisse ou stable, ce jour). Rien si le dernier releve a plus de cinq jours. Sous 0,2 %, il ne bouge pas."""
    f = f or HISTO; H = {}
    if f.exists(): H = {date.fromisoformat(a): float(b) for a, b in (l.split(";") for l in f.read_text("utf-8").split())}
    avant = [d for d in H if jour - timedelta(days=5) <= d < jour]
    if jour not in H: H[jour] = achat; f.write_text("".join(f"{d};{v:.4f}\n" for d, v in sorted(H.items())), "utf-8")
    if not avant: return None
    x = achat / H[max(avant)] - 1; return ("hausse" if x >= .002 else "baisse" if x <= -.002 else "stable"), max(avant)
def tableau(j, lire=None):
    lire = lire or (lambda u: Q.lire(u, **{"User-Agent": "Mozilla/5.0"}).decode("utf-8", "replace")); R = []
    def un(x):
        try: return dict(code=x[0].upper(), drapeau=x[1], nom=x[2], en=x[3], unite=x[4], **cours(lire(SITE + x[0]), x[0], x[4], j))
        except Absente as k: print("  devise sautée :", k)
    with ThreadPoolExecutor(3) as P: R = [r for r in P.map(un, DEVISES) if r]
    if not R or R[0]["code"] != "EUR" or len(R) < 5: raise Absente("moins de cinq devises sûres, ou pas d'euro")
    return [r for r in R if r["jour"] == R[0]["jour"]]   # une seule date sur l'image
RELEVE = Path(__file__).resolve().parent / "donnees" / "taux-releve.json"
def releve(j, f=None):
    """Le tableau complet garde la veille. Rien s'il est absent, illisible, trop vieux ou date du futur."""
    try: R = [{**r, "jour": date.fromisoformat(r["jour"])} for r in json.loads((f or RELEVE).read_text("utf-8"))]
    except (OSError, ValueError, KeyError, TypeError): return None
    return R if len(R) >= 5 and R[0]["code"] == "EUR" and all(timedelta(0) <= j - r["jour"] <= AGE and 0 < r["achat"] < r["vente"] for r in R) else None
def relever(j, f=None, lire=None):
    """Garde le tableau en ligne s'il est complet : les banques effacent les cours de la veille avant que ceux du jour soient publies. Le plus recent reste, puis celui qui compte le plus de banques."""
    f = f or RELEVE; T = (lire or tableau)(j); V = releve(j, f); rang = lambda R: (R[0]["jour"], R[0]["banques"])
    if not V or rang(T) >= rang(V): f.write_text(json.dumps([{**r, "jour": str(r["jour"])} for r in T], ensure_ascii=False, indent=1) + "\n", "utf-8")
    return releve(j, f)
def du_matin(j, f=None, lire=None):
    """Proprietaire, 30/12/2026 : la story reste a 8 h 30, avec les cours de la veille. Le tableau complet le plus recent, avec sa date sur l'image."""
    V = releve(j, f)
    try: T = (lire or tableau)(j)
    except Absente:
        if V: return V
        raise
    return V if V and V[0]["jour"] > T[0]["jour"] else T
if __name__ == "__main__":
    from datetime import datetime
    try: T = relever(datetime.now(Q.TUNIS).date()); print(f"Relevé gardé : cours du {T[0]['jour']:%d/%m}, {len(T)} devises, {T[0]['banques']} banques")
    except Absente as k: print("Pas de relevé :", k)
