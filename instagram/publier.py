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
  python3 publier.py file [--apply]                   les envois reportes par « TROP TOT » et arrives a l'heure (file.json) ; tout passage --apply les reprend aussi, apres les siens
Protections (30/12/2026) : un seul envoi a la fois, toutes machines comprises : la reservation dans en-cours.json n'est acquise que si GitHub l'accepte sans rien de neuf en face ;
une coupure se verifie aupres de Meta avant tout nouvel essai ; tout ce qui a ete regarde est copie et scelle (--vu NOM=SCEAU), et c'est cette copie qui part ;
pause, duree de validite, ecart de 25 minutes et reservation sont relus juste avant l'envoi ; le fichier PAUSE arrete tout envoi. Reglages du proprietaire : choix.json.
Codes : 0 rien a signaler, 1 un echec ou un refus a signaler."""
import argparse, contextlib, csv, fcntl, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, uuid
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from publish import ACCOUNT, call, norm, url_exists, wait_ready
ICI = Path(__file__).resolve().parent; TUNIS = ZoneInfo("Africa/Tunis"); BRANCHE = "claude/optimistic-goodall-tpvlyd"
JOURNAL, DIFF = ICI / "journal.json", ICI / "diffusion"; BRUT = "https://raw.githubusercontent.com/omranii96/APPEDU2026/{sha}/instagram/diffusion/{f}"
AVANCE, RETARD, AGE_MIDI = timedelta(minutes=25), timedelta(hours=4), timedelta(hours=3)
PAUSE, ENCOURS, ACCORDS, VERROU = ICI / "PAUSE", ICI / "en-cours.json", ICI / "accords.txt", Path(tempfile.gettempdir()) / "visitdjerba-envoi.lock"
FILE, MACHINE, BAIL = ICI / "file.json", Path(tempfile.gettempdir()) / "visitdjerba-machine", timedelta(minutes=15)   # BAIL : au-dela, l'autre machine est consideree arretee
CHOIX = json.loads((ICI / "choix.json").read_text("utf-8")); ECART, ECART_FIL, MAX_FIL = timedelta(minutes=25), timedelta(hours=3), CHOIX["publications_par_jour"]
EXCEPTIONS = CHOIX.get("exceptions", {})   # jours ou le proprietaire en a permis davantage, toujours a trois heures d'ecart
SUIVIS = ("journal.json", "diffusion", "en-cours.json", "file.json", "quotidien/taux-historique.csv")
SOUS_ACCORD = {"0208P", "0310C", "0517P", "0802P", "guide-ECLIPSE"}   # fetes lunaires et eclipse : rien sans une ligne dans accords.txt (annonce officielle, relecture d'un expert)
class Stop(Exception): pass
class Tot(Stop):
    """Trop tot, pas un echec : .quand dit quand reessayer."""
    def __init__(s, raison, quand): super().__init__(raison); s.quand = quand
def horloge(): return datetime.now(TUNIS)
def arret():
    if PAUSE.exists(): raise Stop(f"PAUSE générale : {PAUSE.read_text('utf-8').strip() or 'sans motif'}. Rien ne part tant que le fichier PAUSE existe")
@contextlib.contextmanager
def verrou(attente=0):
    """Un seul envoi a la fois sur cette machine. Entre deux machines, c'est la reservation poussee sur GitHub qui tranche, voir pousser()."""
    with VERROU.open("w") as f:
        for k in range(attente + 1):
            try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); break
            except BlockingIOError:
                if k == attente: raise Stop("un autre envoi est en cours, relance dans deux minutes")
                time.sleep(1)
        yield
def somme(f): return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def ecrire(f, d):
    """Tout ou rien : une coupure laisse l'ancien fichier entier."""
    t = f.with_name(f".{f.name}.{os.getpid()}")
    with t.open("w", encoding="utf-8") as o: o.write(json.dumps(d, ensure_ascii=False, indent=1)); o.flush(); os.fsync(o.fileno())
    os.replace(t, f)
def sceller(F, lu, infos=None):
    """Appele par les scripts qui dessinent. lu : quand la source a ete lue. infos : {nom: dict(observe=, fin=, source=)}, quand la donnee a ete observee et jusqu'a quand elle vaut."""
    for f in map(Path, F):
        if f.exists(): ecrire(f.with_suffix(".json"), dict(lu=lu.isoformat(timespec="seconds"), somme=somme(f), **{k: v.isoformat(timespec="seconds") if isinstance(v, datetime) else v if isinstance(v, dict) else str(v) for k, v in ((infos or {}).get(f.stem) or {}).items()}))
DATEES = {"utile-" + x for x in ("meteo", "meteo-demain", "meteo-semaine", "pharmacies", "garde", "devises", "euros", "bac", "bac-soir")}   # la source donne l'heure de la donnee : sans elle, rien ne part
def fiche(f, duree):
    """lu, observe, source et fin (la plus proche entre la duree maximale et la validite de la donnee). None : sans fiche, ou image changee depuis."""
    try: d = json.loads(f.with_suffix(".json").read_text("utf-8")); lu = datetime.fromisoformat(d["lu"]); fin = min(lu + duree, datetime.fromisoformat(d["fin"]) if d.get("fin") else lu + duree)
    except (OSError, ValueError, KeyError): return None
    if f.stem in DATEES and not d.get("observe"): return None
    v = f.with_suffix(".mp4")
    if d.get("video") and not (v.exists() and somme(v) == d["video"]): return None   # la video part, l'image n'est que son apercu : l'une sans l'autre ne vaut rien
    return dict(lu=d["lu"], observe=d.get("observe", "non donnée par la source"), source=d.get("source", ""), fin=fin, pages=d.get("pages") or {}, tags=d.get("tags") or {}, video=v if d.get("video") else None) if d.get("somme") == somme(f) else None
