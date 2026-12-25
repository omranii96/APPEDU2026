"""Contrôles d'une publication. Chacun rend une liste de {code, motif, bloque}.
bloque=True arrête le parcours ; bloque=False demande un regard humain. L'inconnu n'est jamais une permission."""
import csv, json, re, subprocess
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo
import cv2, numpy as np
from base import ICI, V3, analyse, chemin, fichiers, json_ou_vide, lire, liste, noter, sha256, tous
from doublons import VIDEO, images_video, mots, ressemblance

TAILLES = {"photo": (1080, 1350), "carrousel": (1080, 1350), "story": (1080, 1920), "reel": (1080, 1920)}


def pb(code, motif, bloque=True):
    return dict(code=code, motif=motif, bloque=bloque)


def jour_iso(v):
    try:
        return date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


# --- brief et médias ---
def brief(db, p, jour):
    manque = [n for k, n in (("titre", "le titre"), ("concept", "l'idée"), ("public", "le public"), ("famille", "la famille graphique")) if not str(p.get(k) or "").strip()]
    r = [pb("QA_FAILED", f"Il manque {', '.join(manque)}.")] if manque else []
    if p.get("format") not in TAILLES:
        r.append(pb("QA_FAILED", f"Format inconnu : {p.get('format')}."))
    return r


def medias_choisis(db, p, jour):
    ids = liste(p.get("assets"))
    if not ids:
        return [pb("MISSING_ASSET", "Aucun média n'est rattaché à cette publication.")]
    r = [pb("MISSING_ASSET", f"Le média {a} n'est pas dans le registre.") for a in ids if not lire(db, "asset", a)]
    A = [x for x in (lire(db, "asset", a) for a in ids) if x]
    if p.get("format") == "reel" and not any(est_video(a) for a in A):
        r.append(pb("MISSING_ASSET", "Un Reel demande une vraie vidéo : ici, il n'y a que des photos ou aucun plan filmé."))
    return r


def est_video(a):
    return "vid" in str(a.get("type") or "").lower() or str(a.get("fichier") or "").lower().endswith(tuple(VIDEO))


# --- droits ---
LIBRES = re.compile(r"^(cc0|domaine public|public domain|pdm|cc[ -]by([ -]sa)?|pexels|pixabay|unsplash|proprietaire|autorisation ecrite)\b")
OK = {"ok", "accord", "sans objet", "aucun", "aucune", "accorde"}


def sans_accent(t):
    return " ".join(re.findall(r"[a-z0-9.-]+", __import__("unicodedata").normalize("NFD", str(t or "").lower()).encode("ascii", "ignore").decode()))


def droits(db, p, jour):
    r = []
    for a in (lire(db, "asset", i) for i in liste(p.get("assets"))):
        if not a:
            continue
        non = lambda m, b=True: r.append(pb("RIGHTS_UNKNOWN", f"Média {a['id']} : {m}", b))
        lic = sans_accent(a["licence"]).replace("licence ", "")
        if a["droits_statut"] not in (None, "OK"):
            non("droits à réexaminer, sa page de licence a changé." if a["droits_statut"] == "A_REEXAMINER" else "droits pas encore confirmés.")
            if not lic:
                continue
        if re.search(r"\b(nc|nd)\b", lic.replace("-", " ")) or not LIBRES.match(lic):
            non("licence inconnue ou qui interdit cet usage." if lic else "licence inconnue.")
            continue
        manque = [n for k, n in (("auteur", "l'auteur"), ("source_page", "la page d'origine"), ("preuve", "la preuve de licence")) if not a[k]]
        if lic.startswith("cc") and not a["licence_url"]:
            manque.append("le lien de la licence")
        if manque:
            non(f"il manque {', '.join(manque)}.")
        for k, n in (("commercial", "l'usage promotionnel"), ("adaptation", "la modification")):
            if a[k] is False or a[k] == 0:
                non(f"{n} n'est pas permis.")
            elif a[k] is None and not re.match(r"cc|domaine|public|pdm", lic):
                non(f"on ne sait pas si {n} est permis.")
        if re.match(r"cc[ -]by", lic) and a["auteur"]:
            texte = sans_accent(" ".join([p.get("legende") or "", json.dumps(p.get("credits") or "", ensure_ascii=False)]))
            if sans_accent(a["auteur"]) not in texte or "cc" not in texte.split():
                non(f"crédit absent. Il faut écrire l'auteur ({a['auteur']}) et la licence ({a['licence']}).")
        if re.match(r"cc[ -]by[ -]sa", lic) and not a["partage_compatible"]:
            non("licence CC BY-SA. Personne n'a encore décidé de partager notre version sous la même licence.")
        for k, n in (("droits_personnes", "les personnes visibles"), ("droits_oeuvres", "les œuvres visibles")) + ((("droits_audio", "le son"),) if est_video(a) else ()):
            v = sans_accent(a[k])
            if v not in OK:
                non(f"droits non vérifiés pour {n}." if not v else f"droits pour {n} : {a[k]}.")
    return r


