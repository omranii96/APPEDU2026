"""Envoie le guide demande : « Commente SEMAINE » sous une publication, ou SEMAINE en message prive ou en reponse a une story.
  python3 envois.py [--apply]                         commentaires puis messages (sans --apply : simulation) ; --now AAAA-MM-JJTHH:MM en simulation seulement (heure UTC)
  python3 envois.py guide ID_MESSAGE MOT [--apply]    envoie un guide a la main, a quelqu'un qui l'a demande dans une phrase
Guides : guides/guides.json (mot, reponse, pdf, lien) et guides/pdf/. Ce depot est public : aucun nom, message ou identifiant n'y est ecrit, et rien de tel n'est affiche.
Regles d'Instagram : une seule reponse privee par commentaire, dans les 7 jours, en texte (le lien du PDF y est) ; le PDF en piece jointe part quand la personne a ecrit, dans les 24 h.
Confiance toujours, sans verification (proprietaire, 28/12/2026, remplace « Abonnés sûrs seulement ») : une invitation a s'abonner avec le bouton « C'est fait », puis le guide des que la personne le touche, le dit ou redemande. L'abonnement n'est jamais lu.
Memoire : notre reponse publique sous le commentaire. Un commentaire qui en a une n'est plus jamais traite."""
import argparse, fcntl, json, re, subprocess, sys, time, unicodedata, urllib.error, urllib.request, zlib
from collections import namedtuple
from datetime import datetime, timedelta, timezone
from pathlib import Path
import messages as M
from publish import ACCOUNT, call
ICI = Path(__file__).resolve().parent; GUIDES = ICI / "guides/guides.json"; GUIDES_EN = ICI / "guides/guides-en.json"   # absent : pas de guide anglais
DEPOT = "https://raw.githubusercontent.com/omranii96/APPEDU2026/"; PDFS = DEPOT + "claude/optimistic-goodall-tpvlyd/instagram/guides/pdf/"
LIENS = ("https://drive.google.com/", "https://docs.google.com/", DEPOT); TAILLE = 25_000_000   # 25 Mo : maximum d'Instagram pour un PDF
TENTES = Path.home() / ".visitdjerba-envois-tentes"; VERROU = Path.home() / ".visitdjerba-envois-verrou"   # hors du depot
AUTOMATE = ICI / "automate/ACTIF"   # present : l'automate Cloudflare envoie les guides, ce programme n'envoie plus rien tout seul
TEXTES = json.loads((ICI / "fetes/guides/reponses.json").read_text("utf-8"))   # phrases courtes et variees, ecrites par fetes/guides/reponses.py
PLAFOND = 40; PAUSE = 1.0; DOUBLON = timedelta(minutes=5); AGE_PUB = timedelta(days=30); AGE_COM = timedelta(days=6, hours=20)
TON_PDF = "Ton PDF : "
MERCI = TEXTES["envoye"]; ECRIT = TEXTES["ecrit"]
# Trois anciennes invitations, encore reconnues dans les conversations, plus jamais envoyees
BOUTON = "C'est fait ✅"   # 20 caracteres au plus (Instagram) ; le clic envoie exactement ce texte, comme un message ordinaire
A_CONFIRMER = "Ton guide {mot} est prêt, il est réservé aux abonnés de @visitedjerba 😊 Pour le recevoir, touche le bouton ou écris-nous {mot}"
PAS_ABONNE = "Ce guide est réservé aux abonnés 😊 Abonne-toi à @visitedjerba, puis touche le bouton ou écris-nous {mot}, et on te l'envoie"
TOUJOURS_PAS = "On ne voit pas encore ton abonnement. Ouvre le profil @visitedjerba, touche Suivre, puis le bouton ici ou écris-nous {mot}"
ROBOT = set("robot robots bot bots ia automatique automatiques automatise automatisee humain humaine chatgpt automated automatic human".split()); REELLE = re.compile(r"\b(?:real person|are you (?:a )?(?:real|ai))\b")   # jamais de reponse automatique a cette question, jamais de dementi : une personne repond
POLI = set("bonjour bonsoir salut hello coucou slt bjr bsr svp stp s il te vous plait merci beaucoup oui ok moi je veux voudrais j aimerais le la les l votre ton guide programme pdf envoie envoyez envoyer mot please visit djerba visitedjerba hi hey hello pls please thanks thank you your the a me i d can could get have send want would like".split())
OUI = set("oui ouii ouiii ouiiii yes ouais ok okay volontiers daccord yeah yep sure".split()); AVEC_OUI = POLI | OUI | set("d accord avec plaisir bien sur en pdf".split()) - {"guide"}
FAIT = AVEC_OUI | set("c est fait bon abonne abonnee suis viens de m deja maintenant y voila done am ve just now already follow followed following subscribed it is did great perfect".split())   # « c'est fait », apres une invitation seulement
class Arret(Exception): "Limite ou acces : on arrete ce passage, tout reste a faire au suivant."
class Refuse(Exception): "Instagram a dit non : rien n'est parti."
class Incertain(Exception): "Pas de reponse claire : c'est peut-etre parti, on ne relance pas."
Bilan = namedtuple("Bilan", "envoyes reste")
def mots(t): return re.findall(r"[a-z0-9]+", unicodedata.normalize("NFD", (t or "").lower().replace("œ", "oe").replace("’", "'")).encode("ascii", "ignore").decode())
def proche(a, b):
    """Une seule faute : lettre en trop, en moins, changee, ou deux lettres inversees. Mots courts : exacts seulement."""
    if a == b: return True
    if min(len(a), len(b)) < 5 or abs(len(a) - len(b)) > 1: return False
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))); x, y = a[i:], b[i:]
    return x[1:] == y[1:] or x[1:] == y or x == y[1:] or x[2:] == y[2:] and x[:2] == y[:2][::-1]
