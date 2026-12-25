"""Doublons : fichiers, images, vidéos, textes, concepts et rotation.
Un doublon d'image ou de texte est un indice : au-delà du cas sûr, c'est un humain qui tranche.
  python3 doublons.py calibrer [DOSSIER_IMAGES]   mesure faux acceptés et faux rejets"""
import difflib, re, subprocess, sys, unicodedata
from datetime import date
from functools import lru_cache
import cv2, numpy as np
from scipy.fft import dctn
from base import analyse, fichiers, liste, sha256, tous

SIGNALER, REVOIR = 5, 10      # distances pHash, règle du pack
POINTS = 30                   # points communs alignés (ORB + homographie) : voir « calibrer »
TEXTE = 0.55                  # ressemblance de deux textes : voir « calibrer »
PLANS = 0.5                   # part d'une vidéo retrouvée dans l'autre
VIDEO = {".mp4", ".mov", ".webm", ".m4v"}


# --- images ---
def gris(f):
    im = cv2.imread(str(f), cv2.IMREAD_GRAYSCALE)
    if im is None:
        raise ValueError(f"image illisible : {f}")
    return im


def phash(im):
    d = dctn(cv2.resize(im, (32, 32), interpolation=cv2.INTER_AREA).astype(float), norm="ortho")[:8, :8].ravel()
    return f"{int(''.join('1' if x else '0' for x in d > np.median(d[1:])), 2):016x}"


def distance(a, b):
    return (int(a, 16) ^ int(b, 16)).bit_count()


def variantes(im):
    """pHash de l'image, de son miroir, et de trois recadrages centrés (90, 80, 70 %) avec leur miroir."""
    h, w = im.shape
    r = []
    for t in (1, .9, .8, .7):
        y, x = int(h * (1 - t) / 2), int(w * (1 - t) / 2)
        c = im[y:h - y, x:w - x]
        r += [phash(c), phash(c[:, ::-1])]
    return r


def distances(a, b):
    """(distance directe ou miroir, distance avec recadrages centrés)"""
    return min(distance(a[0], b[0]), distance(a[0], b[1])), min(min(distance(a[0], x) for x in b), min(distance(b[0], x) for x in a))


@lru_cache(400)
def reperes(f, miroir=False):
    im = gris(f)
    e = 640 / max(im.shape)
    im = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_AREA)
    k, d = cv2.ORB_create(700).detectAndCompute(im[:, ::-1] if miroir else im, None)
    return np.float32([p.pt for p in k]).reshape(-1, 2), d


def points_communs(f, g):
    """Nombre de détails alignés entre deux images, miroir compris. Attrape aussi les recadrages décentrés."""
    pb, db_ = reperes(str(g))
    mieux = 0
    for miroir in (False, True):
        pa, da = reperes(str(f), miroir)
        if da is None or db_ is None or min(len(da), len(db_)) < 8:
            continue
        m = [x[0] for x in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(da, db_, k=2) if len(x) == 2 and x[0].distance < .75 * x[1].distance]
        if len(m) >= 8:
            H, ok = cv2.findHomography(pa[[x.queryIdx for x in m]], pb[[x.trainIdx for x in m]], cv2.RANSAC, 4)
            mieux = max(mieux, int(ok.sum()) if H is not None else 0)
    return mieux


