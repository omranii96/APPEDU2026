"""Publie sur @visitedjerba. Sans --apply : simulation, rien n'est envoye.
  python3 publier.py midi  [--apply]                  le carrousel du jour (meteo, vols, pharmacies), cree AUJOURD'HUI par quotidien/jour.py --midi
  python3 publier.py story [--apply]                  les stories meteo du jour, creees AUJOURD'HUI par quotidien/stories.py
  python3 publier.py pharmacies [--apply]             la story des pharmacies de cette nuit, a 18 h, creee par quotidien/stories.py pharmacies
  python3 publier.py jeux [--apply]                   la story jeu, question, photo ou video du creneau (10 h 10, reponse a 21 h 10 ; environ un jour sur quatre), voir quotidien/jeux.py
  python3 publier.py guides [--apply]                 la publication « Commente MOT » arrivee a l'heure, voir guides/guides.json ; envois.py envoie ensuite le guide
  python3 publier.py utile [--apply]                  les stories utiles que quotidien/utile.py vient de dessiner
  python3 publier.py fetes [--apply]                  les stories et publications des fetes a date fixe, voir fetes/publication.csv
  python3 publier.py actu [--apply]                   la story d'actualite du jour, creee AUJOURD'HUI par quotidien/actu.py
  python3 publier.py annee [--apply]                  la publication de v3/annee/calendrier-2027.csv arrivee a l'heure
Aucun jeton ici : le proxy de l'environnement l'ajoute vers graph.facebook.com.
Meta lit les fichiers par une adresse publique : ils passent dans diffusion/ (depot public) au moment de la publication, puis en sont retires.
Jamais deux fois : journal.json, puis la liste des legendes deja sur le compte. Une image manquante, un visuel perime ou un retard trop grand = rien ne part.
Protections (30/12/2026) : un seul envoi a la fois ; chaque envoi est reserve dans en-cours.json avant de partir, et une coupure se verifie aupres de Meta avant tout nouvel essai ;
25 minutes entre deux stories ; une image dessinee aujourd'hui ne part qu'avec --vu NOM=SCEAU, le sceau que la simulation affiche, apres l'avoir regardee ; le fichier PAUSE arrete tout envoi.
Codes : 0 rien a signaler, 1 un echec ou un refus a signaler."""
import argparse, contextlib, csv, fcntl, hashlib, json, re, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from publish import ACCOUNT, call, norm, url_exists, wait_ready
ICI = Path(__file__).resolve().parent; TUNIS = ZoneInfo("Africa/Tunis"); BRANCHE = "claude/optimistic-goodall-tpvlyd"
JOURNAL, DIFF = ICI / "journal.json", ICI / "diffusion"; BRUT = "https://raw.githubusercontent.com/omranii96/APPEDU2026/{sha}/instagram/diffusion/{f}"
AVANCE, RETARD, AGE_MIDI = timedelta(minutes=25), timedelta(hours=4), timedelta(hours=3)
PAUSE, ENCOURS, ACCORDS, VERROU = ICI / "PAUSE", ICI / "en-cours.json", ICI / "accords.txt", Path(tempfile.gettempdir()) / "visitdjerba-envoi.lock"
ECART, ECART_FIL, MAX_FIL = timedelta(minutes=25), timedelta(hours=3), 2   # MAX_FIL passe a 1 quand le proprietaire valide « une seule publication par jour »
SOUS_ACCORD = {"0208P", "0310C", "0517P", "0802P", "guide-ECLIPSE"}   # fetes lunaires et eclipse : rien sans une ligne dans accords.txt (annonce officielle, relecture d'un expert)
class Stop(Exception): pass
def horloge(): return datetime.now(TUNIS)
def arret():
    if PAUSE.exists(): raise Stop(f"PAUSE générale : {PAUSE.read_text('utf-8').strip() or 'sans motif'}. Rien ne part tant que le fichier PAUSE existe")
