"""Base locale : schéma, chargement des fichiers texte, somme de contrôle, journal.
La base SQLite se reconstruit depuis les JSON : elle n'est jamais versionnée. null = inconnu, jamais 0."""
import hashlib, json, os, re, sqlite3
from datetime import datetime, timezone
from pathlib import Path

ICI = Path(__file__).resolve().parent
V3 = ICI.parent
RACINE = V3.parent  # dossier instagram/
FICHIER = ICI / "moteur.sqlite"
AUTEUR = "atelier V3"  # auteur supposé quand la fiche ne le dit pas

COLONNES = {
    "concept": "id pilier format audience promesse lieu angle saison langue droits_necessaires sources_attendues valeur etat autres",
    "asset": "id type fichier sha256 phash source_page source_fichier auteur date_collecte date_capture licence licence_version licence_url preuve preuve_sha256 "
             "commercial adaptation attribution droits_personnes droits_oeuvres droits_audio droits_lieu droits_statut partage_compatible lieu gps preuve_geo "
             "qualite filigrane orientation largeur hauteur duree famille_media cout historique autres",
    "claim": "id valeur unite source url date_publication verifie_le valable_jusqu_au perimetre confiance contradicteurs reviewer note autres",
    "post": "id position date heure creneau revision auteur concept promesse angle lieu format famille gabarit public locale titre legende alt cta script storyboard "
            "fichiers assets claims sources credits voix sous_titres logo zones score motifs cout exceptions blocages etat_annonce etat validation checksum autres",
    "provider": "id conditions licence quota quota_utilise cache_heures cout_marginal carte_requise verifie_le actif arret pause_jusqua decision_par autres",
    "performance": "platform_post_id format publie_le periode portee vues temps retention partages enregistrements commentaires likes profil abonnes_nets desabonnements definitions source autres",
}
CLE = {t: c.split()[0] for t, c in COLONNES.items()}
# Autres noms acceptés dans les fichiers préparés à la main.
ALIAS = {
    "asset": {"url_page": "source_page", "page": "source_page", "url": "source_page", "url_fichier": "source_fichier", "geo_preuve": "preuve_geo", "credit": "attribution",
              "date_prise": "date_capture", "personnes": "droits_personnes", "oeuvres": "droits_oeuvres", "audio": "droits_audio", "watermark": "filigrane"},
    "claim": {"contradictions": "contradicteurs", "date_source": "date_publication"},
    "post": {"etat": "etat_annonce", "langue": "locale"},
    "performance": {"id": "platform_post_id", "timestamp": "publie_le", "like_count": "likes", "comments_count": "commentaires", "media_product_type": "format", "reach": "portee", "saved": "enregistrements", "shares": "partages"},
}
SECRET = re.compile(r"(?i)((?:api[_-]?key|access[_-]?token|token|secret|password|authorization|cl[ée])[\"']?\s*[=:]\s*[\"']?)(?:bearer\s+)?[^\s\"'&,}]+|\bbearer\s+\S+|\b(?:EAA|IGQ|sk-|ghp_)\w{8,}")


def masquer(texte):
    """Retire toute clé d'un texte avant qu'il parte dans un journal ou un manifeste."""
    texte = SECRET.sub(lambda m: (m.group(1) or "") + "***", str(texte))
    for nom, v in os.environ.items():
        if len(v) >= 8 and re.search(r"TOKEN|KEY|SECRET|PASSWORD", nom):
            texte = texte.replace(v, "***")
    return texte


def ouvrir(chemin=":memory:"):
    db = sqlite3.connect(str(chemin), check_same_thread=False)
    db.row_factory = sqlite3.Row
    for t, cols in COLONNES.items():
        noms = cols.split()
        db.execute(f"create table if not exists {t} ({noms[0]} primary key not null, {', '.join(noms[1:])})")
    db.execute("create table if not exists journal (quand, objet, id, action, detail)")
    db.execute("create table if not exists cache (provider, cle, jusqua, contenu, primary key (provider, cle))")
    db.execute("create table if not exists analyse (sha256, nom, resultat, primary key (sha256, nom))")
    return db


def noter(db, objet, id_, action, detail=""):
    db.execute("insert into journal values (?,?,?,?,?)", (datetime.now(timezone.utc).isoformat(timespec="seconds"), objet, str(id_), action, masquer(detail)))
    db.commit()


def ecrire(db, table, d, importe=True):
    """Insère ou remplace une fiche ; « importe » accepte les autres noms de champs. Un champ non prévu est gardé dans « autres », jamais perdu en silence."""
    noms, fiche, autres = COLONNES[table].split(), {}, {}
    for k, v in d.items():
        k = ALIAS.get(table, {}).get(k, k) if importe else k
        if k in noms and k != "autres" and fiche.get(k) is None:
            fiche[k] = v
        elif k != "autres":
            autres[k] = v
    if not str(fiche.get(CLE[table]) or "").strip():
        raise ValueError(f"{table} : fiche sans {CLE[table]}")
    fiche["autres"] = {**(d.get("autres") or {}), **autres} or None
    vals = [json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict, bool)) else v for v in map(fiche.get, noms)]
    db.execute(f"insert or replace into {table} values ({','.join('?' * len(noms))})", vals)
    db.commit()