def reexaminer_preuve(db, asset_id, contenu):
    """Compare la page de licence d'aujourd'hui à la preuve gardée le jour de la collecte."""
    import hashlib
    from base import changer
    a, h = lire(db, "asset", asset_id), hashlib.sha256(contenu).hexdigest()
    if a["preuve_sha256"] == h:
        return False
    changer(db, "asset", asset_id, droits_statut="A_REEXAMINER")
    noter(db, "asset", asset_id, "page de licence modifiée", f"ancienne {a['preuve_sha256']}, nouvelle {h}")
    return True


# --- lieu ---
def sur_ile(lat, lon):
    """Même contour que quotidien/collecte.py : boîte de l'île sans les coins du continent."""
    return 10.70 <= lon <= 11.10 and 33.66 <= lat <= 33.93 and not (lon < 10.745 and lat < 33.712) and not (lon > 10.93 and lat < 33.70)


def geo(db, p, jour):
    r = []
    for a in (lire(db, "asset", i) for i in liste(p.get("assets"))):
        if not a or a["type"] in ("carte", "illustration"):
            continue
        plus, gps = a["autres"] or {}, a["gps"]
        try:
            pos = (float(gps["lat"]), float(gps["lon"])) if isinstance(gps, dict) else tuple(map(float, gps if isinstance(gps, list) else re.findall(r"-?\d+\.\d+", str(gps or ""))[:2])) or None
        except (KeyError, TypeError, ValueError):
            pos = None
        if plus.get("hors_ile"):
            if not a["lieu"] or sans_accent(a["lieu"]) not in sans_accent(p.get("legende")):
                r.append(pb("GEO_UNKNOWN", f"Média {a['id']} : pris hors de l'île, la légende doit dire où."))
        elif pos and len(pos) == 2 and not sur_ile(*pos):
            r.append(pb("GEO_UNKNOWN", f"Média {a['id']} : sa position GPS n'est pas à Djerba."))
        elif not a["lieu"] or not (pos or a["preuve_geo"]) or re.search(r"titre|nom du fichier", str(a["preuve_geo"] or "").lower()) and not pos:
            r.append(pb("GEO_UNKNOWN", f"Média {a['id']} : rien ne prouve que c'est à Djerba. Un titre ne suffit pas."))
    return r


# --- faits ---
VOLATIL = re.compile(r"m[ée]t[ée]o|\bvols? (de|du|vers|pour|pr[ée]vu|annul[ée])|pharmacies? de garde|\bvent (du jour|pr[ée]vu|attendu)|temp[ée]rature du jour|trafic", re.I)
PRATIQUE = re.compile(r"\bprix\b|\btarifs?\b|\d\s*(€|euros?|dt|tnd|dinars?)\b|horaire|ouvert|ferm[ée]", re.I)
FETE = re.compile(r"ramadan|\ba[ïi]d\b|festival", re.I)
AFFIRME = re.compile(r"\d[\d,. ]*(?:€|euros?|dt\b|tnd|dinars?|%)|\btop \d|n°\s*1\b|num[ée]ro un|class[ée]e? (premi|parmi|unesco|au patrimoine)|la l[ée]gende (dit|raconte)|on raconte que", re.I)
CHIFFRE = re.compile(r"\d[\d,. ]*(?:km|min|minutes?|heures?|h\b|°)|\b(1[0-9]|20)\d\d\b|\b(le|la|les) (plus|meilleure?s?) \w+", re.I)