@contextlib.contextmanager
def verrou(attente=0):
    """Un seul envoi a la fois sur cette machine. Entre deux machines, c'est la reservation poussee sur GitHub qui tranche."""
    with VERROU.open("w") as f:
        for k in range(attente + 1):
            try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); break
            except BlockingIOError:
                if k == attente: raise Stop("un autre envoi est en cours, relance dans deux minutes")
                time.sleep(1)
        yield
def somme(f): return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def sceller(F, lu):
    """Appele par les scripts qui dessinent : note l'heure de lecture des sources et la somme de l'image."""
    for f in map(Path, F):
        if f.exists(): f.with_suffix(".json").write_text(json.dumps(dict(lu=lu.isoformat(timespec="seconds"), somme=somme(f))), "utf-8")
def lecture(f):
    """L'heure ou les sources ont ete lues, jamais celle du fichier. None : sans fiche ou image changee depuis, donc inutilisable."""
    try: d = json.loads(f.with_suffix(".json").read_text("utf-8")); return datetime.fromisoformat(d["lu"]) if d["somme"] == somme(f) else None
    except (OSError, ValueError, KeyError): return None
def perime(f, now, duree): lu = lecture(f); return lu is None or not timedelta(0) <= now - lu <= duree
def git(*c): return subprocess.run(["git", "-C", str(ICI), *c], check=True, capture_output=True, text=True).stdout.strip()
def journal(): return json.loads(JOURNAL.read_text("utf-8")) if JOURNAL.exists() else {}
def pousser(msg):
    if git("status", "--porcelain", "--ignored", "--", "journal.json", "diffusion", "en-cours.json", "quotidien/taux-historique.csv"):   # --ignored : .gitignore ecarte les .mp4, une video seule passait inapercue
        git("add", "-A", "-f", "--", *[p for p in ("journal.json", "diffusion", "en-cours.json", "quotidien/taux-historique.csv") if (ICI / p).exists() or git("ls-files", p)]); git("commit", "-qm", msg)
    for k in range(4):
        try: git("push", "-q", "origin", f"HEAD:{BRANCHE}"); return git("rev-parse", "HEAD")
        except subprocess.CalledProcessError: time.sleep(3 * 2 ** k); git("pull", "-q", "--no-rebase", "--no-edit", "origin", BRANCHE)
    raise Stop("envoi vers GitHub refuse")
def midi(now):
    d = ICI / "quotidien/sortie" / f"{now.date()}-carrousel"; F = sorted(d.glob("0*.jpg")) + sorted(d.glob("10.jpg"))
    if not F or not (d / "legende.txt").exists(): raise Stop("le carrousel d'aujourd'hui n'existe pas : lance d'abord quotidien/jour.py --midi")
    ages = [now - datetime.fromtimestamp(f.stat().st_mtime, TUNIS) for f in F]
    if max(ages) > AGE_MIDI: raise Stop("carrousel trop ancien : relance quotidien/jour.py --midi")
    if not 3 <= len(F) <= 10: raise Stop(f"{len(F)} image(s) : trop de rubriques manquent, on ne publie pas")
    if not 10 <= now.hour < 17: raise Stop("hors de la plage 10 h - 17 h")
    return [dict(id=f"midi-{now.date()}", format="Carrousel", legende=(d / "legende.txt").read_text("utf-8").strip(), vu="midi", fichiers=F, alt=f"Visit Djerba, infos du {now:%d/%m/%Y} : météo et vols d'aujourd'hui et de demain" + (", pharmacies de cette nuit" if "Pharmacies" in (d / "legende.txt").read_text("utf-8") else ""))]
def stories(now, noms=("meteo", "meteo-demain", "meteo-semaine")):
    if noms == ("pharmacies",) and not 17 <= now.hour < 24: raise Stop("la story des pharmacies part a 18 h")
    F = [f for n in noms if (f := ICI / "quotidien/sortie" / f"{now.date()}-stories" / f"{n}.jpg").exists()]
    if not F: raise Stop("les stories d'aujourd'hui n'existent pas : lance d'abord quotidien/stories.py")
    if any(perime(f, now, AGE_MIDI) for f in F): raise Stop("stories trop anciennes : relance quotidien/stories.py")
    return [dict(id=f"story-{now.date()}-{f.stem}", format="Story", legende="", fichiers=[f], alt="", vu=f.stem) for f in F]