def _decoder(v):
    if isinstance(v, str) and (v[:1] in "[{" or v in ("true", "false")):
        try:
            return json.loads(v)
        except ValueError:
            pass
    return v


def lire(db, table, id_):
    r = db.execute(f"select * from {table} where {CLE[table]}=?", (id_,)).fetchone()
    return {k: _decoder(r[k]) for k in r.keys()} if r else None


def tous(db, table):
    ordre = " order by position" if table == "post" else ""
    return [{k: _decoder(r[k]) for k in r.keys()} for r in db.execute(f"select * from {table}{ordre}")]


def changer(db, table, id_, **champs):
    ecrire(db, table, {**lire(db, table, id_), **champs}, importe=False)


def liste(v):
    return v if isinstance(v, list) else [] if v in (None, "") else [v]


def chemin(f, dossier=None):
    """Retrouve un fichier donné en absolu, ou relatif au pilote, à v3/ ou à instagram/."""
    if not f:
        return None
    essais = [Path(f)] if Path(f).is_absolute() else [Path(d) / f for d in (dossier, V3 / "pilote", V3, RACINE) if d]
    return next((e for e in essais if e.is_file()), essais[0])


def fichiers(post):
    return [chemin(f, (post.get("autres") or {}).get("_dossier")) for f in liste(post.get("fichiers"))]


def sha256(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for bloc in iter(lambda: x.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def analyse(db, f, nom, fonction):
    """Mémorise un calcul lourd par contenu de fichier."""
    cle = (sha256(f), nom)
    r = db.execute("select resultat from analyse where sha256=? and nom=?", cle).fetchone()
    if r:
        return json.loads(r[0])
    v = fonction(f)
    db.execute("insert into analyse values (?,?,?)", (*cle, json.dumps(v)))
    db.commit()
    return v


HORS_SOMME = {"etat", "etat_annonce", "validation", "checksum", "score", "motifs", "blocages", "position", "revision", "autres"}


def somme(db, post):
    """Empreinte de tout ce qui est validé : textes, date, heure, fichiers, médias, droits et faits."""
    def f(p):
        return sha256(p) if p and p.is_file() else None
    dossier = (post.get("autres") or {}).get("_dossier")
    contenu = {
        "post": {k: v for k, v in post.items() if k not in HORS_SOMME},
        "fichiers": [f(p) for p in fichiers(post)],
        "sous_titres": f(chemin(post["sous_titres"], dossier)) if isinstance(post.get("sous_titres"), str) else None,
        "assets": [lire(db, "asset", a) for a in liste(post.get("assets"))],
        "claims": [lire(db, "claim", c) for c in liste(post.get("claims"))],
    }
    return hashlib.sha256(json.dumps(contenu, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def json_ou_vide(f):
    """Fichier absent = liste vide. Fichier illisible = erreur, jamais une liste vide."""
    f = Path(f)
    if not f.is_file():
        return []
    d = json.loads(f.read_text("utf-8"))
    if isinstance(d, dict):
        d = next((v for k, v in d.items() if isinstance(v, list)), [{"id": k, **v} for k, v in d.items() if isinstance(v, dict)])
    return d


def charger(db, dossier=V3):
    """Reconstruit les tables depuis les fichiers texte. Journal et analyses déjà faites sont gardés."""
    dossier = Path(dossier)
    for t in COLONNES:
        db.execute(f"delete from {t}")
    sources = {"asset": sorted((dossier / "donnees").glob("medias*.json")), "claim": sorted((dossier / "donnees").glob("faits*.json")),
               "provider": [dossier / "moteur/fournisseurs.json"], "post": [dossier / "pilote/pilote.json"]}
    compte = {}
    for t, fs in sources.items():
        vus = set()
        for f in fs:
            for i, d in enumerate(json_ou_vide(f)):
                if t == "post":
                    d = {"auteur": AUTEUR, **d, "position": i, "_dossier": str(f.parent)}
                if d.get("id") in vus:
                    raise ValueError(f"{f.name} : identifiant en double, {d['id']}")
                ecrire(db, t, d)
                vus.add(d["id"])
        compte[t] = len(vus)
    f = dossier / "pack/02_Referentiel_240_concepts.csv"
    if f.is_file():
        import csv
        for r in csv.DictReader(f.read_text("utf-8-sig").splitlines(), delimiter=";"):
            ecrire(db, "concept", dict(id=r["concept_id"], pilier=r["pilier"], format=r["format_historique"], audience=r["publics_possibles"], angle=r["concept"],
                                       valeur=r["valeur_attendue"], sources_attendues=r["verification"], etat=r["statut"]))
    compte["concept"] = db.execute("select count(*) from concept").fetchone()[0]
    return compte
