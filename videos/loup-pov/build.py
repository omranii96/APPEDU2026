"""POV loup : relief, forêt, meute, caméra, neige. -> scene.blend + motion.json"""
import bpy,math,json,random,numpy as np
from mathutils import Vector,Matrix,Euler,Quaternion,noise
import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
FPS=24;NF=336
bpy.ops.wm.open_mainfile(filepath=D+'wolves.blend')
S=bpy.context.scene;C=S.collection;rng=random.Random(4);nr=np.random.default_rng(4)
S.render.fps=FPS;S.frame_start=1;S.frame_end=NF
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
# ---------- relief et trajectoire
def h(x,y):
    z=9.5*ss(-12,46,y)-17*ss(47,112,y)-3*ss(100,260,y)
    z-=.0035*x*x*ss(-20,30,y)*(1-ss(60,100,y)); z+=.012*max(0,abs(x)-22)**1.55*ss(55,110,y)
    z+=.55*noise.noise(Vector((x/11,y/11,1.3)))+.13*noise.noise(Vector((x/2.7,y/2.7,7)))
    return z
px=lambda y:2.6*math.sin(y/17)*ss(-5,15,y)
def vel(t):return 7.6+2.6*ss(5.2,7.2,t)-1.6*ss(9,11.5,t)
T=lambda f:(f-1)/FPS
SUB=8;ys={};y=0.
_Y=[0.]
for i in range((NF+30)*SUB):_Y.append(_Y[-1]+vel(i/SUB/FPS)/FPS/SUB)
def hy(f):
    i=max(0.,(f-1)*SUB);k=int(i);return _Y[k]+(_Y[k+1]-_Y[k])*(i-k) if i>=0 else 0