def du_jour(now, f, duree, i):
    """L'element a publier, ou None s'il est perime. Une donnee lue a l'instant mais observee il y a longtemps est perimee aussi."""
    d = fiche(f, duree)
    if not d or not datetime.fromisoformat(d["lu"]) <= now < d["fin"]: return None
    return dict(id=i, format="Story", legende="", fichiers=[d["video"] or f], alt="", vu=f.stem, apercu=f, fin=d["fin"], **({"pages": d["pages"]} if d["pages"] else {}), **({"tags": sorted(d["tags"])} if d["tags"] else {}), preuve={k: d[k] for k in ("lu", "observe", "source")})
def git(*c): return subprocess.run(["git", "-C", str(ICI), *c], check=True, capture_output=True, text=True).stdout.strip()
def journal(): return json.loads(JOURNAL.read_text("utf-8")) if JOURNAL.exists() else {}
def machine():
    if not MACHINE.exists(): MACHINE.write_text(uuid.uuid4().hex)
    return MACHINE.read_text()
def fusionner():
    """Prend ce que l'autre machine a pousse. Un conflit n'est jamais tranche ici."""
    try: git("pull", "-q", "--no-rebase", "--no-edit", "origin", BRANCHE)
    except subprocess.CalledProcessError as x:
        subprocess.run(["git", "-C", str(ICI), "merge", "--abort"], capture_output=True); raise Stop(f"GitHub ne se laisse pas fusionner, à regarder à la main : {(x.stderr or '').strip()[-160:]}")
def ailleurs(R):
    """Les reservations encore vivantes d'une autre machine."""
    return [k for k, r in R.items() if r.get("qui") != machine() and horloge() - datetime.fromisoformat(r["a"]) < BAIL]
def distant(f):
    try: return json.loads(git("show", f"origin/{BRANCHE}:./{f}"))
    except (subprocess.CalledProcessError, ValueError): return {}
def pousser(msg, bail=None):
    """GitHub refuse une poussee des que quelqu'un d'autre a pousse : c'est ce refus qui rend la reservation unique. bail : l'envoi que l'on reserve ; si l'autre machine reserve ou a publie entre-temps, on renonce."""
    if git("status", "--porcelain", "--ignored", "--", *SUIVIS):   # --ignored : .gitignore ecarte les .mp4, une video seule passait inapercue
        git("add", "-A", "-f", "--", *[p for p in SUIVIS if (ICI / p).exists() or git("ls-files", p)]); git("commit", "-qm", msg)
    for k in range(4):
        try: git("push", "-q", "origin", f"HEAD:{BRANCHE}"); return git("rev-parse", "HEAD")
        except subprocess.CalledProcessError: time.sleep(3 * 2 ** k)
        try: git("fetch", "-q", "origin", BRANCHE)
        except subprocess.CalledProcessError: continue
        if bail and (o := ailleurs(distant("en-cours.json"))): raise Stop(f"une autre machine publie déjà ({', '.join(o)})")
        if bail and bail in distant("journal.json"): raise Stop("déjà publié par une autre machine")
        fusionner()
    raise Stop("envoi vers GitHub refuse")
def midi(now):
    d = ICI / "quotidien/sortie" / f"{now.date()}-carrousel"; F = sorted(d.glob("0*.jpg")) + sorted(d.glob("10.jpg"))
    if not F or not (d / "legende.txt").exists(): raise Stop("le carrousel d'aujourd'hui n'existe pas : lance d'abord quotidien/jour.py --midi")
    ages = [now - datetime.fromtimestamp(f.stat().st_mtime, TUNIS) for f in F]
    if max(ages) > AGE_MIDI: raise Stop("carrousel trop ancien : relance quotidien/jour.py --midi")
    if not 3 <= len(F) <= 10: raise Stop(f"{len(F)} image(s) : trop de rubriques manquent, on ne publie pas")
    if not 10 <= now.hour < 17: raise Stop("hors de la plage 10 h - 17 h")
    return [dict(id=f"midi-{now.date()}", format="Carrousel", legende=(d / "legende.txt").read_text("utf-8").strip(), vu="midi", fin=now - max(ages) + AGE_MIDI, fichiers=F, alt=f"Visit Djerba, infos du {now:%d/%m/%Y} : météo et vols d'aujourd'hui et de demain" + (", pharmacies de cette nuit" if "Pharmacies" in (d / "legende.txt").read_text("utf-8") else ""))]
def stories(now, noms=("meteo", "meteo-demain", "meteo-semaine")):
    if noms == ("pharmacies",) and not 17 <= now.hour < 24: raise Stop("la story des pharmacies part a 18 h")
    F = [f for n in noms if (f := ICI / "quotidien/sortie" / f"{now.date()}-stories" / f"{n}.jpg").exists()]
    if not F: raise Stop("les stories d'aujourd'hui n'existent pas : lance d'abord quotidien/stories.py")
    L = [du_jour(now, f, AGE_MIDI, f"story-{now.date()}-{f.stem}") for f in F]
    if None in L: raise Stop("stories trop anciennes : relance quotidien/stories.py")
    return L