def faits(db, p, jour):
    r, effectif = [], max(jour, jour_iso(p.get("date")) or jour)
    for i in liste(p.get("claims")):
        c = lire(db, "claim", i)
        if not c:
            r.append(pb("FACT_EXPIRED", f"Le fait {i} n'est pas dans le registre."))
            continue
        non = lambda m: r.append(pb("FACT_EXPIRED", f"Fait {i} : {m}"))
        texte, echeance = f"{c['valeur']} {c['perimetre'] or ''}", str(c["valable_jusqu_au"] or "").lower()
        toujours = echeance.startswith("sans échéance")
        vu, fin = jour_iso(c["verifie_le"]), jour_iso(c["valable_jusqu_au"])
        if c["valeur"] in (None, ""):
            non("valeur inconnue.")
        if not c["source"] or not c["url"]:
            non("aucune source. On ne le publie pas.")
        if not vu or vu > jour:
            non("date de vérification absente ou impossible.")
        if echeance and not fin and not toujours:
            non(f"date de fin imprécise (« {echeance} »).")
        if fin and fin < effectif:
            non(f"périmé depuis le {fin:%d/%m/%Y}.")
        if re.search(r"faible|basse|v[ée]rifier|suppos|inconnu|confirmer|contradict", str(c["confiance"] or "inconnu").lower()):
            non("pas encore confirmé.")
        if c["contradicteurs"]:
            r.append(pb("FACT_EXPIRED", f"Fait {i} : une autre source dit autre chose. {c['contradicteurs']}", False))
        if VOLATIL.search(texte) and not toujours and vu and (effectif - vu).days > 0:
            non("il change tous les jours : à revérifier le jour de la publication.")
        elif PRATIQUE.search(texte) and not toujours and (not fin or not (c["perimetre"] or c["note"])):
            non("prix ou horaire sans date de fin ou sans conditions.")
        if FETE.search(texte) and not re.search(r"haut|officiel|confirm[ée]", str(c["confiance"] or "").lower()):
            non("date de fête ou de festival à confirmer par l'organisateur ou l'autorité.")
    if not liste(p.get("claims")):
        t = " ".join(str(p.get(k) or "") for k in ("titre", "legende", "cta"))
        m, c = AFFIRME.search(t), CHIFFRE.search(t)
        if m:
            r.append(pb("FACT_EXPIRED", f"Le texte affirme « {m.group(0).strip()} » sans fait vérifié derrière."))
        elif c:
            r.append(pb("FACT_EXPIRED", f"« {c.group(0).strip()} » : si c'est une information, il faut une source.", False))
    return r


# --- coût et fournisseurs ---
def cout(db, p, jour):
    r = []
    for quoi, o in [("La publication", p)] + [(f"Le média {i}", lire(db, "asset", i) or {}) for i in liste(p.get("assets"))]:
        if o.get("cout") not in (None, 0, "0"):
            r.append(pb("COST_RISK", f"{quoi} a un coût : {o['cout']}. Le budget est de 0 €."))
    return r


class Ferme(Exception):
    """Un fournisseur n'a pas le droit d'être appelé."""