# --- vidéos ---
def images_video(f, ips=2, taille=(108, 192)):
    """Images grises échantillonnées, lues avec ffmpeg."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"fps={ips},scale={taille[0]}:{taille[1]},format=gray", "-f", "rawvideo", "-"], capture_output=True, timeout=50)
    v = np.frombuffer(r.stdout, np.uint8).reshape(-1, taille[1], taille[0])
    if r.returncode or not len(v):
        raise ValueError(f"vidéo illisible : {f}")
    return v


def empreinte_video(f):
    return [[phash(i), phash(i[:, ::-1])] for i in images_video(f)]


def part_commune(a, b):
    """Part des images de la vidéo la plus courte retrouvées dans l'autre, quel que soit l'ordre."""
    if len(a) > len(b):
        a, b = b, a
    return sum(any(min(distance(x[0], y[0]), distance(x[0], y[1])) <= REVOIR for y in b) for x in a) / max(1, len(a))


# --- textes ---
VIDES = set("a au aux avec ce ces cette c d dans de des du elle en et est il ils je j l la le les leur lui ma mais me mes mon n ne nos notre nous on ou par pas pour qu que qui s sa se ses si son sur ta te tes toi ton tu un une vos votre vous y ca ici".split())
MEMES = [x.split() for x in ("mer eau plage sable rivage", "voir regarder observer admirer", "manger gouter deguster", "adresse endroit lieu coin", "bon meilleur excellent top",
         "garder enregistrer sauvegarder noter", "partager envoyer", "ami copain pote", "preferer choisir aimer", "revenir rentrer retour retrouver", "matin aube lever reveil", "soir crepuscule coucher",
         "vacance sejour voyage", "conseiller recommander proposer", "souvenir rappeler memoire", "dire raconter commenter", "pause souffler repos", "manquer")]


def mots(t):
    t = unicodedata.normalize("NFD", t.lower().replace("œ", "oe")).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", t)


def racine(m):
    return re.sub(r"(ements?|ations?|er|ez|es|ent|ons|e|s|x)$", "", m)[:6] if len(m) > 3 else m


GROUPE = {racine(m): f"#{i}" for i, g in enumerate(MEMES) for m in g}


def ressemblance(a, b):
    """0 à 1. Mots racines + petits groupes de synonymes, ou lettres dans l'ordre. Ne comprend pas le sens."""
    A, B = ({GROUPE.get(racine(m), racine(m)) for m in mots(t) if m not in VIDES} for t in (a, b))
    lettres = difflib.SequenceMatcher(None, " ".join(mots(a)), " ".join(mots(b))).ratio()
    if not mots(a) or not mots(b):
        return 0.0
    if len(A) < 2 or len(B) < 2:
        return lettres if lettres > .8 else 0.0
    return max(2 * len(A & B) / (len(A) + len(B)), lettres if lettres > .8 else 0.0)


def questions(t):
    return [q.strip() for q in re.findall(r"[^.!?\n]+\?", t or "")]


# --- contrôle d'une publication ---
def jours(a, b):
    try:
        return abs((date.fromisoformat(a["date"][:10]) - date.fromisoformat(b["date"][:10])).days)
    except (TypeError, ValueError):
        return None  # sans date, on ne peut pas dire que l'écart suffit


def controler(db, post):
    """Compare aux publications placées avant celle-ci : la première d'une paire reste, la suivante est signalée."""
    r, tout = [], tous(db, "post")
    rang = lambda p: (p.get("date") or "", p.get("position") or 0, p["id"])
    avant = [p for p in tout if p["id"] != post["id"] and rang(p) < rang(post)]
    exc = {e.get("type"): e for e in liste(post.get("exceptions")) if e.get("motif") and e.get("par") and e.get("nouveaute")}

    def dire(motif, bloque=True, type_="archive"):
        if bloque and type_ in exc:
            bloque, motif = False, f"{motif} Exception de {exc[type_]['par']} : {exc[type_]['motif']} ({exc[type_]['nouveaute']})"
        r.append(dict(code="DUPLICATE", motif=motif, bloque=bloque))

    miens = [f for f in fichiers(post) if f and f.is_file()]
    if len({sha256(f) for f in miens}) < len(miens):
        dire("Le même fichier apparaît deux fois dans cette publication.")
    for p in avant:
        ecart, nom = jours(post, p), f"« {p.get('titre') or p['id']} » ({p['id']})"
        for f in miens:
            for g in fichiers(p):
                if not g or not g.is_file():
                    continue
                if sha256(f) == sha256(g):
                    dire(f"Le fichier {f.name} est exactement le même que dans {nom}.")
                elif {f.suffix.lower(), g.suffix.lower()} <= VIDEO:
                    part = part_commune(analyse(db, f, "video", empreinte_video), analyse(db, g, "video", empreinte_video))
                    if part >= .15:
                        dire(f"{part:.0%} des images de cette vidéo sont déjà dans {nom}, même si l'ordre change.", part >= PLANS)
                elif not {f.suffix.lower(), g.suffix.lower()} & VIDEO:
                    d, dv = distances(*(analyse(db, x, "phash", lambda y: variantes(gris(y))) for x in (f, g)))
                    if d <= SIGNALER:
                        dire(f"L'image {f.name} est quasiment la même que dans {nom} (écart {d} sur 64).")
                    elif d <= REVOIR or dv <= SIGNALER or analyse(db, f, f"points {sha256(g)}", lambda y: points_communs(y, g)) >= POINTS:
                        dire(f"L'image {f.name} ressemble à celle de {nom} : compare-les à l'œil.", False)
        a, b = liste(post.get("assets")), liste(p.get("assets"))
        if a and b and a[0] == b[0] and (ecart is None or ecart < 90):
            dire(f"L'image principale est la même que dans {nom}, à moins de 90 jours.")
        elif set(a) & set(b):
            dire(f"Un média est partagé avec {nom}.", False)
        s = ressemblance(post.get("titre") or "", p.get("titre") or "")
        if mots(post.get("titre") or "") and mots(post.get("titre") or "") == mots(p.get("titre") or "") and (ecart is None or ecart < 30):
            dire(f"Même accroche que {nom}, à moins de 30 jours.", True, "accroche")
        elif s >= TEXTE:
            dire(f"L'accroche ressemble à celle de {nom}.", False)
        for quoi, x, y in (("La légende", [post.get("legende") or ""], [p.get("legende") or ""]), ("Une question", questions(post.get("legende")), questions(p.get("legende"))), ("L'invitation", [post.get("cta") or ""], [p.get("cta") or ""])):
            if any(ressemblance(i, j) >= TEXTE for i in x for j in y if i and j):
                dire(f"{quoi} ressemble à celle de {nom}.", False)
        if post.get("concept") and mots(str(post["concept"])) == mots(str(p.get("concept") or "")):
            F, G = set(liste(post.get("claims"))), set(liste(p.get("claims")))
            autre_angle = not F and not G and s < TEXTE and ressemblance(post.get("legende") or "", p.get("legende") or "") < TEXTE
            if (F - G or autre_angle) and not set(a) & set(b) and a:
                dire(f"Même idée que {nom}, avec d'autres images et un autre angle : à confirmer.", False)
            else:
                dire(f"Même idée que {nom}, sans information nouvelle ou avec les mêmes images.", True, "concept")
    if post.get("lieu") and post.get("date"):
        n = sum(mots(p.get("lieu") or "") == mots(post["lieu"]) and (jours(post, p) or 0) < 7 and bool(p.get("date")) for p in avant)
        if n >= 2:
            dire(f"Déjà {n} publications sur {post['lieu']} en 7 jours.", True, "serie")
    suite = sorted((p for p in avant if (p.get("format") == "story") == (post.get("format") == "story")), key=rang)[-2:]
    if len(suite) == 2 and post.get("famille") and all(p.get("famille") == post["famille"] for p in suite):
        dire(f"Troisième « {post['famille']} » de suite.", bool(post.get("date")), "serie")
    return r


