"""Video animee « Djerba en chiffres », 1080x1920. python3 chiffres.py DEST.mp4 [--fixe t t t]     Dessin en code, charte Visit Djerba, son : vraie prise de mer du depot prive (sons.json)."""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
RAC = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(RAC / "quotidien"), str(RAC / "charte"), str(RAC / "v3/gabarits")]
import style as Y
_d = os.getcwd(); os.chdir(RAC / "charte"); import ile; os.chdir(_d)
from familles import MER
V2 = RAC / "charte-v2"; ARCH = RAC / "charte/fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2"
DUREE, FPS = 24.0, 30
def plume(c): return Y.virgule(",", c, 100)
HTML = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:G;font-weight:600;src:url(file://__V2__/polices/el-messiri-latin-600-normal.woff2)}
@font-face{font-family:A;src:url(file://__ARCH__);font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#051F2F;color:#F7F7F2;font-family:A;position:relative}
.s{position:absolute;inset:0;opacity:0}.x{position:absolute;left:84px;right:84px}
.g{font:600 92px/1.1 G;letter-spacing:-.02em}.k{font:800 128px/.95 A;text-transform:uppercase;letter-spacing:-.025em;color:#F6B93B}
.n{font:800 330px/.86 A;letter-spacing:-.045em;color:#F6B93B;font-variant-numeric:tabular-nums;white-space:nowrap}.t{font:500 54px/1.32 A;text-wrap:balance}
.b{position:absolute;border-radius:10px 10px 0 0;transform-origin:bottom}.c{position:absolute;text-align:center;font:700 32px/1 A}
.m{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.12em;margin-bottom:-.12em}.m>span{display:inline-block}</style><body>
<div class=s id=s0><svg class=x viewBox="-8 -8 616 572" style="top:860px;width:912px"><path id=ile d="__ILE__" pathLength=1 fill="#F7F7F2" fill-opacity=0 stroke="#F7F7F2" stroke-width=5 stroke-dasharray=1 /></svg>
<div class="x g" style="top:330px" data-i=.0>Tu crois connaître</div><div class="x k" style="top:440px;font-size:176px" data-i=.12>Djerba ?</div></div>
<div class=s id=s1><svg id=grande class=x viewBox="-8 -8 616 572" style="top:860px;width:912px"><path d="__ILE__" fill="#F7F7F2"/><g id=paris></g></svg>
<div class="x n" id=n1 style="top:290px">514</div><div class="x g" style="top:596px" data-i=.2>kilomètres carrés</div><div class="x t" style="top:1660px;right:260px" data-i=2>Paris rentre presque cinq fois dedans.</div></div>
<div class=s id=s2><div class="x g" style="top:290px" data-i=0>En un siècle__P__</div><div class="x k" style="top:450px" data-i=.1>Six fois plus<br>de monde</div>
<div class="x t" style="top:830px" data-i=.35><b>32 000</b> au début du XXe siècle</div><div id=b1 style="position:absolute;left:84px;top:920px;height:130px;background:#F3A597;border-radius:10px"></div>
<div class="x t" style="top:1170px" data-i=.9><b id=n2>188 000</b> habitants en 2024</div><div id=b2 style="position:absolute;left:84px;top:1260px;height:130px;background:#F6B93B;border-radius:10px"></div></div>
<div class=s id=s3><div class="x n" style="top:290px"><span id=n3>53</span><span style="font-size:.5em;margin-left:.12em">m</span></div><div class="x g" style="top:596px" data-i=.2>le point le plus haut</div>
<svg style="position:absolute;left:0;top:900px" width=1080 height=1020><path id=col fill="#F7F7F2"/><g id=drap><path d="M0 0V-120" stroke="#D9503F" stroke-width=9 stroke-linecap=round /><path d="M4 -120L88 -92L4 -64Z" fill="#D9503F"/></g></svg>
<div class="x t" style="top:1660px;right:260px;color:#051F2F" data-i=1>Oui, c’est ça, notre montagne.</div></div>
<div class=s id=s4><div class="x g" style="top:290px" data-i=0>La mer__P__</div><div class="x k" style="top:450px;font-size:104px;white-space:nowrap" data-i=.1>Mois par mois</div><div id=mois></div><div class="x t" style="top:1520px;right:260px" data-i=1.5>Octobre est plus chaud que juin. Voilà, c’est dit.</div></div>
<div class=s id=s5><div class="x g" style="top:290px" data-i=0>À l’aéroport__P__</div><div class="x n" id=n5 style="top:450px;font-size:214px">2 000 000</div><div class="x t" style="top:680px" data-i=.4>de passagers par an, et même un peu plus.</div>
<svg style="position:absolute;inset:0" width=1080 height=1920><path id=arc d="M-40 1560C260 1500 560 1180 1140 820" fill=none stroke="#F7F7F2" stroke-width=5 stroke-dasharray="4 22" stroke-linecap=round opacity=.6 /><g id=avion><path d="M70 0C70 -9 56 -13 40 -13H16L-22 -66H-42L-20 -13H-52L-70 -36H-84L-74 0L-84 36H-70L-52 13H-20L-42 66H-22L16 13H40C56 13 70 9 70 0Z" fill="#F6B93B"/></g></svg></div>
<div class=s id=s6 style="background:#F6B93B"><div class="x g" style="top:560px;color:#051F2F" data-i=0>Lequel tu ne</div><div class="x k" style="top:670px;color:#051F2F;font-size:172px" data-i=.12>Savais pas ?</div><div class="x t" style="top:1050px;color:#051F2F" data-i=.5>Dis-le en commentaire.</div><img src="file://__V2__/logo/logo-rose-clair.svg" style="position:absolute;left:84px;top:1230px;width:210px" data-i=.7></div>
<img id=lg src="file://__V2__/logo/logo-rose-sombre.svg" style="position:absolute;right:64px;top:264px;width:124px">
<script>
const $=i=>document.getElementById(i),B=[0,2.9,7.0,11.2,14.4,18.4,21.4,24],MER=__MER__;
const E=(x)=>x<=0?0:x>=1?1:1-Math.pow(1-x,4),IO=x=>x<=0?0:x>=1?1:x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const R=(t,w=9,z=.62)=>{if(t<=0)return 0;const d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(d*t)+z*w/d*Math.sin(d*t))};
const F=n=>Math.round(n).toLocaleString('fr-FR').replace(/\\u202f/g,'\\u00a0');
let h='';MER.forEach((v,i)=>{const x=84+i*77,H=v*25.5;h+=`<div class=b data-m=${i} style="left:${x}px;top:${1400-H}px;width:58px;height:${H}px;background:${Math.round(v)>=24?'#F6B93B':'#F3A597'}"></div><div class=c data-v=${i} style="left:${x-10}px;top:${1400-H-46}px;width:78px">${Math.round(v)}°</div><div class=c style="left:${x}px;top:1420px;width:58px">${'JFMAMJJASOND'[i]}</div>`});$('mois').innerHTML=h;
const P=[[150,110],[300,170],[455,200],[165,285],[315,330]];$('paris').innerHTML=P.map((p,i)=>`<g data-p=${i}><circle r=74 fill="${i==4?'#F3A597':'#D9503F'}"/><text y=11 text-anchor=middle font-size=30 font-weight=800 fill="${i==4?'#051F2F':'#F7F7F2'}">Paris</text></g>`).join('');
window.DURATION=24;
window.seek=t=>{let k=0;while(k<6&&t>=B[k+1])k++;
 for(let i=0;i<7;i++){const s=$('s'+i),on=i==k;s.style.opacity=on?1:0;if(!on)continue;const u=t-B[i],r=B[i+1]-t;
  const out=i<6?IO((.28-r)/.28):0;s.style.transform=`translateY(${-90*out}px)`;s.style.opacity=1-out;
  s.querySelectorAll('[data-i]').forEach(e=>{const a=u-(+e.dataset.i)+(i==0?.35:0),q=R(a,10,.78);e.style.opacity=E(a/.28);e.style.transform=`translateY(${(1-q)*64}px)`});
  if(i==0){const p=IO((u-.1)/1.5);$('ile').style.strokeDashoffset=1-p;$('ile').style.fillOpacity=E((u-1.45)/.5)}
  if(i==1){$('n1').textContent=F(514*E(u/1.1));$('n1').style.opacity=E(u/.2);document.querySelectorAll('[data-p]').forEach(e=>{const j=+e.dataset.p,q=Math.max(0,R(u-1.1-j*.2,12,.55));e.setAttribute('transform',`translate(${P[j]}) scale(${q})`)})}
  if(i==2){$('b1').style.width=912*32/188*E((u-.5)/.5)+'px';const p=IO((u-1.1)/1.5);$('b2').style.width=912*(32/188+(156/188)*p)*E((u-1)/.2)+'px';$('n2').textContent=F(32000+156000*p)}
  if(i==3){$('n3').textContent=Math.round(53*E(u/.9));const q=R(u-.2,7,.55),y=690-330*q;$('col').setAttribute('d',`M0 1020V700C260 700 330 ${y} 560 ${y}C790 ${y} 850 700 1080 700V1020Z`);$('drap').setAttribute('transform',`translate(560 ${y+2}) scale(${Math.max(0,R(u-.9,13,.5))})`)}
  if(i==4){document.querySelectorAll('[data-m]').forEach(e=>e.style.transform=`scaleY(${Math.max(0,R(u-.3-e.dataset.m*.06,10,.7))})`);document.querySelectorAll('[data-v]').forEach(e=>e.style.opacity=E((u-.75-e.dataset.v*.06)/.25))}
  if(i==5){$('n5').textContent=F(2000000*E(u/1.5));$('n5').style.opacity=E(u/.2);const a=$('arc'),L=a.getTotalLength(),p=.06+.86*IO((u-.1)/2.7),A=a.getPointAtLength(L*p),C=a.getPointAtLength(L*p+4);$('avion').setAttribute('transform',`translate(${A.x} ${A.y}) rotate(${Math.atan2(C.y-A.y,C.x-A.x)*180/Math.PI}) scale(1.7)`)}
 }$('lg').style.opacity=k==6?0:E((t-.2)/.4)};seek(0)</script>"""
JS = """const {chromium}=require('playwright');(async()=>{const [h,d,a,b,f]=process.argv.slice(2);const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
const T=f?f.split(',').map(Number):null;for(let i=T?0:+a;i<(T?T.length:+b);i++){await p.evaluate(t=>seek(t),T?T[i]:i/30);await p.screenshot({path:`${d}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95})}await br.close()})()"""
def main(dest, *fixe):
    d = Path(tempfile.mkdtemp()); r = HTML
    for a, b in (("__V2__", V2), ("__ARCH__", ARCH), ("__ILE__", ile.BODY), ("__MER__", json.dumps(MER)), ("__P__", plume("#F3A597"))): r = r.replace(a, str(b))
    (d / "a.html").write_text(r, "utf-8"); (d / "r.js").write_text(JS); im = d / "im"; im.mkdir(); go = lambda a, b, f="": subprocess.run(["node", str(d / "r.js"), str(d / "a.html"), str(im), str(a), str(b), f], check=True)
    if fixe: go(0, 0, ",".join(fixe)); print(im); return
    n = int(DUREE * FPS); pas = -(-n // 4)
    with ThreadPoolExecutor(4) as x: list(x.map(lambda i: go(i * pas, min(n, (i + 1) * pas)), range(4)))
    son = json.loads(Path("/home/user/media/sons.json").read_text())["mer"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(im / "%04d.jpg"), "-stream_loop", "-1", "-i", son, "-filter_complex", f"[1:a]atrim=0:{DUREE},asetpts=PTS-STARTPTS,highpass=f=60,loudnorm=I=-22:TP=-2:LRA=11,aresample=48000,afade=in:d=0.4,afade=out:st={DUREE-.8}:d=0.8[a];[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]", "-map", "[v]", "-map", "[a]", "-t", str(DUREE), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(dest)], check=True)
if __name__ == "__main__": main(sys.argv[1], *([x for x in sys.argv[3:]] if "--fixe" in sys.argv else []))