FRAIS = {"utile-bac": 20, "utile-bac-soir": 20, "utile-vols": 45, "utile-vols-djerba": 45, "utile-vols-tunis": 45, "utile-vols-tunis-arrivees": 45, "utile-vols-tunis-departs": 45, "utile-alerte": 60}   # minutes ; les autres stories utiles : 90
def utile(now):
    """Les stories utiles dessinees a l'instant par quotidien/utile.py. Trop vieille, une info saute sans bruit : elle ne sert plus a rien."""
    L = []
    for f in sorted((ICI / "quotidien/sortie" / f"{now.date()}-stories").glob("utile-*.jpg")):
        if perime(f, now, timedelta(minutes=FRAIS.get(f.stem, 60 if "alerte" in f.stem else 90))): continue
        L.append(dict(id=f"story-{now.date()}-{f.stem}", format="Story", legende="", fichiers=[f], alt="", vu=f.stem))
    return L
def rapatrier(noms, dossier="2027", sommes="v3/annee/2027.sha256"):
    """Ne prend dans le depot prive que les fichiers du jour, et refuse un fichier abime."""
    d = Path(tempfile.mkdtemp()); S = dict(reversed(l.split()) for l in (ICI / sommes).read_text().splitlines())
    for n in noms:
        r = subprocess.run(["gh", "api", f"repos/omranii96/visitdjerba-medias/contents/{dossier}/{n}", "-H", "Accept: application/vnd.github.raw"], capture_output=True)
        if r.returncode: raise Stop(f"{n} : illisible dans visitdjerba-medias ({r.stderr.decode(errors='replace')[:160]})")
        if hashlib.sha256(r.stdout).hexdigest() != S.get(n): raise Stop(f"{n} : fichier abime ou modifie, on ne publie pas")
        (d / n).write_bytes(r.stdout)
    return d
def jeux(now, stock=None):
    """La story jeu, question, photo ou video du creneau (quotidien/jeux.txt), prete dans le depot prive. Passe deux heures, elle saute : une reponse sans sa question n'a pas de sens."""
    L = []; S = [l.split()[1] for l in (ICI / "quotidien/jeux.sha256").read_text().splitlines()]
    for n in S:
        t = datetime.strptime(Path(n).stem, "%Y-%m-%d-%H%M").replace(tzinfo=TUNIS)
        if not t - AVANCE <= now < t + timedelta(hours=2): continue
        if reponse_seule(Path(n).stem): print("SAUTÉE ", n, ": la question du matin n'est pas partie"); continue
        d = Path(stock) if stock else rapatrier([n], "stories", "quotidien/jeux.sha256"); L.append(dict(id=f"jeu-{Path(n).stem}", format="Story", legende="", fichiers=[d / n], alt=""))
    if S and not any(str(now.date()) <= n[:10] <= str(now.date() + timedelta(days=10)) for n in S): print("STOCK BIENTÔT VIDE : aucune story jeu dans les dix prochains jours")
    return L
