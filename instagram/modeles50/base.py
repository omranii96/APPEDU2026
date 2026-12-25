import sys,os,math; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+"/../brand"]
_c=os.getcwd(); os.chdir(H+"/../brand"); import ile as S,lsvg,isle_ref as R; os.chdir(_c)
N,G,W,P,L=S.NAVY,S.GOLD,S.WAVE,S.PINK,S.LIME
T={}; META={}
CSS=f"""@font-face{{font-family:A;src:url(fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:A;font-style:italic;src:url(fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-italic.woff2);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Ar;src:url(fonts/fontsource-alexandria-6.0.0/package/files/alexandria-arabic-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font:500 36px/1.32 A;color:{N}}}
.p{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{L}}}.s{{height:1920px}}.p>*,.a{{position:absolute}}
.t{{font:700 104px/.96 A;font-stretch:125%;letter-spacing:-.03em;text-wrap:balance}}.c{{font:800 260px/.82 A;font-stretch:62%;letter-spacing:-.02em;text-transform:uppercase}}
.b{{text-wrap:balance;font-weight:650;font-stretch:112%}}.sm{{font-size:30px;line-height:1.35}}.ar{{font-family:Ar;direction:rtl;line-height:1.4}}.sh{{filter:drop-shadow(0 26px 26px #051f2f55)}}
img{{display:block}}"""
def ph(f,st="inset:0",pos="50% 50%",extra=""): return f'<div style="{st};background:url(pic/{f}.jpg) {pos}/cover;{extra}"></div>'
def cut(f,w,st,cls="sh"): return f'<img class="{cls}" src="cut/z_{f}.png" style="width:{w}px;{st}">'
def x(s,st,cls="",tag="div"): return f'<{tag} class="{cls}" style="{st}">{s}</{tag}>'
def bx(c,st,s=""): return f'<div style="background:{c};{st}">{s}</div>'
def logo(w,st,mono=None): return f'<div style="width:{w}px;{st}">{lsvg.svg(mono=mono)}</div>'
def at(c=N,st="left:64px;bottom:60px"): return x("@visitedjerba",f"{st};color:{c}","sm")
PL={"Houmt Souk":(10.857,33.876),"Erriadh":(10.856,33.821),"Guellala":(10.858,33.729),"Ajim":(10.752,33.722),"Midoun":(10.992,33.808),"Aghir":(11.015,33.757)}
def isl(w,fill,st="",inner=""): return f'<svg viewBox="-8 -8 616 572" style="width:{w}px;{st}"><path d="{S.BODY}" fill="{fill}"/>{inner}</svg>'
def loc(n,w,fill,st="",dot=P):
    a,b=R.xy(*PL[n]); return isl(w,fill,st,f'<circle cx="{a:.0f}" cy="{b:.0f}" r="40" fill="{dot}" stroke="{fill}" stroke-width="14"/>')
def pic1(st): return st
def add(k,nom,fam,body,bg=L,story=False,src=(),usage="",leg=""):
    T[k]=f'<div class="p{" s" if story else ""}" style="background:{bg}">{body}</div>'; META[k]=dict(nom=nom,fam=fam,story=story,src=list(src),usage=usage,leg=leg)
def km(a,b,c=33.875,d=10.775):
    a,b,c,d=map(math.radians,(a,b,c,d)); return 12742*math.asin(math.sqrt(math.sin((a-c)/2)**2+math.cos(a)*math.cos(c)*math.sin((b-d)/2)**2))
