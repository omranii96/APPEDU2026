"""Messages prives de @visitedjerba. Ce depot est public : aucun message, nom ou identifiant n'y est jamais enregistre.
  python3 messages.py                                     les nouveaux messages qui attendent une reponse
  python3 messages.py repondre ID_MESSAGE "texte" [--apply]   repond a ce message precis (sans --apply : simulation)
Garde-fous : seulement les messages recus depuis DEBUT et il y a moins de 24 h (regle d'Instagram), seulement si personne n'a repondu depuis, un seul envoi, jamais de lien."""
import json, re, sys
from datetime import datetime, timedelta, timezone
from publish import ACCOUNT, call
DEBUT = datetime(2026, 12, 26, 12, 40, tzinfo=timezone.utc)   # « uniquement les nouveaux messages » (proprietaire, 26/12/2026)
CHAMPS = "id,updated_time,messages.limit(12){id,created_time,from,message,attachments,story,is_unsupported}"
def quand(s): return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")
def attente(C, now):
    """Conversations dont le dernier message vient de l'autre personne, est nouveau, et date de moins de 24 h."""
    R = []
    for c in C:
        M = sorted(c.get("messages", {}).get("data", []), key=lambda m: m["created_time"])
        if not M or M[-1]["from"]["id"] == ACCOUNT or M[-1]["from"].get("username") == "visitedjerba": continue
        if quand(M[-1]["created_time"]) < DEBUT or now - quand(M[-1]["created_time"]) > timedelta(hours=23, minutes=30): continue
        R.append(M)
    return R
def lire():
    r = call(f"{ACCOUNT}/conversations", platform="instagram", fields=CHAMPS, limit=25); return attente(r["data"], datetime.now(timezone.utc))
def refus(texte):
    if not texte.strip(): return "texte vide"
    if len(texte.encode()) > 900: return "texte trop long"
    if re.search(r"https?://|www\.|\[[^\]]*\]", texte): return "lien ou passage à compléter"
def repondre(mid, texte, apply):
    if x := refus(texte): print("ARRÊT :", x); return 1
    M = next((M for M in lire() if M[-1]["id"] == mid), None)
    if not M: print("ARRÊT : ce message n'est plus le dernier, a déjà une réponse, ou n'est pas nouveau"); return 1
    if not apply: print("SIMULATION :", texte); return 0
    call(f"{ACCOUNT}/messages", post=True, recipient=json.dumps({"id": M[-1]["from"]["id"]}), message=json.dumps({"text": texte})); print("ENVOYÉ :", texte); return 0
def main(a):
    if a and a[0] == "repondre": return repondre(a[1], a[2], "--apply" in a[3:])
    L = lire(); print(f"{len(L)} message(s) à traiter")
    for M in L:
        print(f"\n== {M[-1]['from'].get('username')}   ID_MESSAGE {M[-1]['id']}")
        for m in M[-8:]: print("  ", m["created_time"][:16], "nous" if m["from"].get("username") == "visitedjerba" else "eux ", "|", m.get("message") or "(sans texte)", "| pièce jointe" if m.get("attachments") else "", "| répond à une story" if m.get("story") else "")
    return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
