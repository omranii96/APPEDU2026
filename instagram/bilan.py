"""Bilan du compte : python3 bilan.py [--ecrire]   chaque lundi. Ajoute une ligne par publication recente a bilan.csv et dit quoi repeter, quoi arreter.
python3 bilan.py stories   releve les stories en ligne dans stories.csv (Instagram efface leurs chiffres apres 24 h : a lancer deux fois par jour, 11 h 38 et 22 h 23).
Statistiques ouvertes depuis le 30/12/2026 (instagram_manage_insights) : portee, vues, partages, enregistrements. Le champ like_count des stories revient toujours a 0 : ne juger une story que sur sa portee, ses reponses et ses sorties.
Regles : une publication a au moins deux fois la mediane de son format est a decliner sous 10 jours ; un format dont les 5 dernieres sont sous la mediane du compte s'arrete ;
moins de 5 publications = pas de conclusion. Les Reels d'essai sont vus par des non-abonnes : compares entre eux seulement."""
import csv, json, re, statistics as S, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from publier import ICI, TUNIS, journal
from publish import ACCOUNT, call
DEBUT = datetime(2026, 12, 26, tzinfo=timezone.utc)
def score(l, c, e=0, p=0): return l + 3 * c + 4 * e + 5 * p   # commentaire, enregistrement, partage : le partage est ce qui fait connaitre le compte
def mesures(mid, noms, **k):
    """{} si Instagram refuse ou n'a pas encore le chiffre : inconnu, jamais zero."""
    try: return {d["name"]: v for d in call(f"{mid}/insights", metric=noms, **k)["data"] if (v := (d.get("values") or [{}])[0].get("value", (d.get("total_value") or {}).get("value"))) is not None and not (isinstance(v, (int, float)) and v < 0)}   # un -1 de Meta veut dire « pas de chiffre »
    except RuntimeError as x: print("chiffres illisibles", mid, str(x)[:120]); return {}
STORIES = ICI / "stories.csv"
def stories():
    """Garde le releve le plus tardif de chaque story."""
    J = {str(v.get("media")): k for k, v in journal().items()}; C = "date heure id portee vues reponses partages visites sorties releve".split()
    V = {r["date"] + r["heure"] + r["id"]: r for r in csv.DictReader(STORIES.open(encoding="utf-8"), delimiter=";")} if STORIES.exists() else {}; now = datetime.now(TUNIS); n = 0
    for m in call(f"{ACCOUNT}/stories", fields="id,timestamp", limit=100)["data"]:
        x = mesures(m["id"], "reach,views,replies,shares,profile_visits"); t = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TUNIS)
        if "reach" not in x: continue
        try: q = {z["dimension_values"][0]: z["value"] for z in call(f"{m['id']}/insights", metric="navigation", breakdown="story_navigation_action_type")["data"][0]["total_value"]["breakdowns"][0].get("results", [])}
        except (RuntimeError, KeyError, IndexError): q = None
        l = dict(date=f"{t:%Y-%m-%d}", heure=f"{t:%H:%M}", id=J.get(m["id"], "hors calendrier"), portee=x["reach"], vues=x.get("views", ""), reponses=x.get("replies", ""), partages=x.get("shares", ""), visites=x.get("profile_visits", ""), sorties="" if q is None else q.get("tap_exit", 0) + q.get("swipe_forward", 0), releve=f"{now:%Y-%m-%d %H:%M}")
        V[l["date"] + l["heure"] + l["id"]] = l; n += 1
    with STORIES.open("w", encoding="utf-8", newline="") as o: w = csv.DictWriter(o, C, delimiter=";", lineterminator="\n"); w.writeheader(); w.writerows(sorted(V.values(), key=lambda r: (r["date"], r["heure"])))
    print(n, "stories relevées")
def rubrique(i): return re.sub(r"-?\d{4}-\d{2}-\d{2}-?|^(story|jeu)|utile-|-\d{4}$", "", i).strip("-") if not i.startswith("jeu") else "jeu"
def bilan_stories(L, now):
    """Portee mediane par rubrique, sept derniers jours, releves d'au moins 10 h seulement (une story plus jeune n'a pas fini de vivre)."""
    F = {}
    for r in L:
        t = datetime.strptime(r["date"] + " " + r["heure"], "%Y-%m-%d %H:%M"); a = (datetime.strptime(r["releve"], "%Y-%m-%d %H:%M") - t).total_seconds() / 3600
        if a >= 10 and now.replace(tzinfo=None) - t < timedelta(days=8): F.setdefault("reveillon" if "reveillon" in r["id"] else rubrique(r["id"]), []).append(r)
    return {k: (len(G), S.median([int(r["portee"]) for r in G]), sum(int(r["reponses"] or 0) for r in G)) for k, G in F.items()}