def reponse_seule(i):
    T = {f"{d}-{int(h):02d}10": t for d, h, t, *_ in (l.split() for l in (ICI / "quotidien/jeux.txt").read_text("utf-8").splitlines() if l[:2] == "20")}
    return T.get(i) == "sol" and not any(k[:10] == i[:10] and v == "quiz" and f"jeu-{k}" in journal() for k, v in T.items())
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
VOEUX = {"0208P": "ramadan", "0310C": "aid"}   # deja annonces la veille par ramadan/publication.py : pas de deuxieme publication
def annee(now, stock=None, retires=()):
    L = []; av = ICI / "v3/annee/avances.csv"   # avances.csv : publications avancees, leur date d'origine reste vide
    A = {x["id"]: x for x in csv.DictReader(av.read_text("utf-8").splitlines(), delimiter=";")} if av.exists() else {}
    lire_ = lambda f: list(csv.DictReader((ICI / "v3/annee" / f).open(encoding="utf-8-sig"), delimiter=";")) if (ICI / "v3/annee" / f).exists() else []
    PLUS = [r for f in ("carrousels-photo.csv", "savoir.csv", "motion.csv", "participatif.csv", "idees.csv") for r in lire_(f)]; pris = {r["remplace"] for r in PLUS if r["remplace"] and r["id"] not in A}   # chacun prend la place d'une photo seule, qui revient a sa date si le carrousel est avance
    for r in [r for r in lire_("calendrier-2027.csv") if r["id"] not in pris] + PLUS:
        o = int(r["date"][5:7]); r = {**r, **A.get(r["id"], {})}; r["legende"] = r["legende"].replace(f"Djerba en {MOIS[o - 1]},", f"Djerba en {MOIS[int(r['date'][5:7]) - 1]},"); t = datetime.fromisoformat(f"{r['date']}T{r['heure']}").replace(tzinfo=TUNIS); limite = timedelta(minutes=90) if r["id"] == "0802P" else RETARD
        if not t - AVANCE <= now < t + limite or r["id"] in retires or r["id"] in VOEUX and any(re.fullmatch(rf"ramadan-{r['date'][:4]}-\d\d-\d\d-{VOEUX[r['id']]}-post", k) for k in journal()): continue
        N = [f"{r['id']}.mp4"] if r["format"] == "Reel" else [f"{r['id']}-{i+1}." + ("mp4" if str(i + 1) in (r.get("videos") or "").split(",") else "jpg") for i in range(int(r["images"]))]
        s = Path(stock) if stock else rapatrier(N); F = [s / n for n in N]
        if abs_ := [f.name for f in F if not f.exists()]: raise Stop(f"{r['id']} : fichiers absents {abs_}")
        L.append(dict(id=r["id"], format=r["format"], legende=r["legende"], fichiers=F, alt=(r.get("texte_alternatif") or "Djerba. " + r["mots_a_l_image"]).strip()[:900]))
    return L
def associer_ou_stop(mot, media=None):
    """Sans media : D1 repond et le guide existe. Avec : ecrit l'association et la relit."""
    sys.path.insert(0, str(ICI / "automate")); import associer
    try: k = associer.cle(mot); associer.associer(media, k) if media else associer.lire()
    except (associer.Indisponible, ValueError) as x: raise Stop(f"guide {mot} : association impossible, {x}")
def associer_en_attente():
    """Chaque publication de guide du journal est associee ; un echec est repris au passage suivant."""
    J, code = journal(), 0
    for i, v in J.items():
        if not v.get("guide") or v.get("associe"): continue
        try: associer_ou_stop(v["guide"], v["media"]); v["associe"] = True; JOURNAL.write_text(json.dumps(J, ensure_ascii=False, indent=1), "utf-8"); print("ASSOCIÉ ", i, v["guide"])
        except Stop as e: print("À ASSOCIER ", i, ":", e); code = code or int(bool(v.get("libre")))   # avec le mot dans la legende, l'automate repond deja
    return code
SANS_ANGLAIS = {"ZERO"}   # le PDF anglais NOCOST ne s'ouvre pas : ne pas l'annoncer
def en_anglais(mot, legende, f=None):
    """Ajoute l'invitation anglaise juste avant les hashtags, quand le guide anglais de ce mot est en ligne."""
    f = f or ICI / "guides/guides-en.json"; m = next((g["mot"] for g in json.loads(f.read_text("utf-8")) if g["fr"] == mot), None) if f.exists() and mot not in SANS_ANGLAIS else None
    if not m or m in legende: return legende
    corps, sep, tags = legende.rpartition("\n\n#"); l = f"🇬🇧 Comment {m} and we’ll send you the guide in English."
    return f"{corps}\n\n{l}{sep}{tags}" if sep else f"{legende}\n\n{l}"