def choix(L, i, sauf=""): L = [t for t in L if t != sauf]; return L[zlib.crc32(str(i).encode()) % len(L)]
def phrase(g, i=""): return f"{g['phrase']} {choix(TEXTES['emojis'], i)}" if g.get("phrase") else g["reponse"]
def parmi(m, g, *familles): t = (m or {}).get("message") or ""; return any(t == x.format(mot=g["mot"]) for L in familles for x in L)
def avec(texte, lien): return f"{texte}\n\n{TON_PDF}{lien}"
EN = {"TON_PDF": "Your PDF: ", "FAIT_BOUTON": "Done ✅", "PERIME": "This programme is over, its dates have passed. Here is Djerba in 24 answers instead: taxis, beaches, budget, weather, papers. For what is on right now, see our stories."}
LANGUE = {"english", "anglais"}
def textes(g): return TEXTES["en"] if g.get("langue") == "en" else TEXTES
def en_anglais(g, G):
    """La version anglaise d'un guide, sinon None."""
    return g if not g or g.get("langue") == "en" else next((x for x in G.values() if x.get("fr") == g["mot"]), None)
def guides_anglais(G):
    """guides/guides-en.json : [{mot, fr, titre, pdf, reponse, phrase, fin}] ; pdf dans guides/pdf/en/. Verifie contre les guides francais G."""
    R = []; F = {g["mot"] for g in G.values() if g.get("langue") != "en"}; vus = {g["cle"] for g in G.values() if g.get("langue") != "en"}; fr = set()
    for g in json.loads(GUIDES_EN.read_text("utf-8")) if GUIDES_EN.exists() else []:
        k = "".join(mots(g["mot"])); p = (g.get("pdf") or "").removeprefix("en/")
        if not k or k in vus or mots(g["mot"]) != [k]: raise ValueError(f"mot anglais invalide ou en double : {g['mot']}")
        if g.get("fr") not in F or g["fr"] in fr: raise ValueError(f"{g['mot']} : guide français inconnu ou déjà traduit : {g.get('fr')}")
        if x := M.refus(g.get("reponse") or "") or M.refus(g.get("phrase") or ""): raise ValueError(f"{g['mot']} : {x}")
        if len(g["reponse"].encode()) > 700 or not re.fullmatch(r"[\w-]+\.pdf", p, re.A): raise ValueError(f"{g['mot']} : texte trop long ou nom de PDF invalide")
        vus.add(k); fr.add(g["fr"]); R.append({**g, "cle": k, "langue": "en", "pdf": "en/" + p})
    if any(g.get("fin") for g in R) and "FAQ" not in fr: raise ValueError("un guide anglais daté demande aussi la version anglaise de FAQ, envoyée à la place une fois les dates passées")
    return R
