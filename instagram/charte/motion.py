import sym as S, re
v=open("kit/logo/visitdjerba-vertical-negatif.svg").read()
W=re.findall(r'<path (?:transform="[^"]+" )?d="[^"]+" fill="#FBFAF6"/>',v[v.index('translate(0 1240)'):])
C="M352 196C210 214 40 190 -50 100C-130 20 -128 -70 -60 -150C10 -232 112 -270 112 -372C112 -470 10 -496 -46 -432C-80 -400 -140 -390 -130 -220"
svg=f'''<svg id="anim" viewBox="-330 -640 1120 1990" xmlns="http://www.w3.org/2000/svg"><defs><mask id="nm" maskUnits="userSpaceOnUse" x="-300" y="-620" width="1100" height="1500"><path id="dr" d="{C}" fill="none" stroke="#fff" stroke-width="150" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/></mask><mask id="im" maskUnits="userSpaceOnUse" x="-300" y="-600" width="1100" height="1500"><rect x="-300" y="-600" width="1100" height="1500" fill="#fff"/><path id="gap" d="{S.NECK}" fill="#000" stroke="#000" stroke-width="20" mask="url(#nm)"/></mask><clipPath id="hz"><rect x="-330" y="-640" width="1120" height="1010"/></clipPath></defs>
<g clip-path="url(#hz)"><circle id="su" cx="352" cy="-176" r="84" fill="{S.PINK}"/></g><g id="is"><path d="{S.BODY}" fill="{S.GOLD}" mask="url(#im)"/></g><g id="lg"><path d="{S.LEG}" fill="{S.LIME}"/><path d="{S.FOOT}" fill="{S.LIME}"/></g><g mask="url(#nm)"><path d="{S.NECK}" fill="{S.LIME}"/><path d="{S.HEAD}" fill="{S.LIME}"/><path d="{S.BEAK}" fill="{S.GOLD}"/><path d="{S.TIP}" fill="{S.LIME}"/></g>
<g transform="translate(-160 900) scale(.78)">{"".join(f'<g class="wd">{p}</g>' for p in W)}</g></svg>'''
js='''const E=x=>{x=Math.min(1,Math.max(0,x));return 1-Math.pow(1-x,4)},$q=s=>document.querySelector(s);
function frame(t){const a=E(t/.9),b=E((t-.5)/1.2),s=E((t-.9)/1.3),l=E((t-.3)/.8);
$q('#is').style.opacity=a;$q('#is').setAttribute('transform',`translate(0 ${60*(1-a)})`);$q('#dr').setAttribute('stroke-dashoffset',1-b);
$q('#su').setAttribute('cy',480-656*s);$q('#lg').style.opacity=l;
document.querySelectorAll('.wd').forEach((g,i)=>{const w=E((t-1.6-i*.12)/.7);g.style.opacity=w;g.style.transform=`translateY(${30*(1-w)}px)`})}'''
open("motion_svg.txt","w").write(svg); open("motion_js.txt","w").write(js)
open("motion.html","w").write(f'<style>body{{margin:0;background:{S.NAVY};display:grid;place-items:center;height:1920px}}svg{{height:1560px}}</style>{svg}<script>{js}</script>')