def pages_pdf(b):
    """Le nombre de pages lues par un vrai lecteur de PDF ; 0 si le fichier ne s'ouvre pas. L'en-tete et la fin ne prouvent rien."""
    r = subprocess.run(["pdfinfo", "-"], input=b, capture_output=True); m = re.search(rb"(?m)^Pages:\s+(\d+)", r.stdout); return int(m[1]) if m and not r.returncode else 0
def guides(now, dossier=None):
    """Une publication « Commente MOT » ne part que si le guide promis est complet : le texte et son PDF."""
    d = Path(dossier) if dossier else ICI / "guides"; L = []
    for g in json.loads((d / "guides.json").read_text("utf-8")):
        t = datetime.fromisoformat(f"{g['date']}T{g['heure']}").replace(tzinfo=TUNIS)
        if not t - AVANCE <= now < t + RETARD: continue
        F = [d / "images" / n for n in g["post"]]
        if abs_ := [n for n in g["post"] if not (d / "images" / n).exists()]: raise Stop(f"guide {g['mot']} : images absentes {abs_}")
        if not g.get("pdf") or not (d / "pdf" / g["pdf"]).is_file() or not pages_pdf((d / "pdf" / g["pdf"]).read_bytes()) or not 0 < len(g["reponse"].encode()) <= 700: raise Stop(f"guide {g['mot']} : rien de complet a envoyer")
        if f"Commente {g['mot']}" not in g["legende"]:   # accroche libre : D1 dit quel guide envoyer, la legende dit ce que le commentaire declenche
            if manque := [m for m in ("comment", "guide", "gratuit", "abonn") if m not in g["legende"].lower()]: raise Stop(f"guide {g['mot']} : la legende doit dire que commenter envoie le guide gratuit aux abonnes, il manque {manque}")
            associer_ou_stop(g["mot"])
        L.append(dict(id=f"guide-{g['mot']}", format="Carrousel" if len(F) > 1 else "Photo", legende=en_anglais(g["mot"], g["legende"]), fichiers=F, alt=g["alt"][:900], guide=g["mot"]))
    return L
def fetes(now, stock=None):
    """Seulement les dates fixes : Ramadan, Aid, Hegire et Mouled attendent l'annonce officielle et ne sont pas dans la liste."""
    L = []
    for r in csv.DictReader((ICI / "fetes/publication.csv").open(encoding="utf-8"), delimiter=";"):
        n = r["fichier"]; t = datetime.fromisoformat(f"{r['date']}T{r['heure']}").replace(tzinfo=TUNIS); post = n.endswith("-post.jpg")
        if not t - AVANCE <= now < t + (RETARD if post else timedelta(hours=2)): continue
        N = [n] + ([n.replace("-post.jpg", "-legende.txt")] if post else []); d = Path(stock) if stock else rapatrier(N, "fetes", "fetes/fetes.sha256")
        L.append(dict(id=f"fete-{Path(n).stem}", format="Photo" if post else "Story", legende=(d / N[1]).read_text("utf-8").strip() if post else "", fichiers=[d / n], alt=f"Visit Djerba, {r['fete']}" if post else ""))
    return L
ESSAI = json.dumps({"graduation_strategy": "SS_PERFORMANCE"})   # Reel d'essai, toujours (proprietaire, 27/12/2026) : non-abonnes d'abord, puis Instagram le montre aux abonnes s'il marche. Refuse : echec, jamais de Reel ordinaire a la place
def conteneur(p, U):
    m = f"{ACCOUNT}/media"
    if p["format"] == "Reel": return call(m, post=True, media_type="REELS", video_url=U[0], caption=p["legende"], share_to_feed="true", thumb_offset="1200", trial_params=ESSAI)["id"]
    if p["format"] == "Story": return call(m, post=True, media_type="STORIES", **{"video_url" if U[0].endswith(".mp4") else "image_url": U[0]})["id"]
    if len(U) == 1: return call(m, post=True, image_url=U[0], caption=p["legende"], alt_text=p["alt"])["id"]
    # photos et videos peuvent se melanger dans un carrousel ; la premiere, une photo, donne le format 4:5
    K = [call(m, post=True, is_carousel_item="true", **(dict(media_type="VIDEO", video_url=u) if u.endswith(".mp4") else dict(image_url=u, alt_text=p["alt"])))["id"] for u in U]
    for k, u in zip(K, U): wait_ready(k, tries=60, pause=8) if u.endswith(".mp4") else wait_ready(k)
    return call(m, post=True, media_type="CAROUSEL", children=",".join(K), caption=p["legende"])["id"]
