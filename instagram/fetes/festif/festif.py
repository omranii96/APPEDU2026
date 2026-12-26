"""Visuels de Nouvel An festifs et animes. Ne publie rien.
python3 festif.py TRAVAIL SORTIE fort|mer|rue [--anime]     TRAVAIL : sortie de preparer.py"""
import subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI.parents[1] / "quotidien")]
import style as Y
N, I, J, R = Y.N, Y.I, Y.J, Y.R
T = {"fort": ("Bonne année,", "Et à très vite sur l’île.", 2.05), "mer": ("Bonne année,", "Et à très vite sur l’île.", 1.2), "rue": ("Bonne année,", "Et à très vite sur l’île.", 1.0)}
RENDU = """const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');(async()=>{const [h,o,t,d]=process.argv.slice(1);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(String(e));process.exit(1)});
await p.goto('file://'+h);await p.evaluate(async()=>{await Promise.all([document.fonts.load('800 100px A','2027'),document.fonts.load('600 100px G','Bonne')]);await Promise.all([...document.images].map(i=>i.decode()))});
if(!+d){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:o,type:'jpeg',quality:93})}else{const n=+d*30,f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-f','lavfi','-t',d,'-i','anullsrc=r=48000:cl=stereo','-shortest','-vf','format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','18M','-profile:v','high','-c:a','aac','-b:a','96k','-movflags','+faststart',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/30);const s=await p.screenshot({type:'jpeg',quality:95});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}await b.close()})()"""
def main(travail, sortie, scene, anime=False, annee=2027):
    w, out = Path(travail).resolve(), Path(sortie).resolve(); out.mkdir(parents=True, exist_ok=True); a, b, t = T[scene]
    im = "".join(f'<img id={n} src="file://{w}/{f}" style="display:none">' for n, f in dict(fort="fort.png", mer="mer.jpg", rameur="rameur.png", rue="rue.jpg").items())
    corps = f'<canvas width=1080 height=1920 class=a style="left:0;top:0"></canvas>{im}' + Y.bloc(Y.virgule(a, R, 138), f"left:68px;top:258px;font-size:138px;color:{I};text-shadow:0 3px 26px {N}AA", "g") + Y.bloc(b, f"left:74px;{'top:436px' if scene == 'mer' else 'bottom:312px'};color:{I};font-size:50px;font-weight:650;text-shadow:0 2px 18px {N}") + Y.logo("right:64px;bottom:300px", 108 if scene == "mer" else 140) + ("" if scene != "fort" else Y.bloc("Rawen Ab, CC BY-SA 4.0", f"left:20px;bottom:12px;color:{I};font-size:14px;text-shadow:0 1px 3px {N}"))
    h = w / f"{scene}.html"; h.write_text(Y.page(corps, N) + f"<script>window.SCENE='{scene}';window.ANNEE={annee}</script><script>{(ICI / 'scenes.js').read_text('utf-8')}</script>", "utf-8")
    o = out / f"festif-{scene}.{'mp4' if anime else 'jpg'}"; subprocess.run(["node", "-e", RENDU, str(h), str(o), str(t), "7" if anime else "0"], check=True); print(o)
if __name__ == "__main__":
    if len(sys.argv) < 4: sys.exit(__doc__)
    main(*sys.argv[1:4], "--anime" in sys.argv)
