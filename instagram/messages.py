"""Messages prives de @visitedjerba. Ce depot est public : aucun message, nom ou identifiant n'y est jamais enregistre.
  python3 messages.py                                     les nouveaux messages qui attendent une reponse
  python3 messages.py veiller [MINUTES]                   envoie les guides demandes (voir envois.py), et s'arrete des qu'un autre message pas encore vu arrive (115 min au plus)
  python3 messages.py repondre ID_MESSAGE "texte" [--apply]   repond a ce message precis (sans --apply : simulation) ; --long seulement si la question demande vraiment une reponse detaillee
Garde-fous : seulement les messages recus depuis DEBUT et il y a moins de 24 h (regle d'Instagram), seulement si personne n'a repondu depuis, un seul envoi, jamais de lien."""
import json, re, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from publish import ACCOUNT, call
DEBUT = datetime(2026, 12, 26, 12, 40, tzinfo=timezone.utc)   # « uniquement les nouveaux messages » (proprietaire, 26/12/2026)
VUS = Path.home() / ".visitdjerba-messages-vus"   # hors du depot : identifiants deja montres, pour ne pas reveiller deux fois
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
    """Jusqu'a 100 conversations actives depuis 24 h : les envois de guides ne doivent pas cacher un message plus ancien."""
    now, C, suite = datetime.now(timezone.utc), [], {}
    for _ in range(4):
        r = call(f"{ACCOUNT}/conversations", platform="instagram", fields=CHAMPS, limit=25, **suite); D = r["data"]; C += D; a = r.get("paging", {}).get("cursors", {}).get("after")
        if not D or not a or not r["paging"].get("next") or not D[-1].get("updated_time") or now - quand(D[-1]["updated_time"]) > timedelta(hours=24): break
        suite = {"after": a}
    return attente(C, now)
def refus(texte):
    if not texte.strip(): return "texte vide"
    if len(texte.encode()) > 900: return "texte trop long"
    if re.search(r"https?://|www\.|\[[^\]]*\]", texte): return "lien ou passage à compléter"
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
CLICHES = ("n'hésite", "bon séjour", "bon voyage", "belle journée", "bonne journée", "je reste à ta disposition", "à votre disposition", "ravi de", "excellente question", "si tu as d'autres questions", "autre chose")
def ton(texte, M=(), long=False):
    """Ce qui fait robot (regles du proprietaire, 27/12/2026) : trop long, formule toute faite, emoji a chaque fois, repetition de ce qu'on a deja ecrit."""
    t = texte.lower().replace("’", "'"); nous = [(m.get("message") or "").lower().replace("’", "'") for m in M if m["from"]["id"] == ACCOUNT or m["from"].get("username") == "visitedjerba"]; R = []
    if not long and (len(texte) > 220 or len(re.findall(r"[.!?…]+(?=\s|$)", texte)) > 3): R.append("trop long, 1 à 3 phrases courtes")
    if texte.count("!") > 1 or re.search(r"[—;]|!!|\*|\n\s*[-•]", texte): R.append("ponctuation trop soignée")
    if len(EMOJI.findall(texte)) > 1: R.append("un seul emoji au plus")
    R += [f"formule toute faite : {c}" for c in CLICHES if c in t]
    if re.search(r"\b(source|selon|d'après|site officiel|trouvé sur)\b", t): R.append("ne cite pas les sources")
    seul = not EMOJI.sub("", texte).strip("\ufe0f \u200d")
    if not seul and len(nous) > 1 and EMOJI.search(texte) and all(EMOJI.search(x) for x in nous[-2:]): R.append("pas d'emoji cette fois, les deux derniers messages en ont déjà")
    if nous and (d := re.findall(r"\w+", t)[:2]) and len(d) == 2 and any(re.findall(r"\w+", x)[:2] == d for x in nous[-4:]): R.append("même début qu'un message déjà envoyé")
    if any(x.startswith(("salut", "bonjour", "coucou", "hello", "aslema")) for x in nous) and t.startswith(("salut", "bonjour", "coucou", "hello", "aslema")): R.append("déjà salué dans cette conversation")
    return R
def repondre(mid, texte, apply, long=False):
    if x := refus(texte): print("ARRÊT :", x); return 1
    M = next((M for M in lire() if M[-1]["id"] == mid), None)
    if not M: print("ARRÊT : ce message n'est plus le dernier, a déjà une réponse, ou n'est pas nouveau"); return 1
    if R := ton(texte, M, long): print("ARRÊT, à réécrire plus simplement :", " / ".join(R)); return 1
    if not apply: print("SIMULATION :", texte); return 0
    call(f"{ACCOUNT}/messages", post=True, recipient=json.dumps({"id": M[-1]["from"]["id"]}), message=json.dumps({"text": texte})); print("ENVOYÉ :", texte); return 0
def neufs(L, vus): return [M for M in L if M[-1]["id"] not in vus]
def veiller(minutes=115, pause=40):
    import envois
    fin = time.monotonic() + minutes * 60; pannes = tour = 0; vus = {}
    while time.monotonic() < fin:
        try:
            if tour % 3 == 0 and envois.passage(True, vus=vus, quoi=("commentaires",)): print("VEILLE ARRÊTÉE : limite ou accès Instagram"); return 1   # les commentaires toutes les 2 min
            deja = VUS.read_text().split() if VUS.exists() else []
            if neufs(lire(), deja):
                time.sleep(15)   # laisse finir une rafale de messages
                if envois.passage(True, quoi=("messages",)): print("VEILLE ARRÊTÉE : limite ou accès Instagram"); return 1
                if neufs(L := lire(), deja): montrer(L); return 0
            pannes = 0
        except Exception as x:
            pannes += 1
            if pannes >= 10: print("VEILLE ARRÊTÉE : Instagram injoignable :", x); return 1
        tour += 1; time.sleep(pause)
    print("Veille terminée, aucun nouveau message."); return 0
def montrer(L):
    print(f"{len(L)} message(s) à traiter")
    for M in L:
        print(f"\n== {M[-1]['from'].get('username')}   ID_MESSAGE {M[-1]['id']}")
        for m in M[-8:]: print("  ", m["created_time"][:16], "nous" if m["from"].get("username") == "visitedjerba" else "eux ", "|", m.get("message") or "(sans texte)", "| pièce jointe" if m.get("attachments") else "", "| répond à une story" if m.get("story") else "")
    with VUS.open("a") as f: f.writelines(M[-1]["id"] + "\n" for M in L)
def main(a):
    if a and a[0] == "repondre": return repondre(a[1], a[2], "--apply" in a[3:], "--long" in a[3:])
    if a and a[0] == "veiller": return veiller(float(a[1]) if len(a) > 1 else 115)
    montrer(lire()); return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