PERIME = "Ce programme est terminé, les dates sont passées. À la place, voici Djerba en 24 réponses : taxi, plage, budget, météo, papiers. Et pour les sorties du moment, regarde nos stories."
def guides(f=None):
    L = json.loads(Path(f or GUIDES).read_text("utf-8")); G = {}
    for g in L:
        k = "".join(mots(g["mot"])); t = g["reponse"]
        if not k or k in G or mots(g["mot"]) != [k]: raise ValueError(f"mot invalide ou en double : {g['mot']}")
        if x := M.refus(t): raise ValueError(f"{g['mot']} : {x}")
        if len(t.encode()) > 700: raise ValueError(f"{g['mot']} : texte trop long, 700 octets au plus")
        if not re.fullmatch(r"[\w-]+\.pdf", g.get("pdf") or "", re.A): raise ValueError(f"{g['mot']} : nom de PDF absent ou invalide")
        l = g.get("lien") or ""
        if l and (not l.startswith(LIENS) or not telechargement(l) or re.search(r"\s", l)): raise ValueError(f"{g['mot']} : lien non permis")
        if any(len(avec(t, x).encode()) > 1000 for x in (l, adresse(g))): raise ValueError(f"{g['mot']} : texte et lien trop longs pour Instagram")
        G[k] = {**g, "cle": k}
    for g in L:   # un autre mot pour le meme guide : ENFANTS recoit FAMILLE
        for a in g.get("aussi", []):
            k = "".join(mots(a))
            if not k or k in G: raise ValueError(f"mot invalide ou en double : {a}")
            G[k] = {**g, "cle": k, "mot": a}
    for g in G.values(): g["phrase"] = TEXTES["pdf"].get(g["mot"], "")
    if f is None: G.update({g["cle"]: g for g in guides_anglais(G)})
    jour = str((datetime.now(timezone.utc) + timedelta(hours=1)).date())
    for k, g in G.items():   # un programme date, passe sa fin : on envoie les reponses utiles a la place, jamais un agenda perime
        if (g.get("fin") or "9999") < jour:
            en = g.get("langue") == "en"; G[k] = {**(en_anglais(G["faq"], G) if en else G["faq"]), "cle": k, "mot": g["mot"], "reponse": EN["PERIME"] if en else PERIME, "phrase": textes(g)["perime"], **({"fr": g["fr"]} if en else {})}
    return G
def cherche(L, G):
    """Le guide nomme dans une liste de mots : le mot exact d'abord, puis une faute legere (jamais si le mot est celui d'un autre guide)."""
    return next((G[m] for m in L if m in G), None) or next((g for m in L for k, g in G.items() if proche(m, k)), None)
def annonce(legende, G):
    L = mots(legende)
    for i, m in enumerate(L):
        if m in ("commente", "commentez"):
            s = L[i + 1:i + 4]; s = s[2:] if s[:2] == ["le", "mot"] else s[:1]
            if s and s[0] in G: return G[s[0]]
def colle(L, G):
    """« trois jours » ou « houmt souk », ecrits en deux mots, valent TROISJOURS et HOUMTSOUK."""
    R = []
    for m in L:
        if R and R[-1] + m in G: R[-1] += m
        else: R.append(m)
    return R
def ouvert(legende):
    """« Commente FAMILLE, un emoji ou ce que tu veux » : sous cette publication, tout commentaire vaut le mot."""
    L = mots(legende); return any(m in ("commente", "commentez") and re.search(r"\b(?:(?:un|n importe quel|l) emojis?|n importe quels? (?:emojis?|mots?|commentaires?)|n importe quoi|(?:tu|vous) (?:veux|voulez))\b", " ".join(L[i + 1:i + 14])) for i, m in enumerate(L))
