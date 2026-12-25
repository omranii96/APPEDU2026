"""Monte un Reel 1080x1920 a 30 images/s a partir d'un scenario JSON. 100 % local et gratuit (Chromium + FFmpeg).
python3 reel.py scenario.json sortie.mp4 [--medias dossier] [--son fichier]
Plans : affiche (sujet detoure + grand mot), photo (lent travelling), clip (extrait d'une vraie video), fin (logo)."""
import argparse, json, os, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).parent; sys.path.insert(0, str(ICI.parent / "quotidien"))
import modeles as M
FPS = 30; COUL = dict(encre=M.N, or_=M.G, vague=M.W, corail=M.P, chaux=M.L)
def plan(i, p, dos, tmp):
    f = COUL.get(p.get("fond", "encre"), M.N); t = COUL.get(p.get("encre", "chaux"), M.L); g = p["type"]; img = lambda: "file://" + str((dos / p["media"]).resolve())
    if g == "affiche":
        c = f'<div class="a c mot" style="left:0;right:0;top:{p.get("mot_y",300)}px;text-align:center;font-size:{p.get("mot_taille",330)}px;color:{t}">{"".join(f"<span style=display:inline-block>{M.e(x)}</span>" for x in p["mot"])}</div><img class="a sujet" src="{img()}" data-m="{p.get("mouvement","pose")}" style="width:{p.get("largeur",900)}px;left:{(1080-p.get("largeur",900))//2+p.get("dx",0)}px;top:{p.get("y",620)}px">'
        if p.get("sol"): c = f'<div class="a" style="left:0;right:0;top:{p["sol_y"]}px;bottom:0;background:{COUL[p["sol"]]}"></div>' + c
    elif g in ("photo", "clip"):
        if g == "clip":
            d = Path(tmp, f"clip{i}"); d.mkdir()
            subprocess.run(["ffmpeg", "-v", "error", "-ss", str(p.get("debut", 0)), "-t", str(p["duree"] + .6), "-i", str(dos / p["media"]), "-vf", f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "3", str(d / "%04d.jpg")], check=True)
            c = f'<img class="a clip" data-d="file://{d}" data-n="{len(list(d.iterdir()))}" style="inset:0;width:1080px;height:1920px">'
        else: c = f'<div class="a vue" data-z="{p.get("sens",1)}" style="inset:-60px;background:url({img()}) {p.get("cadrage","50% 50%")}/cover"></div>'
        c += f'<div class=a style="inset:0;background:linear-gradient(transparent 44%,{M.N}d9 82%)"></div>'
    else: c = f'<div class="a logo" style="left:290px;top:560px;width:500px">{M.lsvg.svg(mono=None if p.get("fond")=="chaux" else t)}</div>'
    if p.get("texte"): c += f'<div class="a t txt" style="left:64px;width:952px;top:{p.get("texte_y",1290)}px;font-size:{p.get("texte_taille",92)}px;color:{COUL.get(p.get("texte_encre"),t) if p.get("texte_encre") else (M.L if g in("photo","clip") else t)}">' + "".join(f'<div style="overflow:hidden;padding-bottom:.14em;margin-bottom:-.14em"><div class=lig>{M.e(l)}</div></div>' for l in p["texte"].split("|")) + "</div>"
    return f'<section class=a data-d="{p["duree"]}" data-g="{g}" style="inset:0;overflow:hidden;background:{f}">{c}</section>'
JS = """const S=[...document.querySelectorAll('section')];let a=0;S.forEach(s=>{s.t0=a;a+=+s.dataset.d});
const cl=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-cl(x),4),res=(t,z=.42,w=9)=>t<=0?0:1-Math.exp(-z*w*t)*(Math.cos(w*Math.sqrt(1-z*z)*t)+z/Math.sqrt(1-z*z)*Math.sin(w*Math.sqrt(1-z*z)*t));
window.seek=async T=>{const w=[];S.forEach((s,i)=>{const t=T-s.t0,d=+s.dataset.d,vu=t>=0&&t<d+(i<S.length-1?.34:9);s.style.display=vu?'':'none';if(!vu)return;s.style.zIndex=i;
 const e=i?out(t/.42):1;s.style.clipPath=i?(i%2?`inset(${(1-e)*100}% 0 0 0)`:`inset(0 0 0 ${(1-e)*100}%)`):'none';
 s.querySelectorAll('.mot span').forEach((m,k)=>{const r=res(t-.06-k*.035,.7,12);m.style.transform=`translateY(${(1-r)*110}%) `});
 const o=s.querySelector('.sujet');if(o){const r=res(t-.1,.55,9),m=o.dataset.m;let x=0,y=(1-r)*900,q=0,z=1+t*.012;
  if(m==='tangue'){q=2.2*Math.sin(t*2.5);y+=12*Math.sin(t*2.5+1)}if(m==='marche'){x=(1-r)*900-t*22;y=Math.abs(Math.sin(t*5))*-9*r;}if(m==='monte'){y=(1-r)*1500}if(m==='zoom'){y=0;z=.72+.28*r+t*.05;q=-4+4*r}
  o.style.transformOrigin='50% 70%';o.style.transform=`translate(${x}px,${y}px) rotate(${q}deg) scale(${z})`}
 const v=s.querySelector('.vue');if(v){const k=cl(t/(d+.34)),u=+v.dataset.z;v.style.transform=`scale(${1.04+.09*(u>0?k:1-k)}) translateX(${u*(k-.5)*26}px)`}
 const c=s.querySelector('.clip');if(c){const n=Math.min(+c.dataset.n,1+Math.floor(t*30));c.src=c.dataset.d+'/'+String(n).padStart(4,'0')+'.jpg';w.push(c.decode())}
 s.querySelectorAll('.lig').forEach((l,k)=>{l.style.transform=`translateY(${(1-out((t-.22-k*.09)/.55))*112}%)`});
 const g=s.querySelector('.logo');if(g){const r=res(t-.15,.75,9);g.style.transform=`scale(${.86+.14*r})`;g.style.opacity=cl((t-.12)/.3)}});await Promise.all(w)}"""
def main():
    a = argparse.ArgumentParser(); a.add_argument("scenario"); a.add_argument("sortie"); a.add_argument("--medias", default="."); a.add_argument("--son"); a = a.parse_args()
    sc = json.loads(Path(a.scenario).read_text("utf-8")); D = sum(p["duree"] for p in sc["plans"]); n = round(D * FPS)
    with tempfile.TemporaryDirectory() as t:
        Path(t, "r.html").write_text(M.page("".join(plan(i, p, Path(a.medias), t) for i, p in enumerate(sc["plans"])) + f"<script>{JS}</script>", M.N), "utf-8")
        subprocess.run(["node", str(ICI / "images.js"), t, str(n), str(FPS)], check=True)
        son = ["-i", a.son] if a.son else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        af = ["-af", f"afade=t=in:d=.4,afade=t=out:st={D-1.2}:d=1.2,loudnorm=I=-16:TP=-1.5"] if a.son else []
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", t + "/f%05d.jpg", *son, *af, "-t", str(D), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", a.sortie], check=True)
    print(a.sortie, f"{D:.1f} s, {n} images")
if __name__ == "__main__": main()
