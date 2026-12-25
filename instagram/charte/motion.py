# animation du logo actuel : chaque forme garde sa place, ses couleurs et ses proportions
import lsvg,ile
def grp(o):
    x0,y0,x1,y1=o["bb"]
    if y0>640: return "tx"
    if y0>=600: return "sa"
    if x0>500 and y0>455: return "pa"
    if x1<480 and y1<330: return "so" if y1<295 else "nu"
    if x0<345 and y1<450: return "il"
    if x0<320: return "v1"
    if x0>505 and y0>380: return "v2"
    return "co"
x0,y0,x1,y1=lsvg.BB
g="".join(f'<g class="{k}"{" clip-path=%surl(#c-%s)%s"%(chr(34),k,chr(34)) if k in("co","pa") else ""}>{lsvg.inner(sel=lambda o,k=k:grp(o)==k)}</g>' for k in("so","nu","il","co","v2","v1","pa","sa","tx"))
svg=f'<svg id="anim" viewBox="{x0} {y0} {x1-x0} {y1-y0}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Logo Visit Djerba animé"><defs><clipPath id="c-co"><rect id="rco" x="480" y="140" width="240" height="320"/></clipPath><clipPath id="c-pa"><rect id="rpa" x="500" y="455" width="140" height="165"/></clipPath></defs>{g}</svg>'
js="""const E=x=>{x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,4)},$q=s=>document.querySelector('#anim '+s);
function frame(t){const p=(a,d)=>E((t-a)/d),mv=(c,o,x,y)=>{const e=$q(c);e.style.opacity=o;e.setAttribute('transform',`translate(${x} ${y})`)};
let a=p(0,.8);mv('.v1',a,-70*(1-a),0);a=p(.1,.8);mv('.v2',a,70*(1-a),0);a=p(.3,.9);mv('.il',a,0,30*(1-a));
a=p(.6,1.1);$q('#rco').setAttribute('y',460-320*a);a=p(.7,1.1);mv('.so',a,0,90*(1-a));a=p(1.1,.7);mv('.nu',a,-30*(1-a),0);
a=p(1.1,.6);mv('.sa',a,0,0);a=p(1.2,.8);$q('#rpa').setAttribute('y',620-165*a);a=p(1.6,.8);mv('.tx',a,0,22*(1-a))}"""
open("motion_svg.txt","w").write(svg); open("motion_js.txt","w").write(js)
open("motion.html","w").write(f'<style>body{{margin:0;background:{ile.LIME};display:grid;place-items:center;height:1920px}}svg{{width:820px}}</style>{svg}<script>{js}</script>')