def fournisseur_ouvert(db, nom):
    f = lire(db, "provider", nom)
    motif = ("fournisseur inconnu" if not f else "arrêt d'urgence" if f["arret"] else "coût inconnu ou payant" if f["cout_marginal"] != 0 else
             "carte bancaire demandée ou non vérifiée" if f["carte_requise"] is not False else "licence ou date de vérification absente" if not (f["licence"] and f["verifie_le"]) else
             "désactivé" if f["actif"] is not True else None)
    if motif:
        noter(db, "provider", nom, "COST_RISK", motif)
        raise Ferme(f"COST_RISK : {nom}, {motif}")
    return f


def appeler(db, nom, cle, fonction, maintenant=None):
    """Seule porte vers un fournisseur : réponse gardée d'abord, puis quota, puis pause. Jamais de dépassement.
    `fonction` rend (code http, contenu). La clé d'accès éventuelle reste dans `fonction`."""
    from base import changer
    f, t = fournisseur_ouvert(db, nom), (maintenant or datetime.now(timezone.utc)).isoformat()
    g = db.execute("select contenu from cache where provider=? and cle=? and jusqua>?", (nom, cle, t)).fetchone()
    if g:
        return json.loads(g[0])
    if f["pause_jusqua"] and f["pause_jusqua"] > t or f["quota"] is not None and (f["quota_utilise"] or 0) >= f["quota"]:
        raise Ferme(f"{nom} : quota gratuit épuisé, on attend.")
    changer(db, "provider", nom, quota_utilise=(f["quota_utilise"] or 0) + 1)
    code, contenu = fonction()
    if code != 200:
        fin = (datetime.fromisoformat(t) + timedelta(hours=1)).isoformat()
        changer(db, "provider", nom, pause_jusqua=fin)
        noter(db, "provider", nom, f"réponse {code}", contenu)
        raise Ferme(f"{nom} : réponse {code}, pause d'une heure.")
    db.execute("insert or replace into cache values (?,?,?,?)", (nom, cle, (datetime.fromisoformat(t) + timedelta(hours=f["cache_heures"] or 0)).isoformat(), json.dumps(contenu)))
    db.commit()
    return contenu


# --- rendu ---
def infos_video(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(f)], capture_output=True, text=True, timeout=30)
    if r.returncode:
        return None
    d = json.loads(r.stdout)
    v = next((s for s in d.get("streams", []) if s["codec_type"] == "video"), None)
    if not v:
        return None
    n, q = map(int, v["avg_frame_rate"].split("/"))
    return dict(codec=v["codec_name"], pixels=v.get("pix_fmt"), taille=[v["width"], v["height"]], ips=n / q if q else 0, duree=float(d["format"].get("duration", 0)), audio=any(s["codec_type"] == "audio" for s in d["streams"]))


def mouvement(f):
    """Cherche une photo animée : un seul déplacement (zoom, glissement, rotation) explique toute l'image.
    Rend, par intervalle d'une demi-seconde, [part des points expliqués, part des zones expliquées]."""
    V = images_video(f, 4, (270, 480))
    note = []
    for a, b in zip(V[:-2:2], V[2::2]):
        pts = cv2.goodFeaturesToTrack(a, 300, .01, 6)
        if pts is None or len(pts) < 25:
            continue
        q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, winSize=(25, 25), maxLevel=4)
        retour, ok2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, winSize=(25, 25), maxLevel=4)
        bon = (ok.ravel() == 1) & (ok2.ravel() == 1) & (np.abs(retour - pts).reshape(-1, 2).max(1) < 1)
        if bon.sum() < 20:
            if abs(a.astype(int) - b).mean() < 25:
                note.append([0.0, 0.0])  # suivi perdu sans changement de plan : vrai mouvement
            continue
        M, ins = cv2.estimateAffinePartial2D(pts[bon], q[bon], ransacReprojThreshold=.6)
        if M is None:
            note.append([0.0, 0.0])
            continue
        w = cv2.warpAffine(a, M, (270, 480), flags=cv2.INTER_LINEAR, borderValue=0)
        dedans = cv2.erode(cv2.warpAffine(np.full_like(a, 255), M, (270, 480)), np.ones((9, 9))) > 0
        reste = cv2.absdiff(cv2.GaussianBlur(w, (5, 5), 0), cv2.GaussianBlur(b, (5, 5), 0)).astype(float)
        blocs = [reste[y:y + 30, x:x + 30][dedans[y:y + 30, x:x + 30]].mean() for y in range(0, 480, 30) for x in range(0, 270, 30) if dedans[y:y + 30, x:x + 30].mean() > .6]
        note.append([float(ins.mean()), float(np.mean(np.array(blocs) < 2.5)) if blocs else 0.0])
    return note