STRIDE=4.0
# ---------- ciel / brume partagés
SUN=Vector((.28,1,.17)).normalized()
def group_sky():
    g=bpy.data.node_groups.new('SKY','ShaderNodeTree');g.interface.new_socket('Dir',in_out='INPUT',socket_type='NodeSocketVector');g.interface.new_socket('Color',in_out='OUTPUT',socket_type='NodeSocketColor')
    N=g.nodes.new;L=g.links.new;i=N('NodeGroupInput');o=N('NodeGroupOutput')
    nz=N('ShaderNodeVectorMath');nz.operation='NORMALIZE';L(i.outputs[0],nz.inputs[0])
    sp=N('ShaderNodeSeparateXYZ');L(nz.outputs[0],sp.inputs[0])
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.50,.56,.66,1);e[1].position=.55;e[1].color=(.17,.24,.37,1);L(sp.outputs[2],r.inputs[0])
    d=N('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(nz.outputs[0],d.inputs[0]);d.inputs[1].default_value=SUN
    c=N('ShaderNodeClamp');L(d.outputs['Value'],c.inputs[0]);last=r.outputs[0]
    for pw,col in((5,(.30,.17,.09,1)),(60,(.75,.45,.24,1)),(900,(1.6,1.15,.75,1))):
        p=N('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=pw;L(c.outputs[0],p.inputs[0])
        m=N('ShaderNodeMix');m.data_type='RGBA';m.blend_type='ADD';L(p.outputs[0],m.inputs['Factor']);ii=[s for s in m.inputs if s.type=='RGBA'];L(last,ii[0]);ii[1].default_value=col;last=[s for s in m.outputs if s.type=='RGBA'][0]
    L(last,o.inputs[0]);return g
SKY=group_sky()
def add_fog(m,Lf=95.,cap=.985):
    n=m.node_tree;N=n.nodes.new;L=n.links.new;out=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL');src=out.inputs[0].links[0].from_socket
    ge=N('ShaderNodeNewGeometry');inv=N('ShaderNodeVectorMath');inv.operation='SCALE';inv.inputs['Scale'].default_value=-1;L(ge.outputs['Incoming'],inv.inputs[0])
    s=N('ShaderNodeGroup');s.node_tree=SKY;L(inv.outputs[0],s.inputs[0]);em=N('ShaderNodeEmission');L(s.outputs[0],em.inputs[0])
    cd=N('ShaderNodeCameraData');a=N('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-1/Lf;L(cd.outputs['View Distance'],a.inputs[0])
    b=N('ShaderNodeMath');b.operation='EXPONENT';L(a.outputs[0],b.inputs[0]);c=N('ShaderNodeMath');c.operation='SUBTRACT';c.inputs[0].default_value=1;L(b.outputs[0],c.inputs[1])
    k=N('ShaderNodeMath');k.operation='MINIMUM';k.inputs[1].default_value=cap;L(c.outputs[0],k.inputs[0])
    lp=N('ShaderNodeLightPath');q=N('ShaderNodeMath');q.operation='MULTIPLY';L(k.outputs[0],q.inputs[0]);L(lp.outputs['Is Camera Ray'],q.inputs[1])
    mx=N('ShaderNodeMixShader');L(q.outputs[0],mx.inputs[0]);L(src,mx.inputs[1]);L(em.outputs[0],mx.inputs[2]);L(mx.outputs[0],out.inputs[0])
w=bpy.data.worlds.new('W');S.world=w;w.use_nodes=True;n=w.node_tree;tc=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeGroup');s.node_tree=SKY
bg=next(x for x in n.nodes if x.type=='BACKGROUND');n.links.new(tc.outputs['Generated'],s.inputs[0]);n.links.new(s.outputs[0],bg.inputs[0])
sun=bpy.data.objects.new('Sun',bpy.data.lights.new('Sun','SUN'));C.objects.link(sun);sun.data.energy=2.6;sun.data.color=(1,.78,.56);sun.data.angle=math.radians(5);sun.rotation_euler=(SUN+Vector((0,0,.14))).to_track_quat('Z','Y').to_euler()
# ---------- matières
def mat(name,col,rough):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.25;return m,b
snow,b=mat('Snow',(.80,.85,.93),.6);n=snow.node_tree;N=n.nodes.new;L=n.links.new
geo=N('ShaderNodeNewGeometry');prev=None
for sc,st,ds in((1.6,.55,.10),(9,.5,.022),(70,.35,.003)):
    t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=3;L(geo.outputs['Position'],t.inputs['Vector'])
    u=N('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=ds;L(t.outputs[0],u.inputs['Height'])
    if prev:L(prev.outputs[0],u.inputs['Normal'])
    prev=u
L(prev.outputs[0],b.inputs['Normal']);add_fog(snow)
fir,b=mat('Fir',(.018,.034,.022),.75);n=fir.node_tree;N=n.nodes.new;L=n.links.new
geo=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(geo.outputs['True Normal'],sp.inputs[0]);ab=N('ShaderNodeMath');ab.operation='ABSOLUTE';L(sp.outputs[2],ab.inputs[0])
t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=3.2;tc=N('ShaderNodeTexCoord');L(tc.outputs['Object'],t.inputs['Vector']);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';L(ab.outputs[0],mu.inputs[0]);L(t.outputs[0],mu.inputs[1])
r=N('ShaderNodeMapRange');r.inputs[1].default_value=.36;r.inputs[2].default_value=.52;L(mu.outputs[0],r.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';ii=[q for q in mx.inputs if q.type=='RGBA'];L(r.outputs[0],mx.inputs['Factor']);ii[0].default_value=(.018,.034,.022,1);ii[1].default_value=(.78,.83,.92,1);L([q for q in mx.outputs if q.type=='RGBA'][0],b.inputs['Base Color']);add_fog(fir)
bark,b=mat('Bark',(.035,.026,.02),.9);add_fog(bark)
mont,b=mat('Mont',(.42,.48,.58),.9);add_fog(mont,260,.90)
flake,b=mat('Flake',(.93,.95,1),.5);b.inputs['Emission Color'].default_value=(.75,.82,.95,1);b.inputs['Emission Strength'].default_value=.75;add_fog(flake,75)
# ---------- terrain
def grid(name,xs,ys,mt,f):
    X,Y=np.meshgrid(xs,ys);V=np.array([(a,c,f(a,c)) for a,c in zip(X.ravel(),Y.ravel())]);nx=len(xs)
    i=np.arange(len(ys)-1)[:,None]*nx+np.arange(nx-1)[None];F=np.stack([i,i+1,i+nx+1,i+nx],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name);me.from_pydata(V.tolist(),[],F.tolist());me.shade_smooth();me.materials.append(mt);o=bpy.data.objects.new(name,me);C.objects.link(o);return o
fine=np.arange(-11,11.01,.28);xs=np.concatenate([-np.geomspace(150,11.6,40),fine,np.geomspace(11.6,150,40)])
grid('Terrain',xs,np.concatenate([np.arange(-12,150,.32),np.geomspace(150,420,60)]),snow,h)
def ridge(x,y):
    d=(y-470)/60;return -25+(60+75*(.5+.5*noise.noise(Vector((x/160,3.3,0))))+26*noise.noise(Vector((x/45,y/60,2)))+9*noise.noise(Vector((x/14,y/20,5))))*math.exp(-d*d)
grid('Monts',np.linspace(-900,900,260),np.linspace(390,560,26),mont,ridge)
# ---------- sapins
def firtree(seed,H):
    r=random.Random(seed);V=[];F=[];MI=[]
    def tri(*p):
        k=len(V);V.extend(p);F.append((k,k+1,k+2));MI.append(0)
    z=H*.10
    while z<H*.985:
        q=(z/H);Lb=(H*.235)*(1-q)**.8+.10;nb=r.randint(6,9);a0=r.random()*6.3
        for k in range(nb):
            a=a0+k*6.283/nb+r.uniform(-.25,.25);l=Lb*r.uniform(.72,1.12);d=Vector((math.cos(a),math.sin(a),0));sd=Vector((-d.y,d.x,0));z0=z+r.uniform(-.1,.1)
            at=lambda u:d*(l*u)+Vector((0,0,z0+.10*l*u-.52*l*u*u))
            m=max(6,int(l/.075))
            for j in range(m):
                u=(j+.6)/m;p=at(u);p2=at(min(1,u+.06));tw=(.10+.30*l*(1-u)**.75)*r.uniform(.7,1.15)
                for s_ in(-1,1):
                    e=p+(sd*s_*.8+d*.6)*tw+Vector((0,0,-.22*tw+r.uniform(-.05,.03)));wd=.045+.02*r.random()
                    tri(p-d*wd,p+d*wd+Vector((0,0,.012)),e)
                    mid=p.lerp(e,.55);tri(mid,mid+d*wd*1.4,mid+(d*.9+sd*s_*.35)*tw*.45+Vector((0,0,-.05)))
        z+=H*.030*(1.25-.6*q)+.03
    k=len(V)
    for i in range(8):V.append(Vector((math.cos(i*.785)*H*.017,math.sin(i*.785)*H*.017,-.6)))
    V.append(Vector((0,0,H)))
    for i in range(8):F.append((k+i,k+(i+1)%8,k+8));MI.append(1)
    me=bpy.data.meshes.new('fir%d'%seed);me.from_pydata([tuple(v) for v in V],[],F);me.materials.append(fir);me.materials.append(bark);me.polygons.foreach_set('material_index',MI);print('sapin',len(F));return me
TR=[firtree(i,H) for i,H in enumerate((8.,10.5,6.,13.))]
col=bpy.data.collections.new('Foret');C.children.link(col);pts=[];tries=0
while len(pts)<430 and tries<20000:
    tries+=1;y=rng.uniform(-8,235);x=rng.choice((-1,1))*(2.1+abs(rng.gauss(0,1))*17)+px(y);dx=abs(x-px(y))
    if 42<y<150 and dx<(8.5+4*rng.random()):continue
    if 36<y<60 and rng.random()<.75:continue
    if y>90 and rng.random()<.45 and dx<30:continue
    if any((x-a)**2+(y-b)**2<(1.7 if dx<12 else 2.6)**2 for a,b in pts):continue
    pts.append((x,y));o=bpy.data.objects.new('F',TR[rng.choice((0,0,1,1,2,3))]);k=rng.uniform(.75,1.2)
    o.location=(x,y,h(x,y)-.15);o.rotation_euler=(rng.uniform(-.04,.04),rng.uniform(-.04,.04),rng.random()*6.3);o.scale=(k,)*3;col.objects.link(o)
print('arbres',len(pts))
# ---------- meute
arm0=bpy.data.objects['WB_arm'];kids=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==arm0];act=bpy.data.actions['WB_run']
src=act.layers[0].strips[0].channelbags[0].fcurves;SRC=[(fc.data_path,fc.array_index,[fc.evaluate(i/4) for i in range(65)]) for fc in src]
base=arm0.matrix_basis.copy()
for m in {m for o in kids for m in o.data.materials if m}: add_fog(m)
def samp(a,p):
    p=(p%1)*64;i=int(p);return a[i]+(a[i+1]-a[i])*(p-i)
hs=bpy.data.particles['WB_hair'];far=hs.copy();far.name='WB_hair_far';far.rendered_child_count=4;far.radius_scale=.0032;far.render_step=2;far.count=3500
#   nom, dx, dy final, retard, teinte, taille, regard
PACK=[('L1',-1.05,1.3,0,(1.35,1.38,1.45),1.0,1),('R1',1.25,1.75,.3,(.42,.43,.47),1.05,0),('L2',-.55,3.6,.5,(2.3,2.25,2.1),.97,0),('R2',2.3,3.9,-.2,(1.15,1.0,.86),1.0,0),
      ('Alpha',.6,6.2,.6,(.75,.78,.85),1.1,0),('L3',-3.0,2.9,-.4,(.9,.85,.8),.95,0),('R3',4.0,2.6,.8,(1.7,1.7,1.75),.92,0),('L4',-2.2,7.0,.2,(.6,.58,.58),1.0,0)]
bones=arm0.data.bones;up=(base.to_3x3().inverted()@Vector((0,0,1))).normalized()
def turnq(bn,ang):
    B=bones[bn].matrix_local.to_quaternion();return B.inverted()@Quaternion(up,ang)@B
hits=[];track={}
def bake(tag,arm,phase,look=None):
    ac=bpy.data.actions.new(tag+'_bake');sl=ac.slots.new('OBJECT',tag);cb=ac.layers.new('l').strips.new(type='KEYFRAME').channelbag(sl,ensure=True)
    fr=np.arange(-1,NF+3);ph=[phase(f) for f in fr];vals={(p,i):[samp(a,q) for q in ph] for p,i,a in SRC}
    if look:
        for bn in('Hals_013_21','Kopf_002_014_20'):
            p='pose.bones["%s"].rotation_quaternion'%bn
            if (p,0) in vals:
                for k,f in enumerate(fr):
                    q=turnq(bn,look(f))@Quaternion([vals[(p,j)][k] for j in range(4)])
                    for j in range(4):vals[(p,j)][k]=q[j]
    for (p,i),v in vals.items():
        fc=cb.fcurves.new(p,index=i);fc.keyframe_points.add(len(fr));fc.keyframe_points.foreach_set('co',np.column_stack([fr,v]).ravel().astype('f'));fc.keyframe_points.foreach_set('interpolation',[1]*len(fr))
    if not arm.animation_data:arm.animation_data_create()
    arm.animation_data.action=ac;arm.animation_data.action_slot=sl
def keyobj(o,rows):
    ac=bpy.data.actions.new(o.name+'_mv');sl=ac.slots.new('OBJECT',o.name);cb=ac.layers.new('l').strips.new(type='KEYFRAME').channelbag(sl,ensure=True);fr=np.arange(-1,NF+3)
    for p,off in(('location',0),('rotation_euler',3)):
        for i in range(3):
            fc=cb.fcurves.new(p,index=i);fc.keyframe_points.add(len(fr));fc.keyframe_points.foreach_set('co',np.column_stack([fr,[r[off+i] for r in rows]]).ravel().astype('f'));fc.keyframe_points.foreach_set('interpolation',[1]*len(fr))
    o.animation_data_create();o.animation_data.action=ac;o.animation_data.action_slot=sl
FR=range(-1,NF+3)
def placed(yf,xf,sc=1,sink=.045):
    rows=[]
    for f in FR:
        y=yf(f);x=xf(f);y2=yf(f+1);x2=xf(f+1);yaw=-math.atan2(x2-x,max(.01,y2-y));p=math.atan2(h(x,y+.45)-h(x,y-.45),.9);ro=math.atan2(h(x+.2,y)-h(x-.2,y),.4)*.4
        rows.append((x,y,(h(x,y+.4)+h(x,y-.4))/2-sink,p,-ro,yaw))
    return rows
for nm,dx,dy,lag,tint,sc,lk in PACK:
    join=lambda f,lag=lag:ss(3.6+lag*.3,11.2+lag,T(f))
    yf=lambda f,dy=dy,join=join,lag=lag:hy(f)+dy+31*(1-join(f))+.35*math.sin(T(f)*1.1+lag*5)
    xf=lambda f,dx=dx,yf=yf,lag=lag:px(yf(f))+dx+.18*math.sin(T(f)*1.7+lag*9)
    dist=[0]
    for f in range(-1,NF+3):dist.append(dist[-1]+(yf(f+1)-yf(f)))
    ph=lambda f,dist=dist,lag=lag,sc=sc:dist[int(f)+1]/(STRIDE*sc)+lag*1.7
    root=bpy.data.objects.new(nm,None);C.objects.link(root);root.scale=(sc,)*3;arm=arm0.copy();arm.animation_data_clear();C.objects.link(arm);arm.parent=root;arm.matrix_basis=base
    for o in kids:
        c=o.copy();C.objects.link(c);c.parent=arm;c.color=(*tint,1)
        for md in c.modifiers:
            if md.type=='ARMATURE':md.object=arm
        for ps in c.particle_systems:
            ps.seed=len(track)*7
            
            if nm not in('L1','R1'):ps.settings=far;c.cycles.use_deform_motion=False
        for ff,hid in((0,True),(118,False)):c.hide_render=hid;c.keyframe_insert('hide_render',frame=ff)
    look=(lambda f:.60*ss(10.6,11.1,T(f))*(1-ss(12.3,12.9,T(f)))*-1) if lk else None
    bake(nm,arm,ph,look);rows=placed(yf,xf);keyobj(root,rows);track[nm]=[[r[0],r[1],r[2]] for r in rows]
    for f in range(1,NF):
        for off,back in((.0,.45),(.45,-.35)):
            if math.floor(ph(f)+off)!=math.floor(ph(f-1)+off):hits.append((f,xf(f),yf(f)+back,yf(f+1)-yf(f),1.))
# ---------- héros : pattes avant + museau + caméra
hph=lambda f:hy(f)/STRIDE
HF=[f for f in range(1,NF) if math.floor(hph(f))!=math.floor(hph(f-1))]
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));C.objects.link(cam);S.camera=cam;cam.data.lens=19;cam.data.clip_start=.02;cam.data.clip_end=2000;cam.rotation_mode='XYZ'
cam.data.dof.use_dof=False
rows=[];n1=lambda t,s:noise.noise(Vector((t,s,0)))
rr=[]
for f in FR:
    y=hy(f) if f>=1 else hy(1)-(1-f)*vel(0)/FPS;t=T(f);x=px(y);q=hph(f)*6.2832
    gz=h(x,y);sl=math.atan2(sum(h(px(y+a),y+a) for a in(3,5,7))/3-gz,5)
    bob=.062*math.sin(q+.6)+.018*math.sin(2*q);yaw=-math.atan2(px(y+4)-x,4)
    look=-.10*ss(6.2,7.4,t)*(1-ss(8.6,9.8,t))+.34*ss(10.3,11.0,t)*(1-ss(12.2,13.0,t))
    rr.append((x+.02*math.sin(q/1+1),y,gz+.80+bob,math.radians(90-9)+sl*.72-.035*math.sin(q+1.2)+.012*n1(t*3,1),.022*math.sin(q*.5+.4)+.03*n1(t*1.3,5),yaw+look*1.0+.035*n1(t*.9,9)))
    rows.append((x,y,gz,sl,yaw))
keyobj(cam,rr)
def carve(name,keep,srcobj,rest):
    o=srcobj.copy();o.data=srcobj.data.copy();o.name=name;C.objects.link(o);o.modifiers.clear();return o
body=next(o for o in kids if o.particle_systems)
def rehair(o,name,count,length,radius,kids_n,align,step=2):
    while o.particle_systems:
        o.modifiers.remove(next(m for m in o.modifiers if m.type=='PARTICLE_SYSTEM'))
    for q in S.objects:q.select_set(False)
    o.hide_viewport=False;bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.particle_system_add();ps=o.particle_systems[0];s=ps.settings;s.name=name
    k=length;s.type='HAIR';s.count=count;s.hair_length=k;s.hair_step=4;s.use_advanced_hair=True;s.emit_from='FACE';s.use_emit_random=True;s.use_even_distribution=True;s.normal_factor=.3*k;s.object_align_factor=tuple(a*k for a in align)
    s.child_type='INTERPOLATED';s.rendered_child_count=kids_n;s.child_percent=0;s.clump_factor=.35;s.roughness_endpoint=.08*k;s.roughness_2=.06*k;s.root_radius=1;s.tip_radius=.1;s.radius_scale=radius;s.material_slot=o.data.materials[-1].name;s.render_step=step
    if any(g.name=='FURDEN' for g in o.vertex_groups):ps.vertex_group_density='FURDEN'
    print(name,'ok',len(ps.particles))
def subset(o,keepv):
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in keepv],context='VERTS');bm.to_mesh(o.data);bm.free()
gi={g.index:g.name for g in body.vertex_groups}
def domin(o,names,th=.5):
    gi={g.index:g.name for g in o.vertex_groups};return {v.index for v in o.data.vertices if sum(g.weight for g in v.groups if any(k in gi[g.group] for k in names))>th}
