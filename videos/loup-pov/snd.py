import numpy as np,json,subprocess,random
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
import os;D=os.path.dirname(os.path.abspath(__file__))+'/';SR=48000;random.seed(3)
def rd(i,af='anull',ss=0,t=99):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',D+f'snd/{i}.wav','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;return np.frombuffer(r,'f4').copy()
os.makedirs(D+'audio/kit',exist_ok=True)
def wr(n,x,pan=0.,stereo=None):
    a=(pan+1)*np.pi/4;s=stereo if stereo is not None else np.stack([x*np.cos(a),x*np.sin(a)],1)*1.2
    wavfile.write(D+f'audio/kit/{n}.wav',SR,np.clip(s,-1,1).astype('f4'));return f'audio/kit/{n}.wav'
def onsets(x,gap,thr):
    w=int(.008*SR);e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same'))[::w//2];s=[];last=-1e9
    th=np.percentile(e,95)*thr
    for i in range(3,len(e)):
        t=i*(w//2)
        if e[i]>th and e[i-3]<e[i]*.7 and t-last>gap*SR:s.append(t);last=t
    return s
def slices(x,on,pre,ln,k):
    o=[]
    for t in on:
        a=max(0,t-int(pre*SR));y=x[a:a+int(ln*SR)].copy()
        if len(y)<int(ln*SR):continue
        f=int(.004*SR);y[:f]*=np.linspace(0,1,f);r=int(ln*.6*SR);y[-r:]*=np.linspace(1,0,r)**1.6;o.append(y/np.abs(y).max()*.7)
    return o[:k]
a=rd(216570,'highpass=f=60');b=rd(421022,'highpass=f=70');st=slices(a,onsets(a,.25,.6),.012,.26,14);st2=slices(b,onsets(b,.25,.6),.012,.26,16)
p=rd(238074,'highpass=f=250,lowpass=f=6500');pn=slices(p,onsets(p,.16,.55),.01,.2,24);print('pas',len(st),len(st2),'souffles',len(pn))
M=json.load(open(D+'motion.json'));F=24;cam=M['cam'];cues=[]
SF=[wr(f'pas_{i}',y,(-1)**i*.12) for i,y in enumerate(st)];
PF=[wr(f'souffle_{i}',y,0) for i,y in enumerate(pn)]
H=[(f-1)/F for f in M['hero_hits']];per=np.diff(H+[H[-1]+.46])
for i,(t,d) in enumerate(zip(H,per)):
    for off,g in((0,-6),(.13,-8.5),(.47,-7),(.60,-9)):
        u=t+(off+.17)*d
        if u<13.6:cues.append(dict(t=round(u,3),file=random.choice(SF),db=g+random.uniform(-1.5,1),tag='land',note='patte'))
    if i<len(H)-1:cues.append(dict(t=round(t+.3*d,3),file=PF[i%len(PF)],db=-13+random.uniform(-1.5,1.5),tag='move',note='souffle'))
# meute : gain et panoramique d'après la position réelle par rapport à la caméra
n=0
for f,x,y,sp,k in M['hits']:
    if k<.9:continue
    c=cam[int(f)+1];dx,dy=x-c[0],y-c[1];r=float(np.hypot(dx,dy))
    if r>11 or n>230:continue
    g=-8-20*np.log10(max(1,r)/1.2);cues.append(dict(t=round((f-1)/F,3),file=wr(f'meute_{n}',random.choice(st2),float(np.clip(dx/r*.85,-.85,.85))),db=float(g),tag='land',note='meute'));n+=1
print('meute',n)
# fonds et hurlements
L=int(15.5*SR)
def loop(x):
    f=int(.5*SR);o=np.zeros(L+len(x));i=0
    while i<L:
        y=x.copy();y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);o[i:i+len(y)]+=y;i+=len(y)-f
    return o[:L]
wl=loop(rd(333900));wr_=np.roll(wl,int(5.3*SR));T=np.arange(L)/SR
sw=np.interp(T,[0,4.8,6.5,9,12,14,15.5],[.7,.75,1.35,1.15,1,.9,.0]);w=np.stack([wl,wr_],1)*sw[:,None];w=w/np.abs(w).max()*.5;cues.append(dict(t=0,file=wr('vent',None,stereo=w),db=-3,tag='move',note='vent'))
def howl(n,i,ss,ln,pan,far,t,db):
    x=rd(i,f'highpass=f=180,lowpass=f={2600 if far else 6000}',ss,ln);f=int(.05*SR);x[:f]*=np.linspace(0,1,f);g=min(len(x),int(.5*SR));x[-g:]*=np.linspace(1,0,g);x/=np.abs(x).max()
    o=np.concatenate([x*(.45 if far else .8),np.zeros(int(2.6*SR))]);e=o.copy();s=np.stack([e,e],1)
    a=(pan+1)*np.pi/4;s*=np.array([np.cos(a),np.sin(a)])*1.2
    rng=np.random.default_rng(1);ir=rng.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None];ir[:int(.06*SR)]=0
    from scipy.signal import fftconvolve
    ir=sosfilt(butter(2,1800,fs=SR,output='sos'),ir,0)
    for c in(0,1):
        q=fftconvolve(o,ir[:,c])[:len(o)];s[:,c]+=q/np.abs(q).max()*(.4 if far else .28)
    s=s/np.abs(s).max()*.7;cues.append(dict(t=t,file=wr(n,None,stereo=s),db=db,tag='appear',note=n))
howl('hurlement_loin',398430,.75,5.5,.25,True,2.6,-9)
howl('hurlement_meute',378334,.2,6.2,-.2,True,6.6,-8)
howl('hurlement_final',220105,1.7,6.,.1,False,11.1,-11)
json.dump(sorted(cues,key=lambda c:c['t']),open(D+'audio/cues.json','w'),indent=0);print(len(cues),'repères')
