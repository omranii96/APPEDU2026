"""Reels longs, émouvants (propriétaire, 30/12/2026 et 02/01/2027) : vrais plans, fondus sur les temps de la chanson,
petite écriture El Messiri (celle des carrousels), sans voile sur l'image, posée là où l'image est la plus calme, et une dernière phrase qui donne envie d'envoyer. Jamais d'appel à réserver.
  python3 longs.py --rushes DOSSIER_DES_VIDEOS --dest DOSSIER [ID ...]
longs.json : plans [video, debut, temps, {haut, bas, x, lent}] ; scene [français, anglais] ; temps = secondes de chaque temps de la chanson (musiques.csv)."""
import argparse, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
ICI = Path(__file__).resolve().parent; IG = ICI.parents[1]; sys.path.insert(0, str(IG / "quotidien")); import style as Y
COURT, LONG = 30, 180   # secondes : moins de 30, c est une story (propriétaire, 30/12/2026)
W, H, ZONE = 1080, 1920, 400; HAUTS = (1120, 720, 330)   # la zone des mots : en bas de preference, au milieu ou en haut, toujours hors des boutons d'Instagram
POLICE = IG / "charte-v2/polices/el-messiri-latin-600-normal.woff2"
def sh(*a):
    r = subprocess.run([str(x) for x in a], capture_output=True)
    if r.returncode: raise SystemExit(r.stderr.decode()[:900])
    return r.stdout
def bornes(r):
    B, n = [0], 0
    for p in r["plans"]: n += p[2]; B.append(r["temps"][n])
    return B
def partage(r):
    """Quand change chaque phrase : toujours sur un temps, de préférence sur une coupe, avec assez de temps pour lire ; la dernière reste au moins 4 s."""
    B = bornes(r); T = [0] + [t for t in r["temps"][1:] if t < B[-1] - .2] + [B[-1]]; S = r["scene"]; n = len(S)
    V = [2.6 + .05 * len(f) for f, *_ in S]; V[0] *= .9; V[-1] = max(4.6, V[-1]); k = B[-1] / sum(V); V = [v * k for v in V]
    C = {(0, 0): (0, None)}
    for i in range(1, n + 1):
        for j in range(1, len(T)):
            if (i == n) != (j == len(T) - 1): continue
            best = None
            for q in range(j):
                if (i - 1, q) not in C: continue
                d = T[j] - T[q]
                if d < (4 if i == n else 1.9): continue
                c = C[i - 1, q][0] + (d / V[i - 1] - 1) ** 2 + (0 if min(abs(T[j] - b) for b in B) < .02 else .12)
                if best is None or c < best[0]: best = (c, q)
            if best: C[i, j] = best
    j = len(T) - 1; L = []
    if (n, j) not in C: raise SystemExit(f"{r['id']} : les phrases ne tiennent pas dans la durée")
    for i in range(n, 0, -1): q = C[i, j][1]; L.insert(0, (T[q], T[j])); j = q
    return L
