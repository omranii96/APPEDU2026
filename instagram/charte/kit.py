import os,io,math
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from mark import *
import sym as S
F="fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-standard-normal.woff2"
def font(w,wd): 
    f=TTFont(F); ax={a.axisTag for a in f["fvar"].axes}; return inst(f,{k:v for k,v in {"wght":w,"wdth":wd}.items() if k in ax})
def text(f,s,size,track=0):
    """tracé, largeur, hauteur de capitale ; origine en haut a gauche des capitales"""
    gs,cm,k=f.getGlyphSet(),f.getBestCmap(),size/f["head"].unitsPerEm; H=f["OS/2"].sCapHeight*k; x=0; out=[]
    for i,ch in enumerate(s):
        n=cm[ord(ch)]; b=BoundsPen(gs); gs[n].draw(b)
        if i==0 and b.bounds: x=-b.bounds[0]*k
        p=SVGPathPen(gs,ntos=lambda v:f"{v:.1f}"); gs[n].draw(TransformPen(p,(k,0,0,-k,x,H))); out.append(p.getCommands())
        end=x+(b.bounds[2]*k if b.bounds else gs[n].width*k); x+=gs[n].width*k+track
    return "".join(out),end,H
def fit(f,s,width,tr):  # taille pour une largeur donnee, interlettrage proportionnel
    d,w,h=text(f,s,1000,1000*tr); return text(f,s,1000*width/w,1000*width/w*tr)
B,M=font(700,125),font(600,125)
sv=lambda w,h,g,bg=None:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 {w+24:.0f} {h+24:.0f}">'+(f'<rect x="-12" y="-12" width="{w+24:.0f}" height="{h+24:.0f}" fill="{bg}"/>' if bg else "")+g+"</svg>"
def words(ink,sub,width=1000):
    a,_,ha=fit(M,"VISIT",width*.385,.22); d,_,hd=fit(B,"DJERBA",width,.05); t,_,ht=fit(M,"THE DREAM ISLAND",width,.2)
    y=ha+width*.052; y2=y+hd+width*.075
    return (f'<path d="{a}" fill="{ink}"/><path transform="translate(0 {y:.1f})" d="{d}" fill="{ink}"/><path transform="translate(0 {y2:.1f})" d="{t}" fill="{sub}"/>',y2+ht)
def mark(c,x,y,h): # symbole hauteur h : boite -165..625 x -505..806
    k=h/1311; return f'<g transform="translate({x+165*k:.1f} {y+505*k:.1f}) scale({k:.4f})">{S.sym(*c,wrap=False)}</g>',790*k
def vertical(c,ink,sub):
    m,w=mark(c,0,0,1150); W,H=words(ink,sub); cx=(1000-w)/2
    m,_=mark(c,cx-10,0,1150); return sv(1000,1150+90+H,m+f'<g transform="translate(0 1240)">{W}</g>')
def horizontal(c,ink,sub):
    m,w=mark(c,0,0,760); W,H=words(ink,sub,1050); return sv(w+90+1050,760,m+f'<g transform="translate({w+90:.0f} {(760-H)/2+40:.0f})">{W}</g>')
N,G,P,L=S.NAVY,S.GOLD,S.PINK,S.LIME
C={"couleur":((N,G,P,G,L),N,N),"negatif":((L,G,P,G,N),L,L),"encre":((N,N,N,N,L),N,N),"blanc":((L,L,L,L,N),L,L)}
if __name__=="__main__":
    os.makedirs("kit/logo",exist_ok=True); w=lambda n,s:open(f"kit/logo/{n}.svg","w").write(s)
    for k,(c,i,s) in C.items():
        w(f"visitdjerba-vertical-{k}",vertical(c,i,s)); w(f"visitdjerba-horizontal-{k}",horizontal(c,i,s)); w(f"visitdjerba-symbole-{k}",S.sym(*c))
    w("visitdjerba-avatar",S.roundel()); w("visitdjerba-ile",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 620 580"><path d="{S.BODY}" fill="{G}"/></svg>')
    import json; T=json.load(open("trace.json")); w("ancien-logo-vectorise",sv(1024,1024,"".join(f'<path fill-rule="evenodd" d="{"".join(T[k])}" fill="{c}"/>' for k,c in (("warm","#DE9623"),("blue","#206B8E"),("navy",N)))))
    r=lambda n:open(f"kit/logo/{n}.svg").read()
    cell=lambda n,bg,w:f"<div style='background:{bg};padding:26px;display:flex;align-items:center'><div style='width:{w}px'>{r(n)}</div></div>"
    open("kit.html","w").write("<body style='margin:0;display:flex;flex-wrap:wrap;background:#fff'>"+cell("visitdjerba-vertical-couleur",L,250)+cell("visitdjerba-vertical-negatif",N,250)+cell("visitdjerba-horizontal-encre",G,430)+cell("visitdjerba-horizontal-blanc","#127A7F",430)+cell("visitdjerba-avatar","#ddd",220)+cell("ancien-logo-vectorise","#fff",330)+"".join(f"<div style='width:{x}px;height:{x}px;border-radius:50%;overflow:hidden;margin:20px'>{r('visitdjerba-avatar')}</div>" for x in(64,32,16)))
