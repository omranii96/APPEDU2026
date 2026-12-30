"""Stories jeux : votes, quiz et leur reponse le soir, questions, photos, videos. Lit jeux.txt, ne publie rien (voir ../publier.py jeux).
python3 jeux.py DEPOT_PRIVE SORTIE [AAAA-MM-JJ[-HHMM] ...]     DEPOT_PRIVE : copie de visitdjerba-medias (jamais dans ce depot public)
L'API d'Instagram ne pose ni sondage ni quiz : on repond en message, et aucun resultat n'est annonce. Les videos sont sans son : pas de musique dont on n'aurait pas les droits.
Les videos : ajouter une ligne « v<numero>;chemin » dans jeux-photos.csv avant d en fabriquer une nouvelle.
Rien d'important dans les 250 px du haut ni les 300 px du bas."""
import csv, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageStat
import fonds as F_, style as Y
from modeles import e
ICI = Path(__file__).resolve().parent; N, I, J, R = Y.N, Y.I, Y.J, Y.R; HEURES = {"8": "0810", "9": "0910", "10": "1010", "12": "1210", "13": "1310", "16": "1610", "20": "2010", "21": "2110"}
def insecable(t): return re.sub(r" ([?!:;»])", "\u00a0\\1", t).replace("« ", "«\u00a0").replace("-l", "-\u2060l").replace("‑", "-")   # ni « : » en debut de ligne, ni « Envoie- » coupe
def lire(f=ICI / "jeux.txt"):
    L = []
    for l in f.read_text("utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        tete, *mots = [x.strip() for x in l.split("|")]; d, h, t, *m = tete.split(); mots = [insecable(x) for x in mots]; L.append(dict(id=f"{d}-{HEURES[h]}", type=t, medias=m, mots=mots))
    return L
class Medias:
    """RACINE : copie du depot prive. jeux-photos.csv dit quelle photo porte chaque numero (retrouvees par comparaison d'images, 29/12/2026 : l'ancien dossier work/ n'existe plus)."""
    def __init__(s, racine): s.r = Path(racine).resolve(); s.P = {r["numero"]: r["photo"] for r in csv.DictReader((ICI / "jeux-photos.csv").open(encoding="utf-8"), delimiter=";")}
    def photo(s, t):
        k, _, pos = t.partition("@"); x, y = (pos or "50,50").split(",")[:2]; p = s.P.get(k, ""); f = ICI / "photos-libres" / p[7:] if p.startswith("public:") else s.r / p
        if not p or not f.exists(): raise SystemExit(f"photo absente : {t}")
        return str(f).replace("'", "%27").replace(" ", "%20").replace("(", "%28").replace(")", "%29"), f"{x}% {y}%", ""
def credit(c, bas=12, col=I): return ""   # regle du proprietaire, 27/12/2026 : aucun credit sur les images
def lum(f, cadrage, zone=(.72, .74, .96, .85)):
    """Clarte de la zone du logo, pour choisir sa version claire ou sombre."""
    im = Image.open(f.replace("%20", " ").replace("%27", "'").replace("%28", "(").replace("%29", ")")); im.draft("RGB", (800, 800)); im = im.convert("L"); w, h = im.size; x, y = (float(v) / 100 for v in cadrage.replace("%", "").split()); r = 9 / 16
    W, H = (h * r, h) if w / h > r else (w, w / r); X, Y0 = (w - W) * x, (h - H) * y; return ImageStat.Stat(im.crop([int(v) for v in (X + zone[0] * W, Y0 + zone[1] * H, X + zone[2] * W, Y0 + zone[3] * H)])).mean[0]
def signe(f, p, st="right:64px;bottom:300px"):
    """Le logo, avec un leger degrade nuit dessous des que le decor est charge."""
    im = Image.open(f.replace("%20", " ").replace("%27", "'").replace("%28", "(").replace("%29", ")")); im.draft("RGB", (800, 800)); im = im.convert("L"); w, h = im.size; x, y = (float(v) / 100 for v in p.replace("%", "").split()); r = 9 / 16
    W, H = (h * r, h) if w / h > r else (w, w / r); X, Y0 = (w - W) * x, (h - H) * y; k = ImageStat.Stat(im.crop([int(v) for v in (X + .72 * W, Y0 + .74 * H, X + .96 * W, Y0 + .85 * H)])).stddev[0] > 26
    return (f'<div class=a style="right:0;bottom:150px;width:560px;height:460px;background:radial-gradient(ellipse at 78% 50%,{N}D9,{N}A6 34%,{N}00 68%)"></div>' if k else "") + Y.logo(st, 134, k or lum(f, p) < 135)
def decal(t): L = t.partition("@")[2].split(","); return int(L[2]) if len(L) > 2 else 0   # @x,y,520 : la photo descend de 520 px, le titre ne couvre plus le sujet
def fond(f, p, d, h=1920):
    """Toujours la photo sur toute l'image, jamais un aplat (proprietaire, 29/12/2026)."""
    return (F_.plein(f, h + 30, cadre=p, bas=False, pres=True) if h < 1920 else Y.photo(f, p)) + haut(h=900)
def titre(t, y=262, c1=I, c2=J, s1=88, large=880, plume=R):
    a, _, b = t.partition(" / "); assert b, t
    return Y.titre(a, e(b), y, 72, c2, c1, s1, min(124, int(large / (.69 * len(b)))), plume)
def rond(l, c, d=104): return f'<span style="flex:none;width:{d}px;height:{d}px;border-radius:50%;background:{c};color:{N};display:grid;place-items:center;text-shadow:none;font:600 {d*.62:.0f}px/1 G;padding-top:{d*.06:.0f}px">{l}</span>'
def choix(l, t, y, c, large=760): z = min(88, int(large / (.69 * len(t)))); return Y.bloc(f'{rond(l, c)}<span class=k style="font-size:{z}px;color:{I};margin-left:26px">{e(t)}</span>', f"left:72px;top:{y}px;display:flex;align-items:center;height:110px")
def haut(k=.74, h=820): return f'<div class=a style="left:0;right:0;top:0;height:{h}px;background:linear-gradient({N}{round(k*255):02X},{N}{round(k*.8*255):02X} 48%,{N}00)"></div>'
HP = 1230   # la photo s'arrete la, les mots ont leur aplat : on ne noircit pas l'image
def duo(M, m, w):
    (a, pa, ca), (b, pb, cb) = M.photo(m[0]), M.photo(m[1]); q = w[0]; z = 82 if len(q) < 21 else 68; assert len(q) < 29, q
    v = lambda st, d: f'<div class=a style="left:0;right:0;height:300px;{st};background:linear-gradient({d},{N}00,{N}A6)"></div>'
    return Y.page(Y.photo(a, pa, "left:0;right:0;top:0;height:970px") + Y.photo(b, pb, "left:0;right:0;top:970px;height:950px") + f'<div class=a style="left:0;right:0;top:560px;height:820px;background:linear-gradient(#0000,#000A 25%,#000C 40%,#000C 62%,#000A 76%,#0000)"></div>'
        + choix("A", w[1], 716, J) + choix("B", w[2], 1114, R) + Y.bloc(f'<div class=g style="font-size:{z}px;white-space:nowrap">{e(q)}</div><div style="font-size:46px;font-weight:600;margin-top:8px;color:{J}">Envoie-nous A ou B</div>', f"left:0;right:0;top:850px;height:240px;color:{I};padding:36px 72px 0") + Y.logo("right:64px;top:886px", 128) + credit(" / ".join(dict.fromkeys(x for x in (ca, cb) if x))), N)
def quiz(M, m, w, fin="Envoie-nous A ou B. La réponse ce soir."):
    f, p, c = M.photo(m[0]); return Y.page(fond(f, p, decal(m[0]), HP) + titre(w[0]) + choix("A", w[1], HP + 44, J, 640) + choix("B", w[2], HP + 172, R, 640) + Y.bloc(e(fin), f"left:74px;top:{HP+312}px;color:{I};font-size:46px;font-weight:600;width:820px;line-height:1.15;text-wrap:balance") + Y.logo(f"right:64px;top:{HP+150}px", 134) + credit(c), N)
def quiz1(M, m, w): return quiz(M, m, w, "Envoie-nous A ou B.")
def sol(M, m, w, lettre="A"):
    f, p, c = M.photo(m[0]); z = min(124, int(740 / (.69 * len(w[0]))))
    return Y.page(F_.plein(f, HP, cadre=p, bas=False, pres=True) + Y.bloc(f'<div style="display:flex;align-items:center">{rond(lettre, J if lettre == "A" else R, 118)}<div style="margin-left:26px"><div class=g style="font-size:56px">La réponse,</div><div class=k style="font-size:{z}px;margin-top:4px;color:{J}">{e(w[0])}</div></div></div><div style="font-size:44px;font-weight:600;line-height:1.26;margin-top:28px;width:770px;text-wrap:pretty">{e(w[1])}</div>'.replace("La réponse,", Y.virgule("La réponse,", R, 56)), f"left:72px;right:40px;top:{HP}px;color:{I}") + Y.logo(f"right:64px;top:{HP+210}px", 134) + credit(c), N)
def q(M, m, w):
    f, p, c = M.photo(m[0]); d = decal(m[0]); return Y.page(fond(f, p, d) + titre(w[0]) + Y.bloc(e(w[1]), f"left:74px;right:120px;top:508px;color:{I};font-size:46px;font-weight:600;line-height:1.25;text-wrap:balance") + signe(f, p) + credit(c), N)
def mot(M, m, w):
    """Un mot a envoyer, un guide en retour : le mot doit exister dans ../guides/guides.json (test_actu.py le verifie)."""
    f, p, c = M.photo(m[0]); z = min(104, int(600 / (.69 * len(w[1]))))
    return Y.page(fond(f, p, 0, HP) + titre(w[0]) + Y.bloc(f'<span style="font-size:48px;font-weight:700">Réponds</span><span class=k style="font-size:{z}px;color:{N};background:{J};border-radius:26px;padding:{z*.2:.0f}px {z*.3:.0f}px {z*.12:.0f}px;margin-left:26px;text-shadow:none">{e(w[1])}</span>', f"left:72px;top:{HP+44}px;height:150px;color:{I};display:flex;align-items:center") + Y.bloc(e(w[2]), f"left:74px;width:700px;top:{HP+222}px;color:{I};font-size:44px;font-weight:600;line-height:1.24;text-wrap:balance") + Y.logo(f"right:64px;top:{HP+230}px", 134) + credit(c), N)
def liste(M, m, w):
    """Une petite liste a jouer : chaque ligne « repere = mission ». Les lettres couvrent tout l'alphabet, les mois l'annee (test_actu.py le verifie)."""
    f, p, c = M.photo(m[0]); L = [x.split(" = ") for x in w[1].split("; ")]; h = min(128, 1010 // len(L)); z = min(46, int(h * .5)); g = max(len(a) for a, _ in L); col = 300 if g > 4 else 260 if g > 2 else 120
    lig = "".join(f'<div style="display:grid;grid-template-columns:{col}px 1fr;align-items:center;height:{h}px;border-top:2px solid {I}30"><b class=k style="font-size:{z*(1 if g > 4 else 1.15):.0f}px;color:{J};line-height:1">{e(a)}</b><span style="font-size:{z}px;font-weight:600;line-height:1.1">{e(b)}</span></div>' for a, b in L)
    return Y.page(Y.photo(f, p) + f'<div class=a style="inset:0;background:{N}D9"></div>' + titre(w[0]) + Y.bloc(lig, f"left:72px;right:72px;top:520px;color:{I}") + Y.logo("right:64px;bottom:210px", 120) + credit(c), N)
CORAIL = "#D9503F"   # la plume sur fond ivoire
def lignes(t, n=11):
    """Coupe les capitales en lignes de n lettres au plus, sans couper un mot."""
    L = [""]
    for x in re.split(r" +", t): L = L[:-1] + [f"{L[-1]} {x}".strip()] if len(f"{L[-1]} {x}".strip()) <= max(n, len(x)) else L + [x]
    return L
def voix(t, y, s1, s2, large, st="left:64px", n=11, saut=6):
    a, _, b = t.partition(" / "); K = lignes(b.upper(), n); z = min(s2, int(large / (.71 * max(map(len, K)))))
    return Y.bloc(f'<div class=g style="font-size:{s1}px;white-space:nowrap">{Y.virgule(e(a), R, s1)}</div><div class=k style="font-size:{z}px;line-height:1;margin-top:{saut}px;word-spacing:.07em;color:{J}">{"<br>".join(map(e, K))}</div>', f"{st};top:{y}px;color:{I}")
def ciel(b=1080): return f'<div class=a style="left:0;right:0;top:0;height:{b}px;background:linear-gradient(#0008,#000A {b-420}px,#0000)"></div><style>.g,.k,b,span,div{{text-shadow:0 1px 10px #0009}}</style>'
def nom(M, m, w):
    """La fete du jour (modele « Prenoms ») : le prenom en tres grand sur la photo."""
    f, p, c = M.photo(m[0]); return Y.page(Y.photo(f, p) + ciel() + voix(w[0], 262, 104, 190, 890, saut=44) + Y.logo("right:64px;top:236px", 118) + Y.bloc(e(w[1]), f"left:66px;right:110px;top:630px;color:{I};font-size:46px;font-weight:600;line-height:1.25;text-wrap:balance") + credit(c), N)
def prenoms(M, m, w):
    """Une lettre, cinq prenoms courants en France (modele « Prenoms »), et ce que la personne doit faire."""
    f, p, c = M.photo(m[0]); P = w[1].split(", "); h = 112; y = 580; bas = y + h * len(P)
    L = "".join(f'<div class=k style="display:flex;align-items:center;height:{h}px;border-top:3px solid {I}4D;font-size:72px">{e(x.upper())}</div>' for x in P)
    return Y.page(Y.photo(f, p) + ciel(1700) + voix(w[0], 262, 92, 112, 940, n=22, saut=44) + Y.logo("right:64px;top:236px", 118) + Y.bloc(L, f"left:64px;right:64px;top:{y}px;color:{I}") + Y.bloc(e(w[2]), f"left:64px;right:110px;top:{bas+48}px;color:{I};font-size:48px;font-weight:600;line-height:1.22;text-wrap:balance") + credit(c), N)
def carte(M, m, w):
    """Le dos d'une carte postale (modele « Envoie-la a... ») : le message a gauche, le timbre et l'adresse a droite."""
    H = 960; f, p, c = M.photo(m[0]); adr = "".join(f'<div style="height:92px;border-bottom:4px solid {I}99"></div>' for _ in range(2))
    return Y.page(F_.plein(f, H + 66, cadre=p, bas=False, pres=True) + voix(w[0], H + 66, 72, 100, 600) + Y.bloc(e(w[1]), f"left:66px;width:610px;top:{H+430}px;color:{I};font-size:42px;font-weight:600;line-height:1.24;text-wrap:pretty") + f'<div class=a style="left:716px;top:{H+66}px;height:600px;width:4px;background:{I}99"></div><div class=a style="right:64px;top:{H+66}px;width:180px;height:208px;border:4px solid {I}99"></div>' + Y.logo(f"right:88px;top:{H+92}px", 132)
        + Y.bloc(adr, f"left:764px;right:64px;top:{H+330}px") + Y.bloc("À", f"left:764px;top:{H+362}px;font-size:56px;color:{I}", "g") + credit(c), N)
def fiche(m, w): return dict(type=m[0], titre=w[0], fort=w[1], lignes=w[2].split("; "), quand=w[3], ou=w[4])
def info(M, m, w):
    """Une info pratique ecrite d'avance (../veille/agenda.csv dit ses sources), dessinee comme l'actualite du jour. Photo « - » : pas de photo."""
    import actu
    d = fiche(m, w); actu.texte_sur(d); f = M.photo(m[1]) if m[1] != "-" else None; return actu.dessin(d, f and f[:2]).replace("</body>", (credit(f[2]) if f else "") + "</body>")
def ph(M, m, w): f, p, c = M.photo(m[0]); return Y.page((fond(f, p, decal(m[0])) + titre(w[0]) if w and w[0] else Y.photo(f, p)) + signe(f, p) + credit(c), N)
def video(M, m, w, sortie, tmp):
    n, deb, dur, x = m[0].split(":"); src = M.r / M.P["v" + n]; a, b = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src)], capture_output=True, text=True, check=True).stdout.strip().strip(",").split(",")[:2]); src = str(src); vert = b > a; t = Path(tmp, n + ".html"); png = Path(tmp, n + ".png"); H = 1400
    if vert: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(float(deb) + float(dur) / 2), "-i", src, "-frames:v", "1", str(png)], check=True); k = lum(str(png), "50% 50%") < 135
    corps = haut(.6) + titre(w[0]) + Y.logo("right:64px;bottom:300px", 134, k) if vert else titre(w[0], 262) + Y.logo("right:64px;top:262px", 134)
    t.write_text(Y.page(corps, "transparent").replace("</style>", "html{background:transparent}" + "</style>"), "utf-8")
    subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()", str(t), str(png)], check=True)
    F = f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30[v];[v][1:v]overlay=0:0,format=yuv420p[o]" if vert else f"[0:v]split[x][y];[x]scale=-2:{H},crop=1080:70:(iw-1080)*{int(x)/100}:0,scale=1080:1920,gblur=sigma=34,eq=brightness=-.16:saturation=1.15,setsar=1,fps=30[f];[y]scale=-2:{H}:flags=lanczos,crop=1080:{H}:(iw-1080)*{int(x)/100}:0,setsar=1,fps=30,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,Y/160)'[v];[f][v]overlay=0:{1920-H}[w];[w][1:v]overlay=0:0:shortest=1,format=yuv420p[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", deb, "-t", dur, "-i", src, "-loop", "1", "-t", dur, "-i", str(png), "-f", "lavfi", "-t", dur, "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", F, "-map", "[o]", "-map", "2:a", "-t", dur, "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "9M", "-bufsize", "14M", "-profile:v", "high", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(sortie)], check=True)