# --- mesure des seuils ---
PARAPHRASES = [("On mange quoi aujourd'hui ?", "Aujourd'hui, on mange quoi ?"), ("Garde ce guide avant de préparer tes vacances.", "Enregistre ce guide pour préparer ton séjour."), ("Tu connais cet endroit ?", "Tu connais ce lieu ?"),
    ("Les habitués, vous conseillez quoi ?", "Vous recommandez quoi, les habitués ?"), ("Le bonheur de revenir.", "Le bonheur de rentrer."), ("Prends quinze secondes pour toi.", "Quinze secondes, rien que pour toi."),
    ("Envoie ça à un ami qui a besoin de vacances.", "Partage avec un copain qui a besoin de vacances."), ("Plutôt lever de soleil ou coucher de soleil ?", "Tu préfères le lever du soleil ou le coucher ?"),
    ("Djerba te manque ?", "Est-ce que Djerba te manque ?"), ("Deux jours sur l'île, sans courir.", "Deux jours sur l'île sans se presser."), ("Raconte-nous ton meilleur souvenir.", "Dis-nous ton meilleur souvenir en commentaire."),
    ("On reste encore un peu ?", "Et si on traînait là ?"), ("Pas de voiture ? Voilà comment faire.", "Se déplacer quand on n'a pas le permis.")]
DISTINCTS = [("Monte le son.", "Le bonheur de rentrer."), ("Tu reconnais ce quai ?", "Tu as déjà goûté ?"), ("Avec ou sans harissa ?", "Pas de voiture ? Voilà les options."), ("On se retrouve au bord de l'eau ?", "On garde un peu de place pour le dessert ?"),
    ("Le goûter après la plage.", "La valise retour, autant en parler tout de suite."), ("Deux jours sur l'île, sans courir.", "Petit budget, vraie journée."), ("Une idée si la météo change.", "Une photo, une histoire vraie."),
    ("Tu choisirais laquelle ?", "Tu nous racontes ?"), ("Première fois ici ? Commence par ça.", "Encore cinq minutes à la plage."), ("On te montre comment ça se prépare.", "On explore quelle activité la prochaine fois ?"),
    ("Ça te rappelle un endroit précis ?", "Un endroit qu'on a oublié ?"), ("Le réveil qu'on préfère.", "Le plan du jour, si les conditions le permettent."), ("Le premier matin sur l'île.", "Deux jours sur l'île, sans courir."),
    ("Les vacances passent trop vite.", "Ça y est, les vacances commencent."), ("Sept plages à connaître.", "Sept plats à connaître.")]