FRAIS = {"utile-bac": 20, "utile-bac-soir": 20, "utile-vols": 45, "utile-vols-djerba": 45, "utile-vols-tunis": 45, "utile-vols-tunis-arrivees": 45, "utile-vols-tunis-departs": 45, "utile-alerte": 60}   # minutes ; les autres stories utiles : 90
def utile(now):
    """Les stories utiles dessinees a l'instant par quotidien/utile.py. Trop vieille, une info saute sans bruit : elle ne sert plus a rien."""
    L = [du_jour(now, f, timedelta(minutes=FRAIS.get(f.stem, 60 if "alerte" in f.stem else 90)), f"story-{now.date()}-{f.stem}") for f in sorted((ICI / "quotidien/sortie" / f"{now.date()}-stories").glob("utile-*.jpg"))]
    return [p for p in L if p]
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
        d = Path(stock) if stock else rapatrier([n], "stories", "quotidien/jeux.sha256"); L.append(dict(id=f"jeu-{Path(n).stem}", format="Story", legende="", fichiers=[d / n], alt="", fin=t + timedelta(hours=2)))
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
    PLUS = [r for f in ("carrousels-photo.csv", "savoir.csv", "motion.csv", "participatif.csv", "idees.csv", "ajouts.csv") for r in lire_(f)]; pris = {r["remplace"] for r in PLUS if r["remplace"] and r["id"] not in A}   # chacun prend la place d'une photo seule, qui revient a sa date si le carrousel est avance
    for r in [r for r in lire_("calendrier-2027.csv") if r["id"] not in pris] + PLUS:
        o = int(r["date"][5:7]); r = {**r, **A.get(r["id"], {})}; r["legende"] = r["legende"].replace(f"Djerba en {MOIS[o - 1]},", f"Djerba en {MOIS[int(r['date'][5:7]) - 1]},"); t = datetime.fromisoformat(f"{r['date']}T{r['heure']}").replace(tzinfo=TUNIS); limite = timedelta(minutes=90) if r["id"] == "0802P" else RETARD
        if not t - AVANCE <= now < t + limite or r["id"] in retires or r["id"] in VOEUX and any(re.fullmatch(rf"ramadan-{r['date'][:4]}-\d\d-\d\d-{VOEUX[r['id']]}-post", k) for k in journal()): continue
        N = [f"{r['id']}.mp4"] if r["format"] == "Reel" else [f"{r['id']}-{i+1}." + ("mp4" if str(i + 1) in (r.get("videos") or "").split(",") else "jpg") for i in range(int(r["images"]))]
        s = Path(stock) if stock else rapatrier(N); F = [s / n for n in N]
        if abs_ := [f.name for f in F if not f.exists()]: raise Stop(f"{r['id']} : fichiers absents {abs_}")
        L.append(dict(id=r["id"], format=r["format"], legende=emotion(r["id"], r["legende"]) if r["format"] == "Reel" else r["legende"], fichiers=F, fin=t + limite, alt=(r.get("texte_alternatif") or "Djerba. " + r["mots_a_l_image"]).strip()[:900]))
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
        try: associer_ou_stop(v["guide"], v["media"]); v["associe"] = True; ecrire(JOURNAL, J); print("ASSOCIÉ ", i, v["guide"])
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
    if len(b) > 60_000_000: return 0
    try: r = subprocess.run(["pdfinfo", "-"], input=b, capture_output=True, timeout=30)
    except subprocess.TimeoutExpired: return 0
    m = re.search(rb"(?m)^Pages:\s+(\d+)", r.stdout); return int(m[1]) if m and not r.returncode else 0
def guides(now, dossier=None):
    """Une publication « Commente MOT » ne part que si le guide promis est complet : le texte et son PDF."""
    d = Path(dossier) if dossier else ICI / "guides"; L = []
    for g in json.loads((d / "guides.json").read_text("utf-8")):
        t = datetime.fromisoformat(f"{g['date']}T{g['heure']}").replace(tzinfo=TUNIS)
        if g.get("canal") == "story" or not t - AVANCE <= now < t + RETARD: continue   # canal story : le guide part en message, annonce par une story, sans publication
        F = [d / "images" / n for n in g["post"]]
        if abs_ := [n for n in g["post"] if not (d / "images" / n).exists()]: raise Stop(f"guide {g['mot']} : images absentes {abs_}")
        if not g.get("pdf") or not (d / "pdf" / g["pdf"]).is_file() or not pages_pdf((d / "pdf" / g["pdf"]).read_bytes()) or not 0 < len(g["reponse"].encode()) <= 700: raise Stop(f"guide {g['mot']} : rien de complet a envoyer")
        if f"Commente {g['mot']}" not in g["legende"] or re.search(r"(?i)un emoji|ce que tu veux", g["legende"]):   # « juste le mot !!! » (proprietaire, 30/12/2026) : la legende doit le demander, lui seul
            raise Stop(f"guide {g['mot']} : la legende doit demander exactement « Commente {g['mot']} », sans autre choix")
        L.append(dict(id=f"guide-{g['mot']}", format="Carrousel" if len(F) > 1 else "Photo", legende=en_anglais(g["mot"], g["legende"]), fichiers=F, alt=g["alt"][:900], guide=g["mot"], fin=t + RETARD))
    return L
def controles():
    """fetes/controles.csv : pour chaque soiree, la page qui l'annonce et l'empreinte de ce qu'elle disait quand on l'a lue."""
    f = ICI / "fetes/controles.csv"; return {c[0]: c[1:] for l in f.read_text("utf-8").splitlines()[1:] if len(c := l.split(";")) == 4} if f.exists() else {}