def famille(i, produit, essai=True):   # sans mention au journal : un Reel d'avant le 30/12/2026, donc d'essai
    if i.startswith("guide-"): return "guide"
    if i.startswith("midi-"): return "infos du jour"
    if i.startswith("fete-"): return "fete"
    if produit == "REELS": return "reel d'essai" if essai else "reel"
    return {"S": "infographie", "Q": "participatif", "I": "idee", "C": "carrousel photo", "P": "photo"}.get(i[-1:], "autre") if i else "hors calendrier"
def lire(now):
    J = {str(v.get("media")): k for k, v in journal().items()}; K, R, suite = journal(), [], {}
    while True:
        r = call(f"{ACCOUNT}/media", fields="id,timestamp,permalink,media_product_type,like_count,comments_count", limit=50, **suite)
        for m in r["data"]:
            t = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
            if t < max(DEBUT, now - timedelta(days=90)): return R
            i = J.get(m["id"], ""); l, c = m.get("like_count", 0), m.get("comments_count", 0); x = mesures(m["id"], "reach,views,shares,saved" + (",ig_reels_avg_watch_time" if m.get("media_product_type") == "REELS" else ",follows")); e, p = x.get("saved", 0), x.get("shares", 0); t = t.astimezone(TUNIS)
            R.append(dict(date=f"{t:%Y-%m-%d}", heure=f"{t:%H:%M}", id=i, famille=famille(i, m.get("media_product_type"), K.get(i, {}).get("essai", True)), jaime=l, commentaires=c, score=score(l, c, e, p), portee=x.get("reach", ""), vues=x.get("views", ""), partages=x.get("shares", ""), enregistrements=x.get("saved", ""), abonnements=x.get("follows", ""), secondes=round(x["ig_reels_avg_watch_time"] / 1000, 1) if "ig_reels_avg_watch_time" in x else "", age=(now - t).days, lien=m["permalink"]))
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
    if "stories" in sys.argv: return stories()
    now = datetime.now(TUNIS); R = lire(now); X = conseils(R)
    if "--ecrire" in sys.argv:
        C = "date heure id famille jaime commentaires partages enregistrements portee vues abonnements secondes score lien".split(); f = ICI / "bilan.csv"; V = {r["lien"]: r for r in csv.DictReader(f.open(encoding="utf-8"), delimiter=";")} if f.exists() else {}
        V |= {r["lien"]: {k: r[k] for k in C} for r in R}
        with f.open("w", encoding="utf-8", newline="") as o: w = csv.DictWriter(o, C, delimiter=";", lineterminator="\n"); w.writeheader(); w.writerows(sorted(V.values(), key=lambda r: (r["date"], r["heure"])))
    A = [l.split(";") for l in (ICI / "suivi.csv").read_text("utf-8").split()[1:]]
    if len(A) > 1: print("Abonnés :", A[-1][1], "| écart sur", len(A[-8:]) - 1, "jours :", int(A[-1][1]) - int(A[-8:][0][1]))
    x = mesures(ACCOUNT, "reach,shares,saves,total_interactions", period="day", metric_type="total_value", since=int(now.timestamp()) - 7 * 86400, until=int(now.timestamp())); print("Sept jours : portée", x.get("reach", "?"), "| interactions", x.get("total_interactions", "?"), "| partages", x.get("shares", "?"), "| enregistrements", x.get("saves", "?"))
    try:
        q = {z["dimension_values"][0]: z["value"] for z in call(f"{ACCOUNT}/insights", metric="follows_and_unfollows", period="day", metric_type="total_value", breakdown="follow_type", since=int(now.timestamp()) - 7 * 86400, until=int(now.timestamp()))["data"][0]["total_value"]["breakdowns"][0]["results"]}; print("Arrivées", q.get("FOLLOWER", 0), "| départs", q.get("NON_FOLLOWER", 0))
    except (RuntimeError, KeyError, IndexError): print("Arrivées et départs : illisibles")
    print("Médiane du compte :", X["mediane"])
    for f, (n, m) in sorted(X["familles"].items(), key=lambda a: -a[1][1]): print(f"  {f} : {n} publication(s), médiane {m}" + ("" if n >= 5 else " (trop peu pour conclure)"))
    print("À décliner :", ", ".join(X["repeter"]) or "rien"); print("À arrêter :", ", ".join(X["arreter"]) or "rien"); print("Essai 15 h / 21 h :", X["heures"])
    if STORIES.exists():
        print("Stories, portée médiane par rubrique (nombre, portée, réponses) :")
        for k, (n, m, q) in sorted(bilan_stories(list(csv.DictReader(STORIES.open(encoding="utf-8"), delimiter=";")), now).items(), key=lambda a: -a[1][1]): print(f"  {k} : {n}, {m:g}, {q}" + ("" if n >= 5 else " (trop peu pour conclure)"))
if __name__ == "__main__": main()