def photo_animee(notes):
    """« photo », « doute » ou « filmé ». Moins de 3 intervalles mesurables : doute."""
    if len(notes) < 3:
        return "doute"
    if np.mean([a >= .93 and b >= .93 for a, b in notes]) >= .6:
        return "photo"
    return "doute" if np.mean([a >= .85 and b >= .7 for a, b in notes]) >= .5 else "filmé"


def luminance(c):
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def contraste(a, b):
    """Rapport de contraste WCAG entre deux couleurs « #RRGGBB »."""
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + .05) / (y + .05)


def zones(p, taille):
    """Textes déclarés par le gabarit : [{texte, boite: [x, y, l, h], corps, couleur, fond}]."""
    r, (L, H) = [], taille
    g, h, d, b = (90, 240, 900, 1510) if H == 1920 else (64, 60, L - 64, H - 48)
    for z in liste(p.get("zones")):
        x, y, l, ht = z["boite"]
        nom = f"« {z.get('texte', 'texte')[:40]} »"
        if x < g or y < h or x + l > d or y + ht > b:
            mieux = [max(g, min(x, d - l)), max(h, min(y, b - ht))]
            tient = l <= d - g and ht <= b - h
            r.append(pb("QA_FAILED", f"{nom} sort de la zone visible sur téléphone. " + (f"Place-le en {mieux[0]}, {mieux[1]}." if tient else "Il est trop grand : raccourcis-le.")))
        if z.get("corps") and z["corps"] < (24 if z.get("role") == "source" else 34):
            r.append(pb("QA_FAILED", f"{nom} est trop petit pour un téléphone."))
        if z.get("couleur") and z.get("fond") and contraste(z["couleur"], z["fond"]) < 4.5:
            r.append(pb("QA_FAILED", f"{nom} se lit mal : contraste {contraste(z['couleur'], z['fond']):.1f}, il faut 4,5."))
    return r


def rendu_present(db, p, jour):
    F = fichiers(p)
    if not F:
        return [pb("MISSING_ASSET", "Pas encore de fichier final.")]
    return [pb("MISSING_ASSET", f"Le fichier {f.name} est introuvable.") for f in F if not f.is_file()]