def page(u):
    sys.path.append(str(ICI / "veille")); import soirees; return soirees.cle(u)
def soiree_sure(p):
    """Relit la page de chaque soiree, a chaque essai et juste avant l'envoi, reportee ou non. Un mot change : quelqu'un doit la relire (python3 veille/soirees.py relu ID)."""
    for u, c in (p.get("pages") or {}).items():
        n = page(u)
        if not n: raise Stop(f"la page de la soirée est illisible, à réessayer : {u}")
        if n != c: raise Stop(f"la page de la soirée a changé, à relire avant de publier : {u}")
def fetes(now, stock=None):
    """Seulement les dates fixes : Ramadan, Aid, Hegire et Mouled attendent l'annonce officielle et ne sont pas dans la liste."""
    L = []; C = controles()
    for r in csv.DictReader((ICI / "fetes/publication.csv").open(encoding="utf-8"), delimiter=";"):
        n = r["fichier"]; t = datetime.fromisoformat(f"{r['date']}T{r['heure']}").replace(tzinfo=TUNIS); post = n.endswith("-post.jpg")
        if not t - AVANCE <= now < t + (RETARD if post else timedelta(hours=2)): continue
        N = [n] + ([n.replace("-post.jpg", "-legende.txt")] if post else []); d = Path(stock) if stock else rapatrier(N, "fetes", "fetes/fetes.sha256")
        L.append(dict(id=f"fete-{Path(n).stem}", format="Photo" if post else "Story", legende=(d / N[1]).read_text("utf-8").strip() if post else "", fichiers=[d / n], alt=f"Visit Djerba, {r['fete']}" if post else "", fin=t + (RETARD if post else timedelta(hours=2)), **({"pages": {C[i][0]: C[i][1]}} if (i := f"fete-{Path(n).stem}") in C else {})))
    return L
ESSAI = dict(trial_params=json.dumps({"graduation_strategy": "SS_PERFORMANCE"}))   # Reel d'essai : non-abonnes d'abord. choix.json dit si le proprietaire veut des essais ou des Reels normaux ; un essai refuse est un echec, jamais un Reel ordinaire a la place
def musique(i):
    """« pour tous les reels je veux systématiquement des chansons / musiques d'autres réels » (proprietaire, 30/12/2026) : v3/annee/musiques.csv, choix fait avec musique.py. Sans chanson choisie et encore disponible, le Reel attend."""
    r = next((x for x in csv.DictReader((ICI / "v3/annee/musiques.csv").open(encoding="utf-8"), delimiter=";") if x["reel"] == i), None)
    if not r: raise Stop(f"{i} : pas de musique choisie (python3 musique.py)")
    try: ok = str(call(r["audio_id"], user_id=ACCOUNT).get("audio_id")) == r["audio_id"]
    except RuntimeError as x: raise Stop(f"{i} : la musique « {r['titre']} » n'est plus proposée par Instagram, en choisir une autre (python3 musique.py) : {str(x)[:120]}")
    if not ok: raise Stop(f"{i} : musique « {r['titre']} » introuvable, en choisir une autre (python3 musique.py)")
    return json.dumps(dict(audio_id=r["audio_id"], audio_volume=100, video_volume=int(r["son_video"])))
REEL_COURT = 30   # « les reels de moins de 30 secondes uniquement en story ! » (proprietaire, 30/12/2026)
SCENES = ICI / "v3/annee/longs.json"
def emotion(i, legende):
    """« sur les reels jamais de contactez nous […] fait pour être partagé au maximum » (proprietaire, 02/01/2027) : la legende reprend la scene du Reel,
    dit a qui l'envoyer, puis garde la description, une reponse utile et les mots de recherche."""
    S = next((r["scene"] for r in json.loads(SCENES.read_text("utf-8")) if r["id"] == i), None)
    if not S: return legende
    P = [p for p in legende.replace("\r", "").split("\n\n") if p.strip()]; utile = next((p for p in P[1:] if "?\n" in p), ""); mots = P[-1]
    F, E = ([x[k].replace("<br>", " ") for x in S] for k in (0, 1))
    return "\n\n".join(x for x in ("\n".join(F[:-1]), F[-1] + " 🤍", P[1], utile, "🇬🇧 " + " ".join(E), mots) if x)
def assez_long(p):
    """« les reels sont TROP courts.. ça passe en story mais jamais en réel » (proprietaire, 30/12/2026) : v3/annee/longs.py monte les versions longues."""
    if p["format"] != "Reel": return
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p["fichiers"][0])], capture_output=True, text=True).stdout.strip() or 0)
    if d < REEL_COURT: raise Stop(f"{p['id']} : {d:.0f} s, trop court pour un Reel ({REEL_COURT} s au moins) : le monter avec v3/annee/longs.py")
sys.path.append(str(ICI / "quotidien"))
def vivre(p):
    """« plus de story sans musique » (proprietaire, 30/12/2026), sauf les infos pratiques (vivant.INFO). Une story du stock encore muette recoit ici un morceau de ses videos ; sans musique possible, elle ne part pas."""
    if p["format"] != "Story" or not p["fichiers"]: return p
    import vivant as V; f = p["fichiers"][0]
    if V.info(p["id"]) or f.suffix == ".mp4" and V.a_du_son(f): return p
    o = Path(tempfile.mkdtemp(prefix="visitdjerba-")) / f"{f.stem}.mp4"
    try: son = V.sonoriser(f, p["id"], o)
    except (V.Muette, OSError, subprocess.SubprocessError) as x: raise Stop(f"{p['id']} : pas de musique, la story ne part pas ({str(x)[:160]})")
    return {**p, "fichiers": [o], "musique": son}
