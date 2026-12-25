"""Prépare les deux loups : nettoyage, échelle réelle, fourrure. Sort wolves.blend"""
import bpy,math
from mathutils import Vector,Matrix
import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def fur_mat(name,img,uvname,gain,sat):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;n.nodes.clear();L=n.links.new;N=n.nodes.new
    out=N('ShaderNodeOutputMaterial');h=N('ShaderNodeBsdfHairPrincipled')
    h.parametrization='COLOR'
    t=N('ShaderNodeTexImage');t.image=img
    uv=N('ShaderNodeUVMap');uv.uv_map=uvname;L(uv.outputs[0],t.inputs[0])
    hs=N('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;hs.inputs['Value'].default_value=gain;hs.name='TINT'
    L(t.outputs[0],hs.inputs['Color'])
    hi=N('ShaderNodeHairInfo');r=N('ShaderNodeMapRange');r.inputs[3].default_value=.7;r.inputs[4].default_value=1.7;L(hi.outputs['Intercept'],r.inputs[0])
    oi=N('ShaderNodeObjectInfo');tm=N('ShaderNodeVectorMath');tm.operation='MULTIPLY';L(hs.outputs[0],tm.inputs[0]);L(oi.outputs['Color'],tm.inputs[1]);mx=N('ShaderNodeVectorMath');mx.operation='SCALE';L(tm.outputs[0],mx.inputs[0]);L(r.outputs[0],mx.inputs['Scale'])
    L(mx.outputs[0],h.inputs['Color']);h.inputs['Roughness'].default_value=.45;h.inputs['Radial Roughness'].default_value=.6
    L(h.outputs[0],out.inputs[0]);return m
def load(f,tag,key,scale,gain,sat,cnt,length):
    old=set(bpy.data.objects);oa=set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=D+'dl/glb/'+f)
    new=[o for o in bpy.data.objects if o not in old];arm=next(o for o in new if o.type=='ARMATURE')
    me=[o for o in new if o.type=='MESH' and o.parent==arm]
    act=next(a for a in bpy.data.actions if a not in oa and key in a.name.lower());act.name=tag+'_run';act.use_fake_user=True
    ad=arm.animation_data
    for t in list(ad.nla_tracks):ad.nla_tracks.remove(t)
    ad.action=act;ad.action_slot=act.slots[0]
    mw=arm.matrix_world.copy();arm.parent=None
    # racine : +Y = avant, z=0 = sol
    root=bpy.data.objects.new(tag,None);S.collection.objects.link(root)
    arm.parent=root;arm.matrix_parent_inverse=Matrix();arm.matrix_basis=Matrix.Rotation(math.pi,4,'Z')@Matrix.Scale(scale,4)@mw
    arm.name=tag+'_arm'
    for o in new:
        if o not in me and o!=arm: bpy.data.objects.remove(o)
    for o in me:o.name=tag+'_'+(o.data.materials[0].name)
    body=max((o for o in me if 'Teeth' not in o.name),key=lambda o:len(o.data.vertices))
    print(tag,'verts',len(body.data.vertices),[u.name for u in body.data.uv_layers],[ (m.name,m.type) for m in body.modifiers],'range',tuple(act.frame_range))
    m0=body.data.materials[0];img=next(n.image for n in m0.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.image.colorspace_settings.name=='sRGB')
    print([ (n.image.name,n.image.filepath,n.image.colorspace_settings.name) for n in m0.node_tree.nodes if n.type=='TEX_IMAGE'])
    # souder les coutures uv pour un pelage continu : non (on garde les normales) ; longueur par groupe
    vg=body.vertex_groups.new(name='FURLEN');vd=body.vertex_groups.new(name='FURDEN')
    arm.data.pose_position='REST';bpy.context.view_layer.update()
    P=[body.matrix_world@v.co for v in body.data.vertices]
    y0=min(p.y for p in P);y1=max(p.y for p in P);z1=max(p.z for p in P);z0=min(p.z for p in P);H=z1-z0;Ln=y1-y0
    print('rest',[round(v,2) for v in(y0,y1,z0,z1)])
    names={g.index:g.name for g in body.vertex_groups}
    for v,p in zip(body.data.vertices,P):
        face=max(0,min(1,(p.y-(y1-.24*Ln*.8))/(.16*Ln)));legs=max(0,min(1,1-(p.z-z0)/(.42*H)))
        tail=max(0,min(1,(y0+.28*Ln-p.y)/(.1*Ln)))
        w=1-.86*face;w*=1-.72*legs;
        if tail<.1 and p.y>y0+.55*Ln and face<.4: w=min(1,w*1.2)
        vg.add([v.index],max(.06,w*.8),'REPLACE')
        nose=1 if p.y>y1-.03*Ln else 0
        vd.add([v.index],0. if nose else 1.,'REPLACE')
    arm.data.pose_position='POSE'
    fm=fur_mat(tag+'_fur',img,body.data.uv_layers[0].name,gain,sat);body.data.materials.append(fm)
    for ob in S.objects:ob.select_set(False)
    bpy.context.view_layer.objects.active=body;body.select_set(True)
    bpy.ops.object.particle_system_add();ps=body.particle_systems[0];s=ps.settings;s.name=tag+'_hair'
    s.type='HAIR';s.count=cnt;s.hair_length=length/scale/(mw.to_scale()[0]);s.hair_step=4
    s.use_advanced_hair=True
    s.emit_from='FACE';s.use_emit_random=True;s.use_even_distribution=True
    k=s.hair_length;s.normal_factor=.3*k;s.object_align_factor=(0,.55*k,-.12*k)
    s.child_type='INTERPOLATED';s.rendered_child_count=14;s.child_percent=0;s.clump_factor=.12;s.roughness_endpoint=.012*k*8;s.roughness_2=.01*k*8;s.child_length=1
    s.root_radius=1;s.tip_radius=.1;s.radius_scale=.0012
    s.material_slot=fm.name;s.render_step=2;s.display_step=2
    ps.vertex_group_length='FURLEN';ps.vertex_group_density='FURDEN'
    return root,arm,body
import sys
load('146817d85ce2447490c4fe9f0bbf6116.glb','WB','run',1.42,1.7,.38,7000,.038)
#load('fb7131463f99420e9c3007569c019d7c.glb','WA','running',1.0,.85,1.0,9000,.07)
S.frame_set(3)
bpy.ops.wm.save_as_mainfile(filepath=D+'wolves.blend')
