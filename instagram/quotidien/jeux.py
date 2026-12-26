"""Stories jeux : votes, quiz et leur reponse le soir, questions, photos, videos. Lit jeux.txt, ne publie rien (voir ../publier.py jeux).
python3 jeux.py MEDIATHEQUE SORTIE [AAAA-MM-JJ[-HHMM] ...]     MEDIATHEQUE contient work/final.json, work/vlist.json, src/ et libres/ (jamais dans ce depot public)
L'API d'Instagram ne pose ni sondage ni quiz : on repond en message, et aucun resultat n'est annonce. Les videos sont sans son : pas de musique dont on n'aurait pas les droits.
Rien d'important dans les 250 px du haut ni les 300 px du bas."""
import csv, json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageStat
import style as Y
from modeles import e
ICI = Path(__file__).resolve().parent; N, I, J, R = Y.N, Y.I, Y.J, Y.R; HEURES = {"9": "0910", "13": "1310", "16": "1610", "20": "2010"}
def lire(f=ICI / "jeux.txt"):
    L = []
    for l in f.read_text("utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        tete, *mots = [x.strip() for x in l.split("|")]; d, h, t, *m = tete.split(); L.append(dict(id=f"{d}-{HEURES[h]}", type=t, medias=m, mots=mots))
    return L
class Medias:
    def __init__(s, racine):
        s.r = Path(racine); s.D = {str(d["n"]): d for d in json.loads((s.r / "work/final.json").read_text())}; s.V = {str(v["n"]): v for v in json.loads((s.r / "work/vlist.json").read_text())}
        s.W = {x["id"][3:]: x for x in csv.DictReader((ICI.parent / "v3/mediatheque/registre.csv").open(encoding="utf-8-sig"), delimiter=";")}
        s.C = json.loads((s.r / "work/credits.json").read_text())   # numero -> credit a afficher
    def photo(s, t):
        k, _, pos = t.partition("@"); x, y = (pos or "50,50").split(",")
        if k[0] == "w": w = s.W[k[1:]]; f = s.r / "libres" / (w["id"] + ".jpg"); c = "" if re.match("CC0|Public", w["licence"]) else f'{re.sub(r"https?:.*|User:", "", w["auteur"])[:40].strip()}, {w["licence"]}'
        else: f = s.r / "src" / s.D[k]["p"]; c = s.C.get(k, "")
        if not f.exists(): raise SystemExit(f"photo absente : {t}")
        return str(f).replace("'", "%27").replace(" ", "%20").replace("(", "%28").replace(")", "%29"), f"{x}% {y}%", c
def credit(c, bas=12, col=I): return Y.bloc(e(c), f"left:20px;bottom:{bas}px;color:{col};font-size:14px;opacity:.85") if c else ""
def lum(f, cadrage, zone=(.72, .74, .96, .85)):
    """Clarte de la zone du logo, pour choisir sa version claire ou sombre."""
    im = Image.open(f.replace("%20", " ").replace("%27", "'").replace("%28", "(").replace("%29", ")")); im.draft("RGB", (800, 800)); im = im.convert("L"); w, h = im.size; x, y = (float(v) / 100 for v in cadrage.replace("%", "").split()); r = 9 / 16
    W, H = (h * r, h) if w / h > r else (w, w / r); X, Y0 = (w - W) * x, (h - H) * y; return ImageStat.Stat(im.crop([int(v) for v in (X + zone[0] * W, Y0 + zone[1] * H, X + zone[2] * W, Y0 + zone[3] * H)])).mean[0]
def titre(t, y=262, c1=I, c2=J, s1=88, large=880, plume=R):
    a, _, b = t.partition(" / "); assert b, t
    return Y.titre(a, e(b), y, 72, c2, c1, s1, min(124, int(large / (.69 * len(b)))), plume)
def rond(l, c, d=104): return f'<span style="flex:none;width:{d}px;height:{d}px;border-radius:50%;background:{c};color:{N};display:grid;place-items:center;font:600 {d*.62:.0f}px/1 G;padding-top:{d*.06:.0f}px">{l}</span>'
def choix(l, t, y, c): z = min(88, int(760 / (.69 * len(t)))); return Y.bloc(f'{rond(l, c)}<span class=k style="font-size:{z}px;color:{I};margin-left:26px">{e(t)}</span>', f"left:72px;top:{y}px;display:flex;align-items:center;height:110px")
def haut(k=.74, h=820): return f'<div class=a style="left:0;right:0;top:0;height:{h}px;background:linear-gradient({N}{round(k*255):02X},{N}{round(k*.8*255):02X} 48%,{N}00)"></div>'
HP = 1230   # la photo s'arrete la, les mots ont leur aplat : on ne noircit pas l'image
def duo(M, m, w):
    (a, pa, ca), (b, pb, cb) = M.photo(m[0]), M.photo(m[1]); q = w[0]; z = 82 if len(q) < 21 else 68; assert len(q) < 29, q
    v = lambda st, d: f'<div class=a style="left:0;right:0;height:300px;{st};background:linear-gradient({d},{N}00,{N}A6)"></div>'
    return Y.page(Y.photo(a, pa, "left:0;right:0;top:0;height:850px") + Y.photo(b, pb, "left:0;right:0;top:1090px;height:830px") + v("top:550px", "180deg") + v("top:1090px", "0deg")
        + choix("A", w[1], 716, J) + choix("B", w[2], 1114, R) + Y.bloc(f'<div class=g style="font-size:{z}px;white-space:nowrap">{e(q)}</div><div style="font-size:36px;font-weight:600;margin-top:14px;color:{J}">Envoie-nous A ou B</div>', f"left:0;right:0;top:850px;height:240px;background:{N};color:{I};padding:44px 72px 0") + Y.logo("right:64px;top:886px", 128) + credit(" / ".join(dict.fromkeys(x for x in (ca, cb) if x))), N)
def quiz(M, m, w, fin="Envoie-nous A ou B. La réponse ce soir."):
    f, p, c = M.photo(m[0]); return Y.page(Y.photo(f, p, f"left:0;right:0;top:0;height:{HP}px") + haut() + titre(w[0]) + choix("A", w[1], HP + 44, J) + choix("B", w[2], HP + 172, R) + Y.bloc(e(fin), f"left:74px;top:{HP+312}px;color:{I};font-size:40px;font-weight:600") + Y.logo(f"right:64px;top:{HP+212}px", 134) + credit(c), N)
def quiz1(M, m, w): return quiz(M, m, w, "Envoie-nous A ou B.")
def sol(M, m, w, lettre="A"):
    f, p, c = M.photo(m[0]); z = min(124, int(740 / (.69 * len(w[0]))))
    return Y.page(Y.photo(f, p, f"left:0;right:0;top:0;height:{HP-40}px") + Y.bloc(f'<div style="display:flex;align-items:center">{rond(lettre, J if lettre == "A" else R, 118)}<div style="margin-left:26px"><div class=g style="font-size:56px">La réponse,</div><div class=k style="font-size:{z}px;margin-top:4px">{e(w[0])}</div></div></div><div style="font-size:44px;font-weight:600;line-height:1.26;margin-top:28px;width:770px;text-wrap:pretty">{e(w[1])}</div>'.replace("La réponse,", Y.virgule("La réponse,", "#D9503F", 56)), f"left:72px;right:40px;top:{HP}px;color:{N}") + Y.logo(f"right:64px;top:{HP+210}px", 134, False) + credit(c, col=N), I)
def q(M, m, w):
    f, p, c = M.photo(m[0]); return Y.page(Y.photo(f, p) + haut(h=900) + titre(w[0]) + Y.bloc(e(w[1]), f"left:74px;right:120px;top:508px;color:{I};font-size:46px;font-weight:600;line-height:1.25;text-wrap:balance") + Y.logo("right:64px;bottom:300px", 134, lum(f, p) < 135) + credit(c), N)
def ph(M, m, w): f, p, c = M.photo(m[0]); return Y.page(Y.photo(f, p) + (haut() + titre(w[0]) if w and w[0] else "") + Y.logo("right:64px;bottom:300px", 134, lum(f, p) < 135) + credit(c), N)
def video(M, m, w, sortie, tmp):
    n, deb, dur, x = m[0].split(":"); v = M.V[n]; vert = v["h"] > v["w"]; t = Path(tmp, n + ".html"); png = Path(tmp, n + ".png"); src = str(M.r / "src" / v["p"]); H = 1400
    if vert: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(float(deb) + float(dur) / 2), "-i", src, "-frames:v", "1", str(png)], check=True); k = lum(str(png), "50% 50%") < 135
    corps = haut(.6) + titre(w[0]) + Y.logo("right:64px;bottom:300px", 134, k) if vert else titre(w[0], 262) + Y.logo("right:64px;top:262px", 134)
    t.write_text(Y.page(corps, "transparent" if vert else N).replace("</style>", ("html{background:transparent}" if vert else "") + "</style>"), "utf-8")
    subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()", str(t), str(png)], check=True)
    F = f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30[v];[v][1:v]overlay=0:0,format=yuv420p[o]" if vert else f"[0:v]scale=-2:{H}:flags=lanczos,crop=1080:{H}:(iw-1080)*{int(x)/100}:0,setsar=1,fps=30[v];[1:v][v]overlay=0:{1920-H}:shortest=1,format=yuv420p[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", deb, "-t", dur, "-i", src, "-loop", "1", "-t", dur, "-i", str(png), "-f", "lavfi", "-t", dur, "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", F, "-map", "[o]", "-map", "2:a", "-t", dur, "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "9M", "-bufsize", "14M", "-profile:v", "high", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(sortie)], check=True)
def lettre(L, x):
    """La lettre gagnante : celle du choix du quiz, le meme jour, qui commence comme la reponse."""
    q = next(y for y in L if y["type"] == "quiz" and y["id"][:10] == x["id"][:10]); g = [l for l, c in zip("AB", q["mots"][1:]) if x["mots"][0].lower().startswith(c.lower())]
    if len(g) != 1 or q["medias"] != x["medias"]: raise SystemExit(f"{x['id']} : la reponse ne correspond pas au quiz")
    return g[0]
def main(racine, sortie, jours=()):
    M = Medias(racine); out = Path(sortie); out.mkdir(parents=True, exist_ok=True); L = [x for x in lire() if not jours or any(x["id"].startswith(j) for j in jours)]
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