def mentions(p):
    """« identifier à chaque fois les pages, sans afficher le nom sur la story » (proprietaire, 30/12/2026). Meta accepte user_tags sur une story : la page est prevenue, rien ne s'affiche."""
    T = list(p.get("tags") or ()); f = ICI / "veille/pages-stories.csv"
    if f.exists(): T += [r["compte"] for r in csv.DictReader(f.open(encoding="utf-8"), delimiter=";") if r["story"] == p.get("id")]
    return list(dict.fromkeys(T))[:20]
def story(m, u, T):
    a = dict(media_type="STORIES", **{"video_url" if u.endswith(".mp4") else "image_url": u})
    if T:
        try: return call(m, post=True, user_tags=json.dumps([{"username": t} for t in T]), **a)["id"]
        except RuntimeError as x: print("SANS MENTION :", ", ".join(T), "refusé par Meta :", str(x)[:160])   # un conteneur refuse n'existe pas : rien ne part deux fois
    return call(m, post=True, **a)["id"]
def conteneur(p, U):
    m = f"{ACCOUNT}/media"
    if p["format"] == "Reel": return call(m, post=True, media_type="REELS", video_url=U[0], caption=p["legende"], share_to_feed="true", thumb_offset="1200", audio_configuration=musique(p["id"]), **(ESSAI if CHOIX["reels_essai"] else {}))["id"]
    if p["format"] == "Story": return story(m, U[0], mentions(p))
    if len(U) == 1: return call(m, post=True, image_url=U[0], caption=p["legende"], alt_text=p["alt"])["id"]
    # photos et videos peuvent se melanger dans un carrousel ; la premiere, une photo, donne le format 4:5
    K = [call(m, post=True, is_carousel_item="true", **(dict(media_type="VIDEO", video_url=u) if u.endswith(".mp4") else dict(image_url=u, alt_text=p["alt"])))["id"] for u in U]
    for k, u in zip(K, U): wait_ready(k, tries=60, pause=8) if u.endswith(".mp4") else wait_ready(k)
    return call(m, post=True, media_type="CAROUSEL", children=",".join(K), caption=p["legende"])["id"]
def reservations(): return json.loads(ENCOURS.read_text("utf-8")) if ENCOURS.exists() else {}
def reserver(i, **k):
    """Note l'etat d'un envoi ; sans detail, libere la reservation."""
    R = reservations(); r = {**R.pop(i, {}), **k, "qui": machine()}
    if k: R[i] = r
    ecrire(ENCOURS, R) if R else ENCOURS.unlink(missing_ok=True)
def noter(i, media, r, **plus):
    """a : l'heure de Meta. retrouve : l'heure ou l'on a compris qu'un envoi coupe etait parti. media vide : parti pour de bon, mais lequel est-ce sur le compte ? A confirmer a l'oeil."""
    J = journal(); J[i] = dict(media=media, a=(datetime.fromisoformat(r["a"]) if plus and r.get("a") else horloge()).isoformat(timespec="minutes"), **plus, **{k: r[k] for k in ("sceau", "preuve") if r.get(k)}, **({"essai": r["essai"]} if "essai" in r else {}), **({"guide": r["guide"], "libre": r["libre"]} if r.get("guide") else {})); ecrire(JOURNAL, J); reserver(i)
    try:
        d = call(media, fields="permalink,timestamp") if media else {}
        if d.get("permalink"): J[i]["lien"] = d["permalink"]
        if d.get("timestamp"): J[i]["a"] = instant(d).isoformat(timespec="minutes")
        ecrire(JOURNAL, J)
    except (RuntimeError, OSError, ValueError): pass
    if r.get("guide"): associer_en_attente()
    return journal()[i].get("lien", media)
def tout(chemin, champs, pages=4):
    """Toutes les pages d'une liste de Meta, quatre au plus."""
    L, k = [], {}
    for _ in range(pages):
        r = call(f"{ACCOUNT}/{chemin}", fields=champs, limit=100, **k); L += r["data"]; a = r.get("paging", {})
        if not a.get("next") or not a.get("cursors", {}).get("after"): break
        k = {"after": a["cursors"]["after"]}
    return L