def que_emojis(t): K = [unicodedata.category(x) for x in t or ""]; return "So" in K and not any(k[0] in "LN" for k in K)
def fache(t): return que_emojis(t) and bool(set(t) & set("😠😡🤬👎🤮🤢💩🖕"))
PLAINTE = re.compile(r"\b(?:arnaques?|arnaqueurs?|escrocs?|escroqueries?|scam|spam|menteurs?|mensonges?|voleurs?|rembours\w*|plaintes?|reclamations?|honte|honteux|(?<!pas )decue?s?|(?:pas|rien|jamais)(?: \w+)? recu|(?:marche|fonctionne|ouvre|repond\w*) (?:pas|plus|jamais)|est nul|liars?|fraud|refunds?|complaints?|(?:never|not|didn t|haven t)(?: \w+)? (?:received?|got|get|gotten|working)|(?:doesn|does|can|won|don|isn)(?: not|not| t) (?:work|open|working)|broken|(?<!not )disappointed|rip off|shame)\b")
def plainte(t): return bool(PLAINTE.search(" ".join(mots(t))))   # une personne repond
def demande_commentaire(texte, g, G, libre=False):
    L = colle(mots(texte), G)
    if ROBOT & set(L) or REELLE.search(" ".join(mots(texte))) or fache(texte) or libre and plainte(texte): return None
    dit = lambda g: g and any(proche(m, g["cle"]) and (m == g["cle"] or m not in G) for m in L); e = en_anglais(g, G)
    if e and LANGUE & set(L) and (dit(g) or all(m in LANGUE | POLI | {"in", "en"} for m in L)): return e   # « the guide in English please »
    if dit(g): return g
    if dit(e): return e
    return seul(texte, G) or (g if libre else None)   # « FAMILLE » ecrit sous la publication SEMAINE
def seul(texte, G):
    """Le mot du guide, avec au plus des mots de politesse : « SEMAINE svp ». Une vraie phrase (« on a passe une semaine ») revient None : a une personne d'y repondre."""
    L = colle(mots(texte), G); en = LANGUE & set(L); reste = [m for m in L if (m not in POLI or m in G) and not (en and m in LANGUE | {"in", "en"})]
    if len(L) > 9 or len(set(reste)) != 1: return None
    g = cherche(reste, G); return en_anglais(g, G) if en else g   # « SEMAINE in English please »
def dit_oui(texte): L = mots(texte); return bool(L) and len(L) <= 6 and any(m in OUI for m in L) and all(m in AVEC_OUI for m in L)
def nous(o): return (o.get("from") or {}).get("id") == ACCOUNT or "visitedjerba" in (o.get("username"), (o.get("from") or {}).get("username"))
def ordre(chemin, **k):
    """Un envoi, jamais relance. Trie les erreurs : limite ou acces, refus net, ou doute."""
    try: return call(chemin, post=True, **k)
    except RuntimeError as x:
        s = str(x); st = re.match(r"Meta (\d+)", s); c = re.search(r'"code"\s*:\s*(\d+)', s); c = int(c[1]) if c else 0
        if c in (4, 17, 32, 190, 341, 368, 613) or 80000 <= c < 80100 or st and st[1] == "429": raise Arret(f"code {c}") from None
        if not st or int(st[1]) >= 500 or c in (1, 2): raise Incertain(f"code {c}") from None
        raise Refuse(f"code {c}") from None
    except Exception as x: raise Incertain(type(x).__name__) from None
def tentes(): return set(TENTES.read_text().split()) if TENTES.exists() else set()
def note(i):
    with TENTES.open("a") as f: f.write(i + "\n")
def oublie(i):
    """La limite est tombee avant tout envoi : la demande sera reprise au passage suivant."""
    L = TENTES.read_text().split(); TENTES.write_text("".join(x + "\n" for x in L if x != i)); print("Limite d'Instagram, rien n'est parti : demande gardée pour plus tard")
_VU = {}
def telechargement(lien):
    """L'adresse qui rend le PDF lui-meme : une page de partage Google repond meme quand le fichier est prive."""
    if m := re.match(r"https://docs\.google\.com/document/d/([\w-]+)", lien): return f"https://docs.google.com/document/d/{m[1]}/export?format=pdf"
    if m := re.match(r"https://drive\.google\.com(?=/).*?(?:/file/d/|[?&]id=)([\w-]+)", lien): return f"https://drive.google.com/uc?export=download&id={m[1]}"
    return lien if lien.startswith(DEPOT) else None
