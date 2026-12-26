"""Images de remplacement pour les defauts 1 a 6, 8 et 9 de controle.md. Memes gabarits que l'edition 2027 (v3/gabarits/charte.py).
python3 corrections.py DEPOT_PRIVE SORTIE [CODE ...]     Le depot prive n'est jamais modifie par ce script.
CODE : (photo, centre x, centre y, zoom, reglages)   zoom 1 = le plus grand cadre possible ; sat = saturation ; vert = part de vert gardee (jaune moins acide) ; clair < 1 = photo eclaircie ; ombre = leger degrade nuit sous le logo"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageEnhance
ICI = Path(__file__).resolve().parent; V3 = ICI.parent / "v3"
sys.path[:0] = [str(V3 / "gabarits"), str(V3 / "annee")]
import charte as C
from lire import fiches
P, O = "packs/photos/djerba/", "sources-2027/photos/p/"
X = {
    "0106C-2": (P + "houmt-souk/houmt-souk-08", .56, 0, .87, {}),
    "0125P-1": (O + "WM-014", .47, .5, 1, dict(ombre=1)),
    "0208P-1": (P + "mosquees/mosquees-33", .70, .31, .57, dict(ombre=1)),
    "0215P-1": (P + "oliviers-et-flore/oliviers-et-flore-04", .48, .5, 1, dict(ombre=1)),
    "0222P-1": (O + "223", .47, .5, 1, dict(sat=.74, vert=.92, ombre=1)),
    "0301P-1": (P + "poterie-de-guellala/poterie-de-guellala-15", .46, .5, 1, {}),
    "0310C-3": (P + "table-djerbienne/table-djerbienne-05", .66, .5, 1, {}),
    "0317C-2": (P + "portes/portes-03", .5, .5, 1, {}),
    "0405P-1": (O + "228", .5, .5, 1, dict(ombre=1)),
    "0407C-2": (P + "houmt-souk/houmt-souk-04", .3, .5, 1, {}),
    "0407C-3": (P + "houmt-souk/houmt-souk-09", .5, .62, 1, {}),
    "0425P-1": (P + "portes/portes-02", .5, .55, 1, dict(ombre=1)),
    "0505C-1": (P + "barques-et-peche/barques-et-peche-18", .685, .5, 1, dict(ombre=1)),
    "0620P-1": (P + "lagune-et-ras-rmel/lagune-et-ras-rmel-03", .64, .55, .8, {}),
    "0704P-1": (P + "dromadaires/dromadaires-16", .4, .6, .85, {}),
    "0718P-1": (P + "cheval-et-caleche/cheval-et-caleche-06", .46, .66, .75, dict(ombre=1)),
    "0801P-1": (P + "barques-et-peche/barques-et-peche-22", .5, .55, 1, dict(ombre=1)),
    "0816P-1": (P + "barques-et-peche/barques-et-peche-21", .76, .5, 1, dict(ombre=1)),
    "0825C-1": (P + "dromadaires/dromadaires-13", .5, .5, 1, {}),
    "0825C-2": (P + "dromadaires/dromadaires-14", .4, .5, 1, {}),
    "0825C-3": (P + "dromadaires/dromadaires-10", .72, .72, .60, {}),
    "0906P-1": (P + "barques-et-peche/barques-et-peche-19", .38, .5, 1, dict(ombre=1)),
    "0908C-1": (P + "houmt-souk/houmt-souk-02", .33, .5, 1, dict(ombre=1)),
    "0913P-1": (O + "247", .5, .5, 1, dict(ombre=1)),
    "0922C-5": (P + "barques-et-peche/barques-et-peche-20", .78, .5, 1, {}),
    "0926P-1": (P + "cheval-et-caleche/cheval-et-caleche-14", .585, .5, 1, {}),
    "1018P-1": (P + "djerbahood/djerbahood-04", .6, .5, 1, dict(ombre=1)),
    "1025P-1": (P + "cheval-et-caleche/cheval-et-caleche-03", .6, .5, 1, dict(ombre=1)),
    "1108P-1": (O + "WM-002", .5, .55, 1, dict(ombre=1)),
    "1117C-1": (P + "flamants-roses/flamants-roses-01", .29, .6, .85, {}),
    "1205P-1": (P + "portes/portes-01", .32, .48, .63, dict(ombre=1)),
    "1206P-1": (O + "WM-184", .37, .5, 1, dict(clair=.6, ombre=1)),
    "1220P-1": (P + "djerbahood/djerbahood-03", .5, .5, 1, dict(ombre=1)),
    "1227P-1": (P + "djerbahood/djerbahood-01", .62, .5, 1, dict(ombre=1)),
    "1229C-5": (P + "dromadaires/dromadaires-13", .4, .5, 1, {}),
}
MOTS = {"0825C-1": "Un pas, puis l'autre."}
OMBRE = '<div class=a style="right:0;bottom:0;width:640px;height:520px;background:radial-gradient(640px 520px at 100% 100%,#051F2FE0,#051F2FB0 38%,#051F2F4D 66%,#051F2F14 88%,#051F2F00 100%)"></div>'
def cadrer(src, x, y, z, sat, vert, clair, ratio, out):
    im = Image.open(src).convert("RGB"); w, h = im.size; a = min(w, h * ratio) * z; b = a / ratio
    l = min(max(x * w - a / 2, 0), w - a); t = min(max(y * h - b / 2, 0), h - b)
    im = im.crop((round(l), round(t), round(l + a), round(t + b))).resize((1080, round(1080 / ratio)), Image.LANCZOS)
    im = im.point([round(255 * (v / 255) ** clair) for v in range(256)] * 3)
    r, g, u = ImageEnhance.Color(im).enhance(sat).split(); Image.merge("RGB", (r, g.point(lambda v: v * vert), u)).save(out, quality=95); return round(1080 / a, 2)
if __name__ == "__main__":
    B, D, *ids = sys.argv[1:]; B, D = Path(B).resolve(), Path(D).resolve(); D.mkdir(parents=True, exist_ok=True)
    F = {f["id"]: f for f in fiches()}
    with tempfile.TemporaryDirectory() as t:
        for code, (ph, x, y, z, o) in X.items():
            if ids and code not in ids: continue
            i, n = code.split("-"); f = json.loads(json.dumps(F[i])); s = f["slides"][int(n) - 1]
            if code in MOTS: s["mots"] = MOTS[code]
            aplat = s.get("mots") and s.get("modele", f["modele"]) != "nu"; s["premier"] = n == "1"
            j = Path(t, code + ".src.jpg"); k = cadrer(B / (ph + ".jpg"), x, y, z, o.get("sat", 1), o.get("vert", 1), o.get("clair", 1), 1080 / (1040 if aplat else 1350), j)
            if k > 1.3: print(code, "photo agrandie", k)
            s |= dict(photo=str(j), pos="50% 50%"); f["slides"] = [s]
            h = next(C.rendre(f))[1]
            if o.get("ombre"): h = re.sub(r'(<img class=a src="[^"]*logo-rose-)(?:sombre|clair)', lambda m: OMBRE + m[1] + "sombre", h)
            Path(t, code + ".html").write_text(h, "utf-8")
        subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