def rendu(db, p, jour):
    r, F, voulu = [], [f for f in fichiers(p) if f.is_file()], TAILLES.get(p.get("format"))
    non = lambda m, b=True: r.append(pb("QA_FAILED", m, b))
    if not voulu:
        return r
    tailles, videos = set(), 0
    for f in F:
        if f.suffix.lower() in VIDEO:
            videos += 1
            i = infos_video(f)
            if not i:
                non(f"{f.name} n'est pas une vidéo lisible.")
                continue
            tailles.add(tuple(i["taille"]))
            for bon, m in ((f.suffix.lower() == ".mp4" and i["codec"] == "h264" and i["pixels"] == "yuv420p", "n'est pas un MP4 H.264 yuv420p"), (abs(i["ips"] - 30) < .1, f"n'est pas à 30 images par seconde ({i['ips']:.2f})"),
                           (6 <= i["duree"] <= 60.05, f"dure {i['duree']:.1f} s, il faut entre 6 et 60 s"), (i["audio"], "n'a pas de piste son")):
                if not bon:
                    non(f"{f.name} {m}.")
            if p["format"] == "reel":
                genre = photo_animee(analyse(db, f, "mouvement", mouvement))
                if genre == "photo":
                    non(f"{f.name} est une photo animée, pas une vraie vidéo.")
                elif genre == "doute":
                    non(f"{f.name} bouge très peu ou d'un seul bloc : regarde si c'est bien filmé.", False)
        else:
            im = cv2.imread(str(f))
            if im is None:
                non(f"{f.name} n'est pas une image lisible.")
                continue
            tailles.add((im.shape[1], im.shape[0]))
            if im.std() < 2:
                non(f"{f.name} est une image vide.")
    if p["format"] == "reel" and not videos:
        non("Un Reel doit contenir une vidéo.")
    if p["format"] == "carrousel" and len(F) < 2:
        non("Un carrousel demande au moins deux images.")
    if len(tailles) > 1:
        non("Les images n'ont pas toutes le même format.")
    for t in sorted(tailles - {voulu}):
        non(f"Taille {t[0]} × {t[1]}, il faut {voulu[0]} × {voulu[1]}.")
    r += zones(p, voulu)
    if not liste(p.get("zones")) and p["format"] != "photo":
        non("La place et la taille des textes ne sont pas déclarées : à vérifier à l'œil sur téléphone.", False)
    for a in (lire(db, "asset", i) for i in liste(p.get("assets"))):
        if not a:
            continue
        if a["filigrane"] is True:
            non(f"Média {a['id']} : il porte un filigrane. On ne l'efface pas, on change de média.")
        elif a["filigrane"] is None:
            non(f"Média {a['id']} : regarde s'il y a un filigrane.", False)
        cote = min(a["largeur"] or 0, a["hauteur"] or 0)
        if cote and cote < 1080:
            non(f"Média {a['id']} : trop petit ({a['largeur']} × {a['hauteur']}), il serait flou.")
        elif not cote:
            non(f"Média {a['id']} : taille d'origine inconnue.", False)
    return r


# --- textes ---
@lru_cache
def phrases_refusees():
    """Phrases creuses citées par le pack : colonne « rejet » de 07 et interdits de 01."""
    P = []
    f7, f1 = V3 / "pack/07_Direction_artistique_et_voix.md", V3 / "pack/01_PROMPT_MAITRE_VISIT_DJERBA.md"
    if not (f7.is_file() and f1.is_file()):
        raise FileNotFoundError("pack/01 ou pack/07 absent : impossible de lire les phrases refusées")
    for l in f7.read_text("utf-8").split("## Tests de goût")[1].splitlines():
        if l.startswith("|"):
            P += re.findall(r"«\s*(.+?)\s*»", l.split("|")[1])
    for l in f1.read_text("utf-8").splitlines():
        if l.startswith("Interdire poésie"):
            P += re.findall(r"«\s*(.+?)\s*»", l.split("Autoriser")[0])
    return [x for x in P if len(mots(x)) >= 3]


CREUX = [(r"\bcomme (des|une?|la|le) (voisines?|plante|ciel|poème|promesse|caresse|rêve|secret|souffle)\b", "métaphore forcée"), (r"\btag(ue)?r? (\d|trois|tes|un)", "demande de tag"), (r"nous,? les djerbiens", "voix inventée"),
         (r"\b(paradis|havre de paix|perle|joyau|magique|incontournables?|authenticité|invitation au voyage|au rythme d|hors du temps|laisse[- ]toi (bercer|porter|envoûter)|à couper le souffle|bijou|écrin)\b", "mot de brochure"), (r"—|–", "tiret long"), (r"c['’]est tout\s*[.!]?$", "chute toute faite")]


PLAFOND = {"photo": 5, "story": 5, "carrousel": 15, "reel": 7}  # mots par image, règle du propriétaire
LEGENDE_MAX = 150  # signes, crédit photo exclu


