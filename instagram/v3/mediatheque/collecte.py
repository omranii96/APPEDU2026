#!/usr/bin/env python3
"""Télécharge ce qui manque dans registre.csv (relançable sans risque).
Exemples : python3 collecte.py --theme gastronomie --max 20
           python3 collecte.py --dossier /chemin/libres --verifier"""
import argparse, csv, hashlib, io, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
UA = {"User-Agent": "visit-media-search/1.0"}
PAUSE = 2.0

def lire(url, essais=6):
    """Un seul appel à la fois ; attend le délai demandé par le serveur (retry-after)."""
    for _ in range(essais):
        time.sleep(PAUSE)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503):
                return None
            delai = e.headers.get("retry-after") or ""
            attente = (int(delai) if delai.isdigit() else 60) + 2
            print(f"  serveur occupé, pause {attente} s", flush=True)
            time.sleep(attente)
        except OSError as e:
            print(f"  réseau : {e}", flush=True)
            time.sleep(10)
    return None

def adresses(ligne):
    """Vignette officielle 1920 px pour une photo plus large, sinon l'original."""
    url = ligne["url_fichier"].split("?")[0]
    if ligne["type"] == "photo" and int(ligne["largeur"]) > 1920:
        base, chemin = url.split("/commons/", 1)
        nom = chemin.rsplit("/", 1)[1]
        tif = nom.lower().endswith((".tif", ".tiff"))
        yield (f"https://thumb.wikimedia.org/wikipedia/commons/thumb/{chemin}/"
               f"{'lossy-page1-' if tif else ''}1920px-{nom}{'.jpg' if tif else ''}")
    yield url

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--registre", type=Path, default=ICI / "registre.csv")
    p.add_argument("--dossier", type=Path, default=ICI / "fichiers")
    p.add_argument("--theme"); p.add_argument("--max", type=int, default=0)
    p.add_argument("--verifier", action="store_true", help="contrôle les fichiers présents, sans réseau")
    a = p.parse_args()
    a.dossier.mkdir(parents=True, exist_ok=True)
    with a.registre.open(encoding="utf-8-sig", newline="") as f:
        lignes = [l for l in csv.DictReader(f, delimiter=";") if not a.theme or l["theme"] == a.theme]
    # Les vignettes d'abord : le serveur des originaux impose souvent dix minutes d'attente.
    lignes.sort(key=lambda l: l["type"] != "photo" or int(l["largeur"]) <= 1920)
    pris = rates = ecarts = 0
    for l in lignes:
        ext = ".jpg" if l["type"] == "photo" else Path(urllib.parse.unquote(l["url_fichier"])).suffix
        cible = a.dossier / (l["id"] + ext)
        if cible.exists():
            if a.verifier and l["sha256"] and hashlib.sha256(cible.read_bytes()).hexdigest() != l["sha256"]:
                ecarts += 1; print("somme différente :", cible.name)
            continue
        if a.verifier or (a.max and pris + rates >= a.max):
            continue
        for url in adresses(l):
            data = lire(url)
            if not data:
                continue
            if l["type"] == "photo":
                try:
                    im = Image.open(io.BytesIO(data)); im.load()
                    if im.format != "JPEG":
                        s = io.BytesIO(); im.convert("RGB").save(s, "JPEG", quality=92); data = s.getvalue()
                except OSError:
                    continue
            tmp = cible.with_suffix(".part"); tmp.write_bytes(data); tmp.replace(cible)
            somme = hashlib.sha256(data).hexdigest(); pris += 1
            note = " (somme différente du registre)" if l["sha256"] and somme != l["sha256"] else ""
            print(cible.name, len(data) // 1024, "Ko", somme + note, flush=True)
            break
        else:
            rates += 1; print("échec :", l["id"], l["page_source"], flush=True)
    print(f"{len(lignes)} lignes, {pris} téléchargés, {rates} échecs, {ecarts} écarts de somme")
    return 1 if rates or ecarts else 0

if __name__ == "__main__":
    sys.exit(main())
