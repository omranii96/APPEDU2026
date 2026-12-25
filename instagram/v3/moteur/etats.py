"""Parcours d'une publication, de l'idée à l'export. Rien ici ne publie.
  python3 etats.py              état et blocages de chaque publication du pilote
  python3 etats.py revue ID     modèle de note de qualité à remplir dans pilote/revues.json
  python3 etats.py exporter ID  dossier d'export d'une publication approuvée"""
import json, shutil, sys
from datetime import date, datetime, timezone
from pathlib import Path
import controles as C, doublons as D
from base import FICHIER, ICI, V3, changer, charger, chemin, fichiers, json_ou_vide, lire, liste, masquer, noter, ouvrir, somme, tous

ETATS = "IDEA BRIEFED SEARCHED RIGHTS_CLEARED RENDERED_DRAFT QA_PASSED VALIDATION_PENDING APPROVED EXPORTED".split()
BLOCAGES = "MISSING_ASSET RIGHTS_UNKNOWN GEO_UNKNOWN FACT_EXPIRED COST_RISK DUPLICATE BRAND_MISSING QA_FAILED".split()
# Contrôles à passer pour entrer dans chaque état ; ceux des étapes d'avant sont rejoués.
ETAPES = {"BRIEFED": [C.brief], "SEARCHED": [C.medias_choisis], "RIGHTS_CLEARED": [C.droits, C.geo, C.faits, C.cout], "RENDERED_DRAFT": [C.rendu_present],
          "QA_PASSED": [C.rendu, C.texte, C.marque, lambda db, p, jour: D.controler(db, p)]}
ETAPE_DE = {"RIGHTS_UNKNOWN": "RIGHTS_CLEARED", "GEO_UNKNOWN": "RIGHTS_CLEARED", "FACT_EXPIRED": "RIGHTS_CLEARED", "COST_RISK": "RIGHTS_CLEARED", "MISSING_ASSET": "SEARCHED"}


class Refus(Exception):
    def __init__(self, motifs):
        self.motifs = motifs
        super().__init__(" ".join(m["motif"] for m in motifs))


def refuser(code, motif):
    raise Refus([C.pb(code, motif)])


def controler(db, id_, cible="APPROVED", jour=None, revues=()):
    """Tous les contrôles nécessaires jusqu'à « cible ». Un contrôle en panne bloque."""
    p, r, jusque = lire(db, "post", id_), [], ETATS.index(cible)
    for etape, fs in ETAPES.items():
        if ETATS.index(etape) > jusque:
            continue
        for f in fs:
            try:
                r += f(db, p, jour or date.today())
            except Exception as e:
                r.append(C.pb("QA_FAILED", masquer(f"Un contrôle n'a pas pu aller au bout ({type(e).__name__} : {e}). Donc on bloque.")))
    for b in liste(p["blocages"]):
        code = b.get("code") if isinstance(b, dict) else str(b).split(":")[0].split(" ")[0]
        motif = (b.get("motif") if isinstance(b, dict) else str(b)[len(code):].strip(" :")) or f"Blocage noté dans la fiche ({code})."
        code = code if code in BLOCAGES else "QA_FAILED"
        if ETATS.index(ETAPE_DE.get(code, "QA_PASSED")) <= jusque:
            r.append(C.pb(code, motif))
    if jusque >= ETATS.index("QA_PASSED"):
        r += C.note(db, p, jour, somme(db, p), revues)
    vus = set()
    return [x for x in r if (x["code"], x["motif"]) not in vus and not vus.add((x["code"], x["motif"]))]


def integrite(db, id_):
    """Si le contenu a changé depuis le contrôle, la validation tombe. Rend True si rien n'a bougé."""
    p = lire(db, "post", id_)
    if ETATS.index(p["etat"]) < ETATS.index("QA_PASSED") or p["checksum"] == somme(db, p):
        return True
    changer(db, "post", id_, etat="BRIEFED", validation=None, checksum=None, revision=(p["revision"] or 0) + 1)
    noter(db, "post", id_, "validation annulée", "contenu modifié après contrôle")
    return False


def avancer(db, id_, par=None, jour=None, revues=()):
    """Passe à l'état suivant, ou lève Refus avec les raisons. APPROVED demande le nom d'une personne."""
    if not integrite(db, id_):
        refuser("QA_FAILED", "Le contenu a changé : la validation est annulée, on recommence les contrôles.")
    p = lire(db, "post", id_)
    i = ETATS.index(p["etat"])
    if i + 1 >= len(ETATS):
        refuser("QA_FAILED", "Déjà exporté.")
    cible = ETATS[i + 1]
    if cible == "APPROVED":
        if not str(par or "").strip():
            refuser("QA_FAILED", "Il faut le nom de la personne qui valide.")
        if C.sans_accent(par) == C.sans_accent(p["auteur"]):
            refuser("QA_FAILED", "L'auteur ne peut pas valider son propre contenu.")
    if cible == "EXPORTED" and not p["validation"]:
        refuser("QA_FAILED", "Pas de validation humaine.")
    m = [x for x in controler(db, id_, cible, jour, revues) if x["bloque"]]
    if m:
        changer(db, "post", id_, motifs=m)
        noter(db, "post", id_, f"refus {cible}", " ".join(sorted({x["code"] for x in m})))
        raise Refus(m)
    champs = dict(etat=cible, motifs=None)
    if i + 1 >= ETATS.index("QA_PASSED"):
        champs["checksum"] = somme(db, p)
    if cible == "APPROVED":
        champs["validation"] = dict(par=par, le=datetime.now(timezone.utc).isoformat(timespec="seconds"), checksum=champs["checksum"])
    changer(db, "post", id_, **champs)
    noter(db, "post", id_, cible, par or "")
    return cible


