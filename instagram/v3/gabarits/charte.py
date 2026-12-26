"""La charte validee par le proprietaire le 26 decembre 2026, pour les publications et les Reels 2027 : titre a deux voix, plume, bleu nuit, ivoire, soleil, rose, petit logo en vraies couleurs.
Remplace les anciens cadres (cadres.py), dont il garde la lecture des photos.   python3 charte.py fiches.json [ID ...] --photos DOSSIER --dest DOSSIER"""
import argparse, json, re, subprocess, sys, tempfile, textwrap
from html import escape
from pathlib import Path
from PIL import Image, ImageFilter, ImageStat
import cadres as K, familles as F
V3 = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(V3.parent / "quotidien")); import style as Y
from style import N, I, J, R
from cadres import nb, FONDS
CORAIL = "#D9503F"; APLAT = dict(chaux=I, corail=I, rose=I, ocre=I)   # sinon la nuit. Jamais de jaune ni de rose : le soleil ou le flamant du logo y disparaitrait
mots_ = lambda t: re.sub(r"[^\w]+", " ", t.replace("<br>", " ").replace("’", "'")).lower().split()
VOIX = {tuple(mots_(l)): l.partition("/")[::2] for l in (V3 / "annee/titres.txt").read_text("utf-8").splitlines() if l and l[0] != "#"}
ESPACE = ".k{word-spacing:.07em}"
def voix(m):
    m = m.replace("<br>", " "); a, b = VOIX.get(tuple(mots_(m))) or m.partition(", ")[::2] if ", " in m or tuple(mots_(m)) in VOIX else ("", m)
    if ", " in m and tuple(mots_(m)) not in VOIX: a += ","
    f = lambda t: escape(re.sub(r"\.$", "", t.strip()).replace("'", "’"), quote=False); return f(a), re.sub(r" (?=[?!:])", "\u00a0", f(b))
def titre(m, y, large, c1=I, c2=J, v=R, x=72, bas=False, grand=128):
    """Une seconde voix trop longue passe sur deux lignes plutot que de rapetisser."""
    a, b = voix(m); L = [b]; k = lambda L: min(grand, int(large / (.70 * max(map(len, L)))))
    if k(L) < 74 and " " in b: L = min((textwrap.wrap(b, n, break_long_words=False) for n in range(6, len(b))), key=lambda l: (len(l) != 2, max(map(len, l))))
    s2 = k(L); s1 = min(88, int(large / (.50 * max(1, len(a))))); h = (s1 * 1.0 + 6 if a else 0) + s2 * .95 * len(L)
    return Y.titre(a, "<br>".join(L), round(y - h if bas else y), x, c2, c1, s1, s2, v)
def degrade(h, k=.72, bas=False): return f'<div class=a style="left:0;right:0;{"bottom" if bas else "top"}:0;height:{h}px;background:linear-gradient({"0deg" if bas else "180deg"},{N}{round(k*255):02X},{N}{round(k*.78*255):02X} 45%,{N}00)"></div>'
def vue(s, w, h):
    """La photo telle qu'elle sera cadree, en petit, pour juger ou poser les mots et le logo."""
    if s["photo"] == "ECLIPSE": return Image.new("L", (w // 5, h // 5), 10)
    im = Image.open(K.source(s["photo"])); im.draft("RGB", (900, 900)); im = im.convert("L"); p = [float(v) / 100 for v in re.findall(r"([\d.]+)%", s["pos"])[:2]] or [.5, .5]; p += p[:1] * (2 - len(p))
    r = max(w / im.width, h / im.height); a, b = w / r, h / r; x, y = (im.width - a) * p[0], (im.height - b) * p[1]; return im.crop((int(x), int(y), int(x + a), int(y + b))).resize((w // 5, h // 5))
def calme(im, z): e = im.crop([v // 5 for v in z]); return ImageStat.Stat(e.filter(ImageFilter.FIND_EDGES)).mean[0]
def nu(s):
    im = vue(s, 1080, 1350); corps = K.image(s["photo"], s["pos"], "left:0;top:0;width:1080px;height:1350px"); m = s["mots"]; ou = s.get("ou") or ("bas" if m and calme(im, (0, 900, 1080, 1300)) < .62 * calme(im, (0, 40, 1080, 420)) else "haut")
    if m: corps += degrade(700, bas=ou == "bas") + (titre(m, 1268, 760, bas=True) if ou == "bas" else titre(m, 92, 930))
    if s.get("premier"): corps += Y.logo("right:64px;bottom:76px", 124, ou == "bas" and bool(m) or ImageStat.Stat(im.crop((176, 210, 205, 256))).mean[0] < 135)
    return Y.page(corps, N, 1350).replace("</style>", ESPACE + "</style>")
def aplat(s, f):
    """La photo, et les mots dessous sur un aplat de la charte."""
    h = 1040; sombre = f == N
    return Y.page(K.image(s["photo"], s["pos"], f"left:0;top:0;width:1080px;height:{h}px") + f'<div class=a style="left:0;right:0;top:{h}px;bottom:0;background:{f}"></div>' + titre(s["mots"], h + 54, 770, I if sombre else N, J if sombre else N, R if sombre else CORAIL) + Y.logo(f"right:64px;top:{h+76}px", 130, sombre), f, 1350).replace("</style>", ESPACE + "</style>")
def rendre(c):
    for i, s in enumerate(c["slides"]):
        s = {"pos": "50% 50%", "mots": "", "premier": i == 0, **s}; assert nb(s["mots"]) <= K.MAX, f"{c['id']} : {s['mots']}"
        yield i + 1, aplat(s, APLAT.get(s.get("fond", c.get("fond", "chaux")), N)) if s["mots"] and s.get("modele", c["modele"]) != "nu" else nu(s)
# --- Reels : les mots en haut, la ou Instagram ne pose rien, et le logo tout du long ---------------------------------
def etiquette_reel(t, style="titre"): return degrade(900, .66) + titre(t, 292, 730, grand=120)
def logo_reel(sombre): return Y.logo("right:64px;top:276px", 124, sombre)
ZONE = (.80, .14, .95, .23)   # la place du logo dans l'image, pour choisir sa version claire ou sombre
def html_reel(x): return Y.page(x, "transparent").replace("</style>", ESPACE + "html{background:transparent}</style>", 1)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("json"); A.add_argument("ids", nargs="*"); A.add_argument("--photos", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve(); D.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for c in json.loads(Path(a.json).read_text("utf-8")):
            if a.ids and c["id"] not in a.ids: continue
            for i, h in rendre(c): Path(t, f"{c['id']}{'' if len(c['id']) == 3 and c['id'][0] == 'P' else f'-{i}'}.html").write_text(h, "utf-8")
        subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
