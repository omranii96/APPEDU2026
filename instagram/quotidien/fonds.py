"""Les fonds des stories quotidiennes et du carrousel de midi : une vraie photo plein cadre, jamais un aplat (proprietaire, 29/12/2026).
Photos du proprietaire, ou libres sans credit obligatoire, 1080 x 1920, gardees dans le depot prive (fonds/) et verifiees par fonds.sha256. Une photo differente chaque jour.
python3 fonds.py PACKS DEST : refabrique les fichiers a partir de la mediatheque."""
import hashlib, subprocess, sys
from pathlib import Path
import style as Y
ICI = Path(__file__).resolve().parent; CACHE = ICI / ".fonds"; SECOURS = ICI / "photos-libres/c041.jpg"   # port d'Ajim, CC0
D, T = "djerba/", "tunisie/"
P = {
 "vols-djerba": "lagune-et-ras-rmel-09 lagune-et-ras-rmel-08 lagune-et-ras-rmel-04 lagune-et-ras-rmel-07 vue-du-ciel-01",
 "vols-tunis": "tunis-07 carthage-04 tunis-08",
 "meteo": "lagune-et-ras-rmel-03 dromadaires-01 catamaran-02 lagune-et-ras-rmel-01 barques-et-peche-22 bateau-pirate-09 bac-d-ajim-07",
 "meteo-semaine": "hotels-08 lagune-et-ras-rmel-02 mosquees-18 bateau-pirate-03 djerbahood-13 mosquees-02",
 "meteo-demain": "barques-et-peche-20 couchers-de-soleil-09 lagune-et-ras-rmel-06",
 "gris": "cheval-et-caleche-06 mosquees-30 cheval-et-caleche-05 dromadaires-13 mosquees-17",
 "pharmacies": "paddle-01 swincar-02 lagune-et-ras-rmel-06",
 "garde": "portes-05 mosquees-29 oukalas-et-fondouks-02 oukalas-et-fondouks-07",
 "devises": "houmt-souk-08 souks-et-marches-13 houmt-souk-12 souks-et-marches-08 houmt-souk-07 souks-et-marches-14",
 "bac": "bac-d-ajim-02 bac-d-ajim-01 bac-d-ajim-07 bac-d-ajim-06",
 "euros": "poterie-de-guellala-22 houmt-souk-09 portes-07",
 "ce-soir": "cote-et-tournages-04 table-djerbienne-01 paddle-03 table-djerbienne-03 table-djerbienne-04",
 "week-end": "quad-et-buggy-02 plongee-01 catamaran-06 kitesurf-06 dromadaires-14 cheval-et-caleche-03"}
P = {k: v.split() for k, v in P.items()}
def prendre(nom):
    """Copie locale, sinon depot prive. Injoignable ou abimee : la photo de secours, jamais un fond uni."""
    f = CACHE / f"{nom}.jpg"; S = dict(reversed(l.split()) for l in (ICI / "fonds.sha256").read_text().splitlines()); bon = lambda b: hashlib.sha256(b).hexdigest() == S.get(f.name)
    if f.exists() and bon(f.read_bytes()): return f
    try: b = subprocess.run(["gh", "api", f"repos/omranii96/visitdjerba-medias/contents/fonds/{f.name}", "-H", "Accept: application/vnd.github.raw"], capture_output=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError): b = b""
    if not bon(b): print("  fond", nom, "indisponible : photo de secours"); return SECOURS
    CACHE.mkdir(exist_ok=True); f.write_bytes(b); return f
def du_jour(rub, j, plus=0): L = P[rub]; return prendre(L[(j.toordinal() + plus) % len(L)])
def clarte(f, haut=None):
    """Clarte moyenne ; avec « haut », celle des zones claires sous cette hauteur (0 a 1), la ou le texte est pose."""
    from PIL import Image, ImageStat
    from urllib.parse import unquote
    im = Image.open(unquote(str(f))); im.draft("L", (135, 240)); im = im.convert("L")
    if haut is None: return ImageStat.Stat(im).mean[0]
    d = max(0, im.width - im.height * 9 / 16) / 2; im = im.crop((int(d), int(haut * im.height), int(im.width - d), im.height)); v = sorted(im.resize((60, 60)).tobytes()); return max(sum(v) / len(v), .62 * v[int(.85 * len(v))])
def plein(f, texte=250, h=1920, cadre="50% 50%", bas=True, pres=False):
    """La photo en vraies couleurs sur toute l'image. La meme, assombrie sans la teinter, derriere le texte seulement : plus la photo est claire, plus on l'assombrit."""
    b = max(.24, min(.62, 50 / max(1, clarte(f, texte / h if pres else None)))); a = max(0, texte - 150); m = f"linear-gradient(#0000 {a - 60}px,#000 {texte + 20}px,#000 {h - (520 if bas else 0)}px,{'#0008' if bas else '#000'} {h - (150 if bas else 0)}px)"
    if texte < 100: m = "linear-gradient(#000,#000)"
    return Y.photo(f, cadre) + f'<div class=a style="inset:0;background:url(file://{f}) {cadre}/cover;filter:brightness({b:.2f}) saturate(1.2);-webkit-mask-image:{m}"></div><style>.g,.k,b,span,div{{text-shadow:0 1px 10px #0009}}img[src*=logo]{{filter:drop-shadow(0 0 8px #000A) drop-shadow(0 0 22px #0008)}}</style>'
def main(packs, dest):
    from PIL import Image, ImageOps
    dest = Path(dest); dest.mkdir(parents=True, exist_ok=True); L = []
    for n in sorted({x for v in P.values() for x in v}):
        s = next(Path(packs, "photos").rglob(n + ".jpg")); im = ImageOps.exif_transpose(Image.open(s)).convert("RGB"); ImageOps.fit(im, (1080, 1920), Image.LANCZOS).save(dest / f"{n}.jpg", quality=88, optimize=True); L.append(f"{hashlib.sha256((dest / f'{n}.jpg').read_bytes()).hexdigest()}  {n}.jpg")
    (ICI / "fonds.sha256").write_text("\n".join(L) + "\n"); print(len(L), "fonds")
if __name__ == "__main__": main(*sys.argv[1:])