def ecrire(f, d): f.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
def reservations(): return json.loads(ENCOURS.read_text("utf-8")) if ENCOURS.exists() else {}
def reserver(i, **k):
    """Note l'etat d'un envoi ; sans detail, libere la reservation."""
    R = reservations(); R[i] = {**R.get(i, {}), **k}
    if not k: del R[i]
    ecrire(ENCOURS, R) if R else ENCOURS.unlink(missing_ok=True)
def noter(i, media, r):
    J = journal(); J[i] = dict(media=media, a=horloge().isoformat(timespec="minutes"), **({"guide": r["guide"], "libre": r["libre"]} if r.get("guide") else {})); ecrire(JOURNAL, J); reserver(i)
    try: J[i]["lien"] = call(media, fields="permalink")["permalink"]; ecrire(JOURNAL, J)
    except RuntimeError: pass
    if r.get("guide"): associer_en_attente()
    return journal()[i].get("lien", media)
def reprendre(i):
    """Un envoi coupe : Meta dit si le media est parti. Parti, il entre au journal ; pas parti, le meme conteneur pourra resservir. Rend le conteneur encore utilisable. Dans le doute, rien n'est renvoye."""
    r = reservations().get(i)
    if not r: return None
    if not r.get("conteneur"): reserver(i); return None   # coupe avant tout envoi
    if horloge() - datetime.fromisoformat(r["a"]) < timedelta(minutes=2): raise Stop(f"{i} : envoi coupé il y a moins de deux minutes, état encore inconnu")
    try: etat = call(r["conteneur"], fields="status_code")["status_code"]
    except (RuntimeError, OSError, KeyError) as x: raise Stop(f"{i} : état inconnu chez Meta, rien n'est renvoyé ({str(x)[:120]})")
    if etat == "PUBLISHED":
        connus = {str(v.get("media")) for v in journal().values()}; story = r["format"] == "Story"
        L = [m for m in call(f"{ACCOUNT}/{'stories' if story else 'media'}", fields="id,timestamp" + ("" if story else ",caption"), limit=100)["data"] if m["id"] not in connus and instant(m) >= datetime.fromisoformat(r["a"]) - timedelta(minutes=1) and (story or norm(m.get("caption")) == norm(r["legende"]))]
        if len(L) != 1: raise Stop(f"{i} : déjà parti selon Meta, mais {len(L)} média(s) possible(s) sur le compte. À vérifier à la main, rien n'est renvoyé")
        noter(i, L[0]["id"], r); print("RETROUVÉ ", i, ": il était déjà en ligne"); return None
    if etat in ("FINISHED", "IN_PROGRESS"): return r["conteneur"]
    reserver(i); return None   # ERROR ou EXPIRED : jamais parti