def reprendre(i):
    """Un envoi coupe : Meta dit si le media est parti. Rend le conteneur encore utilisable, ou None. Dans le doute, la reservation reste et rien n'est renvoye."""
    r = reservations().get(i)
    if not r: return None
    if i in journal(): reserver(i); return None   # coupe entre le journal et la liberation
    if i in ailleurs({i: r}): raise Stop(f"{i} : une autre machine s'en occupe")
    if not r.get("conteneur"): reserver(i); return None   # coupe avant tout envoi
    if horloge() - datetime.fromisoformat(r["a"]) < timedelta(minutes=2): raise Stop(f"{i} : envoi coupé il y a moins de deux minutes, état encore inconnu")
    try: etat = call(r["conteneur"], fields="status_code")["status_code"]
    except (RuntimeError, OSError, KeyError) as x: raise Stop(f"{i} : état inconnu chez Meta, rien n'est renvoyé ({str(x)[:120]})")
    if etat == "PUBLISHED":
        connus = {str(v.get("media")) for v in journal().values()}; story = r["format"] == "Story"; t = datetime.fromisoformat(r["a"])
        L = [m for m in tout("stories" if story else "media", "id,timestamp" + ("" if story else ",caption")) if m["id"] not in connus and t - timedelta(minutes=1) <= instant(m) <= t + timedelta(minutes=10) and (story or norm(m.get("caption")) == norm(r["legende"]))]
        if story: noter(i, None, r, retrouve=horloge().isoformat(timespec="minutes"), a_confirmer=[m["id"] for m in L])   # une story n'a ni legende ni nom : l'heure seule ne prouve pas laquelle c'est, mais elle est partie
        elif len(L) == 1: noter(i, L[0]["id"], r, retrouve=horloge().isoformat(timespec="minutes"))
        else: raise Stop(f"{i} : déjà parti selon Meta, mais {len(L)} publication(s) avec cette légende. À vérifier à la main, rien n'est renvoyé")
        print("RETROUVÉ ", i, ": il était déjà en ligne" + (", média à confirmer à l'œil" if story else "")); return None
    if etat == "FINISHED": return r["conteneur"]
    if etat in ("ERROR", "EXPIRED"): reserver(i); return None   # Meta l'affirme : jamais parti
    raise Stop(f"{i} : {'Meta le prépare encore' if etat == 'IN_PROGRESS' else f'état {etat} inconnu'}, rien n'est renvoyé")
def instant(m): return datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TUNIS)
def figer(p):
    """Copie privee des fichiers : ce qui est regarde, scelle et envoye est la meme chose, meme si l'original change entre-temps."""
    d = Path(tempfile.mkdtemp(prefix="visitdjerba-")); F = [Path(shutil.copy(f, d / f.name)) for f in p["fichiers"]]; return {**p, "fichiers": F, "sommes": [somme(f) for f in F], "dossier": d}
def feu_vert(p):
    """Tout ce qui peut avoir change pendant la preparation, relu juste avant l'envoi. La pause en dernier."""
    r = reservations().get(p["id"], {})
    if [somme(f) for f in p["fichiers"]] != p["sommes"] or r.get("sceau") != sceau(p): raise Stop("l'image a changé pendant la préparation")
    if r.get("qui") != machine() or ailleurs(reservations()): raise Stop("la réservation est passée à une autre machine")
    if not autorise(p): raise Stop("accord absent ou retiré")
    trop_tot(p); soiree_sure(p)
    if horloge() - datetime.fromisoformat(r["a"]) > timedelta(minutes=2): raise Stop("trop de temps depuis la réservation")
    if p.get("fin") and horloge() >= p["fin"]: raise Stop("l'information a expiré pendant la préparation")
    arret()
def publier(p, now=None):
    p = p if "sommes" in p else figer(p); i = p["id"]; c = reprendre(i)
    if i in journal(): return journal()[i].get("lien", "")
    assez_long(p)
    if c and reservations()[i].get("sceau") != sceau(p): c = None   # image, legende, format, texte alternatif ou essai change : l'ancien conteneur n'est jamais parti, on n'y revient pas
    d = DIFF / i; parti = False
    try:
        d.mkdir(parents=True, exist_ok=True); [shutil.copy(f, d / f.name) for f in p["fichiers"]]
        reserver(i, a=horloge().isoformat(timespec="seconds"), sommes=p["sommes"], sceau=sceau(p), preuve=p.get("preuve"), format=p["format"], legende=p["legende"], conteneur=c, **({"essai": CHOIX["reels_essai"]} if p["format"] == "Reel" else {}), **({"guide": p["guide"], "libre": f"Commente {p['guide']}" not in p["legende"]} if p.get("guide") else {}))
        sha = pousser(f"Diffusion {i}", bail=i)
        if i in journal(): raise Stop("déjà publié par une autre machine")
        if not c:
            U = [BRUT.format(sha=sha, f=f"{i}/{f.name}") for f in p["fichiers"]]
            for u in U:
                if not any(url_exists(u) or time.sleep(3) for _ in range(6)): raise Stop("fichier pas encore lisible : " + u)
            c = conteneur(p, U)
        wait_ready(c, tries=60, pause=8); arret()
        reserver(i, conteneur=c, a=horloge().isoformat(timespec="seconds")); pousser(f"Envoi {i}", bail=i)   # ecrit et pousse avant l'envoi : une coupure laisse une trace
        feu_vert(p); parti = True
        return noter(i, call(f"{ACCOUNT}/media_publish", post=True, creation_id=c)["id"], reservations()[i])   # jamais relance ici : reprendre() demande d'abord a Meta
    except BaseException:
        if not parti: reserver(i)   # rien n'est parti, c'est certain : la place est libre
        raise
    finally:
        shutil.rmtree(d, ignore_errors=True)
        try: pousser(f"Journal {i}")
        except (Stop, subprocess.CalledProcessError) as x: print("À POUSSER ", i, ": le journal est à jour ici, pas encore sur GitHub :", x)
def serie(i):
    """Seules suites permises sans attendre 25 minutes : arrivees et departs de Tunis, et les tableaux du premier jour du Ramadan."""
    return re.sub(r"-(arrivees|departs)$", "", i) if "vols-tunis" in i else re.sub(r"^(ramadan-\d{4}-\d\d-\d\d)-(mois-.*|imsak-iftar)$", r"\1", i)
