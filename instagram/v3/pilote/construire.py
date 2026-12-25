"""Assemble les 30 contenus du pilote : fiches.py + images.json -> pilote.json, et le registre des medias utilises.
python3 construire.py --compte DOSSIER   (DOSSIER contient videos.json et photos.json du compte ; hors depot)"""
import argparse, csv, json, re
from pathlib import Path
import fiches as F, compte as CP
ICI = Path(__file__).resolve().parent; V3 = ICI.parent
A = argparse.ArgumentParser(); A.add_argument("--compte", required=True); K = Path(A.parse_args().compte)
J = lambda f: json.loads(Path(f).read_text("utf-8"))
VID = {v["n"]: v for v in J(K / "videos.json")}; PHO = {p["n"]: p for p in J(K / "photos.json")}
ligne = [l.split(";") for l in (V3.parent / "quotidien/photos-libres/CREDITS.csv").read_text("utf-8-sig").splitlines()[1:]]
LIB = {l[0][:-4]: l for l in ligne if len(l) >= 3}; VDM = {m["asset_id"]: m for m in J(V3 / "mediatheque/01_REGISTRE_MEDIAS.json")}
SOURCES = {f["id"]: f for g in "abc" for f in J(V3 / f"donnees/faits-{g}.json")}
URL_L = {"CC0": "https://creativecommons.org/publicdomain/zero/1.0/", "domaine public": "https://creativecommons.org/publicdomain/mark/1.0/"}
STILL = {"taxi3": "057", "bac1": "060"}   # image tiree d'une video du compte
assets = {}
def compte(kind, n):
    d = (VID if kind == "V" else PHO)[int(n)]; i = f"{kind}-{n}"
    lieu = CP.LIEU.get(i) or ("Djerba" if i in CP.CONFIRMES else None); autre = CP.AUTRE.get(i) or (re.search(CP.CREDIT, d.get("cap") or "", re.I) and "la légende d'origine crédite quelqu'un d'autre")
    assert not autre, f"{i} : {autre}"
    assets[i] = dict(id=i, type="video" if kind == "V" else "photo", source_page=d["permalink"], date_capture=None, date_publication=d["date"], auteur="Visit Djerba", licence="proprietaire", preuve=CP.AUTEUR, droits_statut="OK", commercial=True, adaptation=True,
        droits_personnes="sans objet", droits_oeuvres="sans objet", droits_audio=("à écouter avant de publier" if i == "V-031" else "sans objet") if kind == "V" else None,
        note="Personne de reconnaissable dans les plans utilisés, vérifié à l'image. Son d'origine retiré, sauf V-031.", lieu=lieu, preuve_geo=("confirmé par le propriétaire du compte le 25 décembre 2026" if i in CP.CONFIRMES else "lieu écrit dans la légende d'origine ou sur la vidéo") if lieu else None, cout=0); return i
def media(p):
    p = str(p); k = p.replace("/V/", "").replace(".jpg", "")
    if k in VDM:
        m = VDM[k]; assets[k] = dict(id=k, type="photo", fichier=f"mediatheque/{k}.jpg", source_page=m["page_source"], source_fichier=m["url_original"], auteur=m["auteur"], licence=m["licence"], licence_url=m["licence_url"], preuve=m["credit_a_reporter"], date_collecte=m["date_verification"],
            commercial=True, adaptation=True, partage_compatible=True, decision_partage="Image recadrée partagée sous la même licence, dite dans la légende.", droits_personnes="sans objet", droits_oeuvres="sans objet", droits_statut="OK",
            lieu=re.sub(r"GPS[^;]*; ?|,? ?(20\d\d|;.*)", "", m["localisation_et_date"]).strip() or "Djerba", gps=[33.70636, 10.861904] if k == "VDM-P011" else None, preuve_geo="lieu déclaré par l'auteur sur sa fiche Wikimedia Commons", cout=0); return k
    if k in LIB:
        l = LIB[k]; m = re.match(r"(.*?) ?\(([^()]*)\)$", l[1]); lic = m[2]; v = re.search(r"CC (BY(?:-SA)?) ([\d.]+)", lic)
        assets[k] = dict(id=k, type="photo", fichier=f"../quotidien/photos-libres/{k}.jpg", source_page=l[2], auteur=m[1].strip(), licence=lic, licence_url=f"https://creativecommons.org/licenses/{v[1].lower()}/{v[2]}/" if v else URL_L.get(lic),
            preuve="fiche Wikimedia Commons lue à la collecte", commercial=True, adaptation=True, droits_personnes="sans objet" if k not in ("c061", "c087") else "ok", droits_oeuvres="sans objet", droits_statut="OK", lieu="Djerba", preuve_geo="fiche et catégorie Wikimedia Commons sur Djerba", cout=0); return k
    n = STILL.get(k, k); return compte("V" if p.startswith("/V/") else "P", n)