def instant(m): return datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TUNIS)
def publier(p, now):
    c = reprendre(p["id"]); S = [somme(f) for f in p["fichiers"]]
    if p["id"] in journal(): return journal()[p["id"]].get("lien", "")
    if c and reservations()[p["id"]]["sommes"] != S: c = None   # l'image a change : l'ancien conteneur n'est jamais parti, on n'y revient pas
    d = DIFF / p["id"]; d.mkdir(parents=True, exist_ok=True); [shutil.copy(f, d / f.name) for f in p["fichiers"]]
    try:
        reserver(p["id"], a=horloge().isoformat(timespec="seconds"), sommes=S, format=p["format"], legende=p["legende"], conteneur=c, **({"guide": p["guide"], "libre": f"Commente {p['guide']}" not in p["legende"]} if p.get("guide") else {}))
        sha = pousser(f"Diffusion {p['id']}")
        if p["id"] in journal(): reserver(p["id"]); raise Stop("déjà publié par une autre machine")
        if not c:
            U = [BRUT.format(sha=sha, f=f"{p['id']}/{f.name}") for f in p["fichiers"]]
            for u in U:
                if not any(url_exists(u) or time.sleep(3) for _ in range(6)): raise Stop("fichier pas encore lisible : " + u)
            c = conteneur(p, U)
        wait_ready(c, tries=60, pause=8); arret()
        reserver(p["id"], conteneur=c, a=horloge().isoformat(timespec="seconds")); pousser(f"Envoi {p['id']}")   # ecrit et pousse avant l'envoi : une coupure laisse une trace
        return noter(p["id"], call(f"{ACCOUNT}/media_publish", post=True, creation_id=c)["id"], reservations()[p["id"]])   # jamais relance ici : reprendre() demande d'abord a Meta
    finally: shutil.rmtree(d, ignore_errors=True); pousser(f"Journal {p['id']}")
def serie(i):
    """Seules suites permises sans attendre 25 minutes : arrivees et departs de Tunis, et les tableaux du premier jour du Ramadan."""
    return re.sub(r"-(arrivees|departs)$", "", i) if "vols-tunis" in i else re.sub(r"^(ramadan-\d{4}-\d\d-\d\d)-(mois-.*|imsak-iftar)$", r"\1", i)
def trop_tot(p, V):
    """V : (instant, id ou None) de tout ce qui est en ligne, publications faites a la main comprises. Rend la raison du refus, ou None."""
    t = horloge()
    if p["format"] == "Story":
        if "utile-alerte" in p["id"]: return None   # une alerte meteo n'attend pas
        a = max((x for x, i, f in V if f == "Story" and not (i and serie(i) == serie(p["id"]))), default=None); return f"relance à partir de {a + ECART + timedelta(minutes=1):%H:%M}, une story est partie à {a:%H:%M}" if a and t - a < ECART else None
    F = [x for x, i, f in V if f == "Fil"]; n = sum(x.date() == t.date() for x in F)
    return f"déjà {n} publication(s) aujourd'hui" if n >= MAX_FIL else f"une publication est partie à {max(F):%H:%M}, il faut trois heures" if F and t - max(F) < ECART_FIL else None
def en_ligne():
    N = {str(v.get("media")): k for k, v in journal().items()}
    V = [(instant(m), N.get(m["id"]), "Story") for m in call(f"{ACCOUNT}/stories", fields="id,timestamp", limit=100)["data"]]
    return V + [(datetime.fromisoformat(v["a"]).replace(tzinfo=TUNIS), k, "Story") for k, v in journal().items() if v.get("a") and re.match(r"story-|jeu-|fete-.*-story$|ramadan-.*(?<!-post)$", k)]
def suivi(now):
    """Une ligne par jour : le nombre d'abonnes, pour voir ce qui marche."""
    f = ICI / "suivi.csv"; t = f.read_text("utf-8") if f.exists() else "date;abonnes;publications\n"
    if f"{now.date()};" not in t: r = call(ACCOUNT, fields="followers_count,media_count"); f.write_text(t + f"{now.date()};{r['followers_count']};{r['media_count']}\n", "utf-8")
def autorise(i): return i not in SOUS_ACCORD or ACCORDS.exists() and any(l.split(";")[0].strip() == i and len(l.split(";")) > 1 and l.split(";")[1].strip() for l in ACCORDS.read_text("utf-8").splitlines())
def sceau(p): return hashlib.sha256("".join(map(somme, p["fichiers"])).encode()).hexdigest()[:8]
def lancer(L, now, apply, vus=()):
    """vus : « nom=sceau » des images du jour regardees une par une. Une image refusee n'a pas de sceau donne, donc ne part jamais, meme encore fraiche."""
    if not apply: return envoyer(L, now, False, vus)
    try:
        arret()
        with verrou(): return envoyer(L, now, True, vus)
    except Stop as e: print("ARRÊT :", e); return 1
