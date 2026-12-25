# vectorise le logo actuel : contour exact + degrade ajuste forme par forme
import numpy as np,potrace,json
from PIL import Image
from scipy import ndimage as nd
S=3; im=Image.open("logo.jpg").convert("RGB"); A=np.asarray(im).astype(float)
a=np.asarray(im.resize((1024*S,)*2,Image.LANCZOS)).astype(float)
BG=np.median(A[:60].reshape(-1,3),0)
lum=a.min(2); ink=lum<150          # mi-chemin sombre/fond
w=a[...,0]>a[...,2]+12; loose=lum<212
Y,X=np.mgrid[0:1024*S,0:1024*S]
# la vague de droite prolonge le cou : coupe suivant la pointe du creux blanc (540,427)
wave=(Y/S>np.interp(X/S,[508,541,575,610,650,690],[432,427.4,427,420,404,380]))&(X/S>508)&(X/S<692)&(Y/S<456)
lines=np.zeros_like(ink); L2,k=nd.label(loose&w)
for q,sl in enumerate(nd.find_objects(L2),1):
    hh,ww=sl[0].stop-sl[0].start,sl[1].stop-sl[1].start
    if ww>9*hh and ww>90 and sl[0].start/S>600: lines[sl]|=L2[sl]==q
nk=ink&~w&~wave; parts=[nk,ink&~w&wave,(ink&w)|lines]
lab=np.zeros(ink.shape,int); n=0
for p in parts:
    l,k=nd.label(p); lab+=np.where(l>0,l+n,0); n+=k
m=lab>0; sz=nd.sum(m,lab,range(1,n+1)); OB=nd.find_objects(lab); out=[]
def path(q):
    o=[]
    for c in potrace.Bitmap(~q).trace(turdsize=30,alphamax=0.85,opttolerance=0.25):
        s=c.start_point; d=[f"M{s.x/S:.2f} {s.y/S:.2f}"]
        for e in c.segments: d.append(f"L{e.c.x/S:.2f} {e.c.y/S:.2f}L{e.end_point.x/S:.2f} {e.end_point.y/S:.2f}" if e.is_corner else f"C{e.c1.x/S:.2f} {e.c1.y/S:.2f} {e.c2.x/S:.2f} {e.c2.y/S:.2f} {e.end_point.x/S:.2f} {e.end_point.y/S:.2f}")
        o.append("".join(d)+"Z")
    return "".join(o)
for i in range(1,n+1):
    if sz[i-1]<120: continue
    sl=OB[i-1]; sl=tuple(slice(max(0,s.start-4),s.stop+4) for s in sl); q=np.zeros_like(m); q[sl]=lab[sl]==i; ext=q.copy()
    if n and i==lab[int(300*S),int(655*S)]: ext=nd.binary_dilation(q,iterations=9)&ink&~w
    core=nd.binary_erosion(q[sl],iterations=4); core=core if core.sum()>60 else q[sl]
    c=a[sl][core]; x=X[sl][core]/S; y=Y[sl][core]/S; k=np.random.default_rng(0).permutation(len(c))[:20000]; c,x,y=c[k],x[k],y[k]; best=None
    for th in np.arange(0,180,7.5):
        u=np.array([np.cos(np.radians(th)),np.sin(np.radians(th))]); t=x*u[0]+y*u[1]; e=np.linspace(t.min(),t.max(),8); b=np.clip(np.digitize(t,e)-1,0,6)
        mu=np.array([np.median(c[b==j],0) if (b==j).sum()>5 else [np.nan]*3 for j in range(7)]); r=np.nanmean(np.abs(c-mu[b]))
        if best is None or r<best[0]: best=(r,u,e,mu)
    r,u,e,mu=best; flat=np.nanmax(np.nanstd(mu,0))<6; med=np.median(c,0); bb=[round(v/S) for v in (sl[1].start,sl[0].start,sl[1].stop,sl[0].stop)]
    H=lambda v:"#%02X%02X%02X"%tuple(int(round(z)) for z in v)
    out.append(dict(d=path(ext),bb=bb,fill=H(med),g=None if flat else dict(a=[*(u*e[0])],b=[*(u*e[-1])],s=[((j+.5)/7,H(mu[j])) for j in range(7) if not np.isnan(mu[j][0])]),r=round(float(r),1)))
    cx,cy=x.mean(),y.mean()
    if not flat:
        w=np.array([-u[1],u[0]]); o=w*(cx*w[0]+cy*w[1]); g=out[-1]["g"]; g["a"]=[round(v,1) for v in u*e[0]+o]; g["b"]=[round(v,1) for v in u*e[-1]+o]
json.dump(out,open("logo.json","w"))
for o in out: print(o["bb"],o["fill"],"grad" if o["g"] else "",o["r"])