def trop_tot(p):
    """Leve Tot, avec l'heure du prochain essai, si une autre story ou publication est trop proche. Compte tout ce qui est en ligne, le fait main compris, et les envois dont on ignore encore le sort."""
    t = horloge(); V = [x for x in en_ligne() if x[1] != p["id"]]
    if p["format"] == "Story":
        if "utile-alerte" in p["id"]: return   # une alerte meteo n'attend pas
        a = max((x for x, i, f in V if f == "Story" and not (i and serie(i) == serie(p["id"]))), default=None)
        if a and t - a < ECART: raise Tot(f"une story est partie à {a:%H:%M}", (a + ECART + timedelta(minutes=1)).replace(second=0, microsecond=0))
        return
    F = [x for x, i, f in V if f == "Fil"]; n = sum(x.date() == t.date() for x in F)
    if n >= EXCEPTIONS.get(t.date().isoformat(), MAX_FIL): raise Tot(f"déjà {n} publication(s) aujourd'hui", datetime.combine(t.date() + timedelta(days=1), datetime.min.time(), TUNIS))
    if F and t - max(F) < ECART_FIL: raise Tot(f"une publication est partie à {max(F):%H:%M}, il faut trois heures", max(F) + ECART_FIL)
def en_ligne():
    J = journal(); N = {str(v.get("media")): k for k, v in J.items()}; h = lambda x: (d if (d := datetime.fromisoformat(x)).tzinfo else d.replace(tzinfo=TUNIS))
    V = [(instant(m), N.get(m["id"]), "Story") for m in tout("stories", "id,timestamp")] + [(instant(m), N.get(m["id"]), "Fil") for m in call(f"{ACCOUNT}/media", fields="id,timestamp", limit=25)["data"]]
    V += [(h(v["a"]), k, "Story") for k, v in J.items() if v.get("a") and re.match(r"story-|jeu-|fete-.*-story$|ramadan-.*(?<!-post)$", k)]
    return V + [(h(r["a"]), k, "Story" if r.get("format") == "Story" else "Fil") for k, r in reservations().items() if r.get("conteneur")]
def file(): return json.loads(FILE.read_text("utf-8")) if FILE.exists() else {}
def reporter(p, quoi, e):
    """Un envoi trop proche attend dans file.json, avec son sceau : la meme image, ou rien."""
    F = {k: v for k, v in file().items() if v["fin"][:10] >= str(horloge().date() - timedelta(days=7))}; fin = p.get("fin") or horloge() + RETARD; ok = e.quand < fin
    F[p["id"]] = dict(quoi=quoi, vu=p.get("vu", ""), sceau=sceau(p), prochain=e.quand.isoformat(timespec="minutes"), fin=fin.isoformat(timespec="minutes"), essais=F.get(p["id"], {}).get("essais", 0) + 1, etat="attend" if ok else "abandonné : trop tard"); ecrire(FILE, F); return ok
def urgence(i): return 0 if "alerte" in i else 1 if i.startswith("story-") else 2 if i.startswith("fete-") else 3
def dus(now):
    """Les envois reportes dont l'heure est venue. Chacun est reconstruit et revalide par sa propre regle : perime ou disparu, il est abandonne et note."""
    F = file(); L = []
    for i, v in sorted(F.items(), key=lambda x: (urgence(x[0]), x[1]["fin"])):
        if v["etat"] != "attend" or datetime.fromisoformat(v["prochain"]) > now: continue
        if i in journal(): v["etat"] = "publié"; continue
        try: p = next((p for p in liste(v["quoi"], now) if p["id"] == i), None)
        except Stop as e: p = None; print("REPORT ", i, ":", e)
        if not p or now >= datetime.fromisoformat(v["fin"]): v["etat"] = "abandonné : expiré"; print("ABANDONNÉ ", i, ": l'information n'est plus à jour"); continue
        L.append((p, v))
    if F != file(): ecrire(FILE, F)
    return L
def suivi(now):
    """Une ligne par jour : le nombre d'abonnes, pour voir ce qui marche."""
    f = ICI / "suivi.csv"; t = f.read_text("utf-8") if f.exists() else "date;abonnes;publications\n"
    if f"{now.date()};" not in t: r = call(ACCOUNT, fields="followers_count,media_count"); f.write_text(t + f"{now.date()};{r['followers_count']};{r['media_count']}\n", "utf-8")
def autorise(p):
    """accords.txt : « id;accord donne le;adresse https de l'annonce officielle ou de la relecture;valable du;valable au;sceau ». Une ligne incomplete, expiree ou pour une autre image ne vaut rien."""
    if p["id"] not in SOUS_ACCORD: return True
    for l in ACCORDS.read_text("utf-8").splitlines() if ACCORDS.exists() else ():
        c = [x.strip() for x in l.split(";")]
        if c[0] != p["id"] or len(c) != 6: continue
        try: a, d, f = (datetime.fromisoformat(x).date() for x in (c[1], c[3], c[4]))
        except ValueError: continue
        j = horloge().date()
        if a <= j and d <= j <= f and re.match(r"https://[^\s/]+\.[^\s]+", c[2]) and c[5] == sceau(p): return True
    return False
