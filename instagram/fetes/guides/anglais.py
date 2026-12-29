"""Version anglaise des guides : meme structure, memes photos ou d'autres, chaque texte francais remplace par sa traduction. Ne publie rien.
python3 anglais.py PHOTOS SORTIE lire MOT ...      ecrit SORTIE/MOT.fr.txt : un texte francais par ligne, dans l'ordre
python3 anglais.py PHOTOS SORTIE ranger MOT ...    lit SORTIE/MOT.en.txt (meme nombre de lignes, « = » : inchange) et range anglais/MOT.json
python3 anglais.py PHOTOS SORTIE faire MOT ...     cree SORTIE/Visit-Djerba-MOTANGLAIS.pdf et met guides-en.json a jour. Un texte francais change sans traduction arrete la fabrication."""
import json, re, subprocess, sys, tempfile, types
from pathlib import Path
ICI = Path(__file__).resolve().parent; a_ = sys.argv; GU = ICI.parents[1] / "guides"; sys.path[:0] = [str(GU), str(GU.parent / "quotidien")]
MOTS = dict(x.split("=") for x in "AGENDA=EVENTS SEMAINE=WEEK SORTIES=NEWYEAR FAMILLE=FAMILY VOYAGE=TRAVEL BUDGET=PRICES ACTIVITES=IDEAS FLAMANTS=FLAMINGOS BEBE=BABY ECLIPSE=SOLAR PREMIER=FIRST HIVER=WINTER ADOS=TEENS SOIR=NIGHT RAMADAN=IFTAR SUD=SAHARA GOURMAND=FOOD COUPLE=ROMANCE PARENTS=KIDS TAXI=CAB FAQ=ANSWERS PRATIQUE=TIPS ZERO=NOCOST HOUMTSOUK=OLDTOWN MER=BEACH TUNISIE=ROADTRIP JOURNEE=ONEDAY WEEKEND=TWODAYS PHOTO=PICTURES MARCHE=MARKET MIDOUN=FRIDAY PATRIMOINE=HERITAGE AMIS=FRIENDS ARTISAN=CRAFTS PLUIE=RAIN SOLO=ALONE SPORT=ACTIVE CALME=SLOW FILM=STARWARS VALISE=PACKING RETOUR=RETURN SAISON=WEATHER TROISJOURS=THREEDAYS DORMIR=HOTELS".split())
FIN = "The full guide is in the PDF. An activity, a table or a desert trip? Contact us here to book"
def change(t, L):
    for a, b in L: assert a in t, a; t = t.replace(a, b)
    return t
FAB = [("<html lang=fr>", "<html lang=en>"), ("Garde ce guide pour ton voyage", "Keep this guide for your trip"), ('"Le conseil|"', '"Our tip|"'), ("[0])} : </b>", "[0])}: </b>"), ('"À savoir,", "Avant de partir"', '"Good to know,", "Before you go"'),
 ("Activité, table ou désert ?<br>Contacte-nous pour réserver : @visitedjerba", "An activity, a table or the desert?<br>Contact us to book: @visitedjerba"), ('"Ton guide,", "Dans l’ordre"', '"Your guide,", "Page by page"'), ('"À savoir,", "avant de partir"', '"Good to know,", "before you go"'),
 ('a = a.rstrip(","); return a, (" " if b.split()[0] in ("Et", "Ou") else " : ") + (b if b', 'q = a.endswith("?"); s = a.endswith(","); a = a.rstrip(","); return a, (" " if q or not s or b.split()[0] in ("And", "Or", "In", "At", "For", "With", "Without") else ": ") + (b if q or b'), ('"Lundi", "Mos"', '"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "Guellala", "Midoun", "I", "January", "April", "July", "October", "Luke’s", "Google", "Star", "Mos"')]
