"""Installe ou met a jour l'automate chez Cloudflare. Sans --apply : controle seulement, rien n'est change.
  python3 automate/installer.py [--actif oui|non] [--apply]      (non par defaut : simulation, aucun envoi)
L'acces Cloudflare est ajoute par le reseau de l'environnement, jamais lu ici. La cle Meta (secret JETON_META) est posee par le proprietaire dans Cloudflare et conservee a chaque mise a jour.
JAMAIS deux envois a la fois : avant --actif oui, arreter messages.py veiller / envois.py pour les guides."""
import argparse, json, subprocess, sys, tempfile
import associer
from pathlib import Path
ICI = Path(__file__).resolve().parent; NOM = "visitdjerba-guides"; FICHIERS = ("worker.mjs", "passage.mjs", "regles.mjs", "textes.mjs", "essai.mjs")
def cf(methode, chemin, corps=None, formulaire=()):
    a = ["curl", "-sS", "-m", "60", "-X", methode, "https://api.cloudflare.com/client/v4" + chemin]
    if corps is not None: a += ["-H", "Content-Type: application/json", "--data", json.dumps(corps)]
    for f in formulaire: a += ["-F", f]
    r = subprocess.run(a, capture_output=True, text=True)
    try: d = json.loads(r.stdout)
    except ValueError: sys.exit(f"ARRÊT : réponse illisible de Cloudflare ({r.returncode})")
    return d.get("success") is True, d.get("result"), [(e.get("code"), e.get("message")) for e in d.get("errors") or []]
def exiger(quoi, r):
    if not r[0]: sys.exit(f"ARRÊT, {quoi} : {r[2]}")
    print("OK :", quoi); return r[1]
def metadonnees(actif, premiere, base):
    m = dict(main_module="worker.mjs", compatibility_date="2026-06-01", keep_bindings=["secret_text"], observability=dict(enabled=False),
             bindings=[dict(type="durable_object_namespace", name="AUTOMATE", class_name="Automate"), dict(type="plain_text", name="ACTIF", text=actif), dict(type="d1", name="DB", id=base)])
    if premiere: m["migrations"] = dict(new_tag="v1", new_sqlite_classes=["Automate"])
    return m
def main():
    p = argparse.ArgumentParser(); p.add_argument("--actif", choices=("oui", "non"), default="non"); p.add_argument("--apply", action="store_true"); o = p.parse_args()
    C = exiger("accès au compte", cf("GET", "/accounts"))
    if len(C) != 1: sys.exit(f"ARRÊT : {len(C)} comptes visibles, un seul attendu")
    b = f"/accounts/{C[0]['id']}/workers"; S = exiger("liste des programmes", cf("GET", b + "/scripts")); premiere = NOM not in [s["id"] for s in S]
    print("Première installation" if premiere else "Mise à jour", "| actif :", o.actif)
    if not o.apply:
        try: print("OK : base D1,", len(associer.lire()), "publication(s) associée(s)")
        except associer.Indisponible as x: print("D1 PAS PRÊTE :", x)
    if not o.apply: return print("Contrôle seulement, rien n'est changé.")
    try: base = associer.base(creer=True)[0]; print("OK : base D1")
    except associer.Indisponible as x: sys.exit(f"ARRÊT, rien n'est changé : {x}")
    m = metadonnees(o.actif, premiere, base)
    with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
        json.dump(m, f); f.flush()
        exiger("programme", cf("PUT", f"{b}/scripts/{NOM}", formulaire=[f"metadata=@{f.name};type=application/json", *(f"{x}=@{ICI / x};filename={x};type=application/javascript+module" for x in FICHIERS)]))
    exiger("passage toutes les 2 minutes", cf("PUT", f"{b}/scripts/{NOM}/schedules", [dict(cron="*/2 * * * *")]))
    d = cf("GET", b + "/subdomain"); d = d[1] if d[0] and d[1] else exiger("adresse", cf("PUT", b + "/subdomain", dict(subdomain="visitdjerba")))
    exiger("page d'état", cf("POST", f"{b}/scripts/{NOM}/subdomain", dict(enabled=True))); print(f"État : https://{NOM}.{d['subdomain']}.workers.dev/")
if __name__ == "__main__": main()