def sobriete(p, non):
    """La photo raconte 90 % de l'histoire : peu de mots à l'image, légende courte."""
    images = p.get("mots_image") or (p.get("autres") or {}).get("mots_image") or [z.get("texte") for z in liste(p.get("zones"))]
    for t in images:
        n = len(re.findall(r"[\w'’.]+", str(t or "")))
        if n > PLAFOND.get(p.get("format"), 5):
            non(f"Trop de texte à l'image : {n} mots pour « {str(t)[:30]} ».")
    leg = re.split(r"\n+Photos?\b[^\n]*:", p.get("legende") or "")[0].strip()
    if len(leg) > LEGENDE_MAX:
        non(f"Légende trop longue : {len(leg)} signes, {LEGENDE_MAX} au plus.")


def texte(db, p, jour):
    r, non = [], lambda m, b=True: r.append(pb("QA_FAILED", m, b))
    sobriete(p, non)
    T = {"Le titre": p.get("titre") or "", "La légende": p.get("legende") or "", "L'invitation": p.get("cta") or ""}
    for z in liste(p.get("zones")):
        T[f"Le texte à l'image « {z.get('texte', '')[:20]} »"] = z.get("texte") or ""
    for nom, t in T.items():
        for x in phrases_refusees():
            if ressemblance(x, t) >= .7 or sans_accent(x).strip(". ") in sans_accent(t):
                non(f"{nom} reprend une phrase déjà refusée : « {x} ».")
                break
        for m, quoi in CREUX:
            if re.search(m, t, re.I):
                non(f"{nom} : {quoi} (« {re.search(m, t, re.I).group(0)} »).")
    leg = T["La légende"]
    if not leg.strip():
        non("Pas de légende.", False)
    if not str(p.get("alt") or "").strip():
        non("Il manque la description pour les personnes malvoyantes.")
    elif ressemblance(p["alt"], leg) >= .7:
        non("La légende décrit seulement l'image. Retire-la ou change l'angle.")
    if leg and mots(leg) == mots(T["Le titre"]):
        non("La légende répète le titre.")
    if (leg + T["L'invitation"]).count("?") > 1:
        non("Plus d'une question : garde une seule invitation.", False)
    if len(re.findall("[\U0001F000-\U0001FAFF\u2600-\u27BF]", leg)) > 1:
        non("Plusieurs emojis.", False)
    guide = re.search(r"guide|live", str(p.get("famille") or ""), re.I)
    if guide and not liste(p.get("claims")):
        non("Un guide sans un seul fait vérifié n'apprend rien : trouve une information concrète et sourcée.")
    st, dossier = p.get("sous_titres"), (p.get("autres") or {}).get("_dossier")
    if p.get("voix"):
        f = chemin(st, dossier) if isinstance(st, str) else None
        if not f or not f.is_file() or "-->" not in f.read_text("utf-8"):
            non("Quelqu'un parle et il n'y a pas de sous-titres.")
    elif p.get("voix") is None and p.get("format") == "reel":
        non("On ne sait pas si quelqu'un parle : s'il y a une voix, il faut des sous-titres.", False)
    if p.get("locale") and not str(p["locale"]).startswith("fr") and not (p.get("autres") or {}).get("relu_par"):
        non("Texte pas en français : il faut la relecture d'une personne qui parle la langue.")
    return r


# --- marque ---
def marque(db, p, jour):
    """logo = « sans », ou {fichier, boite: [largeur, hauteur]}. Seuls les fichiers listés dans marque.json sont admis."""
    l = p.get("logo")
    if l == "sans":
        return []
    if not l:
        return [pb("BRAND_MISSING", "On ne sait pas si le logo est présent : vérifie que c'est bien l'original.", False)]
    f = chemin(l.get("fichier"), (p.get("autres") or {}).get("_dossier")) if isinstance(l, dict) else None
    if not f or not f.is_file():
        return [pb("BRAND_MISSING", "Le fichier du logo manque.")]
    if sha256(f) not in {x.get("sha256") for x in json_ou_vide(ICI / "marque.json")}:
        return [pb("BRAND_MISSING", "Ce logo n'est pas le fichier original approuvé.")]
    im, b = cv2.imread(str(f), cv2.IMREAD_UNCHANGED), l.get("boite")
    if not b or im is None or abs((b[0] / b[1]) / (im.shape[1] / im.shape[0]) - 1) > .01:
        return [pb("BRAND_MISSING", "Le logo est étiré ou sa taille n'est pas indiquée.")]
    return []