MAG = [('("Ce soir,", "Tu as envie de quoi ?")', '("Tonight,", "What do you fancy?")'), ('"Le conseil")} : </b>', '"Our tip")}: </b>'), ('"Carte"', '"Map"'), (", en saison", ", in season"), ("Touche un nom : Google Maps s’ouvre", "Tap a name to open Google Maps"), ('"Prénom"', '"First name"'), ('"Son plus beau souvenir"', '"Best memory"'), ("Écris à @visitedjerba", "Message @visitedjerba"), ("Nos autres guides", "More guides"), ("Ils sortent un par un sur notre compte.", "Coming out one by one on our account.")]
def module(nom, f, L): m = types.ModuleType(nom); m.__file__ = str(f); sys.modules[nom] = m; exec(compile(change(f.read_text("utf-8"), L), str(f), "exec"), m.__dict__); return m
B = module("fabrique", GU / "fabrique.py", FAB); Zm = module("magazine_en", ICI / "magazine.py", MAG)
sys.argv = ["x", a_[1], "/tmp/rien", "AUCUN"]; FA = ICI / "fabriquer.py"
src = change(FA.read_text("utf-8"), [("\nmain(sys.argv[1], sys.argv[2], sys.argv[3:])", ""), ("Path(__file__)", "Path(FICHIER)"), ('charge("magazine", ICI / "magazine.py")', "MAGAZINE"), ("Ouvrir la carte", "Open the map")])
G_ = {"FICHIER": str(FA), "__name__": "g", "MAGAZINE": Zm}; exec(src, G_); T, Photos = G_["T"], G_["Photos"]; F0 = dict(B.FICHES); F_ = {**F0, **G_["F"]}
AUTRES = {g["mot"]: {**g, "dm": B.C[g["mot"]], "fiches": B.F[g["mot"]].split(), "pages": [(*x[:4], c) for x, c in zip(g["pages"], B.K[g["mot"]], strict=True)], "autre": True} for g in B.L if g["mot"] not in {x["mot"] for x in T.L}}   # guides de ../../guides/contenu.py
SAUF = {"mot", "photo", "sources", "tags", "legende_ig", "public", "cle", "modele", "insta", "carte", "cols", "Q", "fiches", "gros", "magazine"}
PHO = re.compile(r"^(?:[lk]:[\w-]+|P\d\d|WM-\d+|D\d+|[\dA-Z][\w-]{1,9})@[\d.]+,[\d.]+$|^\d{3}$")
HEURE = re.compile(r"^(\d{1,2}) h(?: (\d\d))?$")
DUREE = False   # ACTIVITES : « 6 h » y est une duree
def heure(o):
    a, b = HEURE.match(o).groups(); a = int(a)
    if DUREE: assert b in (None, "30"), o; return f"{a}{'.5' if b else ''} hrs"
    return "Noon" if a == 12 and not b else f"{a % 12 or 12}{'.' + b if b else ''} {'pm' if a >= 12 else 'am'}"
def passe(o, f, non, k=""):   # applique f a chaque texte visible
    if isinstance(o, dict): return {c: v if c in SAUF or (c == "legende" and "tags" in o) else passe(v, f, non, c) for c, v in o.items()}
    if isinstance(o, (list, tuple)): return type(o)(passe(v, f, non, k) for v in o)
    if isinstance(o, str) and HEURE.match(o): return heure(o)
    return f(o) if isinstance(o, str) and len(o) > 1 and re.search(r"[^\W\d_]", o) and not PHO.match(o) and o not in non else o
def prend(m):
    g = next((x for x in T.L if x["mot"] == m), None) or AUTRES[m]; non = {x[3]["cle"] for x in g["pages"] if isinstance(x[3], dict)} | set(g.get("Q", {})) | {x[3]["modele"] for x in g["pages"] if isinstance(x[3], dict) and "modele" in x[3]}
    R = json.loads((ICI / "reponses.json").read_text("utf-8"))["pdf"]
    return {**g, "fiche_": [(F0 if "autre" in g else F_)[k] for k in g["fiches"]], "phrase_": R[m]}, non
PRIX = "Prix et horaires relevés fin décembre 2026. Ils peuvent changer : appelle avant de te déplacer."
def textes(m):
    if m == "COMMUN": return list(dict.fromkeys([s for v in F_.values() for s in COM(v)] + [PRIX]))
    g, non = prend(m); L = []; passe(g, lambda t: L.append(t) or t, non); return list(dict.fromkeys(L))
def lire(d, mots):
    for m in mots: L = [t.replace("\n", "\\n") for t in textes(m) if m == "COMMUN" or t not in commun()]; (d / f"{m}.fr.txt").write_text("\n".join(L), "utf-8"); print(m, len(L), sum(map(len, L)))
def commun(): f = ICI / "anglais/COMMUN.json"; return json.loads(f.read_text("utf-8")) if f.exists() else {}
def dico(m): f = ICI / f"anglais/{m}.json"; return {**commun(), **(json.loads(f.read_text("utf-8")) if f.exists() else {})}
def memoire():   # une phrase deja traduite dans un autre guide se reprend telle quelle
    M = {}
    for f in sorted((ICI / "anglais").glob("*.json")):
        if f.stem not in ("photos", "COMMUN", "a-vous"): M |= {a: b for a, b in json.loads(f.read_text("utf-8")).items()}
    return M
def ranger(d, mots):   # MOT.en.txt : une ligne par texte, ou « 12|texte » d'apres les numeros de MOT.fr.txt, les lignes absentes venant de la memoire
    for m in mots:
        deja = commun() if m != "COMMUN" else {}; A = [t for t in textes(m) if t not in deja]; E = (d / f"{m}.en.txt").read_text("utf-8").rstrip("\n").split("\n")
        if re.match(r"\d+\|", E[0]):
            Z = dict(x.split("|", 1) for x in E); W = memoire(); E = [Z.get(str(i)) or W.get(a) for i, a in enumerate(A, 1)]; print(f"{m} repris :", [f"{a} => {b}" for i, (a, b) in enumerate(zip(A, E), 1) if str(i) not in Z and len(a) < 26]); vide = [f"{i} {a}" for i, (a, b) in enumerate(zip(A, E), 1) if not b]
            assert not vide and all(int(k) <= len(A) for k in Z), (m, vide)
        assert len(A) == len(E), (m, len(A), len(E))
        X = {a: a if b == "=" else b.replace("\\n", "\n") for a, b in zip(A, E)}; (ICI / "anglais").mkdir(exist_ok=True); (ICI / f"anglais/{m}.json").write_text(json.dumps(X, ensure_ascii=False, indent=0), "utf-8")
        for a, b in X.items():   # les nombres doivent se retrouver ; une heure de l'apres-midi change de forme
            n = lambda s: sorted(re.findall(r"\d+", s)); h = lambda s: re.sub(r"\b(1[3-9]|2[0-3]) h\b", lambda k: str(int(k[1]) - 12), s)
            if n(a) != n(b) and n(h(a)) != n(b): print(m, "NOMBRES", a, "=>", b)
