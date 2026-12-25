"""Prepare les 8 rubriques d'une journee. Ne publie rien.
python3 jour.py                     aujourd'hui (heure de Djerba)
python3 jour.py --midi              le rendez-vous quotidien : le carrousel (meteo et vols de demain, pharmacies de cette nuit), puis les adresses de demain
python3 jour.py --sujet ajim bleu   carrousels photo par lieu, theme ou envie (donnees/carrousels.json)
python3 jour.py --date 2026-12-26   une date      |  --demo : exemples fictifs, tamponnes EXEMPLE
Sortie : sortie/AAAA-MM-JJ/*.jpg + legendes.json ; code 1 s'il manque une rubrique."""
import argparse, json, subprocess, sys, tempfile, urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
import accroches as A, carrousel as K, collecte as C, modeles as M, sources as Q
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
    dem = auj + timedelta(days=1); D, manque = {}, {}; out = ICI / "sortie" / f"{auj}-carrousel"; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.*"): f.unlink()
    for nom, f in (("meteo", lambda: Q.meteo(dem)), ("arrivees", lambda: C.vols(dem, "arrivees")), ("departs", lambda: C.vols(dem, "departs")), ("pharmacies", lambda: C.pharmacies(auj))):
        try: D[nom] = f()
        except Q.Absente as x: manque[nom] = str(x)
        except Exception as x: manque[nom] = f"source modifiée ou illisible, rubrique écartée par prudence ({type(x).__name__}: {x})"
    n = 0
    try:
        try: s = Q.fiche("spot", dem); fond = dict(chemin=photo(s), cadrage=s["cadrage"], credit=s["credit"])
        except Exception: fond = None  # sans photo, la couverture dessine l'ile
        P = K.composer(D, auj, dem, fond); n = len(P); ph = (A.choisir(["vols"], auj, cle="carrousel") or [""])[0]
        rendre(P, out)
        if ph: A.noter(auj, "carrousel", ph)
        (out / "legende.txt").write_text(K.legende(D, auj, dem, ph, fond), "utf-8")
    except Q.Absente as x: manque["carrousel"] = str(x)
    print(f"Carrousel du {auj} : {n} images dans {out}"); [print("  sautée :", k, "—", v) for k, v in manque.items()]
    return manque
def rendre(pages, out):
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.*"): f.unlink()
    with tempfile.TemporaryDirectory() as t:
        for i, h in enumerate(pages): Path(t, f"{i+1:02}.html").write_text(h, "utf-8")
        subprocess.run(["node", str(ICI / "rendu.js"), t, str(out), "1350"], check=True)
def sujet(quoi):
    """Un carrousel photo : un identifiant (ajim, bleu, calme...), ou la date pour celui du jour."""
    T = json.loads((ICI / "donnees" / "carrousels.json").read_text("utf-8"))
    if isinstance(quoi, date):  # lieu, theme, envie, en alternance ; une boucle complete avant de revenir
        G = [[x for x in T if x["genre"] == g] for g in ("lieu", "theme", "interet")]; O = [g[i] for i in range(max(map(len, G))) for g in G if i < len(g)]; c = O[quoi.toordinal() % len(O)]
    else: c = next((x for x in T if x["id"] == quoi), None) or sys.exit("Sujets : " + ", ".join(x["id"] for x in T))
    out = ICI / "sortie" / "carrousels" / c["id"]
    try: F = [photo(p) for p in c["photos"]]
    except Q.Absente as x: print(f"  sauté : carrousel {c['id']} — {x}"); return 1
    rendre(K.photos(c, F), out); (out / "legende.txt").write_text(K.legende_photos(c), "utf-8"); print(f"Carrousel « {c['id']} » : {len(F)} images dans {out}"); return 0
def main():
    a = argparse.ArgumentParser(); a.add_argument("--date"); a.add_argument("--demo", action="store_true"); a.add_argument("--midi", action="store_true"); a.add_argument("--sujet", nargs="+"); a = a.parse_args()
    auj = datetime.now(Q.TUNIS).date()
    if a.sujet: return max(map(sujet, a.sujet))
    if a.midi: m = {**carrousel(auj), **preparer(auj + timedelta(days=1), seules=list(A.SUJETS)[4:])}; sujet(auj)
    else: m = preparer(date.fromisoformat(a.date) if a.date else auj, a.demo)
    return 1 if m else 0
if __name__ == "__main__": sys.exit(main())