def envoyer(L, now, apply, vus):
    code = 0
    if apply:
        for i in list(reservations()):
            try: reprendre(i)
            except Stop as e: print("INCERTAIN ", e); code = 1
        if associer_en_attente(): code = 1
    J = journal()
    if not L: print("Rien à publier maintenant."); return code
    M = call(f"{ACCOUNT}/media", fields="caption,timestamp", limit=50)["data"]; ligne = {norm(m.get("caption")) for m in M}
    for p in L:
        if p["id"] in J or p["legende"] and norm(p["legende"]) in ligne: print("DÉJÀ PUBLIÉ ", p["id"]); continue
        s = f"{p['vu']}={sceau(p)}" if p.get("vu") else ""
        if not apply: print("SIMULATION ", p["id"], p["format"], [f.name for f in p["fichiers"]], "|", p["legende"][:90].replace("\n", " ") + (f"si l'image est bonne : --vu {s}" if s else "")); continue
        if not autorise(p["id"]): print("BLOQUÉ ", p["id"], ": il faut une ligne dans accords.txt (annonce officielle ou relecture)"); code = 1; continue
        if s and s not in vus: print("PAS REGARDÉE ", p["id"], f": ouvre {p['fichiers'][0]}, puis relance avec --vu {s}" if not any(v.startswith(p["vu"] + "=") for v in vus) else ": l'image a changé depuis, regarde-la à nouveau"); code = 1; continue
        if r := trop_tot(p, en_ligne() + [(instant(m), None, "Fil") for m in M if m.get("timestamp")]): print("TROP TÔT ", p["id"], ":", r, "(pas un échec : programme cette relance, une seule fois)"); code = 1; continue
        try:
            print("PUBLIÉ ", p["id"], publier(p, now))
            if p["format"] != "Story": M = M + [dict(timestamp=horloge().strftime("%Y-%m-%dT%H:%M:%S%z"))]
        except (Stop, RuntimeError, OSError, subprocess.CalledProcessError) as e: print("ÉCHEC ", p["id"], ":", e); code = 1
    return code
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("quoi", choices=["midi", "story", "pharmacies", "jeux", "guides", "fetes", "actu", "annee", "utile"]); A.add_argument("--stock", help="dossier local, a la place du depot prive"); A.add_argument("--apply", action="store_true"); A.add_argument("--now", help="simulation seulement"); A.add_argument("--vu", nargs="*", default=[], help="nom=sceau de chaque image du jour regardee"); a = A.parse_args()
    if a.now and a.apply: A.error("--now est réservé à la simulation")
    now = datetime.fromisoformat(a.now).replace(tzinfo=TUNIS) if a.now else datetime.now(TUNIS); ret = ICI / "v3/annee/retirees.txt"
    if a.apply:
        try: arret()
        except Stop as e: print("ARRÊT :", e); sys.exit(1)
        try: suivi(now)
        except Exception as e: print("Suivi des abonnés non noté :", e)
    try: sys.exit(lancer(midi(now) if a.quoi == "midi" else utile(now) if a.quoi == "utile" else stories(now) if a.quoi == "story" else stories(now, ("pharmacies",)) if a.quoi == "pharmacies" else stories(now, ("actu",)) if a.quoi == "actu" else guides(now, a.stock) if a.quoi == "guides" else fetes(now, a.stock) if a.quoi == "fetes" else jeux(now, a.stock) if a.quoi == "jeux" else annee(now, a.stock, ret.read_text().split() if ret.exists() else ()), now, a.apply, a.vu))
    except Stop as e: print("ARRÊT :", e); sys.exit(1)