print(sorted(set(gi.values())))
import bmesh
pm,_=mat('PeauPatte',(.012,.010,.009),.85);add_fog(pm)
pf=bpy.data.materials.new('PoilPatte');pf.use_nodes=True;pn=pf.node_tree;pn.nodes.clear();ph_=pn.nodes.new('ShaderNodeBsdfHairPrincipled');po=pn.nodes.new('ShaderNodeOutputMaterial');ph_.parametrization='COLOR'
hi0=pn.nodes.new('ShaderNodeHairInfo');cr=pn.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.014,.012,.011,1);cr.color_ramp.elements[1].color=(.13,.115,.10,1);pn.links.new(hi0.outputs['Random'],cr.inputs[0]);pn.links.new(cr.outputs[0],ph_.inputs['Color']);pn.links.new(ph_.outputs[0],po.inputs[0]);ph_.inputs['Roughness'].default_value=.45
grf,gb=mat('Griffe',(.02,.017,.015),.35)
def ell(bm,c,r,rot=0):
    g=bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=14,radius=1)
    M=Matrix.Translation(c)@Matrix.Rotation(rot,4,'X')@Matrix.Diagonal((*r,1));bmesh.ops.transform(bm,matrix=M,verts=g['verts'])
LEN=.50
def limb(side):
    bm=bmesh.new()
    for k in range(26):
        u=k/25;r_=.050*(1-u)**1.2+.027+.006*math.exp(-((u-.82)/.06)**2);ell(bm,Vector((0,u*(LEN-.05),.012*math.sin(u*3.1))),(r_,.034,r_*1.08))
    ell(bm,Vector((0,LEN-.015,-.004)),(.040,.050,.028))
    toes=((-.030,.022,-.004),(-.011,.042,.002),(.011,.042,.002),(.030,.022,-.004))
    for x,y,z in toes:ell(bm,Vector((x,LEN+y,z-.004)),(.0150,.030,.0175),-.25)
    me=bpy.data.meshes.new('Patte');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('HeroPatte'+side,me);C.objects.link(o)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.0045;s=o.modifiers.new('s','SMOOTH');s.iterations=5
    bpy.context.view_layer.update();me2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me2;me2.shade_smooth();me2.materials.clear();me2.materials.append(pm);me2.materials.append(pf)
    v=o.vertex_groups.new(name='FURLEN')
    for q in me2.vertices:v.add([q.index],max(.38,min(1,1.2-q.co.y/LEN*.85)),'REPLACE')
    rehair(o,'PattePoils'+side,11000,.019,.00034,12,(0,.35,.0));o.particle_systems[0].settings.material_slot='PoilPatte';o.particle_systems[0].vertex_group_length='FURLEN'
    for x,y,z in toes:
        bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=.0042,radius2=.0004,depth=.024);g=bpy.context.object;g.data.materials.append(grf);g.data.shade_smooth();g.parent=o;g.location=(x,LEN+y+.034,z-.004);g.rotation_euler=(math.radians(-108),0,0);g.name='HeroGriffe'
    return o
