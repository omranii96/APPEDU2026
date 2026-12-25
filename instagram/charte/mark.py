import json,math,sys,asyncio
import numpy as np
isle=json.load(open("isle.json"))
def cr(p,closed=True,t=.5):
    n=len(p); o=f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(n if closed else n-1):
        g=lambda k:p[k%n] if closed else p[max(0,min(n-1,k))]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); s=t/3*2
        o+=f"C{b[0]+(c[0]-a[0])*s/2:.1f} {b[1]+(c[1]-a[1])*s/2:.1f} {c[0]-(d[0]-b[0])*s/2:.1f} {c[1]-(d[1]-b[1])*s/2:.1f} {c[0]:.1f} {c[1]:.1f}"
    return o+("Z" if closed else "")
def bez(P,n=60):
    out=[]
    for i in range(0,len(P)-1,3):
        a,b,c,d=map(np.array,P[i:i+4])
        for t in np.linspace(0,1,n,endpoint=False): out.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
    out.append(np.array(P[-1],float)); return np.array(out)
def ribbon(P,w,step=9):
    c=bez([np.array(x,float) for x in P]); d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]
    nrm=np.stack([-d[:,1],d[:,0]],1); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; s/=s[-1]
    ww=np.interp(s,[x for x,_ in w],[y for _,y in w])/2
    # adoucir la largeur
    k=np.ones(25)/25; ww=np.convolve(np.pad(ww,12,mode="edge"),k,"valid")
    L=c+nrm*ww[:,None]; R=c-nrm*ww[:,None]
    q=[tuple(x) for x in L[::step]]+[tuple(L[-1])]+[tuple(x) for x in R[::-1][::step]]+[tuple(R[0])]
    return cr(q)
if __name__=="__main__":
    for i,p in enumerate(isle): print(i,[round(v) for v in p],end=" ")
