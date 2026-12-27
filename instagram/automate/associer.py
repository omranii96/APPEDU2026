"""Associe une publication a un guide dans D1 (Cloudflare, offre gratuite) : la legende n'a plus besoin de contenir le mot, tout commentaire vaut le guide.
  python3 automate/associer.py                         la liste
  python3 automate/associer.py ID_PUBLICATION MOT      associe ou corrige
publier.py le fait seul apres chaque publication de guide. L'acces Cloudflare est ajoute par le reseau, jamais lu ici."""
import json, subprocess, sys
from datetime import datetime, timezone
BASE = "visitdjerba-guides"; TABLE = "CREATE TABLE IF NOT EXISTS publications (publication TEXT PRIMARY KEY, guide TEXT NOT NULL, ajoute TEXT NOT NULL)"
class Indisponible(RuntimeError): pass
def cf(methode, chemin, corps=None):
    a = ["curl", "-sS", "-m", "30", "-X", methode, "https://api.cloudflare.com/client/v4" + chemin]
    if corps is not None: a += ["-H", "Content-Type: application/json", "--data", json.dumps(corps)]
    try: d = json.loads(subprocess.run(a, capture_output=True, text=True).stdout)
    except ValueError: raise Indisponible("réponse illisible de Cloudflare") from None
    if d.get("success") is not True: raise Indisponible("D1 : " + "; ".join(f"{e.get('code')} {e.get('message')}" for e in d.get("errors") or []))
    return d["result"]
def base(creer=False):
    C = cf("GET", "/accounts")
    if len(C) != 1: raise Indisponible(f"{len(C)} comptes Cloudflare visibles, un seul attendu")
    b = f"/accounts/{C[0]['id']}/d1/database"; L = [x for x in cf("GET", b) if x["name"] == BASE]
    if not L and not creer: raise Indisponible("la base n'existe pas encore : lance automate/installer.py --apply")
    i = L[0]["uuid"] if L else cf("POST", b, dict(name=BASE))["uuid"]
    if creer: cf("POST", f"{b}/{i}/query", dict(sql=TABLE))
    return i, f"{b}/{i}/query"
def lire(): return {r["publication"]: r["guide"] for r in cf("POST", base()[1], dict(sql="SELECT publication, guide FROM publications"))[0]["results"]}
def associer(publication, guide):
    if not str(publication).isdigit(): raise ValueError("identifiant de publication attendu : des chiffres")
    cf("POST", base()[1], dict(sql="INSERT INTO publications VALUES (?1, ?2, ?3) ON CONFLICT(publication) DO UPDATE SET guide = ?2", params=[str(publication), guide, datetime.now(timezone.utc).isoformat(timespec="seconds")]))
    if lire().get(str(publication)) != guide: raise Indisponible("association non relue")
def cle(mot):
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import envois
    k = "".join(envois.mots(mot))
    if k not in envois.guides(): raise ValueError(f"guide inconnu : {mot}")
    return k
if __name__ == "__main__":
    try:
        if len(sys.argv) == 3: associer(sys.argv[1], cle(sys.argv[2])); print("ASSOCIÉ")
        for p, g in lire().items(): print(p, g)
    except (Indisponible, ValueError) as x: sys.exit(f"ARRÊT : {x}")
