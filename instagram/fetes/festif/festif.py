"""Nouvel An festif : six visuels (images) et, avec --anime, les stories en video de 7 s sans son. Ne publie rien.
python3 festif.py TRAVAIL SORTIE [id ...] [--anime]     TRAVAIL : sortie de preparer.py ; textes : ../textes.txt"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI.parent), str(ICI.parents[1] / "quotidien")]
import fetes as F, style as Y
N, I, J, R = Y.N, Y.I, Y.J, Y.R; OMBRE = f"text-shadow:0 2px 20px {N}CC"; ANNEE = 2027; T = F.textes(ANNEE)
def deux(k, larg=780):
    t = T[k]; return F.titre(t["titre"], 262) + F.mot(t["phrase"], f"left:74px;width:{larg}px;top:{262 + F.sous(t['titre'], 88, 136)}px;{OMBRE}")
def j2():
    a, _, b = T["j2"]["titre"].partition(" / "); n, u = b.split()
    return Y.bloc(F.e(a), f"left:72px;top:262px;font-size:88px;color:{I};{OMBRE}", "g") + Y.bloc(f'{n}<span style="font-size:150px;margin-left:34px">{F.e(u)}</span>', f"left:60px;top:380px;font-size:520px;line-height:.78;color:{J};text-shadow:0 0 70px #F6B93B66", "k") + F.mot(T["j2"]["phrase"], f"left:74px;right:200px;top:850px;{OMBRE}", z=50) + Y.logo("right:64px;bottom:300px", 108)
def resolution():
    t = T["resolution"]; L = "".join(Y.bloc(F.e(x.strip()), f"left:300px;top:{986 + i * 188}px;font-size:58px;font-weight:700;color:{I};white-space:nowrap") for i, x in enumerate(t["choix"].split("|")))
    return F.titre(t["titre"], 262) + L + F.mot(t["phrase"], "left:74px;top:1546px", z=44) + Y.logo("right:64px;bottom:300px", 120)
def voeux(post=False):
    t = T["voeux"]
    return Y.bloc(Y.virgule(F.e(t["titre"]), R, 138), f"left:68px;top:{64 if post else 258}px;font-size:138px;color:{I};text-shadow:0 3px 26px {N}AA", "g") + Y.bloc(F.e(t["phrase"]), f"left:74px;bottom:{52 if post else 312}px;color:{I};font-size:50px;font-weight:650;{OMBRE}") + Y.logo(f"right:64px;bottom:{26 if post else 300}px", 92 if post else 140) + ("" if post else F.credit("Rawen Ab, CC BY-SA 4.0"))
# id : (fichier, scene, mode, habillage, instant de l'image, hauteur, decalage vertical du decor)
S = {"j2": ("2026-12-30-j2-story", "mer", "j2", j2, 1.2, 1920, 0), "resolution": ("2026-12-30-resolution-story", "cabane", "resolution", resolution, 2.0, 1920, 0),
     "reveillon": ("2026-12-31-reveillon-story", "rue", "reveillon", lambda: deux("reveillon") + Y.logo("right:64px;bottom:300px", 134), 1.0, 1920, 0),
     "voeux": ("2027-01-01-voeux-story", "fort", "", voeux, 2.05, 1920, 0), "voeux-post": ("2027-01-01-voeux-post", "fort", "", lambda: voeux(True), 2.05, 1350, 230),
     "ensemble": ("2027-01-01-ensemble-story", "barque", "ensemble", lambda: deux("ensemble") + Y.logo("right:64px;bottom:300px", 134) + F.credit("Skander zarrad, CC BY-SA 4.0"), 2.6, 1920, 0)}
RENDU = """const {chromium}=require('playwright'),{spawn}=require('child_process');(async()=>{const [h,o,t,d,H]=process.argv.slice(1);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:+H}});p.on('pageerror',e=>{console.error(String(e));process.exit(1)});
await p.goto('file://'+h);await p.evaluate(async()=>{await Promise.all([document.fonts.load('800 100px A','2027'),document.fonts.load('600 100px G','Bonne ABC')]);await Promise.all([...document.images].map(i=>i.decode()))});
if(!+d){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:o,type:'jpeg',quality:93})}else{const n=+d*30,f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-f','lavfi','-t',d,'-i','anullsrc=r=48000:cl=stereo','-shortest','-vf','format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','18M','-profile:v','high','-c:a','aac','-b:a','96k','-movflags','+faststart',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/30);const s=await p.screenshot({type:'jpeg',quality:95});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}await b.close()})()"""
def rend(w, out, k, anime):
    nom, scene, mode, hab, t, H, dy = S[k]
    im = "".join(f'<img id={n} src="file://{w}/{f}" style="display:none">' for n, f in dict(fort="fort.png", mer="mer.jpg", rameur="rameur.png", rue="rue.jpg", cabane="cabane.jpg", barque="barque.jpg").items())
    corps = f'<canvas width=1080 height=1920 class=a style="left:0;top:{-dy}px"></canvas>{im}' + hab(); h = w / f"{k}.html"
    h.write_text(Y.page(corps, N, H) + f"<script>window.SCENE='{scene}';window.MODE='{mode}';window.ANNEE={ANNEE}</script><script>{(ICI / 'scenes.js').read_text('utf-8')}</script>", "utf-8")
    o = out / f"{nom}.{'mp4' if anime else 'jpg'}"; subprocess.run(["node", "-e", RENDU, str(h), str(o), str(t), "7" if anime else "0", str(H)], check=True); print(o.name)
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--anime"]; anime = "--anime" in sys.argv
    if len(a) < 2 or set(a[2:]) - set(S): sys.exit(__doc__)
    w, out = Path(a[0]).resolve(), Path(a[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as p: list(p.map(lambda k: rend(w, out, k, anime), [k for k in a[2:] or S if not (anime and k == "voeux-post")]))