def progresser(db, id_, jour=None, revues=()):
    """Avance tant que les contrôles passent, au plus jusqu'à l'attente de validation. Rend les raisons de l'arrêt."""
    while lire(db, "post", id_)["etat"] not in ("VALIDATION_PENDING", "APPROVED", "EXPORTED"):
        try:
            avancer(db, id_, jour=jour, revues=revues)
        except Refus as e:
            return e.motifs
    return []


def lot(db):
    """Un lot où des contenus sont des copies ne part pas en validation."""
    P = tous(db, "post")
    copies = [p["id"] for p in P if any(x["bloque"] for x in D.controler(db, p))]
    if copies:
        refuser("DUPLICATE", f"{len(copies)} contenus du lot sont des copies : {', '.join(copies)}.")
    return len(P)


def exporter(db, id_, dossier=ICI / "exports", jour=None, revues=()):
    p = lire(db, "post", id_)
    if p["etat"] != "APPROVED":
        refuser("QA_FAILED", "Seule une publication approuvée peut être exportée.")
    qa = controler(db, id_, "EXPORTED", jour, revues)
    avancer(db, id_, jour=jour, revues=revues)
    p, d = lire(db, "post", id_), Path(dossier) / id_
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    noms = []
    for n, f in enumerate(fichiers(p), 1):
        noms.append(f"{n:02}{f.suffix.lower()}")
        shutil.copyfile(f, d / noms[-1])
    if isinstance(p["sous_titres"], str):
        shutil.copyfile(chemin(p["sous_titres"], (p["autres"] or {}).get("_dossier")), d / "sous-titres.srt")
    (d / "legende.txt").write_text(p["legende"] or "", "utf-8")
    (d / "description.txt").write_text(p["alt"] or "", "utf-8")
    choix = lambda t, ids, ks: [{k: x[k] for k in ks.split()} for x in (lire(db, t, i) for i in liste(ids)) if x]
    m = dict(id=id_, titre=p["titre"], format=p["format"], concept=p["concept"], fichiers=noms, script=p["script"], cout=p["cout"] or 0, credits=p["credits"], checksum=p["checksum"], validation=p["validation"], a_regarder=qa,
             sources=p["sources"], notes=[x for x in revues if x.get("post") == id_], publication="NON_AUTORISEE", medias=choix("asset", p["assets"], "id sha256 auteur licence licence_url source_page preuve attribution lieu preuve_geo"),
             faits=choix("claim", p["claims"], "id valeur source url verifie_le valable_jusqu_au"))
    (d / "manifeste.json").write_text(masquer(json.dumps(m, ensure_ascii=False, indent=1)), "utf-8")
    return d


def noter_publication(db, id_, recu=None):
    """N'envoie rien. Enregistre une publication déjà faite ailleurs, si le connecteur a été ouvert par une décision à part et si le reçu est vérifié."""
    p, f = lire(db, "post", id_), lire(db, "provider", "instagram")
    if not (f and f["actif"] is True and f["decision_par"] and not f["arret"]):
        refuser("QA_FAILED", "Publication fermée : personne n'a ouvert le connecteur.")
    if not integrite(db, id_) or p["etat"] != "EXPORTED" or not p["validation"]:
        refuser("QA_FAILED", "Il faut une version validée et exportée.")
    if not (recu and recu.get("platform_post_id") and recu.get("verifie") is True):
        noter(db, "post", id_, "publication en échec", json.dumps(recu))
        refuser("QA_FAILED", "Pas de reçu vérifié : la publication n'est pas faite.")
    noter(db, "post", id_, "PUBLISHED", recu["platform_post_id"])
    return "PUBLISHED"


def preparer(base=FICHIER, dossier=V3, decisions=ICI / "decisions.json", jour=None):
    """Reconstruit tout depuis les fichiers texte, puis réapplique les validations encore exactes."""
    db = ouvrir(base)
    charger(db, dossier)
    revues = json_ou_vide(Path(dossier) / "pilote/revues.json")
    dernier = {x["id"]: x for x in json_ou_vide(decisions)}
    for p in tous(db, "post"):
        changer(db, "post", p["id"], etat="IDEA", validation=None, checksum=None)
    for p in tous(db, "post"):
        progresser(db, p["id"], jour, revues)
        d = dernier.get(p["id"])
        if d and d["choix"] == "valider" and lire(db, "post", p["id"])["etat"] == "VALIDATION_PENDING" and d["checksum"] == somme(db, lire(db, "post", p["id"])):
            try:
                avancer(db, p["id"], d["par"], jour, revues)
            except Refus:
                pass  # le refus est déjà au journal et dans « motifs »
    return db, revues


if __name__ == "__main__":
    db, revues = preparer()
    a = sys.argv[1:]
    if not a:
        P = tous(db, "post")
        for p in P:
            print(f"{p['id']:10} {p['etat']:19} {' '.join(sorted({m['code'] for m in liste(p['motifs'])}))}")
        print(f"{len(P)} publications." if P else "Aucune publication : pilote/pilote.json est absent ou vide.")
    elif a[0] == "revue" and len(a) == 2 and lire(db, "post", a[1]):
        print(json.dumps([dict(post=a[1], reviewer="", date=date.today().isoformat(), checksum=somme(db, lire(db, "post", a[1])), notes={c: dict(note=None, pourquoi="") for c in C.CRITERES})], ensure_ascii=False, indent=1))
    elif a[0] == "exporter" and len(a) == 2 and lire(db, "post", a[1]):
        try:
            print(exporter(db, a[1], revues=revues))
        except Refus as e:
            sys.exit(f"Refusé. {e}")
    else:
        sys.exit(__doc__)
