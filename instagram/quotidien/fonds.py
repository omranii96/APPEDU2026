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
 "vols-tunis": "tunis-07 tunis-10 carthage-09 tunis-09",
 "meteo": "v-plage v-lagon lagune-et-ras-rmel-03 v-survol",
 "meteo-semaine": "v-cavalier v-survol v-barques v-lagon",
 "sept-jours": "v-dromadaire v-lagon v-dunes v-survol",
 "meteo-demain": "v-couchant v-barques v-ponton",
 "gris": "cheval-et-caleche-06 mosquees-30 cheval-et-caleche-05 dromadaires-13 mosquees-17",
 "pharmacies": "couchers-de-soleil-12 couchers-de-soleil-11 couchers-de-soleil-10",
 "garde": "portes-05 mosquees-29 oukalas-et-fondouks-02 oukalas-et-fondouks-07",
 "devises": "houmt-souk-08 souks-et-marches-13 houmt-souk-12 souks-et-marches-08 houmt-souk-07 souks-et-marches-14",
 "bac": "bac-d-ajim-02 bac-d-ajim-01 bac-d-ajim-07 bac-d-ajim-06",
 "euros": "poterie-de-guellala-22 portes-07 souks-et-marches-13",
 "ce-soir": "v-soiree v-ponton v-ciel-rose",
 "week-end": "v-cavalier v-plage v-barques v-couchant"}
P = {k: v.split() for k, v in P.items()}   # « v-... » : un fond filme (« la météo sur un fond de vidéos aussi, mer, plage, coucher de soleil, désert, drone », proprietaire, 30/12/2026) ; le .jpg est une de ses images
CENTRE = {"tunis-09": .17, "tunis-10": .28, "carthage-09": .24}   # sujet hors du milieu : ou couper, de 0 (gauche) a 1 (droite)
SAHARA = ("v-dromadaire", "v-dunes")   # ecrit sur l'image : jamais un autre lieu pris pour Djerba
def film(nom):
    """La video a cote de son image. Absente ou abimee : la photo avance doucement a la place."""
    f = CACHE / f"{nom}.mp4"; S = dict(reversed(l.split()) for l in (ICI / "fonds.sha256").read_text().splitlines()); bon = lambda: f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() == S.get(f.name)
    if bon(): return
    try:
        with f.open("wb") as o: subprocess.run(["gh", "api", f"repos/omranii96/visitdjerba-medias/contents/fonds/{f.name}", "-H", "Accept: application/vnd.github.raw"], stdout=o, timeout=120)
    except (OSError, subprocess.SubprocessError): pass
    if not bon(): f.unlink(missing_ok=True); print("  film", nom, "indisponible : image à la place")
def prendre(nom):
    if nom.startswith("v-"): CACHE.mkdir(exist_ok=True); film(nom)
    return image(nom)
def image(nom):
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
    for n in sorted({x for v in P.values() for x in v if not x.startswith("v-")}):
        s = next(Path(packs, "photos").rglob(n + ".jpg")); im = ImageOps.exif_transpose(Image.open(s)).convert("RGB"); ImageOps.fit(im, (1080, 1920), Image.LANCZOS, centering=(CENTRE.get(n, .5), .5)).save(dest / f"{n}.jpg", quality=88, optimize=True); L.append(f"{hashlib.sha256((dest / f'{n}.jpg').read_bytes()).hexdigest()}  {n}.jpg")
    L += [l for l in (ICI / "fonds.sha256").read_text().splitlines() if "  v-" in l]; (ICI / "fonds.sha256").write_text("\n".join(L) + "\n"); print(len(L), "fonds")
if __name__ == "__main__": main(*sys.argv[1:])