# --- note de qualité ---
CRITERES = "naturel chaleur originalite utilite pertinence authenticite_locale partage graphique".split()


def note(db, p, jour, checksum, revues):
    """Note donnée par une autre personne que l'auteur, sur cette version exacte. La moyenne n'efface jamais un blocage."""
    r, non = [], lambda m, b=True: r.append(pb("QA_FAILED", m, b))
    R = [x for x in revues if x.get("post") == p["id"] and x.get("checksum") == checksum]
    if not R:
        vieux = any(x.get("post") == p["id"] for x in revues)
        non("La note de qualité porte sur une ancienne version : il faut relire." if vieux else "Personne n'a encore noté la qualité.")
    for x in R:
        qui = str(x.get("reviewer") or "").strip()
        if not qui:
            non("Une note n'est pas signée.")
        elif sans_accent(qui) == sans_accent(p.get("auteur")) or not p.get("auteur"):
            non("L'auteur ne peut pas noter son propre contenu.")
        N = x.get("notes") or {}
        for c in CRITERES:
            n = N.get(c) or {}
            if not isinstance(n.get("note"), (int, float)) or isinstance(n.get("note"), bool) or not 0 <= n["note"] <= 10 or not str(n.get("pourquoi") or "").strip():
                non(f"Note incomplète pour « {c} » : il faut un chiffre de 0 à 10 et une raison.")
            elif c in ("naturel", "chaleur") and n["note"] < 8:
                non(f"{c.capitalize()} : {n['note']} sur 10, il faut au moins 8. {n['pourquoi']}")
        if x.get("refuse"):
            non(f"Refusé par {qui} : {x['refuse']}")
    for c in CRITERES:
        v = [n["note"] for x in R if isinstance((n := (x.get("notes") or {}).get(c) or {}).get("note"), (int, float))]
        if v and max(v) - min(v) >= 3:
            non(f"Les relecteurs ne sont pas d'accord sur « {c} » : à trancher.", False)
    return r


def moyenne(revue):
    return sum(revue["notes"][c]["note"] for c in CRITERES) / len(CRITERES)


# --- calendrier ---
def heure_publication(jour, heure, fuseau="Africa/Tunis"):
    """Heure locale vers UTC. Refuse une heure qui n'existe pas ou qui existe deux fois (changement d'heure)."""
    z = ZoneInfo(fuseau)
    t = datetime.fromisoformat(f"{jour}T{heure}")
    a, b = (t.replace(tzinfo=z, fold=k).astimezone(timezone.utc) for k in (0, 1))
    if a != b:
        raise ValueError(f"{heure} le {jour} n'est pas une heure sûre à {fuseau}")
    return a


def calendrier(feed, stories):
    """Erreurs d'un calendrier 2027-2028 (fichiers CSV du pack ou même format)."""
    L = lambda f: list(csv.DictReader(Path(f).read_text("utf-8-sig").splitlines(), delimiter=";"))
    F, S, e = L(feed), L(stories), []
    J = {(date(2027, 1, 1) + timedelta(n)).isoformat() for n in range(731)}
    for ok, m in ((len(F) == 728, f"{len(F)} publications au lieu de 728"), (len({x["date"] for x in F}) == len(F), "deux publications le même jour"), ({x["date"] for x in S} == J, "jours de story manquants"), ({x["date"] for x in F} <= J, "publication hors période"),
                  ({(x["date"], x["slot"]) for x in S} == {(j, str(k)) for j in J for k in (1, 2, 3)} and len(S) == 2193, "stories en double ou manquantes"),
                  (all(x["publication"] == "NON_AUTORISEE" for x in F + S), "une idée est marquée comme autorisée")):
        if not ok:
            e.append(m)
    return e