def sceau(p):
    """Tout ce qui part : images dans l'ordre, legende, texte alternatif, heure de lecture et d'observation, limite de validite. Un mot change, le sceau change."""
    return hashlib.sha256(json.dumps([p["id"], p["format"], p["legende"], p["alt"], p.get("guide"), p["fin"].isoformat() if p.get("fin") else None, p.get("preuve"), p.get("sommes") or [somme(f) for f in p["fichiers"]]] + ([CHOIX["reels_essai"]] if p["format"] == "Reel" else []), ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def lancer(L, now, apply, vus=(), quoi=None):
    """vus : « nom=sceau » des images du jour regardees une par une. Une image refusee n'a pas de sceau donne, donc ne part jamais, meme encore fraiche."""
    if not apply: return envoyer(L, now, False, vus, quoi)
    try:
        arret()
        with verrou():
            fusionner()
            if o := ailleurs(reservations()): raise Stop(f"une autre machine publie déjà ({', '.join(o)})")
            code = envoyer(L, now, True, vus, quoi); D = dus(horloge())
            for p, v in D: code = envoyer([p], now, True, [f"{v['vu']}={v['sceau']}"], v["quoi"], v["sceau"]) or code
            for i, v in (F := file()).items():
                if i in journal(): v["etat"] = "publié"
            if F != file(): ecrire(FILE, F)
            pousser("Etat des envois"); return code
    except Stop as e: print("ARRÊT :", e); return 1
def envoyer(L, now, apply, vus, quoi=None, attendu=None):
    code = 0
    if apply:
        for i in list(reservations()):
            try: reprendre(i)
            except Stop as e: print("INCERTAIN ", e); code = 1
        if associer_en_attente(): code = 1
    J = journal()
    if not L: print("Rien à publier maintenant."); return code
    ligne = {norm(m.get("caption")) for m in tout("media", "caption")}
    for p in L:
        if p["id"] in J or p["legende"] and norm(p["legende"]) in ligne: print("DÉJÀ PUBLIÉ ", p["id"]); continue
        original = [p.get("apercu") or (p["fichiers"] or [""])[0]]
        try: p = figer(vivre(p))
        except Stop as e: print("ÉCHEC ", e); code = 1; continue
        try:
            s = f"{p['vu']}={sceau(p)}" if p.get("vu") else ""
            if not apply: print("SIMULATION ", p["id"], p["format"], [f.name for f in p["fichiers"]], "|", p["legende"][:90].replace("\n", " ") + (f"si l'image est bonne : --vu {s}" if s else f" | accord à noter dans accords.txt, sceau {sceau(p)}" if p["id"] in SOUS_ACCORD else "")); continue
            if not autorise(p): print("BLOQUÉ ", p["id"], ": il faut une ligne complète et à jour dans accords.txt (annonce officielle ou relecture)"); code = 1; continue
            if s and s not in vus: print("PAS REGARDÉE ", p["id"], f": ouvre {original[0]}, puis relance avec --vu {s}" if not any(v.startswith(p["vu"] + "=") for v in vus) else ": l'image ou ses données ont changé depuis, regarde-la à nouveau"); code = 1; continue
            if attendu and attendu != sceau(p): print("ABANDONNÉ ", p["id"], ": le contenu reporté a changé"); code = 1; continue
            trop_tot(p); soiree_sure(p); print("PUBLIÉ ", p["id"], publier(p, now))
        except Tot as e:
            if quoi: print("TROP TÔT ", p["id"], ":", e, f"(pas un échec : gardé dans la file, relance « python3 publier.py file --apply » à partir de {e.quand:%H:%M}, une seule fois)" if reporter(p, quoi, e) else "(abandonné : l'information ne sera plus à jour)")
            else: print("TROP TÔT ", p["id"], ":", e, f"(pas un échec : relance à partir de {e.quand:%H:%M})")
            code = 1
        except (Stop, RuntimeError, OSError, subprocess.CalledProcessError) as e: print("ÉCHEC ", p["id"], ":", e); code = 1
        finally: shutil.rmtree(p["dossier"], ignore_errors=True)
    return code
def liste(quoi, now, stock=None):
    ret = ICI / "v3/annee/retirees.txt"
    return {"midi": lambda: midi(now), "utile": lambda: utile(now), "story": lambda: stories(now), "pharmacies": lambda: stories(now, ("pharmacies",)), "actu": lambda: stories(now, ("actu",)), "guides": lambda: guides(now, stock), "fetes": lambda: fetes(now, stock),
            "jeux": lambda: jeux(now, stock), "annee": lambda: annee(now, stock, ret.read_text().split() if ret.exists() else ()), "file": lambda: [] }[quoi]()
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("quoi", choices=["midi", "story", "pharmacies", "jeux", "guides", "fetes", "actu", "annee", "utile", "file"]); A.add_argument("--stock", help="dossier local, a la place du depot prive"); A.add_argument("--apply", action="store_true"); A.add_argument("--now", help="simulation seulement"); A.add_argument("--vu", nargs="*", default=[], help="nom=sceau de chaque image du jour regardee"); a = A.parse_args()
    if a.now and a.apply: A.error("--now est réservé à la simulation")
    now = datetime.fromisoformat(a.now).replace(tzinfo=TUNIS) if a.now else datetime.now(TUNIS)
    if a.apply:
        try: arret()
        except Stop as e: print("ARRÊT :", e); sys.exit(1)
        try: suivi(now)
        except Exception as e: print("Suivi des abonnés non noté :", e)
    if a.quoi == "file" and not a.apply: print(json.dumps(file(), ensure_ascii=False, indent=1)); sys.exit(0)
    try: sys.exit(lancer(liste(a.quoi, now, a.stock), now, a.apply, a.vu, a.quoi))
    except Stop as e: print("ARRÊT :", e); sys.exit(1)