def scene(g, w=540, h=675):
    """Fausse photo : dégradé, formes et texture. Assez de détails pour les empreintes."""
    y = np.linspace(0, 1, h)[:, None]
    im = g.uniform(40, 200) + (y - .5) * g.uniform(-150, 150) + cv2.resize(g.normal(0, 40, (9, 7)), (w, h), interpolation=cv2.INTER_CUBIC)
    im = np.clip(im, 0, 255).astype(np.uint8).copy()
    for _ in range(35):
        x, z, t = g.integers(0, w), g.integers(0, h), int(g.integers(8, 110))
        c = int(g.integers(0, 256))
        if g.random() < .5:
            cv2.circle(im, (int(x), int(z)), t // 2, c, -1)
        else:
            cv2.fillPoly(im, [np.int32([x, z] + g.integers(-t, t, (4, 2)))], c)
    return im


def calibrer(dossier=None):
    import tempfile
    from pathlib import Path
    g = np.random.default_rng(7)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if dossier:
            src = sorted(Path(dossier).glob("*.jpg"))
        else:
            src = [tmp / f"s{i}.png" for i in range(40)]
            for f in src:
                cv2.imwrite(str(f), scene(g))
        essai = src[:: max(1, len(src) // 40)][:40]
        V = {f: variantes(gris(f)) for f in src}
        alt = {"compression": lambda i: cv2.imdecode(cv2.imencode(".jpg", i, [1, 35])[1], 0), "réduction 50 %": lambda i: cv2.resize(i, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), "miroir": lambda i: i[:, ::-1],
               "recadrage centré 85 %": lambda i: i[int(i.shape[0] * .075):int(i.shape[0] * .925), int(i.shape[1] * .075):int(i.shape[1] * .925)], "recadrage coin 70 %": lambda i: i[:int(i.shape[0] * .7), :int(i.shape[1] * .7)]}
        res = dict(origine=str(dossier or "images fabriquées"), images=len(src))
        for nom, f in alt.items():
            n = dict(bloque=0, a_regarder=0, rate=0)
            for s in essai:
                t = tmp / "t.png"
                cv2.imwrite(str(t), f(gris(s)))
                reperes.cache_clear()
                d, dv = distances(variantes(gris(t)), V[s])
                n["bloque" if d <= SIGNALER else "a_regarder" if d <= REVOIR or dv <= SIGNALER or points_communs(t, s) >= POINTS else "rate"] += 1
            res[nom] = n
        reperes.cache_clear()
        paires = [(a, b) for i, a in enumerate(src) for b in src[i + 1:]]
        D = [distances(V[a], V[b]) for a, b in paires]
        tir = [paires[i] for i in g.choice(len(paires), min(700, len(paires)), replace=False)]
        res["paires différentes"] = dict(total=len(paires), bloque=sum(d <= SIGNALER for d, _ in D), a_regarder_phash=sum(d > SIGNALER and (d <= REVOIR or v <= SIGNALER) for d, v in D),
                                         points_testees=len(tir), points_communs=sum(points_communs(a, b) >= POINTS for a, b in tir))
        res["_proches"] = [(a.name, b.name, d) for (a, b), d in zip(paires, D) if d[0] <= REVOIR or d[1] <= SIGNALER]
    res["textes"] = dict(seuil=TEXTE, paraphrases=len(PARAPHRASES), ratees=[a for a, b in PARAPHRASES if ressemblance(a, b) < TEXTE], distincts=len(DISTINCTS), signales_a_tort=[a for a, b in DISTINCTS if ressemblance(a, b) >= TEXTE])
    return res


if __name__ == "__main__":
    if sys.argv[1:2] != ["calibrer"]:
        sys.exit(__doc__)
    for k, v in calibrer(*sys.argv[2:3]).items():
        print(f"{k:24}", v[:12] if isinstance(v, list) else v)
    print("Mesure faite sur ces images et sur des phrases écrites pour l'essai, pas sur l'ensemble réel des publications : seuils provisoires.")
