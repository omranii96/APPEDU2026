# rendu reprenable : -- dossier pct spp départ pas
import bpy,sys,os,time
import os;D=os.path.dirname(os.path.abspath(__file__))+'/';o,p,s,a,st,z=sys.argv[sys.argv.index('--')+1:]
S=bpy.context.scene;S.render.resolution_percentage=int(p);S.cycles.samples=int(s);os.makedirs(D+o,exist_ok=True)
for f in range(int(a),int(z)+1,int(st)):
    q=D+f'{o}/{f:04d}.png'
    if os.path.exists(q) and os.path.getsize(q)>5000:continue
    t=time.time();S.frame_set(f);S.render.filepath=D+f'{o}/tmp_{f}.png';bpy.ops.render.render(write_still=True);os.replace(D+f'{o}/tmp_{f}.png',q);print('T',f,round(time.time()-t,1),flush=True)