def lisible(url):
    """True : un vrai PDF, de 25 Mo au plus, lisible sans connexion. False : prive, absent ou abime. None : site injoignable d'ici, on ne sait pas. Seul un oui est retenu."""
    if _VU.get(url): return True
    try:
        with urllib.request.urlopen(urllib.request.Request(url), timeout=30) as f: d = f.read(TAILLE + 1)
    except urllib.error.HTTPError: return False
    except Exception: return None
    _VU[url] = d[:5] == b"%PDF-" and 1000 < len(d) <= TAILLE; return _VU[url]
def adresse(g): return PDFS + g["pdf"]
def piece(g):
    """Adresse pour la piece jointe : GitHub sert les PDF comme des fichiers quelconques et Instagram les refuse ; jsDelivr (gratuit) sert le meme fichier comme un PDF. Version figee par son commit, donc jamais une ancienne copie."""
    r = subprocess.run(["git", "log", "-1", "--format=%H", "--", f"guides/pdf/{g['pdf']}"], cwd=ICI, capture_output=True, text=True); h = r.stdout.strip()
    return f"https://cdn.jsdelivr.net/gh/omranii96/APPEDU2026@{h}/instagram/guides/pdf/{g['pdf']}" if re.fullmatch(r"[0-9a-f]{40}", h) else adresse(g)
def lien_pdf(g):
    """Le lien du guide s'il s'ouvre pour tout le monde, sinon l'adresse du PDF dans notre depot, sinon rien. Google injoignable d'ici : « lien_verifie » de guides.json fait foi."""
    if l := g.get("lien"):
        v = lisible(telechargement(l))
        if v or v is None and g.get("lien_verifie"): return l
    return adresse(g) if lisible(adresse(g)) else ""
def message(dest, **m): return ordre(f"{ACCOUNT}/messages", recipient=json.dumps(dest), message=json.dumps(m, ensure_ascii=False))
def inviter(dest, texte, g):
    """Texte et bouton ; si Instagram refuse nettement le bouton, le texte seul (il dit aussi quel mot ecrire)."""
    t = texte.format(mot=g["mot"]); b = EN["FAIT_BOUTON"] if g.get("langue") == "en" else BOUTON
    try: return message(dest, text=t, quick_replies=[dict(content_type="text", title=b, payload=g["mot"])])
    except Refuse as x: print("Bouton refusé, on envoie le texte seul :", g["mot"], x); return message(dest, text=t)
def invitation(m, G):
    """Le guide propose par une de nos invitations, sinon None."""
    t = m.get("message") or ""; x = re.search(r"(?:[éÉ]cris-nous|[mM]essage us) ([^\s,]+)", t)
    return G.get("".join(mots(x[1]))) if x and "@visitedjerba" in t else None
def donner_pdf(qui, g):
    """Le PDF en piece jointe, toujours depuis le depot (un lien Drive /view n'est pas un fichier) ; s'il manque ou si Instagram le refuse nettement, son lien, une seule fois."""
    if lisible(adresse(g)):
        try: return message({"id": qui}, attachment=dict(type="file", payload=dict(url=piece(g))))
        except Refuse as x: print("Pièce jointe refusée, on envoie le lien :", g["mot"], x)
    return message({"id": qui}, text=(EN["TON_PDF"] if g.get("langue") == "en" else TON_PDF) + lien_pdf(g))
def pages(chemin, garder, maxi, **k):
    """Lit les pages suivantes tant que garder(page) est vrai."""
    R = []
    for _ in range(maxi):
        r = call(chemin, **k); D = r.get("data", []); R += D; a = r.get("paging", {}).get("cursors", {}).get("after")
        if not D or not a or not r["paging"].get("next") or not garder(D): break
        k["after"] = a
    return R