hr=bpy.data.objects.new('Hero',None);C.objects.link(hr)
keyobj(hr,[(q[0],q[1],q[2]-.5*(q[2]-(g[2]+.80)),g[3]*.72,0,g[4]) for q,g in zip(rr,rows)])
def swing(p):
    p%=1            # extension rapide, bref maintien, appui, retour sous le corps
    if p<.26:return 108-94*ss(0,.26,p)
    if p<.50:return 14-6*ss(.26,.50,p)
    if p<.70:return 8+88*ss(.50,.72,p)
    return 96+12*ss(.70,1,p)
for sd,sx,dph in(('G',-1,.0),('D',1,.13)):
    o=limb(sd);o.parent=hr;o.scale=(.74,1,.80)
    keyobj(o,[(sx*.135,.17,-.245,math.radians(-swing(hph(f)+.30-dph)),0,sx*-.02) for f in FR])
# museau : tête au repos, fixée à la caméra avec un léger retard
arm0.data.pose_position='REST';bpy.context.view_layer.update()
eye=sum(((arm0.matrix_world@arm0.pose.bones[b].head) for b in arm0.pose.bones.keys() if b.lower().startswith(('aug_l_07','aug_r_06'))),Vector())/2
mz=bpy.data.objects.new('Museau',None);C.objects.link(mz);mz.parent=cam
for o in kids:
    if 'claw' in o.name.lower() or 'Teeth' in o.name:continue
    if 'Fur' in o.name:continue
    M=o.matrix_world.copy();kv={v.index for v in o.data.vertices if (M@v.co).y>eye.y+.015 and (M@v.co).z>eye.z-.30}
    if not kv or 'Eyes' in o.name:continue
    c=o.copy();c.data=o.data.copy();C.objects.link(c);c.name='HeroMuseau';subset(c,kv);c.data.transform(Matrix.Translation(-eye)@M);c.modifiers.remove(next(m for m in c.modifiers if m.type=='ARMATURE')) if any(m.type=='ARMATURE' for m in c.modifiers) else None
    c.parent=mz;c.matrix_parent_inverse=Matrix();c.matrix_basis=Matrix();c.color=(1,1,1,1)
    print('museau',len(c.data.vertices),[round(v,3) for v in (max(p.co.y for p in c.data.vertices),min(p.co.z for p in c.data.vertices),max(p.co.z for p in c.data.vertices))],[m.type for m in c.modifiers])
    sb=c.modifiers.new('ss','SUBSURF');sb.levels=sb.render_levels=2;c.data.shade_smooth()
    c.vertex_groups.remove(c.vertex_groups['FURDEN'])
    tip=max((p.co for p in c.data.vertices),key=lambda q:q.y).copy();print('museau bout',tip[:])
    rehair(c,'MuseauPoils',9000,.0065,.00026,12,(0,-1.5,.1))
    sk,_=mat('PeauMuseau',(.02,.017,.015),.8);c.data.materials[0]=sk
    fm=c.data.materials['WB_fur'].copy();fm.name='PoilMuseau';mr_=next(n for n in fm.node_tree.nodes if n.type=='MAP_RANGE');mr_.inputs[3].default_value=.35;mr_.inputs[4].default_value=1.5
    hi_=next(n for n in fm.node_tree.nodes if n.type=='HAIR_INFO');rv=fm.node_tree.nodes.new('ShaderNodeMath');rv.operation='MULTIPLY_ADD';rv.inputs[1].default_value=.9;rv.inputs[2].default_value=.45;fm.node_tree.links.new(hi_.outputs['Random'],rv.inputs[0])
    vs=next(n for n in fm.node_tree.nodes if n.type=='VECT_MATH' and n.operation=='SCALE' and n.inputs['Scale'].is_linked and n.inputs['Scale'].links[0].from_node==mr_)
    mm=fm.node_tree.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';fm.node_tree.links.new(mr_.outputs[0],mm.inputs[0]);fm.node_tree.links.new(rv.outputs[0],mm.inputs[1]);fm.node_tree.links.new(mm.outputs[0],vs.inputs['Scale'])
    c.data.materials[[m.name for m in c.data.materials].index('WB_fur')]=fm;c.particle_systems[0].settings.material_slot='PoilMuseau';c.color=(.95,.97,1.02,1)
