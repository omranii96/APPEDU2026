"""Prepare les 8 rubriques d'une journee. Ne publie rien.
python3 jour.py                     aujourd'hui (heure de Djerba)
python3 jour.py --date 2026-12-26   une date      |  --demo : exemples fictifs, tamponnes EXEMPLE
Sortie : sortie/AAAA-MM-JJ/*.jpg + legendes.json ; code 1 s'il manque une rubrique."""
import argparse, json, subprocess, sys, tempfile, urllib.parse
from datetime import date, datetime
from pathlib import Path
import accroches as A, modeles as M, sources as Q
ICI = Path(__file__).parent; PHOTOS = ICI / "photos"
def photo(f):
    """Photo locale (photos/<nom>) ou, si la fiche donne « commons », telechargee une fois depuis Wikimedia Commons."""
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
    if r.startswith("vols"): return f"Vols du {s}. Vérifie toujours l’horaire avec ta compagnie."
    if r == "pharmacies": return f"Pharmacies de garde à Djerba, {s}. Appelle avant de te déplacer.\n" + "\n".join(f"{p['nom']}, {p['zone']} : {p['tel']} ({p['garde']})" for p in d["liste"])
    return "\n".join(x for x in (d["nom"] + (f", {d['lieu']}" if d.get("lieu") else ""), d["pourquoi"], d.get("action"), d.get("credit")) if x)
def main():
    a = argparse.ArgumentParser(); a.add_argument("--date"); a.add_argument("--demo", action="store_true"); a = a.parse_args()
    j = date.fromisoformat(a.date) if a.date else datetime.now(Q.TUNIS).date()
    D = json.loads((ICI / "donnees" / "exemples.json").read_text("utf-8")) if a.demo else {}
    out = ICI / "sortie" / (j.isoformat() + ("-exemple" if a.demo else "")); out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.jpg"): f.unlink()
    faire = [("1-meteo", "meteo", lambda: Q.meteo(j), M.meteo)] + [(f"{i}-vols-{s}", "vols", lambda s=s: Q.vols(j, s), lambda d, k, s=s: M.vols(d, k, s)) for i, s in ((2, "arrivees"), (3, "departs"))] \
        + [("4-pharmacies", "pharmacies", lambda: Q.pharmacies(j), M.pharmacies)] + [(f"{5+i}-{r}", r, lambda r=r: Q.fiche(r, j), getattr(M, r)) for i, r in enumerate(("restaurant", "hotel", "excursion", "activite", "spot"))]
    pages, leg, manque = {}, {}, {}
    for nom, r, donnees, modele in faire:
        try:
            d = D[nom[2:]] if a.demo and nom[2:] in D else donnees()
            if "photo" in d: d = {**d, "photo": photo(d)}
            pages[nom] = modele(d, j) + ('<div style="position:absolute;right:-90px;top:90px;width:420px;transform:rotate(45deg);background:#F0705F;color:#051F2F;text-align:center;font:700 34px/64px A;z-index:9">EXEMPLE</div>' if a.demo and nom[2:] in D else "")
            phrase = (A.choisir(A.SUJETS.get(nom[2:], []), j, cle=nom) or [""])[0]
            if phrase and not a.demo: A.noter(j, nom, phrase)
            leg[nom] = "\n\n".join(x for x in (legende(r, d, j), phrase) if x)
        except Q.Absente as x: manque[nom] = str(x)
    with tempfile.TemporaryDirectory() as t:
        for n, h in pages.items(): Path(t, n + ".html").write_text(h, "utf-8")
        if pages: subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    (out / "legendes.json").write_text(json.dumps(dict(pretes=leg, manquantes=manque), ensure_ascii=False, indent=1), "utf-8")
    print(len(pages), "rubriques prêtes dans", out); [print("  à compléter :", k, "—", v) for k, v in manque.items()]
    return 1 if manque else 0
if __name__ == "__main__": sys.exit(main())