def lettre(L, x):
    """La lettre gagnante : celle du choix du quiz, le meme jour, qui commence comme la reponse."""
    q = next(y for y in L if y["type"] == "quiz" and y["id"][:10] == x["id"][:10]); g = [l for l, c in zip("AB", q["mots"][1:]) if x["mots"][0].lower().startswith(c.lower())]
    if len(g) != 1 or q["medias"][0].split("@")[0] != x["medias"][0].split("@")[0]: raise SystemExit(f"{x['id']} : la reponse ne correspond pas au quiz")
    return g[0]
def main(racine, sortie, jours=()):
    M = Medias(racine); out = Path(sortie); out.mkdir(parents=True, exist_ok=True); L = [x for x in lire() if not jours or any(x["id"].startswith(j) for j in jours)]; L = [x for x in L if x["type"] != "court"]   # deja montes, rien a rendre
    with tempfile.TemporaryDirectory() as t:
        pages = Path(t, "p"); pages.mkdir()
        for x in L:
            if x["type"] != "vid": (pages / (x["id"] + ".html")).write_text(globals()[x["type"]](M, x["medias"], x["mots"], *([lettre(lire(), x)] if x["type"] == "sol" else [])), "utf-8")
        subprocess.run(["node", str(ICI / "rendu.js"), str(pages), str(out)], check=True)
        with ThreadPoolExecutor(3) as ex: list(ex.map(lambda x: video(M, x["medias"], x["mots"], out / (x["id"] + ".mp4"), t), [x for x in L if x["type"] == "vid"]))
    print(len(L), "stories dans", out)
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