truffe,tb=mat('Truffe',(.012,.011,.012),.32);tb.inputs['Specular IOR Level'].default_value=.6
tn=truffe.node_tree;tx=tn.nodes.new('ShaderNodeTexVoronoi');tx.inputs['Scale'].default_value=420;tu=tn.nodes.new('ShaderNodeBump');tu.inputs['Strength'].default_value=.25;tu.inputs['Distance'].default_value=.0006;tn.links.new(tx.outputs[0],tu.inputs['Height']);tn.links.new(tu.outputs[0],tb.inputs['Normal'])
import bmesh
bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=1)
for v in bm.verts:
    v.co=Vector((v.co.x*.0102*(1+.15*v.co.z),v.co.y*.010,v.co.z*.0082))
nm_=bpy.data.meshes.new('Truffe');bm.to_mesh(nm_);nm_.shade_smooth();nm_.materials.append(truffe);no=bpy.data.objects.new('HeroTruffe',nm_);C.objects.link(no);no.parent=mz;no.location=tip+Vector((0,-.004,.0035))
mz.location=(0,-.036,.0);mz.rotation_euler=(math.radians(-90+24),0,0)
mr=[(.0015*math.sin(hph(f)*6.283),-.036+.003*math.sin(hph(f)*6.283-.5),0,math.radians(-66)+.028*math.sin(hph(f)*6.283-.9),.02*math.sin(hph(f)*3.14),0) for f in FR];keyobj(mz,mr)
arm0.data.pose_position='POSE'
for o in kids+[arm0]:o.hide_render=True;o.hide_viewport=True
# ---------- neige : gerbes des foulées
P0=[];V0=[];B=[];R=[]
for f in HF: hits.append((f,px(hy(f)+.5),hy(f)+.35,hy(f+1)-hy(f),.35))
for f,x,y,sp,k in hits:
    z=h(x,y)
    for _ in range(int(260*k)):
        big=rng.random()<.16;a=rng.uniform(0,6.3);e=rng.uniform(.3,1.3)*(1.0 if big else 1.25)
        P0.append((x+rng.gauss(0,.13),y+rng.gauss(0,.16),z+.02));V0.append((math.cos(a)*e*.75,-.6*e+math.sin(a)*e*.7+sp*FPS*.16,rng.uniform(.6,2.7)*(1 if big else .85)));B.append(f+rng.uniform(-.6,2));R.append(rng.uniform(.005,.014) if big else rng.uniform(.0015,.0045))
