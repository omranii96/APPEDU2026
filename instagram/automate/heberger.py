"""Heberge les guides PDF chez Cloudflare (fichiers statiques : gratuits et illimites), dans un programme SEPARE de l'automate, qui n'est jamais touche.
  python3 automate/heberger.py [--apply]      sans --apply : controle seulement, rien n'est envoye
Adresse stable de chaque guide : https://guides.<adresse du compte>.workers.dev/Visit-Djerba-MOT.pdf. Doc : developers.cloudflare.com/workers/static-assets/direct-upload/"""
import argparse, base64, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
import installer as I
PDF = I.ICI.parent / "guides/pdf"; NOM = "guides"; LIMITE = 25 * 2**20; NOMBRE = 20000   # limites de l'offre gratuite, lues le 29/12/2026
def fichiers(d=PDF):
    F = {}
    for p in sorted(d.rglob("*.pdf")):
        o = p.read_bytes(); k = "/" + p.name
        if k in F: raise ValueError(f"deux guides portent le nom {p.name}")
        if not o.startswith(b"%PDF"): raise ValueError(f"{p.name} n'est pas un PDF")
        if len(o) > LIMITE: raise ValueError(f"{p.name} depasse 25 Mo")
        F[k] = dict(chemin=p, hash=hashlib.sha256(o + b"pdf").hexdigest()[:32], size=len(o))
    if not F or len(F) > NOMBRE: raise ValueError(f"{len(F)} guides")
    return F
def manifeste(F): return {k: dict(hash=v["hash"], size=v["size"]) for k, v in F.items()}
def envoyer(base, jeton, paquet, H):
    with tempfile.TemporaryDirectory() as t:
        a = []
        for h in paquet: Path(t, h).write_bytes(base64.b64encode(H[h].read_bytes())); a += ["-F", f"{h}=@{t}/{h};filename={h};type=application/pdf"]
        c = Path(t, "entete"); c.touch(0o600); c.write_text(f"Authorization: Bearer {jeton}")   # jeton d'une heure, jamais affiche ni en argument
        r = subprocess.run(["curl", "-sS", "-m", "300", "-X", "POST", "-H", f"@{c}", f"https://api.cloudflare.com/client/v4{base}/assets/upload?base64=true", *a], capture_output=True, text=True)
    try: d = json.loads(r.stdout)
    except ValueError: sys.exit(f"ARRÊT : réponse illisible de Cloudflare ({r.returncode})")
    if d.get("success") is not True: sys.exit(f"ARRÊT, envoi des PDF : {[(e.get('code'), e.get('message')) for e in d.get('errors') or []]}")
    return (d.get("result") or {}).get("jwt")
def main():
    p = argparse.ArgumentParser(); p.add_argument("--apply", action="store_true"); o = p.parse_args(); F = fichiers()
    print(f"{len(F)} guides, {sum(v['size'] for v in F.values()) / 2**20:.0f} Mo, le plus lourd {max(v['size'] for v in F.values()) / 2**20:.1f} Mo")
    if not o.apply: return print("Contrôle seulement, rien n'est envoyé.")
    C = I.exiger("accès au compte", I.cf("GET", "/accounts"))
    if len(C) != 1: sys.exit(f"ARRÊT : {len(C)} comptes visibles, un seul attendu")
    b = f"/accounts/{C[0]['id']}/workers"; d = I.exiger("adresse", I.cf("GET", b + "/subdomain"))["subdomain"]
    if "djerba" not in d: sys.exit("ARRÊT : l'adresse du compte n'est pas encore celle de la marque, aucun PDF envoyé")   # l'ancienne contient un nom de personne
    s = I.exiger("liste des guides", I.cf("POST", f"{b}/scripts/{NOM}/assets-upload-session", dict(manifest=manifeste(F)))); fin = s["jwt"] if not s.get("buckets") else None
    H = {v["hash"]: v["chemin"] for v in F.values()}
    for n, q in enumerate(s.get("buckets") or [], 1): fin = envoyer(b, s["jwt"], q, H) or fin; print(f"OK : paquet {n}/{len(s['buckets'])}")
    if not fin: sys.exit("ARRÊT : Cloudflare n'a pas confirmé l'envoi, rien n'est mis en ligne")
    with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
        json.dump(dict(compatibility_date="2026-06-01", assets=dict(jwt=fin)), f); f.flush()
        I.exiger("mise en ligne", I.cf("PUT", f"{b}/scripts/{NOM}", formulaire=[f"metadata=@{f.name};type=application/json"]))
    I.exiger("adresse publique", I.cf("POST", f"{b}/scripts/{NOM}/subdomain", dict(enabled=True))); print(f"Guides : https://{NOM}.{d}.workers.dev/")
if __name__ == "__main__": main()