B = lambda code, motif: dict(code=code, motif=motif); LIENS = lambda c: sorted({SOURCES[k]["url"] for k in c if SOURCES[k].get("url")})
MONT = {m["id"]: [re.sub("<[^>]+>", " ", x[1]) for x in m["textes"]] for m in J(V3 / "montage/montages.json")}
posts = []
def post(id_, titre, format_, famille, public, concept, legende, fichiers, assets_, **k): posts.append(dict(id=id_, titre=titre, format=format_, famille=famille, public=public, concept=f"PILOTE-{id_}" if concept == "hors référentiel" else concept, langue="fr", legende=legende, fichiers=fichiers, logo=dict(fichier="../charte/logo/logo-visitdjerba-couleur.png", boite=[150, 191.25]) if fichiers else None, assets=assets_, cout=0, **k))
def blocages(ids, *plus):
    s = [i for i in ids if assets.get(i, {}).get("type") != "illustration" and not assets.get(i, {}).get("lieu")]
    return ([B("GEO_UNKNOWN", "Lieu à confirmer : " + ", ".join(s) + ".")] if s else []) + list(plus)
for i, t, fam, pub, con, plans, son, script, leg, pourquoi, savoir, alt in F.R:
    a = [compte("V", n) for n in plans.split(" · ")]; post(i, t, "reel", fam, pub, con, leg, [f"rendus/{i}.mp4"], a, script=script, mots_image=MONT[i], son=son, promesse=pourquoi, a_savoir=savoir, alt=alt, claims=[], sources=[], blocages=blocages(a))
for i, t, fam, pub, con, ph, leg, pourquoi, savoir in F.P:
    a = [media(ph)]; post(i, t, "photo", fam, pub, con, leg, [f"rendus/{i}.jpg"], a, promesse=pourquoi, a_savoir=savoir, alt=F.ALT[i], claims=[], sources=[assets[a[0]]["source_page"]], blocages=blocages(a))
RECADRE = lambda ids: any((assets[i].get("licence") or "").startswith("CC BY") for i in ids)
for c in J(ICI / "images.json"):
    if c["id"] not in F.C: continue   # photos simples et story : fiches a part
    titre, fam, pub, con, leg, pourquoi, alt = F.C[c["id"]]; a = list(dict.fromkeys(media(s["photo"]) for s in c["slides"] if s["photo"] != "ECLIPSE")); cl = ["FC-001", "FC-003"] if c["id"] == "C07" else []
    if cl: assets["ILLU-eclipse"] = dict(id="ILLU-eclipse", type="illustration", auteur="Visit Djerba", licence="proprietaire", source_page="gabarits/cadres.py", preuve="dessin en code", commercial=True, adaptation=True, droits_personnes="sans objet", droits_oeuvres="sans objet", droits_statut="OK", cout=0); a.append("ILLU-eclipse")
    if RECADRE(a): assert "CC BY" in leg, c["id"]
    plus = []  # Q01 : passants de 1960, le proprietaire a choisi de garder
    n = len(c["slides"]); post(c["id"], titre, "photo" if n == 1 else "carrousel", fam, pub, con, leg, [f"rendus/{c['id']}-{k+1}.jpg" for k in range(n)], a, promesse=pourquoi, alt=alt, mots_image=[re.sub('<[^>]+>', ' ', s["mots"]) for s in c["slides"]], cadre=c["modele"], claims=cl, sources=LIENS(cl), blocages=blocages(a, *plus))
a = [media("098"), media("c009")]; q, r = F.Q
post(q[0], q[1], "story", q[2], q[3], q[4], q[6], ["rendus/Q02-1.jpg"], a, script=q[5], promesse=q[7], mots_image=["On filme quoi ?"], alt="Des couffins au marché en haut, un potier à son tour en bas.", claims=[], sources=[], blocages=blocages(a))
for x in (r, *F.G): post(x[0], x[1], "reel", x[2], x[3], x[4], x[6], [], [], script=x[5], promesse=x[7], alt="", claims=[], sources=[], blocages=[B("MISSING_ASSET", "À filmer. La fiche est prête dans tournage.md.")])
ordre = {k: i for i, k in enumerate("RPCQG")}; posts.sort(key=lambda p: (ordre[p["id"][0]], p["id"])); assert len(posts) == 30, len(posts)
for p in posts:
    for f in p["fichiers"]: assert (ICI / f).is_file(), f
    assert "—" not in p["legende"] and len(p["legende"].split("\n\nPhoto")[0]) <= 150, p["id"]
w = lambda f, d: Path(f).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", "utf-8")
w(ICI / "pilote.json", posts); w(V3 / "donnees/medias-pilote.json", list(assets.values()))
print(len(posts), "contenus,", len(assets), "medias ;", sum(bool(p["fichiers"]) for p in posts), "rendus")
