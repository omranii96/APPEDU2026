"""Prepare les 8 rubriques d'une journee. Ne publie rien.
python3 jour.py                     aujourd'hui (heure de Djerba)
python3 jour.py --midi              le rendez-vous quotidien : le carrousel (meteo et vols d'aujourd'hui et de demain, pharmacies de cette nuit), puis les adresses de demain
python3 jour.py --publications toutes   le lot de donnees/publications.json (ou des identifiants : ajim quiz...)
python3 jour.py --date 2026-12-26   une date      |  --demo : exemples fictifs, tamponnes EXEMPLE
Sortie : sortie/AAAA-MM-JJ/*.jpg + legendes.json ; code 1 s'il manque une rubrique."""
import argparse, json, subprocess, sys, tempfile, urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
import accroches as A, carrousel as K, publications as B, redaction as RD, collecte as C, modeles as M, sources as Q
ICI = Path(__file__).parent; PHOTOS = ICI / "photos"
def photo(f):
    """Photo locale (photos/<nom>) ou, si la fiche donne « commons », telechargee une fois depuis Wikimedia Commons."""
    libre = ICI / "photos-libres" / f["photo"]  # licences libres, credits dans photos-libres/CREDITS.csv
    if libre.exists(): return str(libre.resolve())
    p = PHOTOS / f["photo"]
    if not p.exists() and f.get("commons"):
        PHOTOS.mkdir(exist_ok=True)
        d = json.loads(Q.lire("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", titles=f["commons"], prop="imageinfo", iiprop="url", iiurlwidth=1920, format="json"))))
        i = next(iter(d["query"]["pages"].values()))["imageinfo"][0]; p.write_bytes(Q.lire(i.get("thumburl") or i["url"]))
    if not p.exists() or p.stat().st_size < 20000: raise Q.Absente(f"photo {f['photo']} absente")
    return str(p.resolve())
def legende(r, d, j):
    s = M.date_fr(j)
    if r == "meteo": return f"Météo à Djerba, {s} : {d['max']}° au plus chaud. {d['conseil']}\nPrévisions : MET Norway (CC BY 4.0)."
    if r.startswith("vols"): return f"{len(d['vols'])} vols {'à l’arrivée à' if r.endswith('arrivees') else 'au départ de'} Djerba, {s}. Vérifie toujours l’horaire avec ta compagnie.\nSource : {d['source']}, relevé à {d['releve']}."
    if r == "pharmacies": return f"Pharmacies ouvertes la nuit ou de garde à Djerba, {s}. Appelle avant de te déplacer.\n" + "\n".join(f"{p['nom']}, {p['zone']} : {p['tel']} ({p['garde']})" for p in d["liste"])
    if "tel" in d: return f"{d['nom']}, côté {d['lieu']} : {d['tel']}\nAppelle avant d’y aller : horaires et saison peuvent changer.\n{d['credit']}"
    return "\n".join(x for x in (d["nom"] + (f", {d['lieu']}" if d.get("lieu") else ""), d["pourquoi"], d.get("action"), d.get("credit")) if x)
def fiche(r, j):
    """Vos fiches avec photo d'abord ; sinon une adresse confirmee par deux sources, sans photo."""
    try: return Q.fiche(r, j)
    except Q.Absente:
        if r not in C.RUB: raise
        return C.adresse(r, j)
def preparer(j, demo=False, seules=None, sauf=()):
    D = json.loads((ICI / "donnees" / "exemples.json").read_text("utf-8")) if demo else {}
    out = ICI / "sortie" / (j.isoformat() + ("-exemple" if demo else "")); out.mkdir(parents=True, exist_ok=True)
    faire = [("1-meteo", lambda: Q.meteo(j), M.meteo)] + [(f"{i}-vols-{s}", lambda s=s: C.vols(j, s), lambda d, k, s=s: M.vols(d, k, s)) for i, s in ((2, "arrivees"), (3, "departs"))] \
        + [("4-pharmacies", lambda: C.pharmacies(j), M.pharmacies)] + [(f"{5+i}-{r}", lambda r=r: fiche(r, j), lambda d, k, r=r: (M.adresse if "tel" in d and "photo" not in d else getattr(M, r))(d, k)) for i, r in enumerate(("restaurant", "hotel", "excursion", "activite", "spot"))]
    faire = [x for x in faire if (not seules or x[0][2:] in seules) and x[0][2:] not in sauf]
    for f in [f for x in faire for f in out.glob(x[0] + "*.jpg")]: f.unlink()
    f = out / "legendes.json"; tout = json.loads(f.read_text("utf-8")) if f.exists() else dict(pretes={}, manquantes={})
    pages, leg, manque = {}, {}, {}
    for nom, donnees, modele in faire:
        r = nom[2:]
        try:
            ex = demo and r in D; d = D[r] if ex else donnees()
            if "photo" in d: d = {**d, "photo": photo(d)}
            h = modele(d, j); h = h if isinstance(h, list) else [h]
            for i, x in enumerate(h): pages[nom + (f"-{i+1}" if len(h) > 1 else "")] = x + ('<div style="position:absolute;right:-90px;top:90px;width:420px;transform:rotate(45deg);background:#F0705F;color:#051F2F;text-align:center;font:700 34px/64px A;z-index:9">EXEMPLE</div>' if ex else "")
            phrase = (A.choisir(A.SUJETS.get(r, []), j, cle=nom) or [""])[0]
            if phrase and not demo: A.noter(j, nom, phrase)
            leg[nom] = "\n\n".join(x for x in (legende(r, d, j), phrase) if x)
        except Q.Absente as x: manque[nom] = str(x)
        except Exception as x: manque[nom] = f"source modifiée ou illisible, rubrique écartée par prudence ({type(x).__name__}: {x})"
    with tempfile.TemporaryDirectory() as t:
        for n, h in pages.items(): Path(t, n + ".html").write_text(h, "utf-8")
        if pages: subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    for nom in [x[0] for x in faire] + [k for k in tout["manquantes"] if k[2:] in sauf]: tout["pretes"].pop(nom, None); tout["manquantes"].pop(nom, None)
    tout["pretes"].update(leg); tout["manquantes"].update(manque); f.write_text(json.dumps(tout, ensure_ascii=False, indent=1), "utf-8")
    print(f"{j} : {len(leg)} rubriques, {len(pages)} images dans {out}"); [print("  sautée :", k, "—", v) for k, v in manque.items()]
    return manque
