from mark import *
NAVY,GOLD,SEA,PINK,LIME="#051F2F","#DE9623","#127A7F","#F0705F","#FBFAF6"
P=[tuple(p) for i,p in enumerate(isle) if i not in (7,8,9,10,11,12,38,36,20,3,26)]
P[[i for i,p in enumerate(P) if p==tuple(isle[37])][0]]=(330,14)
def soft(p,it=2):
    p=np.array(p,float); q=np.vstack([p,p[:1]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; t=np.linspace(0,L[-1],150,endpoint=False)
    r=np.stack([np.interp(t,L,q[:,k]) for k in(0,1)],1); w=np.exp(-np.arange(-6,7)**2/9); w/=w.sum()
    r=np.stack([np.convolve(np.r_[r[-6:,k],r[:,k],r[:6,k]],w,"valid") for k in(0,1)],1); return [tuple(x) for x in r[::2]]
BODY=cr(soft(P),t=1)
# le cou se fond dans l'ile : la base s'effile en aile, comme dans le logo actuel
NECK=ribbon([(352,196),(210,214),(40,190),(-50,100),(-130,20),(-128,-70),(-60,-150),(10,-232),(112,-270),(112,-372),(112,-470),(10,-496),(-46,-432)],
            [(0,0),(.08,34),(.2,86),(.32,104),(.45,84),(.62,62),(.82,54),(.93,58),(1,66)],step=6)
HEAD="M40 -486C-30 -500 -106 -470 -124 -408L-80 -366C-44 -356 -12 -374 4 -402C14 -420 32 -430 58 -430Z"
BEAK="M-127 -400C-147 -374 -155 -342 -150 -311L-109 -338C-103 -350 -95 -356 -82 -360Z"
TIP="M-149 -301C-146 -274 -137 -252 -124 -234C-107 -258 -101 -294 -105 -330Z"
LEG=ribbon([(286,470),(288,540),(284,560),(284,610),(284,660),(290,690),(288,800)],[(0,0),(.18,40),(.3,22),(.5,14),(.56,20),(.62,14),(1,13)],step=5)
FOOT="M226 806C250 792 268 788 290 788C306 788 318 794 328 806Z"
_n=0
def sym(neck=NAVY,isle=GOLD,sun=PINK,beak=GOLD,gap=LIME,vb="-190 -540 830 1380",wrap=True,legs=True):
    global _n; _n+=1
    g=f'<mask id="m{_n}" maskUnits="userSpaceOnUse" x="-300" y="-600" width="1100" height="1500"><rect x="-300" y="-600" width="1100" height="1500" fill="#fff"/><path d="{NECK}" fill="#000" stroke="#000" stroke-width="20" stroke-linejoin="round"/></mask><path d="{BODY}" fill="{isle}" mask="url(#m{_n})"/>'
    g+=f'<path d="{NECK}" fill="{neck}"/><path d="{HEAD}" fill="{neck}"/><path d="{BEAK}" fill="{beak}"/><path d="{TIP}" fill="{neck}"/>'
    if legs: g+=f'<path d="{LEG}" fill="{neck}"/><path d="{FOOT}" fill="{neck}"/>'
    if sun: g+=f'<circle cx="352" cy="-176" r="84" fill="{sun}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{g}</svg>' if wrap else g
def roundel(bg=NAVY,neck=LIME,sun=PINK,beak=GOLD,isle=GOLD):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="{bg}"/><g transform="translate(372 632) scale(1.0)">{sym(neck,isle,sun,beak,bg,wrap=False,legs=False)}</g></svg>'
if __name__=="__main__":
    a=sym(); b=sym(NAVY,NAVY,NAVY,NAVY,LIME); r=roundel(); d=sym(LIME,GOLD,PINK,GOLD,NAVY)
    h="<body style='margin:0;background:#fbfaf6;display:flex;align-items:end;gap:30px;padding:30px'>"+"".join(f"<div style='width:290px;background:{c}'>{v}</div>" for v,c in ((a,LIME),(b,LIME),(d,NAVY)))+"".join(f"<div style='width:{w}px;height:{w}px;border-radius:50%;overflow:hidden'>{r}</div>" for w in (170,48,24,16))
    open("sym.html","w").write(h)