def COM(v): L = []; passe(v, lambda t: L.append(t) or t, set()); return L
LIBRES = {*json.loads((ICI / "anglais/a-vous.json").read_text("utf-8")), "huileries-souterraines-05"}   # photos de l'agence (« à vous » dans le catalogue), et une CC0
def propres(o, R):   # une photo qui demande un credit est remplacee par une photo de l'agence
    if isinstance(o, dict): return {c: propres(v, R) for c, v in o.items()}
    if isinstance(o, (list, tuple)): return type(o)(propres(v, R) for v in o)
    return R.get(o.split("@")[0], o) if isinstance(o, str) and PHO.match(o) else o
def photos_de(o): return sum(map(photos_de, o.values() if isinstance(o, dict) else o), []) if isinstance(o, (dict, list, tuple)) else [o] if isinstance(o, str) and "@" in o and PHO.match(o) else []
def faire(d, mots):
    global DUREE
    M = Photos(a_[1]); f = GU / "guides-en.json"; S = {g["fr"]: g for g in (json.loads(f.read_text("utf-8")) if f.exists() else [])}; PH = json.loads((ICI / "anglais/photos.json").read_text("utf-8")); P = B.programme()
    for m in mots:
        DUREE = m == "ACTIVITES"; D = dico(m); g, non = prend(m); print("  heures :", [x for x in re.findall(r"['\"](\d{1,2} h(?: \d\d)?)['\"]", str(g))]); manque = [t for t in textes(m) if t not in D]; assert not manque, (m, manque[:3]); g = passe(g, lambda t: re.sub(r"(\d) (am|pm)\b", "\\1\u00a0\\2", re.sub(r"\b(\d) h (\d\d)\b", r"\1h\2", D[t])), non); en = MOTS[m]
        for k, v in PH.get(m, {}).items():
            if k == "0": g["photo"] = g["photo"] if v == "=" else v   # « = » : la couverture francaise est la plus belle
            else: x = list(g["pages"][int(k) - 1]); x[0] = v; g["pages"][int(k) - 1] = tuple(x)
        if "autre" in g: g["fiche_"] = [(F_[k][0] if k in G_["F"] else PH["fiches"][k], *v[1:]) for k, v in zip(g["fiches"], g["fiche_"])]
        g = {**propres(g, PH["*"]), "photo": g["photo"] if "0" in PH.get(m, {}) else propres(g["photo"], PH["*"])}; VUES = [x for x in photos_de([g["photo"], g["pages"], g["fiche_"]])]
        for x in VUES: M.photo(x)   # la photo existe ; toutes sont autorisees (proprietaire, 28/12/2026)
        dou = {x.split("@")[0] for x in VUES if [y.split("@")[0] for y in VUES].count(x.split("@")[0]) > 1}; dou and print("  deux fois :", dou)
        for k, v in zip(g["fiches"], g["fiche_"]): B.FICHES[f"{k}_{m}"] = v
        assert "—" not in str(g), m; B.F[m] = " ".join(f"{k}_{m}" for k in g["fiches"]); B.K[m] = [x[4] if len(x) > 4 else "" for x in g["pages"]]; sortie = d / f"Visit-Djerba-{en}.pdf"
        with tempfile.TemporaryDirectory() as t: n = B.pdf(M, g, sortie, t)
        assert n, m; rep = g["dm"] + "\n\n" + FIN; assert len(rep.encode()) < 700, (m, len(rep.encode()))
        S[m] = dict(mot=en, fr=m, titre=g["titre"].replace(" /", ""), pdf=sortie.name, reponse=rep, phrase=g["phrase_"]) | ({"fin": P[m]["fin"]} if P[m].get("fin") else {}); print(en, n, "pages", sortie.stat().st_size // 1024, "Ko")
        x = subprocess.run(["pdftotext", sortie, "-"], capture_output=True, text=True).stdout
        for l in x.split("\n"):
            if re.search(r"\b(?:le|les|des|du|une|un|et|est|avec|pour|dans|sur|ou|où|ton|tes|ta|au|aux|à|en|pas|jours?|heures?|fermée?|matin|soir)\b|\d ?h\b| [:?!]", l): print("  a voir :", l)
    f.write_text(json.dumps(sorted(S.values(), key=lambda g: list(P).index(g["fr"])), ensure_ascii=False, indent=1), "utf-8")
if __name__ == "__main__":
    d = Path(a_[2]).resolve(); d.mkdir(parents=True, exist_ok=True); dict(lire=lire, ranger=ranger, faire=faire)[a_[3]](d, a_[4:])