def page(f, e, genre=""):
    """aller(t) règle toute la page à l'instant t : même image à chaque rendu."""
    lignes = f.split("<br>")
    if genre == "notif":   # un message qui tombe sur l'ecran, sans marque de telephone
        return f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:A;src:url(file://{IG}/charte/fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}html,body{{background:transparent;width:{W}px;height:{ZONE}px;overflow:hidden}}
#n{{position:absolute;left:90px;right:90px;top:70px;border-radius:44px;background:#F7F7F2F2;box-shadow:0 18px 60px #051F2F73;padding:40px 46px;color:{Y.N};font:500 50px/1.28 A}}#n small{{display:flex;justify-content:space-between;font-size:31px;opacity:.62;margin-bottom:16px}}#e{{font-size:35px;opacity:.72;margin-top:14px}}</style><body><div id=n><small><b>Nouveau message</b><span>21:47</span></small>{f}<div id=e>{e}</div></div>
<script>document.fonts.load('20px q');const N=document.getElementById('n');function aller(t){{const x=Math.min(1,t/.6),p=1-Math.pow(1-x,3),s=1+Math.sin(x*Math.PI)*.035;N.style.opacity=Math.min(1,t/.25);N.style.transform=`translateY(${{(1-p)*-190}}px) scale(${{s}})`}}window.DUREE=.8</script>"""
    f = re.sub(r"(\w+)-(\w+)", r"<span style='white-space:nowrap'>\1-\2</span>", " ".join(x.strip() for x in lignes)); z = 60 if len(re.sub("<[^>]+>", "", f)) < 62 else 54
    return f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:q;src:url(file://{POLICE})}}@font-face{{font-family:A;src:url(file://{IG}/charte/fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2);font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}html,body{{background:transparent;width:{W}px;height:{ZONE}px;overflow:hidden}}body{{display:flex;align-items:center;justify-content:center}}
#t{{position:relative;max-width:800px;text-align:center;color:{Y.I};font:600 {z}px/1.16 q;letter-spacing:-.012em;text-wrap:balance;text-shadow:0 0 2px #051F2F80,0 1px 10px #051F2F99;opacity:0}}
#t:before{{content:"";position:absolute;inset:-46px -80px;z-index:-1;background:radial-gradient(closest-side,#051F2F8C,#051F2F66 45%,#051F2F00);filter:blur(14px)}}
#e{{font:500 34px/1.3 A;letter-spacing:0;opacity:.9;margin-top:12px}}</style><body><div id=t>{f}<div id=e>{e}</div></div>
<script>const N=document.getElementById('t');function aller(t){{const x=Math.max(0,Math.min(1,t/.6)),p=1-Math.pow(1-x,3);N.style.opacity=p;N.style.transform=`translateY(${{(1-p)*14}}px)`}}window.DUREE=.7</script>"""
def calme(r, R):
    """Ou poser les mots : la bande la moins chargee et la moins claire du Reel, la meme du debut a la fin, pour ne pas faire sauter le regard."""
    N = np.zeros(len(HAUTS)); n = 0
    for v, a, k, *o in r["plans"]:
        o = o[0] if o else {}; raw = sh("ffmpeg", "-v", "error", "-ss", round(a + .4, 2), "-i", R / f"{v}.mp4", "-frames:v", "1", "-vf", f"crop=iw:trunc(ih*{o.get('bas', 1) - o.get('haut', 0)}):0:trunc(ih*{o.get('haut', 0)}),scale=108:192:force_original_aspect_ratio=increase,crop=108:192,format=gray", "-f", "rawvideo", "-")
        I = np.frombuffer(raw[:108 * 192], np.uint8).reshape(192, 108).astype(float)
        for j, h in enumerate(HAUTS): B = I[h // 10 + 8:h // 10 + 32, 14:94]; N[j] += k * (np.abs(np.diff(B, axis=0)).mean() + np.abs(np.diff(B, axis=1)).mean() + B.mean() / 22)
        n += k
    return HAUTS[int(np.argmin(N / n * (.8, 1.1, 1)))]
JS = """const{chromium}=require('playwright'),fs=require('fs'),J=JSON.parse(fs.readFileSync(process.argv[2]));(async()=>{const b=await chromium.launch();await Promise.all([0,1].map(async k=>{const p=await b.newPage({viewport:{width:1080,height:+process.argv[3]}});
for(let j=k;j<J.length;j+=2){const[h,d,av]=J[j];await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);if(!await p.evaluate(()=>document.fonts.check('20px q')))throw'police';const n=Math.ceil(await p.evaluate(()=>DUREE)*30);
for(let i=0;i<=n;i++){await p.evaluate(t=>aller(t),i==n?99:i/30+av);await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.png`,omitBackground:true})}}}));await b.close()})().catch(e=>{console.error(e);process.exit(1)})"""
def sain(src, a, b, x, z):
    """Peut-on déborder de x secondes avant et après le plan ? Non si l'image saute (coupe ou texte incrusté dans la vidéo d'origine)."""
    d0 = max(0, a - x); raw = sh("ffmpeg", "-v", "error", "-ss", d0, "-t", b + x - d0, "-i", src, "-vf", "fps=15,scale=48:80,format=gray", "-f", "rawvideo", "-")
    I = np.frombuffer(raw, np.uint8).reshape(-1, 80, 48).astype(float); D = np.abs(np.diff(I, axis=0)).mean((1, 2)); t = d0 + (np.arange(len(D)) + 1) / 15
    dedans = D[(t > a + .07) & (t < b - .07)]; s = max(3.0, 2.5 * (np.median(dedans) if len(dedans) else 0))
    return a - x >= 0 and not (D[t <= a + .07] > s).any(), t.size and t[-1] >= b + x - .15 and not (D[t >= b - .07] > s).any()
def monter(r, R, D):
    B = bornes(r); duree = B[-1]; n = len(r["plans"]); d = D / "travail" / r["id"]; d.mkdir(parents=True, exist_ok=True)
    if not COURT <= duree <= LONG: raise SystemExit(f"{r['id']} : {duree:.1f} s, un Reel dure de {COURT} à {LONG} s")
    X = [0] + [round(min(.5, .32 * min(B[i] - B[i - 1], B[i + 1] - B[i])) * 30) / 30 for i in range(1, n)] + [0]   # durée de chaque fondu
    E, F = [], []
    for i, (v, a, k, *o) in enumerate(r["plans"]):
        o = o[0] if o else {}; z = o.get("lent", 1); src = R / f"{v}.mp4"; t = B[i + 1] - B[i]; b = a + t * z; g, h = X[i] / 2, X[i + 1] / 2
        og, oh = sain(src, a, b, max(g, h) * z + .07, z) if g or h else (False, False); a0 = a - (g * z if og else 0); b0 = b + (h * z if oh else 0)
        w, hh = map(int, sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src).decode().strip().strip(",").split(",")[:2])
        y0, y1 = o.get("haut", 0) * hh, o.get("bas", 1) * hh; q = y1 - y0; ww = q * W / H
        if ww > w: ww = w; q2 = w * H / W; y0 += (q - q2) / 2; q = q2
        E += ["-ss", round(a0, 3), "-t", round(b0 - a0 + .1, 3), "-i", src]; total = t + g + h
        F.append(f"[{i}:v]crop={int(ww)//2*2}:{int(q)//2*2}:{int((w-ww)*o.get('x',.5))}:{int(y0)},scale={W}:{H}:flags=lanczos,eq=saturation={o.get('sat',1)}:brightness={o.get('lum',0)},unsharp=5:5:0.35,"
                 + (f"setpts=PTS/{z},minterpolate=fps=30:mi_mode=blend" if z < 1 else "fps=30") + f",setsar=1,format=yuv420p,tpad=start_mode=clone:start_duration={0 if og else g}:stop_mode=clone:stop_duration=1,trim=duration={total:.4f},setpts=PTS-STARTPTS,settb=1/30[p{i}]")
    c = "p0"
    for i in range(1, n): F.append(f"[{c}][p{i}]xfade=transition=fade:duration={X[i]:.4f}:offset={B[i]-X[i]/2:.4f}[x{i}]"); c = f"x{i}"
    V = D / "travail"; E += ["-loop", "1", "-framerate", "30", "-t", duree, "-i", V / "logo.png"]; T = partage(r); fin = T[-1][0]; HAUT = r.get("haut") or calme(r, R); J = []
    F.append(f"[{n}:v]format=rgba,split[l0][l1];[l0]trim=duration=3,fade=out:st=2.4:d=0.6:alpha=1[l2];[l1]trim=start={fin:.3f},setpts=PTS-STARTPTS,fade=in:st=0:d=0.6:alpha=1,setpts=PTS+{fin:.3f}/TB[l3];[{c}][l2]overlay=format=auto:eof_action=pass[l4];[l4][l3]overlay=format=auto:eof_action=pass[c0]")   # le logo : au debut et a la fin seulement
    for i, ((f, e, *g), (s, z)) in enumerate(zip(r["scene"], T)):
        q = d / f"{i}"; q.mkdir(exist_ok=True); [p.unlink() for p in q.glob("*.png")]; (d / f"{i}.html").write_text(page(f, e, *g)); J.append([str(d / f"{i}.html"), str(q), .55 if i == 0 else 0])
        s = s + (.1 if i else 0); E += ["-framerate", "30", "-i", q / "%03d.png"]; m = z - s - (0 if i == len(r["scene"]) - 1 else .05)
        F.append(f"[{n+1+i}:v]format=rgba,tpad=stop_mode=clone:stop_duration={m:.2f},trim=duration={m:.3f}" + ("" if i == len(r["scene"]) - 1 else f",fade=out:st={m-.35:.3f}:d=0.35:alpha=1") + f",setpts=PTS-STARTPTS+{s:.3f}/TB[t{i}]"); F.append(f"[c{i}][t{i}]overlay=0:{HAUT}:eof_action=pass[c{i+1}]")
    (d / "j.json").write_text(json.dumps(J)); sh("node", V / "mots.js", d / "j.json", ZONE); k = len(r["scene"])
    F.append(f"[c{k}]format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]"); s = D / f"{r['id']}.mp4"
    sh("ffmpeg", "-y", "-v", "error", *E, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", ";".join(F), "-map", "[v]", "-map", f"{n+1+k}:a", "-t", f"{duree:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", s)
    subprocess.run(["rm", "-rf", str(d)]); print(r["id"], f"{duree:.1f} s", s.stat().st_size // 1000, "ko", flush=True)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--rushes", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    D = Path(a.dest).resolve(); V = D / "travail"; V.mkdir(parents=True, exist_ok=True); (V / "mots.js").write_text(JS)
    (V / "logo.html").write_text(f"<!doctype html><style>*{{margin:0;padding:0}}html,body{{background:transparent}}.a{{position:absolute}}</style>" + Y.logo("left:490px;top:226px", 100, True))
    (V / "v.js").write_text("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[2]);await p.screenshot({path:process.argv[3],omitBackground:true});await b.close()})()"); sh("node", V / "v.js", V / "logo.html", V / "logo.png")
    for r in json.loads((ICI / "longs.json").read_text("utf-8")):
        if not a.ids or r["id"] in a.ids: monter(r, Path(a.rushes).resolve(), D)