def ptmesh(name,P,**at):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in P],[],[])
    for k,(ty,v) in at.items():
        a=me.attributes.new(k,ty,'POINT');a.data.foreach_set('vector' if ty=='FLOAT_VECTOR' else 'value',np.array(v,'f').ravel())
    o=bpy.data.objects.new(name,me);C.objects.link(o);return o
class G:
    def __init__(s,name,o,mt):
        s.g=bpy.data.node_groups.new(name,'GeometryNodeTree');s.g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');s.g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
        s.i=s.N('NodeGroupInput');s.o=s.N('NodeGroupOutput');s.mt=mt;m=o.modifiers.new('gn','NODES');m.node_group=s.g
    def N(s,t,**k):
        n=s.g.nodes.new(t)
        for a,b in k.items():setattr(n,a,b)
        return n
    def L(s,a,b):s.g.links.new(a,b)
    def attr(s,n,ty):x=s.N('GeometryNodeInputNamedAttribute',data_type=ty);x.inputs[0].default_value=n;return x.outputs[0]
    def m(s,op,a,b=None):
        x=s.N('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:s.L(v,x.inputs[i])
        return x.outputs[0]
    def v(s,op,a,b=None,scale=None,c=None):
        x=s.N('ShaderNodeVectorMath',operation=op)
        for i,q in enumerate((a,b,c)):
            if q is None:continue
            if isinstance(q,(tuple,Vector)):x.inputs[i].default_value=q
            else:s.L(q,x.inputs[i])
        if scale is not None:
            if isinstance(scale,(int,float)):x.inputs['Scale'].default_value=scale
            else:s.L(scale,x.inputs['Scale'])
        return x.outputs[0]
    def finish(s,pos,rad,dele=None):
        sp=s.N('GeometryNodeSetPosition');s.L(s.i.outputs[0],sp.inputs[0]);s.L(pos,sp.inputs['Position']);out=sp.outputs[0]
        if dele is not None:d=s.N('GeometryNodeDeleteGeometry');s.L(out,d.inputs[0]);s.L(dele,d.inputs[1]);out=d.outputs[0]
        p=s.N('GeometryNodeMeshToPoints');s.L(out,p.inputs[0]);s.L(rad,p.inputs['Radius']);q=s.N('GeometryNodeSetMaterial');q.inputs['Material'].default_value=s.mt;s.L(p.outputs[0],q.inputs[0]);s.L(q.outputs[0],s.o.inputs[0])
sp=ptmesh('Gerbes',P0,v0=('FLOAT_VECTOR',V0),b=('FLOAT',B),r=('FLOAT',R));g=G('Gerbes',sp,flake)
tm=g.N('GeometryNodeInputSceneTime').outputs['Seconds'];fr=g.N('GeometryNodeInputSceneTime').outputs['Frame'];t=g.m('DIVIDE',g.m('SUBTRACT',fr,g.attr('b','FLOAT')),FPS)
dr=g.m('DIVIDE',g.m('SUBTRACT',1,g.m('EXPONENT',g.m('MULTIPLY',t,-1.6))),1.6);pos=g.v('ADD',g.N('GeometryNodeInputPosition').outputs[0],g.v('SCALE',g.attr('v0','FLOAT_VECTOR'),scale=dr))
cx=g.N('ShaderNodeCombineXYZ');g.L(g.m('MULTIPLY',g.m('MULTIPLY',t,t),-3.0),cx.inputs[2]);pos=g.v('ADD',pos,cx.outputs[0])
bad=g.N('FunctionNodeBooleanMath',operation='OR');c1=g.N('FunctionNodeCompare',operation='LESS_THAN');c2=g.N('FunctionNodeCompare',operation='GREATER_THAN');g.L(t,c1.inputs[0]);c1.inputs[1].default_value=0;g.L(t,c2.inputs[0]);c2.inputs[1].default_value=1.1;g.L(c1.outputs[0],bad.inputs[0]);g.L(c2.outputs[0],bad.inputs[1])
g.finish(pos,g.attr('r','FLOAT'),bad.outputs[0]);print('gerbes',len(P0))
# ---------- neige qui tombe : boîte qui suit la caméra
def fall(name,n,box,rmin,rmax,ahead):
    P=nr.random((n,3))*np.array(box);r=rmin+(rmax-rmin)*nr.random(n)**2;v=np.column_stack([-.9+nr.normal(0,.25,n),-1.0+nr.normal(0,.25,n),-1.15-nr.random(n)*.6])
    o=ptmesh(name,P,v0=('FLOAT_VECTOR',v),r=('FLOAT',r),s=('FLOAT',nr.random(n)*6.28));g=G(name,o,flake);bx=Vector(box)
    tm=g.N('GeometryNodeInputSceneTime').outputs['Seconds'];oi=g.N('GeometryNodeObjectInfo');oi.inputs[0].default_value=cam
    p=g.v('ADD',g.N('GeometryNodeInputPosition').outputs[0],g.v('SCALE',g.attr('v0','FLOAT_VECTOR'),scale=tm))
    cx=g.N('ShaderNodeCombineXYZ');a=g.m('ADD',g.m('MULTIPLY',tm,2.3),g.attr('s','FLOAT'));g.L(g.m('MULTIPLY',g.m('SINE',a),.16),cx.inputs[0]);g.L(g.m('MULTIPLY',g.m('COSINE',a),.16),cx.inputs[1]);p=g.v('ADD',p,cx.outputs[0])
    org=g.v('ADD',oi.outputs['Location'],(-box[0]/2,ahead,-box[2]*.42));p=g.v('ADD',g.v('WRAP',g.v('SUBTRACT',p,org),bx,None,(0,0,0)),org)
    g.finish(p,g.attr('r','FLOAT'));o.cycles.use_deform_motion=False;o.cycles.use_motion_blur=True
fall('NeigePres',26000,(9,12,6),.0028,.0075,.35);fall('NeigeLoin',110000,(46,60,22),.009,.024,3)
# ---------- rendu
R=S.render;R.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=12;R.use_persistent_data=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.04;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';c=S.cycles;w.cycles.sampling_method='NONE';c.use_light_tree=False;c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transmission_bounces=2;c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;w.light_settings.distance=6;c.debug_use_spatial_splits=True;S.cycles.transparent_max_bounces=12;S.cycles.sample_clamp_indirect=4
R.use_motion_blur=True;R.motion_blur_shutter=.36;R.resolution_x=1280;R.resolution_y=720;R.resolution_percentage=100;R.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX';S.view_settings.look=next((l for l in('AgX - Medium High Contrast','Medium High Contrast') if l in [i.identifier for i in S.view_settings.bl_rna.properties['look'].enum_items]),S.view_settings.look);S.view_settings.exposure=.25
bpy.ops.wm.save_as_mainfile(filepath=D+'scene.blend')
json.dump(dict(fps=FPS,frames=NF,hero_hits=HF,hits=[list(q) for q in hits],cam=[list(r) for r in rr],track=track),open(D+'motion.json','w'))
print('y',[round(hy(f),1) for f in(1,60,120,132,168,240,336)])