def carrousel(auj):
    D, manque = {}, {}; out = ICI / "sortie" / f"{auj}-carrousel"; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.*"): f.unlink()
    dem = auj + timedelta(days=1)
    def reste(s):
        d = C.vols(auj, s); d["vols"] = K.a_venir(d["vols"], f"{C.maintenant():%H:%M}")
        if not d["vols"]: raise Q.Absente("plus aucun vol aujourd’hui")
        return d
    for nom, f in (("meteo", lambda: Q.meteo(auj)), ("meteo2", lambda: Q.meteo(dem)), ("arrivees", lambda: reste("arrivees")), ("departs", lambda: reste("departs")), ("arrivees2", lambda: C.vols(dem, "arrivees")), ("departs2", lambda: C.vols(dem, "departs")), ("pharmacies", lambda: C.pharmacies(auj))):
        try: D[nom] = f()
        except Q.Absente as x: manque[nom] = str(x)
        except Exception as x: manque[nom] = f"source modifiée ou illisible, rubrique écartée par prudence ({type(x).__name__}: {x})"
    if {"meteo", "meteo2"} <= set(D): D["ailleurs"] = Q.ailleurs(auj, dem)   # Tunis, Tozeur, Douz
    n = 0
    try:
        try: s = Q.fiche("spot", auj); fond = dict(chemin=photo(s), cadrage=s["cadrage"], credit=s["credit"])
        except Exception: fond = None  # sans photo, la couverture dessine l'ile
        P = K.composer(D, auj, fond); n = len(P)
        rendre(P, out)
        (out / "legende.txt").write_text(K.legende(D, auj, fond), "utf-8")
    except Q.Absente as x: manque["carrousel"] = str(x)
    print(f"Carrousel du {auj} : {n} images dans {out}"); [print("  sautée :", k, "—", v) for k, v in manque.items()]
    return manque
def rendre(pages, out):
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.*"): f.unlink()
    with tempfile.TemporaryDirectory() as t:
        for i, h in enumerate(pages): Path(t, f"{i+1:02}.html").write_text(h, "utf-8")
        subprocess.run(["node", str(ICI / "rendu.js"), t, str(out), "1350"], check=True)
def publier(ids=None, jour=None, dest=None):
    """Rend des publications. ids : celles demandees (validees ou non). jour : la publication validee du jour, sans repeter avant d'avoir tout passe."""
    T = B.lire()
    if ids and ids != ["toutes"]:
        if inconnus := set(ids) - {p["id"] for p in T}: sys.exit(f"Inconnues : {', '.join(inconnus)}. Possibles : " + ", ".join(p["id"] for p in T))
    R = RD.controler(T, B.PH, B.credits())
    if jour:
        V = [p for p in T if p["statut"] == "valide" and not R[p["id"]]]
        if not V: print("Publication du jour : aucune publication validée pour l’instant, rien n’est préparé."); return 0
        ids = [V[jour.toordinal() % len(V)]["id"]]
    P = [p for p in T if ids == ["toutes"] or p["id"] in ids]; ko = 0
    for p in P:
        if R[p["id"]]: ko += 1; print(f"  refusée au contrôle : {p['id']} — " + " ; ".join(dict.fromkeys(R[p["id"]])))
    P = [p for p in P if not R[p["id"]]]; base = Path(dest) if dest else ICI / "sortie" / "publications"
    with tempfile.TemporaryDirectory() as t:
        for p in P:
            for i, h in enumerate(B.images(p)): Path(t, f"{p['id']}@{i+1:02}.html").write_text(h, "utf-8")
        o = Path(t, "o"); o.mkdir()
        if P: subprocess.run(["node", str(ICI / "rendu.js"), t, str(o), "1350"], check=True)
        for p in P:
            d = base / p["id"]; d.mkdir(parents=True, exist_ok=True)
            for f in d.glob("*.*"): f.unlink()
            for f in sorted(o.glob(p["id"] + "@*.jpg")): (d / f.name.split("@")[1]).write_bytes(f.read_bytes())
            (d / "legende.txt").write_text(B.legende(p), "utf-8")
    print(f"{len(P)} publication(s) dans {base}, {ko} refusée(s)"); return 1 if ko else 0
def main():
    a = argparse.ArgumentParser(); a.add_argument("--date"); a.add_argument("--demo", action="store_true"); a.add_argument("--midi", action="store_true"); a.add_argument("--publications", nargs="+", metavar="ID", help="identifiants, ou : toutes"); a = a.parse_args()
    auj = datetime.now(Q.TUNIS).date()
    if a.publications: return publier(a.publications)
    if a.midi: m = {**carrousel(auj), **preparer(auj + timedelta(days=1), seules=list(A.SUJETS)[4:])}; publier(jour=auj)
    else: m = preparer(date.fromisoformat(a.date) if a.date else auj, a.demo)
    return 1 if m else 0
if __name__ == "__main__": sys.exit(main())
