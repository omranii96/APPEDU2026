"""Statistiques : ce qui n'est pas connu reste null, et on ne compare que des publications comparables.
  python3 stats.py FICHIER.json"""
import json, re, statistics, sys
from collections import defaultdict
from base import ecrire, json_ou_vide, noter, ouvrir, tous

FORMATS = {"REELS": "reel", "CAROUSEL_ALBUM": "carrousel", "IMAGE": "photo", "STORY": "story", "VIDEO": "vidéo"}


def importer(db, fichier):
    """Accepte la liste de publications de l'API (like_count…) ou nos propres noms de champs. Rend le nombre lu."""
    n = 0
    for d in json_ou_vide(fichier):
        d = {k: v for k, v in d.items() if k in "id platform_post_id timestamp publie_le like_count likes comments_count commentaires media_product_type media_type format reach portee vues temps retention saved enregistrements shares partages profil abonnes_nets desabonnements source periode".split()}
        genre = d.pop("media_product_type", None), d.pop("media_type", None)
        d["format"] = d.get("format") or FORMATS.get(genre[0]) or FORMATS.get(genre[1])
        quand = str(d.get("timestamp") or d.get("publie_le") or "")
        d["periode"] = d.get("periode") or (quand[:7] if re.match(r"\d{4}-\d\d", quand) else None)
        ecrire(db, "performance", d)
        n += 1
    return n


def ratio(a, b):
    return None if a is None or not b else a / b


def interactions(p):
    """Somme des réactions, ou null si l'une des deux de base est inconnue."""
    return None if p["likes"] is None or p["commentaires"] is None else p["likes"] + p["commentaires"]


def comparer(P, mesure=interactions, mini=5):
    """Médiane par groupe (format, période). Sous « mini » valeurs connues, pas de médiane."""
    G = defaultdict(list)
    for p in P:
        if p["format"] and p["periode"]:
            G[p["format"], p["periode"]].append(mesure(p))
    return {k: dict(total=len(v), connus=len(c := [x for x in v if x is not None]), mediane=statistics.median(c) if len(c) >= mini else None) for k, v in sorted(G.items())}


def rang(p, P, mesure=interactions, mini=5):
    """Part des publications du même format et de la même période que celle-ci dépasse, ou null."""
    v = [mesure(x) for x in P if (x["format"], x["periode"]) == (p["format"], p["periode"]) and x["platform_post_id"] != p["platform_post_id"]]
    v, m = [x for x in v if x is not None], mesure(p)
    return None if m is None or None in (p["format"], p["periode"]) or len(v) < mini else sum(m > x for x in v) / len(v)


def derive(periodes):
    """[{desabonnements, qualite}] dans l'ordre. Trois périodes de suite qui se dégradent : revoir la cadence."""
    d = periodes[-3:]
    if len(d) < 3 or any(x.get(k) is None for x in d for k in ("desabonnements", "qualite")):
        return "Pas assez de données pour conclure."
    pire = all(b["desabonnements"] > a["desabonnements"] and b["qualite"] < a["qualite"] for a, b in zip(d, d[1:]))
    return "Les départs montent et la qualité baisse : publie moins et revois les contenus." if pire else "Rien à changer."


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    db = ouvrir()
    print(importer(db, sys.argv[1]), "publications lues.")
    for (f, m), g in comparer(tous(db, "performance")).items():
        print(f"{m}  {f:10} {g['total']:4} publications, médiane j'aime + commentaires : {g['mediane'] if g['mediane'] is not None else 'pas assez de données'}")