def commentaires(G, apply, now, vus=None):
    """vus : {publication: nombre de commentaires} de la veille, pour ne relire que ce qui a bouge."""
    n = reste = 0; deja = tentes(); vus = {} if vus is None else vus
    P = pages(f"{ACCOUNT}/media", lambda D: now - M.quand(D[-1]["timestamp"]) < AGE_PUB, 4, fields="id,caption,timestamp,comments_count", limit=50)
    for p in P:
        g = annonce(p.get("caption"), G); libre = ouvert(p.get("caption"))
        if not g or now - M.quand(p["timestamp"]) > AGE_PUB or not p.get("comments_count") or vus.get(p["id"]) == p["comments_count"]: continue
        C = pages(f"{p['id']}/comments", lambda D: any(now - M.quand(c["timestamp"]) < AGE_COM for c in D), 20, fields="id,text,timestamp,from,username,replies.limit(50){id,username,from}", limit=50)
        qui = lambda c: (c.get("from") or {}).get("id") or c.get("username"); servis = [c for c in C if c["id"] in deja or any(nous(r) for r in c.get("replies", {}).get("data", []))]; attente = 0
        double = lambda c, d: any(qui(s) == qui(c) and (not demande_commentaire(c.get("text"), g, G) or abs(M.quand(s["timestamp"]) - M.quand(c["timestamp"])) < DOUBLON and (demande_commentaire(s.get("text"), g, G, libre) or {}).get("cle") == d["cle"]) for s in servis)   # meme personne, meme mot, dans les 5 minutes
        for c in sorted(C, key=lambda c: c["timestamp"]):
            if nous(c) or any(nous(r) for r in c.get("replies", {}).get("data", [])) or c["id"] in deja or now - M.quand(c["timestamp"]) > AGE_COM: continue
            if not (d := demande_commentaire(c.get("text"), g, G, libre)) or double(c, d): continue
            if n >= PLAFOND: attente += 1; continue
            if not lien_pdf(d): print("PDF PAS EN LIGNE, commentaire gardé pour plus tard :", d["mot"]); attente += 1; continue
            n += 1; servis.append(c)
            if not apply: print("SIMULATION : commentaire →", d["mot"], "(invitation)"); continue
            public = choix(textes(d)["ecrit"], c["id"]); dest = {"comment_id": c["id"]}
            try: inviter(dest, choix(textes(d)["inviter"], c["id"]), d); print("ENVOYÉ : commentaire →", d["mot"], "(invitation)")
            except Refuse as x: public = choix(textes(d)["rate"], c["id"]).format(mot=d["mot"]); print("REFUSÉ par Instagram :", d["mot"], x)
            except Incertain as x: public = choix(textes(d)["rate"], c["id"]).format(mot=d["mot"]); print("INCERTAIN, pas relancé :", d["mot"], x)
            note(c["id"])   # apres Arret, rien n'est note : le commentaire sera repris
            try: ordre(f"{c['id']}/replies", message=public)
            except (Refuse, Incertain) as x: print("Réponse publique non posée :", x)
            time.sleep(PAUSE)
        if attente: reste += attente
        elif apply: vus[p["id"]] = p["comments_count"]
    if reste: print("À reprendre au prochain passage :", reste, "commentaire(s)")
    return Bilan(n, reste)
def analyse(C, G):
    """(guide, texte a envoyer ?) si la fin de la conversation ne demande qu'un guide, sinon None."""
    i = next((i for i in range(len(C) - 1, -1, -1) if nous(C[i])), -1); eux = C[i + 1:]
    if not eux or any(not (m.get("message") or "").strip() for m in eux): return None   # vocal, photo, reaction : a une personne
    t = " ".join(m["message"] for m in eux)
    debut = lambda m, g: nous(m) and any(p and " ".join(mots(m.get("message"))).startswith(" ".join(mots(p))[:80]) for p in (g["reponse"], g.get("phrase")))
    if i >= 0 and (g := invitation(C[i], G)) and (L := mots(t)) and len(L) <= 9 and all(m in FAIT for m in L) and not {"pas", "non"} & set(L) and set(L) & (OUI | {"fait", "bon", "abonne", "abonnee", "voila", "done", "follow", "followed", "following", "subscribed"}): return g, True
    if dit_oui(t) and not seul(t, G): return next(((g, False) for g in G.values() if i >= 0 and debut(C[i], g)), None)
    if not (g := seul(t, G)): return None
    return g, not any(debut(m, g) for m in C)   # deja recu ou non : un abonne qui a perdu son guide peut le redemander
