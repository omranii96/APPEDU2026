"""Reels 1080 x 1920 a partir des photos libres : la photo remplit l'ecran, le texte arrive au bon moment. Local et gratuit, sans son.
python3 reels_photo.py ID... | tous  [--dest dossier] [--images 0.5,3]   (--images : arrets sur image, pour verifier)
Zone sure : rien d'utile au-dessus de 230 px, sous 1420 px, ni dans les 120 px de droite (boutons d'Instagram)."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "quotidien"))
import publications as B
from modeles import G, L, N, P, W, logo, lsvg
FPS = 30; C_ = B.C_; e = B.e
def fond(p, cl="vue", st=""): return f'<div class="a {cl}" data-z="{p.get("z", 1)}" style="inset:-40px;background:url(file://{B.PH / p["p"]}) {p.get("c", "50% 50%")}/cover;{st}"></div>'
def et(t, f, k, px, t0, y, l=880): return f'<div class="a ap" data-t="{t0}" style="left:60px;width:{l}px;{y}">{B.et(t, f, k, px)}</div>'
def plan(p, i, n):
    k, d = p["k"], p["d"]; f, c = B.COUL[p.get("coul", "chaux")]; y = p.get("y", 1080)
    if k == "photo": h = fond(p) + et(p["t"], f, c, p.get("px", 76), .12 if i else 0, f"top:{y}px")
    elif k == "mot":
        px = min(430, 1900 // len(p["t"])); s = f"color:{N}" if p.get("fonce") else f"color:{L};text-shadow:0 4px 40px #051F2FB0,0 0 6px #051F2F66"
        h = fond(p) + f'<div class="a c pousse" data-t=".05" style="left:56px;top:{(620 if p.get("haut") else 1040) - px * .86:.0f}px;font-size:{px}px;line-height:.86;{s}">{e(p["t"])}</div>' + et(p["s"], f, c, 58, .3, f"top:{660 if p.get('haut') else 1080}px")
    elif k == "vf":
        co = {"FAUX": P, "VRAI": W, "VA SAVOIR": G}[p["v"]]
        h = fond(p) + et(p["t"], C_, N, 76, .05, "top:290px") + f'<div class="a t tampon" data-t="1.45" style="left:70px;top:860px;font-size:{150 if len(p["v"]) < 6 else 112}px;border:13px solid {co};color:{co};background:{C_};border-radius:28px;padding:8px 48px 26px">{p["v"]}</div>' + et(p["s"], N, L, 58, 1.85, "top:1130px")
    elif k == "quiz":
        ch = "".join(f'<div class="b ap choix {"bon" if j == p["bon"] else "non"}" data-t="{.35 + j * .14}" style="background:{C_};color:{N};border-radius:80px;padding:20px 44px 22px 24px;font-size:52px;line-height:1.1;display:flex;align-items:center;gap:26px;margin-top:20px;width:fit-content"><b style="background:{G};border-radius:50%;width:76px;height:76px;display:grid;place-items:center;flex:none">{"ABC"[j]}</b>{e(x)}</div>' for j, x in enumerate(p["choix"]))
        h = fond(p) + et(p["t"], N, L, 74, 0, "top:270px") + f'<div class=a style="left:60px;bottom:510px">{ch}</div><div class="a t rebours" style="left:790px;top:640px;width:210px;height:210px;border-radius:50%;background:{P};color:{N};display:grid;place-items:center;font-size:130px;line-height:1">3</div>'
    elif k == "heure": h = fond(p) + f'<div class="a glisse" data-t=".05" style="left:0;top:270px;background:{B.c_(p, "or")[0]};color:{B.c_(p, "or")[1]};padding:30px 56px 32px 60px;border-radius:0 32px 32px 0"><div class=c style="font-size:190px;line-height:.86">{e(p["h"])}</div><div class=b style="font-size:42px;margin-top:12px">{e(p["lieu"])}</div></div><div class="a ap main" data-t=".4" style="left:56px;width:880px;top:1080px;background:{C_};color:{N};font-size:82px;padding:36px 46px 46px;border-radius:14px;rotate:-1deg;box-shadow:0 12px 40px #0006;text-wrap:balance">{e(p["t"])}</div>'
    elif k == "polaroid": h = f'<div class="a pola" data-r="{(-3, 2.4, -1.8, 3)[i % 4]}" style="left:70px;top:270px;width:920px;height:1170px;background:{C_};box-shadow:0 20px 70px #0008"><div class=a style="left:34px;right:34px;top:34px;height:880px;overflow:hidden">{fond(p, st="inset:0;")}</div><div class="a main" style="left:52px;right:52px;top:930px;height:210px;display:flex;align-items:center;font-size:82px;color:{N};text-wrap:balance">{e(p["t"])}</div></div>'; f = B.c_(p, "encre")[0]
    elif k == "lampe": h = fond(p) + f'<div class="a lum" data-de="{p["de"]}" data-a="{p["a"]}" style="inset:0"></div><div class="a main ap" data-t=".5" style="left:62px;width:880px;top:1120px;font-size:112px;color:{G if not i else L};text-wrap:balance">{e(p["t"])}</div>'
    elif k == "hublot": h = f'<div class="a mur" style="inset:0;background:#EDEAE1"></div><div class="a cadre" style="left:150px;top:260px;width:780px;height:1000px;border-radius:390px;background:#DEDACF;box-shadow:inset 0 0 0 4px #c9c4b6"></div><div class="a trou" style="inset:0;clip-path:inset(320px 210px 720px 210px round 330px)">{fond(p)}</div>' + f'<div class="a t ap part" data-t="0" style="left:62px;width:880px;top:1290px;font-size:78px;color:{N}">{e(p["t"])}</div>'
    elif k == "bulles":
        b = "".join(f'<div class="a bul" data-t="{1.3 + j * 1.65}" style="{"right:130px" if q == "toi" else "left:60px"};top:{700 + j * 142}px;background:{W if q == "toi" else C_};color:{L if q == "toi" else N};border-radius:52px;border-bottom-{"right" if q == "toi" else "left"}-radius:12px;padding:24px 42px 28px;font-size:55px;line-height:1.2;font-weight:560;white-space:nowrap;transform-origin:{"100%" if q == "toi" else "0"} 100%">{e(x)}</div>' for j, (q, x) in enumerate(p["bulles"]))
        h = fond(p) + et(p["t"], G, N, 80, 0, "top:260px") + f'<div class="a b ap" data-t=".7" style="left:60px;top:610px;font-size:38px;background:{N};color:{L};border-radius:40px;padding:10px 32px 13px">{e(p["qui"])}</div>' + b
    elif k == "fin": h = f'<div class="a logo" style="left:330px;top:470px;width:420px">{lsvg.svg(mono=None)}</div><div class="a t ap" data-t=".25" style="left:100px;width:880px;top:1130px;text-align:center;font-size:84px;color:{N};text-wrap:balance">{e(p["t"])}</div>'; f = C_
    return f'<section class=a data-d="{d}" data-k="{k}" style="inset:0;overflow:hidden;background:{f if k in ("polaroid", "fin") else N}">{h}{logo("left:64px;top:140px;filter:drop-shadow(0 1px 8px #051F2F99)", 86, L) if k not in ("fin", "hublot") else ""}</section>'
JS = """const S=[...document.querySelectorAll('section')];let a=0;S.forEach(s=>{s.t0=a;a+=+s.dataset.d});const F=1/30,cl=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-cl(x),4),io=x=>{x=cl(x);return x*x*(3-2*x)},
res=(t,z=.62,w=13)=>t<=0?0:1-Math.exp(-z*w*t)*(Math.cos(w*Math.sqrt(1-z*z)*t)+z/Math.sqrt(1-z*z)*Math.sin(w*Math.sqrt(1-z*z)*t));
window.seek=T=>{S.forEach((s,i)=>{const t=T-s.t0,d=+s.dataset.d,vu=t>=-1e-6&&(t<d-1e-6||i==S.length-1);s.style.display=vu?'':'none';if(!vu)return;const q=x=>s.querySelectorAll(x),k=s.dataset.k;
q('.vue').forEach(v=>{const b=+v.dataset.z,u=i%2?1-cl(t/d):cl(t/d),p=k=='lampe'?0:.10*(i?Math.exp(-t*7):0);v.style.transform=`scale(${b*(1.01+.08*u+p)})`});
q('.ap').forEach(o=>{const z=+o.dataset.t,r=z==0&&i==0?1:res(t-z);o.style.opacity=cl(r*3);o.style.transform=`translateY(${(1-r)*70}px)`});
q('.pousse').forEach(o=>{const r=res(t-o.dataset.t,.55,15);o.style.opacity=cl(r*4);o.style.transformOrigin='0 100%';o.style.transform=`scale(${.7+.3*r})`});
q('.glisse').forEach(o=>{o.style.transform=`translateX(${(1-res(t-o.dataset.t,.8,12))*-110}%)`});
q('.tampon').forEach(o=>{const u=t-o.dataset.t;o.style.opacity=u>=0?1:0;o.style.transform=`rotate(-6deg) scale(${1+1.5*Math.exp(-Math.max(0,u)*20)})`});
q('.pola').forEach(o=>{const r=i?res(t,.7,10):1,g=+o.dataset.r;o.style.transform=`translate(${(1-r)*(i%2?900:-900)}px,${(1-r)*260}px) rotate(${g+(1-r)*(i%2?26:-26)+Math.sin(t*.9)*.35}deg)`});
q('.lum').forEach(o=>{const A=JSON.parse(o.dataset.de),Z=JSON.parse(o.dataset.a),u=io(t/(d*.62)),x=A[0]+(Z[0]-A[0])*u+Math.sin(t*2.3)*1.1,y=A[1]+(Z[1]-A[1])*u+Math.cos(t*1.9)*.8,r=20+16*u;o.style.background=`radial-gradient(circle at ${x}% ${y}%,#0000 ${r*.45}%,#051F2FC8 ${r}%,#051F2FF4 ${r+22}%)`});
q('.trou').forEach(o=>{const u=io((t-1.7)/1.5),m=(x,y)=>x+(y-x)*u;o.style.clipPath=`inset(${m(320,0)}px ${m(210,0)}px ${m(720,0)}px ${m(210,0)}px round ${m(330,0)}px)`;q('.part').forEach(p=>p.style.opacity=1-cl((t-1.6)/.35));q('.cadre').forEach(p=>{p.style.opacity=1-cl(u*3)});});
q('.bul').forEach(o=>{const r=res(t-o.dataset.t,.6,14);o.style.opacity=cl(r*4);o.style.transform=`scale(${.6+.4*r})`});
q('.rebours').forEach(o=>{const f=d-1.55,u=f-t,n=Math.ceil(u/((f-.7)/3));o.style.opacity=t>.7&&u>0?1:0;o.textContent=Math.max(1,Math.min(3,n));const w=((u/((f-.7)/3))%1+1)%1;o.style.transform=`scale(${.9+.16*w})`;const v=out((-u)/.25);q('.non').forEach(x=>{if(u<=0)x.style.opacity=1-.62*v});q('.bon').forEach(x=>{if(u<=0){x.style.background='@W';x.style.color='@L';x.style.transform=`scale(${1+.07*res(-u,.4,14)})`;x.style.transformOrigin='0 50%'}else{x.style.background='@C_';x.style.color='@N'}})});
q('.logo').forEach(o=>{const r=res(t,.7,11);o.style.transform=`scale(${.8+.2*r})`;o.style.opacity=cl(t/.15)})})}""".replace("@W", W).replace("@L", L).replace("@C_", C_).replace("@N", N)
def html(r): return B.M.page(f"<style>{B.CSS}</style>" + "".join(plan(p, i, len(r["plans"])) for i, p in enumerate(r["plans"])) + f"<script>{JS}</script>", N)
def legende(r):
    C = B.credits(); A = list(dict.fromkeys(C[p["p"]]["auteur et licence"] for p in r["plans"] if "p" in p)); return r["legende"] + "\n\nPhotos : " + ", ".join(A) + ", via Wikimedia Commons. Recadrées, animées, texte ajouté."
def main():
    a = argparse.ArgumentParser(); a.add_argument("ids", nargs="+"); a.add_argument("--dest", default=str(ICI / "sortie")); a.add_argument("--images"); a = a.parse_args()
    T = json.loads((ICI / "reels.json").read_text("utf-8")); o = Path(a.dest); o.mkdir(parents=True, exist_ok=True)
    for r in T:
        if a.ids != ["tous"] and r["id"] not in a.ids: continue
        D = sum(p["d"] for p in r["plans"]); n = round(D * FPS)
        with tempfile.TemporaryDirectory() as t:
            Path(t, "r.html").write_text(html(r), "utf-8")
            if a.images:
                js = "const {chromium}=require('playwright');(async()=>{const [h,o,l]=process.argv.slice(1);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);for(const x of l.split(',')){await p.evaluate(t=>seek(t),+x);await p.screenshot({path:o+'@'+x.padStart(5,'0')+'.jpg',type:'jpeg'})}await b.close()})()"
                L_ = a.images if a.images != "auto" else ",".join(f"{sum(q['d'] for q in r['plans'][:i]) + p['d'] - .12:.2f}" for i, p in enumerate(r["plans"]))
                subprocess.run(["node", "-e", js, t + "/r.html", str(o / r["id"]), L_], check=True); continue
            subprocess.run(["node", str(ICI / "images.js"), t, str(n), str(FPS)], check=True)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", t + "/f%05d.jpg", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(D), "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-crf", "20", "-preset", "medium", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(o / (r["id"] + ".mp4"))], check=True)
        (o / (r["id"] + ".txt")).write_text(legende(r), "utf-8"); print(r["id"], f"{D:.1f} s", flush=True)
if __name__ == "__main__": main()
