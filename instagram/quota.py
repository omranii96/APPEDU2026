"""Quota de l'application Meta, a lire une fois avant une publication : python3 quota.py (code de sortie 0 = on peut publier, 1 = attendre 10 minutes).
Une seule lecture, aucune donnee du compte. Quota depasse = Instagram refuse tout envoi (code 4), et insister prolonge le blocage (27/12/2026)."""
import json, sys, urllib.error, urllib.request
SEUIL = 90
def quota(ouvre=urllib.request.urlopen):
    try: h = ouvre("https://graph.facebook.com/v26.0/app?fields=id", timeout=30).headers
    except urllib.error.HTTPError as x: h = x.headers
    v = json.loads(h.get("X-App-Usage") or "{}"); return v
if __name__ == "__main__":
    try: v = quota()
    except Exception as x: print("Quota illisible :", type(x).__name__); sys.exit(1)
    print("Quota Meta :", v or "aucun compteur, donc loin de la limite"); sys.exit(1 if v and max(v.values()) >= SEUIL else 0)