def confiance(C, G):
    """Deja invitee a s'abonner, ou deja servie : on la croit et le guide part (proprietaire, 28/12/2026 : confiance toujours, sans verification)."""
    debut = lambda m, g: any(p and " ".join(mots(m.get("message"))).startswith(" ".join(mots(p))[:80]) for p in (g["reponse"], g.get("phrase")))
    return any(nous(m) and (invitation(m, G) or any(debut(m, g) for g in G.values())) for m in C)
def livrer(C, g, avec_texte, apply, G=None):
    """Sans G : une personne a choisi ce guide, il part directement."""
    if not lien_pdf(g): print("PDF PAS EN LIGNE :", g["mot"], ": message laissé à une personne"); return False
    qui = C[-1]["from"]["id"]
    if G and not confiance(C, G):
        if not apply: print("SIMULATION : message →", g["mot"], "invitation"); return True
        note(C[-1]["id"])
        try: inviter({"id": qui}, choix(textes(g)["inviter"], C[-1]["id"]), g); print("INVITATION envoyée :", g["mot"]); return True
        except (Refuse, Incertain, Arret) as x:
            print("INVITATION pas partie, pas relancée :", g["mot"], type(x).__name__, x)
            if isinstance(x, Arret): oublie(C[-1]["id"]); raise
            return False
    if not apply: print("SIMULATION : message →", g["mot"], "texte et PDF" if avec_texte else "PDF"); return True
    note(C[-1]["id"]); parti = False
    try:
        if avec_texte: message({"id": qui}, text=phrase(g, C[-1]["id"])); parti = True; time.sleep(PAUSE)
        donner_pdf(qui, g); print("ENVOYÉ : message →", g["mot"]); return True
    except (Refuse, Incertain, Arret) as x:
        print("ENVOI INCOMPLET, pas relancé :", g["mot"], type(x).__name__, x)
        if isinstance(x, Arret):
            if not parti: oublie(C[-1]["id"])
            raise
        return False
def messages(G, apply, now=None):
    n = 0; deja = tentes()
    for C in M.lire():
        if C[-1]["id"] in deja or not (r := analyse(C, G)): continue
        if n >= PLAFOND: break
        n += livrer(C, *r, apply, G)
    return n
def verrou():
    f = VERROU.open("w")
    try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); return f
    except OSError: f.close(); return None
def passage(apply, now=None, vus=None, quoi=("commentaires", "messages")):
    """Un passage complet. Deux programmes ne peuvent pas envoyer en meme temps."""
    if not GUIDES.exists(): return 0
    if apply and AUTOMATE.exists(): print("Guides envoyés par l'automate Cloudflare : rien à faire ici."); return 0
    now = now or datetime.now(timezone.utc); G = guides()
    if not (v := verrou()): print("Un autre passage est en cours."); return 0
    try:
        if "commentaires" in quoi: commentaires(G, apply, now, vus)
        if "messages" in quoi: messages(G, apply)
        return 0
    except Arret as x: print("ARRÊT : Instagram demande d'attendre ou refuse l'accès :", x); return 1
    finally: v.close()
def main(a):
    if a and a[0] == "guide":
        if len(a) < 3: print(__doc__); return 2
        g = guides().get("".join(mots(a[2])))
        if not g: print("ARRÊT : guide inconnu :", a[2]); return 1
        if not (v := verrou()): print("ARRÊT : un autre passage est en cours"); return 1
        try:
            C = next((C for C in M.lire() if C[-1]["id"] == a[1]), None)
            if not C: print("ARRÊT : ce message n'est plus le dernier, a déjà une réponse, ou n'est pas nouveau"); return 1
            if a[1] in tentes(): print("ARRÊT : un envoi a déjà été tenté pour ce message"); return 1
            return 0 if livrer(C, g, True, "--apply" in a[3:]) else 1
        except Arret as x: print("ARRÊT :", x); return 1
        finally: v.close()
    p = argparse.ArgumentParser(); p.add_argument("--apply", action="store_true"); p.add_argument("--now"); o = p.parse_args(a)
    if o.now and o.apply: p.error("--now est réservé à la simulation")
    if not GUIDES.exists(): print("Pas encore de guides/guides.json."); return 0
    return passage(o.apply, datetime.fromisoformat(o.now).replace(tzinfo=timezone.utc) if o.now else None)
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
