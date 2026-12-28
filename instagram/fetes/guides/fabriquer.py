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
        k, _, pos = t.partition("@"); x, y = (pos or "50,50").split(",")
        if k[:2] == "l:": f = s.r / "lieux" / f"{k[2:]}.jpg"; assert f.exists(), t; return str(f), f"{x}% {y}%", ""   # photos des lieux, accord du proprietaire
        if k[:2] == "k:": f = next((q for q in (s.r.parent / "packs/photos" / z / k[2:-3] / f"{k[2:]}.jpg" for z in ("djerba", "sahara-et-sud", "tunisie")) if q.exists()), Path("absente")); assert f.exists(), t; return str(f), f"{x}% {y}%", ""   # packs : seulement les photos notees « a vous » dans le catalogue
        f = s.r / ("photosV3" if re.fullmatch(r"P\d\d", k) else "photos/p") / f"{k}.jpg"
        if not f.exists(): raise SystemExit(f"photo absente : {t}")
        c = R.get(k) or W.get(k); a = re.sub(r"https?:\S*|User:|Ceci est un travail de l'", "", c["auteur"]).strip()[:44] if c else ""
        if k[0] == "W" and not c: raise SystemExit(f"credit absent : {k}")
        return str(f), f"{x}% {y}%", "" if not c or re.match("CC0|Public", c["licence"]) else f'Photo : {a}, {c["licence"]}'
IM = dict(vent="WM-079@50,60", bouger="191@50,60", jours="233@50,60", manger="D043@50,62")
F = {k: (IM[k],) + v[1:] for k, v in B.FICHES.items() if k in IM}
F["manger"] = F["manger"][:3] + ([(a, t.replace("environ 8 à 18 dinars", "environ 10 à 20 dinars")) for a, t in F["manger"][3]],) + F["manger"][4:]
def lie(h):   # cartes, telephones et sites : on touche, ca s'ouvre
    a = lambda u, t: f'<a href="{u}" style="color:inherit;font-weight:700;text-decoration:underline;text-underline-offset:.16em;white-space:nowrap">{t}</a>'
    h = re.sub(r"\[\[(\w+)(?:\|([^\]]+))?\]\]", lambda m: a("https://www.google.com/maps/search/?api=1&amp;query=" + quote(T.CARTE[m[1]]), m[2] or "Ouvrir la carte"), h)
    h = re.sub(r"\+216 (\d\d) (\d{3}) (\d{3})", lambda m: a("tel:+216" + m[1] + m[2] + m[3], f"+216\u00a0{m[1]}\u00a0{m[2]}\u00a0{m[3]}"), h)
    return re.sub(r"(?<![/\w.])(lagoradjerba\.tn|meteo\.tn)", lambda m: a("https://www." + m[1], m[1]), h)
_apercu, _appel = B.apercu, B.appel   # le guide complet montre ses chapitres, pas ses 40 pages
B.apercu = lambda g, n: _apercu(g, g["chapitres"] if g.get("chapitres") else n)
def appel(M, g):
    if not g.get("chapitres"): return _appel(M, g)
    F_ = B.F[g["mot"]]; B.F[g["mot"]] = ""; h = _appel(M, g | dict(pages=[("", a, b) for _, a, b in g["chapitres"]])); B.F[g["mot"]] = F_; return h
B.appel = appel
Z = charge("magazine", ICI / "magazine.py"); Z.B, Z.Y = B, B.Y   # guides « magazine » : fiches de lieux, carte, programmes
_etape, _pratique, _ap = B.etape, B.pratique, B.apercu
B.etape = lambda M, g, x, i, n, *a, **k: Z.page(M, g, x, i, n) if g.get("magazine") else _etape(M, g, x, i, n, *a, **k)
B.apercu = lambda g, n: Z.envies(g) if g.get("magazine") else _ap(g, n)
B.pratique = lambda M, g, n: Z.contact(g, n) if g.get("magazine") else _pratique(M, g, n)
_page = B.page; B.page = lambda c, f: _page(lie(c), f)
def main(photos, sortie, mots):
    M = Photos(photos); out = Path(sortie).resolve(); out.mkdir(parents=True, exist_ok=True); B.FICHES.update(F); L = [g for g in T.L if not mots or g["mot"] in mots]; J = []
    for g in L:
        m = g["mot"]; B.F[m] = " ".join(g["fiches"]); B.K[m] = [x[4] if len(x) > 4 else "" for x in g["pages"]]
        assert all(ord(c) < 0x2500 for c in str(g)) and "—" not in str(g), m; assert g["tags"].count("#") == 5 and f"Commente {m} et on t’envoie" in g["legende"], m
        rep = g["dm"] + "\n\n" + B.FIN; assert len(rep.encode()) < 700, (m, len(rep.encode()))
        J.append(dict(mot=m, titre=g["titre"].replace(" /", ""), pdf=f"Visit-Djerba-{m}.pdf", post=[f"{m}-post-{i}.jpg" for i in (1, 2, 3)], reponse=rep, legende=g["legende"] + "\n\n" + g["tags"], sources=g["sources"]))
    with tempfile.TemporaryDirectory() as t, tempfile.TemporaryDirectory() as h:
        with ThreadPoolExecutor(5) as ex: n = list(ex.map(lambda g: B.pdf(M, g, out / f'Visit-Djerba-{g["mot"]}.pdf', t), L))
        print({g["mot"]: x for g, x in zip(L, n)})
        if not all(5 <= x <= (45 if g.get("gros") else 10) for g, x in zip(L, n)): raise SystemExit("a corriger")
        for g in L:
            m = g["mot"]
            B.page = lambda c, f: _page(lie(re.sub(r" ?\[\[[^\]]*\]\]", "", c)), f)   # image : on ne peut pas toucher, donc pas de lien
            for i, c in enumerate((B.couverture(M, g, True), Z.envies(g, False) if g.get("magazine") else B.etape(M, g, g["pages"][0], 2, 3), B.appel(M, g)), 1): Path(h, f"{m}-post-{i}.html").write_text(c, "utf-8")
        subprocess.run(["node", str(I_ / "quotidien/rendu.js"), h, str(out), "1350"], check=True)
        for f in Path(h).glob("*.html"):
            i = out / (f.stem + ".jpg"); im = Image.open(i).convert("RGB"); c = im.getpixel((8, 1342)); assert not (c[0] > 230 and c[1] < 40 and c[2] > 230), i.name; im.save(i, quality=88, optimize=True)
    if not mots: (ICI / "guides.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), "utf-8")
main(sys.argv[1], sys.argv[2], sys.argv[3:])
