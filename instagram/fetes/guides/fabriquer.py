"""python3 fabriquer.py PHOTOS SORTIE [MOT ...]   PHOTOS : dossier sources-2027 du depot prive. Reprend la mise en page de ../../guides/fabrique.py, ajoute liens et cartes. Ne publie rien."""
import csv, json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
from PIL import Image
ICI = Path(__file__).resolve().parent; I_ = ICI.parents[1]
import importlib.util
def charge(nom, f): s = importlib.util.spec_from_file_location(nom, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T = charge("lot2", ICI / "contenu.py"); sys.path.insert(0, str(I_ / "guides")); import fabrique as B
R = {x["id"]: x for x in csv.DictReader((I_ / "v3/mediatheque/registre.csv").open(encoding="utf-8-sig"), delimiter=";")}
W = {x["id"]: x for x in json.loads((I_ / "v3/donnees/medias.json").read_text())}
class Photos:
    def __init__(s, r): s.r = Path(r).resolve()
    def photo(s, t):
        k, _, pos = t.partition("@"); x, y = (pos or "50,50").split(","); f = s.r / ("photosV3" if re.fullmatch(r"P\d\d", k) else "photos/p") / f"{k}.jpg"
        if not f.exists(): raise SystemExit(f"photo absente : {t}")
        c = R.get(k) or W.get(k); a = re.sub(r"https?:\S*|User:|Ceci est un travail de l'", "", c["auteur"]).strip()[:44] if c else ""
        if k[0] == "W" and not c: raise SystemExit(f"credit absent : {k}")
        return str(f), f"{x}% {y}%", "" if not c or re.match("CC0|Public", c["licence"]) else f'Photo : {a}, {c["licence"]}'
LONG = ("QUESTIONS",)   # carrousel complet : couverture, les 6 pages, appel
IM = dict(vent="WM-079@50,60", bouger="191@50,60", jours="233@50,60", manger="D043@50,62")
F = {k: (IM[k],) + v[1:] for k, v in B.FICHES.items() if k in IM}
F["manger"] = F["manger"][:3] + ([(a, t.replace("environ 8 à 18 dinars", "environ 10 à 20 dinars")) for a, t in F["manger"][3]],) + F["manger"][4:]
def lie(h):   # cartes, telephones et sites : on touche, ca s'ouvre
    a = lambda u, t: f'<a href="{u}" style="color:inherit;font-weight:700;text-decoration:underline;text-underline-offset:.16em;white-space:nowrap">{t}</a>'
    h = re.sub(r"\[\[(\w+)(?:\|([^\]]+))?\]\]", lambda m: a("https://www.google.com/maps/search/?api=1&amp;query=" + quote(T.CARTE[m[1]]), m[2] or "Ouvrir la carte"), h)
    h = re.sub(r"\+216 (\d\d) (\d{3}) (\d{3})", lambda m: a("tel:+216" + m[1] + m[2] + m[3], f"+216\u00a0{m[1]}\u00a0{m[2]}\u00a0{m[3]}"), h)
    return re.sub(r"(?<![/\w.])(lagoradjerba\.tn|meteo\.tn)", lambda m: a("https://www." + m[1], m[1]), h)
_page = B.page; IMG = []   # dans une image de post, rien ne se touche : on retire "Ouvrir la carte"
B.page = lambda c, f: _page(lie(re.sub(r"\s*\[\[\w+\]\]", "", c) if IMG else c), f)
def main(photos, sortie, mots):
    M = Photos(photos); out = Path(sortie).resolve(); out.mkdir(parents=True, exist_ok=True); B.FICHES.update(F); L = [g for g in T.L if not mots or g["mot"] in mots]; J = []
    for g in L:
        m = g["mot"]; B.F[m] = " ".join(g["fiches"]); B.K[m] = [x[4] if len(x) > 4 else "" for x in g["pages"]]
        assert all(ord(c) < 0x2500 for c in str(g)) and "—" not in str(g), m; assert g["tags"].count("#") == 5 and f"Commente {m} et on t’envoie" in g["legende"], m
        rep = g["dm"] + "\n\n" + B.FIN; assert len(rep.encode()) < 700, (m, len(rep.encode()))
        J.append(dict(mot=m, titre=g["titre"].replace(" /", ""), pdf=f"Visit-Djerba-{m}.pdf", post=[f"{m}-post-{i}.jpg" for i in range(1, 9 if m in LONG else 4)], reponse=rep, legende=g["legende"] + "\n\n" + g["tags"], sources=g["sources"]))
    with tempfile.TemporaryDirectory() as t, tempfile.TemporaryDirectory() as h:
        with ThreadPoolExecutor(5) as ex: n = list(ex.map(lambda g: B.pdf(M, g, out / f'Visit-Djerba-{g["mot"]}.pdf', t), L))
        print({g["mot"]: x for g, x in zip(L, n)})
        if not all(5 <= x <= 10 for x in n): raise SystemExit("a corriger")
        IMG.append(1)
        for g in L:
            m = g["mot"]
            for i, c in enumerate([B.couverture(M, g, True)] + [B.etape(M, g, x, k, len(g["pages"]) + 2 if m in LONG else 3) for k, x in enumerate(g["pages"] if m in LONG else g["pages"][:1], 2)] + [B.appel(M, g)], 1): Path(h, f"{m}-post-{i}.html").write_text(c, "utf-8")
        subprocess.run(["node", str(I_ / "quotidien/rendu.js"), h, str(out), "1350"], check=True)
        for f in Path(h).glob("*.html"):
            i = out / (f.stem + ".jpg"); im = Image.open(i).convert("RGB"); assert im.getpixel((8, 1342)) != (255, 0, 255), i.name; im.save(i, quality=88, optimize=True)
    if not mots: (ICI / "guides.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), "utf-8")
main(sys.argv[1], sys.argv[2], sys.argv[3:])
