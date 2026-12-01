"""Original A-Square Blender cinematic. Requires Blender 5.2+ and MPFB 2.0.18 source.
Creates an MPFB anatomical character + Mixamo rig, authored costume/set, animated camera,
hand-keyed performance and title/lobby reveal. No commercial-game assets are copied.
"""
from __future__ import annotations
import bpy, json, math, os, sys, time, traceback
from pathlib import Path
from mathutils import Vector

OUT=Path(os.getenv('ASQ_OUTPUT','/kaggle/working/A-Square-Cinematic')).resolve(); OUT.mkdir(parents=True,exist_ok=True)
FRAMES=max(48,min(int(os.getenv('ASQ_FRAMES','288')),288))  # authoring timeline at 24 fps
FPS=max(24,min(int(os.getenv('ASQ_FPS','60')),120))
FRAME_SCALE=FPS/24.0
FINAL_FRAMES=int(round(FRAMES*FRAME_SCALE))
SAMPLES=max(8,min(int(os.getenv('ASQ_SAMPLES','32')),128))
RESOLUTION=os.getenv('ASQ_RESOLUTION','4K').upper()
R={'blender':bpy.app.version_string,'frames':FINAL_FRAMES,'authoring_frames':FRAMES,'fps':FPS,'samples':SAMPLES,'engine':'Cycles','resolution_preset':RESOLUTION}
M={}
BENGALI_FONT=None

def mat(name,color,rough=.5,metal=0,noise=100,bump=.1,emit=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    n=m.node_tree.nodes; l=m.node_tree.links; bs=n.get('Principled BSDF')
    if emit:
        bs.inputs['Emission Color'].default_value=(*color,1); bs.inputs['Emission Strength'].default_value=emit
    bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Roughness'].default_value=rough; bs.inputs['Metallic'].default_value=metal
    if 'skin' in name.lower():
        if bs.inputs.get('Subsurface Weight'): bs.inputs['Subsurface Weight'].default_value=.10
        if bs.inputs.get('Subsurface Radius'): bs.inputs['Subsurface Radius'].default_value=(1.0,.43,.22)
        if bs.inputs.get('Specular IOR Level'): bs.inputs['Specular IOR Level'].default_value=.32
    if 'cloth' in name.lower() or 'vest' in name.lower():
        if bs.inputs.get('Sheen Weight'): bs.inputs['Sheen Weight'].default_value=.24
    tex=n.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value=noise; tex.inputs['Detail'].default_value=4; tex.inputs['Roughness'].default_value=.72
    fine=n.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value=noise*3.7; fine.inputs['Detail'].default_value=2.5; fine.inputs['Roughness'].default_value=.68
    vor=n.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value=max(3.0,noise*.42); vor.inputs['Randomness'].default_value=.82
    ramp=n.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color=(*(v*.76 for v in color),1); ramp.color_ramp.elements[1].color=(*(min(1,v*1.18+.009) for v in color),1)
    coord=n.new('ShaderNodeTexCoord'); l.new(coord.outputs['Generated'],tex.inputs['Vector']); l.new(coord.outputs['Generated'],fine.inputs['Vector']); l.new(coord.outputs['Generated'],vor.inputs['Vector']); l.new(tex.outputs['Fac'],ramp.inputs['Fac']); l.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    roughness_ramp=n.new('ShaderNodeValToRGB'); roughness_ramp.color_ramp.elements[0].color=(max(.025,rough*.76),)*3+(1,); roughness_ramp.color_ramp.elements[1].color=(min(.99,rough*1.22+.025),)*3+(1,); l.new(fine.outputs['Fac'],roughness_ramp.inputs['Fac']); l.new(roughness_ramp.outputs['Color'],bs.inputs['Roughness'])
    micro=n.new('ShaderNodeMixRGB'); micro.blend_type='MULTIPLY'; micro.inputs[0].default_value=.22; l.new(fine.outputs['Fac'],micro.inputs[1]); l.new(vor.outputs['Distance'],micro.inputs[2])
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.012; l.new(tex.outputs['Fac'],b.inputs['Height'])
    b2=n.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=min(.34,bump*1.45); b2.inputs['Distance'].default_value=.0025; l.new(micro.outputs['Color'],b2.inputs['Height']); l.new(b.outputs[0],b2.inputs['Normal']); l.new(b2.outputs[0],bs.inputs['Normal'])
    return m

def mats():
    vals={'skin':((.30,.135,.075),.44,0,170,.055),'hair':((.014,.010,.009),.32,0,190,.08),'cloth':((.035,.05,.047),.78,0,145,.18),'vest':((.11,.13,.084),.65,0,180,.20),'leather':((.08,.04,.023),.55,0,120,.14),'metal':((.045,.057,.064),.25,.78,130,.06),'brass':((.43,.20,.05),.28,.8,110,.04),'rubber':((.012,.016,.018),.86,0,190,.16),'road':((.025,.04,.048),.2,.15,48,.24),'concrete':((.10,.12,.125),.72,0,42,.20),'brick':((.17,.075,.05),.8,0,40,.2),'tin':((.16,.19,.20),.31,.6,75,.12),'water':((.012,.07,.09),.12,.42,23,.13),'wood':((.14,.08,.04),.65,0,40,.18),'glass':((.012,.045,.06),.15,.68,50,.03),'warm':((1,.34,.10),.3,0,100,0),'cyan':((.08,.42,.68),.3,0,100,0),'gold':((.86,.49,.17),.22,.7,100,.02)}
    for k,(c,r,me,no,bu) in vals.items(): M[k]=mat('ASQ | '+k,c,r,me,no,bu,2.6 if k in ('warm','cyan','gold') else 0)

def cube(name,loc,scale,material,bev=.03,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
    if rot:o.rotation_euler=rot
    if bev:
        b=o.modifiers.new('soft finished edges','BEVEL'); b.width=bev; b.segments=3; o.modifiers.new('weighted normals','WEIGHTED_NORMAL')
    return o

def ball(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    for p in o.data.polygons:p.use_smooth=True
    return o

def curve(name,pts,material,width=.012,cyclic=False):
    d=bpy.data.curves.new(name,'CURVE'); d.dimensions='3D'; d.resolution_u=16; s=d.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type='AUTO';b.handle_right_type='AUTO'
    s.use_cyclic_u=cyclic; d.bevel_depth=width;d.bevel_resolution=3;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.data.materials.append(material);return o

def bone_parent(o,rig,bone):
    # Blender Object.parent_bone is a string property in 5.x, not a Bone datablock.
    bone_name=bone.name if hasattr(bone,'name') else str(bone)
    if bone_name not in rig.data.bones:
        raise ValueError(f'Cannot bone-parent {o.name!r}: missing rig bone {bone_name!r}')
    world=o.matrix_world.copy()
    o.parent=rig
    o.parent_type='BONE'
    o.parent_bone=bone_name
    o.matrix_world=world

def make_human():
    src=os.getenv('MPFB_SOURCE','')
    if src:
        sys.path.insert(0,src)
    attempts=[]
    # MPFB 2.x is a Blender Extension. Prefer an installed repository namespace so
    # bpy.utils.extension_path_user receives a real extension package name.
    import addon_utils
    for package in ('bl_ext.user_default.mpfb','bl_ext.blender_org.mpfb'):
        try:
            # Let Blender create the Addon preferences entry before MPFB.register()
            # reads its extension-local settings during module initialization.
            addon_utils.enable(package,default_set=True,persistent=True)
            mpfb=__import__(package,fromlist=['register'])
            services=package+'.services'
            HumanService=__import__(services+'.humanservice',fromlist=['HumanService']).HumanService
            TargetService=__import__(services+'.targetservice',fromlist=['TargetService']).TargetService
            R['mpfb_package']=package
            break
        except Exception as exc:
            attempts.append(f'{package}: {exc!r}')
    else:
        # Legacy-only fallback is permitted only for a genuine legacy install.
        try:
            addon_utils.enable('mpfb',default_set=True,persistent=True)
            import mpfb
            from mpfb.services.humanservice import HumanService
            from mpfb.services.targetservice import TargetService
            R['mpfb_package']='mpfb (legacy add-on)'
        except Exception as exc:
            raise RuntimeError('MPFB 2.0.18 extension is not installed in Blender. '+ '; '.join(attempts)+f'; legacy fallback: {exc!r}')
    macro=TargetService.get_default_macro_info_dict()
    macro.update({'gender':.82,'age':.30,'muscle':.67,'weight':.46,'height':.55,'race':{'asian':.92,'caucasian':.04,'african':.04}})
    body=HumanService.create_human(mask_helpers=True,detailed_helpers=True,extra_vertex_groups=True,feet_on_ground=True,scale=.1,macro_detail_dict=macro)
    rig=HumanService.add_builtin_rig(body,'mixamo',import_weights=True)
    if rig is None:
        raise RuntimeError('MPFB failed to generate Mixamo-compatible rig')
    body.name='ASQ_HERO_ANATOMICAL_MESH'; rig.name='ASQ_HERO_DEFORM_RIG'
    body.data.materials.clear();body.data.materials.append(M['skin'])
    for p in body.data.polygons:
        p.use_smooth=True
    R.update({'character':'MPFB full anatomical mesh','rig':'MPFB Mixamo-compatible rig','vertex_count':len(body.data.vertices)})
    return body,rig

def wardrobe(body,rig):
    # The anatomical MPFB base stays continuous; all external wardrobe is layered and bone-bound.
    def shell(name,levels,material,bone='mixamorig:Spine2'):
        v=[];f=[];N=64
        for z,rx,ry in levels:
            for j in range(N):
                a=2*math.pi*j/N;v.append((rx*math.cos(a),ry*math.sin(a),z))
        for k in range(len(levels)-1):
            for j in range(N):a=k*N+j;b=k*N+(j+1)%N;f.append((a,b,b+N,a+N))
        f.extend([tuple(range(N-1,-1,-1)),tuple((len(levels)-1)*N+j for j in range(N))])
        me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(material)
        o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
        solid=o.modifiers.new('tailored fabric thickness','SOLIDIFY');solid.thickness=.022
        sub=o.modifiers.new('tailored surface refinement','SUBSURF');sub.levels=2;sub.render_levels=2
        for p in me.polygons:p.use_smooth=True
        bone_parent(o,rig,bone);return o
    shell('ASQ | tailored field jacket',[(.86,.17,.10),(.98,.22,.125),(1.15,.255,.14),(1.34,.28,.145),(1.48,.245,.13),(1.57,.16,.09)],M['cloth'])
    shell('ASQ | layered ballistic carrier',[(.98,.225,.145),(1.13,.275,.17),(1.34,.285,.16),(1.48,.235,.13)],M['vest'])
    shell('ASQ | reinforced waist layer',[(.82,.20,.12),(.91,.235,.135),(1.02,.23,.14)],M['cloth'],'mixamorig:Hips')
    bone='mixamorig:Spine2'
    # Tailored center zip, seam piping and shoulder webbing.
    o=curve('ASQ | jacket centre zip',[(0,-.15,1.0),(0,-.17,1.19),(0,-.16,1.38),(0,-.13,1.49)],M['metal'],.009);bone_parent(o,rig,bone)
    for side in (-1,1):
        strap=cube('ASQ | shoulder webbing',(side*.145,-.10,1.42),(.058,.045,.35),M['leather'],.018,rot=(0,0,side*.14));bone_parent(strap,rig,bone)
        for z in (1.12,1.29,1.42):
            pouch=cube('ASQ | stitched utility pouch',(side*.165,-.16,z),(.125,.07,.12),M['vest'],.026);bone_parent(pouch,rig,bone)
            flap=cube('ASQ | pouch flap',(side*.165,-.202,z+.025),(.12,.018,.042),M['leather'],.009);bone_parent(flap,rig,bone)
            snap=ball('ASQ | brass pouch fastener',(side*.165,-.216,z+.02),(.009,.006,.009),M['brass']);bone_parent(snap,rig,bone)
        pad=cube('ASQ | articulated shoulder pad',(side*.245,-.012,1.44),(.21,.24,.16),M['vest'],.055);bone_parent(pad,rig,'mixamorig:LeftShoulder' if side>0 else 'mixamorig:RightShoulder')
        # Raised carrier stitching and modular MOLLE webbing.
        for row,z in enumerate((1.22,1.28,1.34,1.40)):
            for col,x in enumerate((-.13,-.043,.043,.13)):
                loop=cube('ASQ | carrier MOLLE loop',(x,-.235,z),(.052,.014,.026),M['cloth'],.006);bone_parent(loop,rig,bone)
                tack=ball('ASQ | carrier bar tack',(x,-.246,z),(.004,.003,.008),M['brass']);bone_parent(tack,rig,bone)
    belt=curve('ASQ | double-stitched utility belt',[(.22*math.cos(a),.12*math.sin(a),.94) for a in [2*math.pi*i/64 for i in range(64)]],M['leather'],.029,True);bone_parent(belt,rig,'mixamorig:Hips')
    buckle=cube('ASQ | machined belt buckle',(0,-.14,.94),(.13,.028,.078),M['brass'],.016);bone_parent(buckle,rig,'mixamorig:Hips')
    pack=cube('ASQ | compact field pack',(0,.16,1.24),(.36,.19,.49),M['cloth'],.075);bone_parent(pack,rig,bone)
    for side in (-1,1):
        for z in (1.10,1.21,1.32,1.43):
            web=cube('ASQ | field pack compression strap',(side*.17,.255,z),(.035,.02,.045),M['leather'],.008);bone_parent(web,rig,bone)
        pocket=cube('ASQ | field pack side pocket',(side*.19,.17,1.25),(.10,.13,.22),M['vest'],.03);bone_parent(pocket,rig,bone)
    radio=cube('ASQ | shoulder radio',(.23,-.10,1.36),(.078,.06,.15),M['metal'],.018);bone_parent(radio,rig,bone)
    for z in (1.32,1.36,1.40):
        led=ball('ASQ | radio status LED',(.23,-.134,z),(.009,.005,.009),M['cyan']);bone_parent(led,rig,bone)
    # Close-cut hair and a low-profile communications headset keep the face readable.
    hair=ball('ASQ | close-cut hair cap',(0,0,1.63),(.205,.19,.13),M['hair']);bone_parent(hair,rig,'mixamorig:Head')
    for x in (-.18,.18):
        side=ball('ASQ | sideburn',(x,-.004,1.54),(.034,.12,.095),M['hair']);bone_parent(side,rig,'mixamorig:Head')
        cup=ball('ASQ | headset ear cup',(x*.98,.008,1.54),(.052,.074,.08),M['metal']);bone_parent(cup,rig,'mixamorig:Head')
        band=curve('ASQ | headset band',[(x*.98,.02,1.56),(x*.72,.055,1.73),(0,.07,1.76)],M['rubber'],.016);bone_parent(band,rig,'mixamorig:Head')
    mic=curve('ASQ | radio boom microphone',[(.17,-.03,1.54),(.13,-.14,1.49),(.075,-.18,1.48)],M['metal'],.009);bone_parent(mic,rig,'mixamorig:Head')
    eye=mat('ASQ | eye ivory',(.42,.34,.25),.18,0,150,.02);iris=mat('ASQ | iris',(.035,.018,.012),.15,.05,150,.01)
    brow=mat('ASQ | brow hair',(.028,.018,.014),.72,0,180,.04)
    nose=ball('ASQ | nose bridge',(0,-.178,1.555),(.036,.050,.074),M['skin']);bone_parent(nose,rig,'mixamorig:Head')
    nose=ball('ASQ | nose tip',(0,-.216,1.535),(.038,.035,.027),M['skin']);bone_parent(nose,rig,'mixamorig:Head')
    lip=curve('ASQ | upper lip',[(-.043,-.205,1.485),(0,-.213,1.478),(.043,-.205,1.485)],M['leather'],.006);bone_parent(lip,rig,'mixamorig:Head')
    lip=curve('ASQ | lower lip',[(-.035,-.204,1.47),(0,-.211,1.466),(.035,-.204,1.47)],M['skin'],.007);bone_parent(lip,rig,'mixamorig:Head')
    for side in (-1,1):
        brow_obj=curve('ASQ | shaped eyebrow '+str(side),[(side*.035,-.185,1.635),(side*.070,-.197,1.651),(side*.112,-.185,1.638)],brow,.012);bone_parent(brow_obj,rig,'mixamorig:Head')
        # Curved upper/lower eyelid rims add facial definition without replacing the base topology.
        upper=curve('ASQ | upper eyelid',[(side*.034,-.177,1.602),(side*.065,-.192,1.611),(side*.096,-.179,1.602)],M['skin'],.006);bone_parent(upper,rig,'mixamorig:Head')
        lower=curve('ASQ | lower eyelid',[(side*.034,-.177,1.578),(side*.065,-.189,1.574),(side*.096,-.179,1.579)],M['skin'],.005);bone_parent(lower,rig,'mixamorig:Head')
        lid=ball('ASQ | animated eyelid cover '+str(side),(side*.065,-.198,1.59),(.031,.012,.002),M['skin']);bone_parent(lid,rig,'mixamorig:Head')
    for x in (-.065,.065):
        a=ball('ASQ | eye',(x,-.17,1.59),(.032,.018,.017),eye);bone_parent(a,rig,'mixamorig:Head')
        b=ball('ASQ | iris',(x,-.187,1.59),(.012,.007,.012),iris);bone_parent(b,rig,'mixamorig:Head')
    # Boots, glove palms, finger phalanges and thumbs use the actual MPFB Mixamo hand/foot bones.
    for side in (-1,1):
        foot_bone='mixamorig:LeftFoot' if side>0 else 'mixamorig:RightFoot'
        hand_bone='mixamorig:LeftHand' if side>0 else 'mixamorig:RightHand'
        boot=cube('ASQ | reinforced field boot',(side*.105,-.055,.075),(.19,.34,.15),M['rubber'],.05);bone_parent(boot,rig,foot_bone)
        sole=cube('ASQ | layered boot sole',(side*.105,-.075,.025),(.20,.36,.035),M['leather'],.012);bone_parent(sole,rig,foot_bone)
        for lace in range(4):
            cord=curve('ASQ | boot lace',[(side*.105-.055,-.20,.105+lace*.018),(side*.105,-.215,.118+lace*.018),(side*.105+.055,-.20,.105+lace*.018)],M['brass'],.004);bone_parent(cord,rig,foot_bone)
        palm=ball('ASQ | reinforced glove palm',(side*.66,-.035,1.39),(.075,.075,.055),M['leather']);bone_parent(palm,rig,hand_bone)
        glove=cube('ASQ | glove cuff',(side*.66,-.01,1.39),(.105,.11,.09),M['leather'],.025);bone_parent(glove,rig,hand_bone)
        dorsal=cube('ASQ | glove dorsal reinforcement',(side*.67,-.07,1.405),(.13,.07,.045),M['vest'],.018);bone_parent(dorsal,rig,hand_bone)
        for digit in ('Index','Middle','Ring','Pinky','Thumb'):
            # Resolve the exact MPFB Mixamo digit chain; every phalanx is a separate skinned object.
            for segment in (1,2,3):
                bone_name=f'mixamorig:{"Left" if side>0 else "Right"}Hand{digit}{segment}'
                bone=rig.data.bones.get(bone_name)
                if bone is None:raise RuntimeError('MPFB Mixamo finger bone missing: '+bone_name)
                head=rig.matrix_world @ bone.head_local
                tail=rig.matrix_world @ bone.tail_local
                axis=tail-head;length=max(axis.length,.018)
                mid=(head+tail)*.5
                phalanx=ball('ASQ | glove phalanx '+bone_name,tuple(mid),(length*.68,.014,.012),M['leather'])
                phalanx.rotation_euler=axis.to_track_quat('X','Z').to_euler();bone_parent(phalanx,rig,bone_name)
                knuckle=ball('ASQ | glove knuckle '+bone_name,tuple(head),(.014,.013,.013),M['vest']);bone_parent(knuckle,rig,bone_name)
                if segment==3:
                    nail=ball('ASQ | glove nail '+bone_name,tuple(tail),(.006,.008,.004),M['metal']);bone_parent(nail,rig,bone_name)
    # Original fictional prop, aligned to the character's forward axis (-Y) and bound to the chest.
    for name,loc,size,material,bevel in [
        ('rubber stock',(0,.27,1.27),(.105,.24,.11),M['rubber'],.03),
        ('machined receiver',(0,.055,1.27),(.13,.28,.12),M['metal'],.025),
        ('handguard',(0,-.22,1.27),(.105,.29,.095),M['vest'],.022),
        ('barrel',(0,-.51,1.27),(.038,.31,.038),M['metal'],.01),
        ('muzzle brake',(0,-.68,1.27),(.058,.075,.055),M['metal'],.012),
        ('optic',(0,.045,1.39),(.10,.10,.065),M['glass'],.018),
        ('magazine',(0,.075,1.13),(.085,.12,.20),M['rubber'],.02),
        ('top rail',(0,-.15,1.355),(.034,.33,.022),M['brass'],.008),
        ('front sight',(0,-.43,1.36),(.045,.04,.065),M['metal'],.009),
        ('stock cheek rest',(0,.23,1.34),(.11,.19,.035),M['leather'],.018)]:
        obj=cube('ASQ prop | '+name,loc,size,material,bevel);bone_parent(obj,rig,bone)
    for i in range(9):
        tooth=cube('ASQ prop | rail tooth',(0,-.31+i*.035,1.373),(.10,.018,.012),M['metal'],.003);bone_parent(tooth,rig,bone)
    trigger=curve('ASQ prop | trigger guard',[(-.035,-.02,1.18),(-.035,-.08,1.15),(0,-.11,1.15),(.035,-.08,1.15),(.035,-.02,1.18)],M['metal'],.008);bone_parent(trigger,rig,bone)
    sling=curve('ASQ prop | fabric sling',[(-.17,.19,1.42),(-.22,.15,1.08),(0,.21,.98),(.20,.18,1.39)],M['leather'],.014);bone_parent(sling,rig,bone)
    R['wardrobe']='MPFB anatomical base with layered field jacket, ballistic carrier, pack, radio, boots, headset, articulated glove phalanges and original prop'
    R['hand_rig']='MPFB Mixamo 52-bone rig; 30 finger/thumb phalanges available for authored grip animation'

def animate(rig):
    P=rig.pose.bones
    seq={
    'mixamorig:Head':[(1,(0,0,0)),(60,(0,.025,.025)),(94,(0,-.035,.045)),(142,(0,-.08,.05)),(190,(0,.045,-.025)),(240,(0,.018,0)),(288,(0,0,0))],
    'mixamorig:Spine':[(1,(0,0,0)),(64,(0,0,-.018)),(122,(0,0,-.032)),(170,(0,0,.025)),(224,(0,0,.018)),(288,(0,0,0))],
    'mixamorig:Spine1':[(1,(0,0,0)),(82,(.025,0,-.018)),(138,(.035,0,.025)),(192,(0,0,.018)),(244,(0,0,.008)),(288,(0,0,0))],
    'mixamorig:Spine2':[(1,(0,0,0)),(76,(0,0,.015)),(126,(.015,0,-.025)),(184,(0,0,.018)),(238,(0,0,0)),(288,(0,0,0))]}
    for name,keys in seq.items():
        if name not in P:continue
        pb=P[name];pb.rotation_mode='XYZ'
        for frame,rot in keys:pb.rotation_euler=rot;pb.keyframe_insert('rotation_euler',frame=frame,group='ASQ cinematic performance')

    # Full-body counterbalance: the hero settles his stance instead of being a floating upper-body rig.
    stance={
        'mixamorig:Hips':[(1,(0,0,0)),(72,(.008,0,.012)),(112,(-.012,0,-.018)),(156,(.01,0,.014)),(212,(0,0,0)),(288,(0,0,0))],
        'mixamorig:LeftUpLeg':[(1,(0,0,0)),(90,(.012,0,.018)),(132,(.018,0,.026)),(190,(0,0,0)),(288,(0,0,0))],
        'mixamorig:LeftLeg':[(1,(0,0,0)),(90,(-.018,0,0)),(132,(-.025,0,0)),(190,(0,0,0)),(288,(0,0,0))],
        'mixamorig:RightUpLeg':[(1,(0,0,0)),(90,(-.012,0,-.018)),(132,(-.018,0,-.026)),(190,(0,0,0)),(288,(0,0,0))],
        'mixamorig:RightLeg':[(1,(0,0,0)),(90,(.014,0,0)),(132,(.020,0,0)),(190,(0,0,0)),(288,(0,0,0))]
    }
    for name,keys in stance.items():
        pb=P.get(name)
        if pb is None: continue
        pb.rotation_mode='XYZ'
        for frame,rot in keys:
            pb.rotation_euler=rot
            pb.keyframe_insert('rotation_euler',frame=frame,group='ASQ full-body weight transfer')
    # Discrete blinks, eye focus and a small jaw/lip response give the close shot a human beat.
    for obj in [o for o in bpy.data.objects if o.name.startswith('ASQ | animated eyelid cover')]:
        for frame,scale_z in [(1,.002),(52,.002),(53,.026),(55,.002),(142,.002),(143,.026),(145,.002),(225,.002),(226,.026),(228,.002),(288,.002)]:
            obj.scale.z=scale_z
            obj.keyframe_insert('scale',frame=frame,group='ASQ facial blink performance')
    for obj in [o for o in bpy.data.objects if o.name.startswith('ASQ | shaped eyebrow')]:
        side=-1 if '.-1' in obj.name else 1
        for frame,angle in [(1,0),(88,0),(112,side*.018),(142,side*.032),(188,side*.014),(240,0),(288,0)]:
            obj.rotation_euler.y=angle
            obj.keyframe_insert('rotation_euler',frame=frame,group='ASQ facial expression')
    lower_lip=bpy.data.objects.get('ASQ | lower lip')
    if lower_lip:
        lip_rest_z=lower_lip.location.z
        for frame,offset in [(1,0),(106,0),(116,-.003),(128,-.005),(142,-.002),(156,0),(288,0)]:
            lower_lip.location.z=lip_rest_z+offset
            lower_lip.keyframe_insert('location',frame=frame,group='ASQ micro-expression')
    # Small authored cloth-tail and loose strap motion; the heavy carrier stays mass-stable.
    for side in (-1,1):
        strip=curve('ASQ | loose jacket hem '+str(side),[(side*.17,.025,.96),(side*.22,.02,.78),(side*.19,.015,.58)],M['cloth'],.025)
        bone_parent(strip,rig,'mixamorig:Hips')
        for frame,angle in [(1,0),(74,side*.035),(112,side*.075),(144,-side*.055),(190,side*.02),(240,0),(288,0)]:
            strip.rotation_euler.y=angle
            strip.keyframe_insert('rotation_euler',frame=frame,group='ASQ cloth secondary motion')

    for frame,angle in [(1,0),(72,0),(112,math.radians(-3)),(158,math.radians(-7)),(204,math.radians(-3)),(244,math.radians(-2)),(288,0)]:
        rig.rotation_euler.z=angle;rig.keyframe_insert('rotation_euler',frame=frame,index=2,group='ASQ body turn')
    def make_target(name,points,display='SPHERE'):
        ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob)
        ob.empty_display_type=display;ob.empty_display_size=.055;ob.hide_render=True;ob.parent=rig
        for frame,loc in points:
            ob.location=loc;ob.keyframe_insert('location',frame=frame,group='ASQ grip choreography')
        return ob
    right_target=make_target('ASQ IK | right hand grip',[
        (1,(-.46,-.04,1.04)),(72,(-.46,-.04,1.04)),(100,(-.30,-.08,1.16)),
        (128,(-.15,.045,1.275)),(184,(-.15,.045,1.275)),(240,(-.15,.045,1.275)),(288,(-.15,.045,1.275))])
    left_target=make_target('ASQ IK | left support hand',[
        (1,(.46,-.04,1.04)),(72,(.46,-.04,1.04)),(100,(.28,-.13,1.18)),
        (128,(.15,-.225,1.275)),(184,(.15,-.225,1.275)),(240,(.15,-.225,1.275)),(288,(.15,-.225,1.275))])
    right_pole=make_target('ASQ IK | right elbow pole',[
        (1,(-.35,.20,1.20)),(72,(-.35,.20,1.20)),(100,(-.39,.19,1.23)),(128,(-.37,.17,1.18)),(288,(-.37,.17,1.18))],'CIRCLE')
    left_pole=make_target('ASQ IK | left elbow pole',[
        (1,(.35,.20,1.20)),(72,(.35,.20,1.20)),(100,(.39,.19,1.23)),(128,(.37,.17,1.18)),(288,(.37,.17,1.18))],'CIRCLE')
    for bone,target,pole in [
        ('mixamorig:RightForeArm',right_target,right_pole),
        ('mixamorig:LeftForeArm',left_target,left_pole)]:
        if bone not in P:raise RuntimeError('Required MPFB IK bone is missing: '+bone)
        ik=P[bone].constraints.new('IK');ik.name='ASQ | authored two-bone grip IK'
        ik.target=target;ik.pole_target=pole;ik.chain_count=2;ik.iterations=80;ik.use_stretch=False
    # The 52-bone Mixamo rig includes separate joints for every finger and thumb.
    for side in ('Right','Left'):
        for digit in ('Index','Middle','Ring','Pinky'):
            curl=.18 if side=='Right' and digit=='Index' else {'Index':.40,'Middle':.52,'Ring':.49,'Pinky':.40}[digit]
            for segment in (1,2,3):
                bone_name=f'mixamorig:{side}Hand{digit}{segment}'
                pb=P.get(bone_name)
                if pb is None:raise RuntimeError('Finger animation bone missing: '+bone_name)
                pb.rotation_mode='XYZ'
                factor={1:.58,2:1.0,3:.84}[segment]
                for frame,amount in [(1,0),(72,0),(98,.08),(128,curl),(184,curl),(240,curl*.96),(288,curl*.96)]:
                    pb.rotation_euler.z=amount*factor
                    pb.keyframe_insert('rotation_euler',frame=frame,group='ASQ articulated hand performance')
        for segment in (1,2,3):
            bone_name=f'mixamorig:{side}HandThumb{segment}';pb=P.get(bone_name)
            if pb is None:raise RuntimeError('Thumb animation bone missing: '+bone_name)
            pb.rotation_mode='XYZ'
            factor={1:.55,2:1.0,3:.78}[segment]
            for frame,amount in [(1,0),(72,0),(98,.06),(128,.28),(184,.28),(240,.26),(288,.26)]:
                pb.rotation_euler=(0,amount*.35,amount*factor)
                pb.keyframe_insert('rotation_euler',frame=frame,group='ASQ articulated thumb performance')
    # A slow eye-line adjustment supports the character's turn into camera.
    for idx,obj in enumerate([o for o in bpy.data.objects if o.name.startswith('ASQ | iris')]):
        obj.rotation_mode='XYZ'
        for frame,value in [(1,0),(72,0),(102,.035),(142,.07),(190,.025),(240,0),(288,0)]:
            obj.rotation_euler.y=value if idx==0 else -value
            obj.keyframe_insert('rotation_euler',frame=frame,group='ASQ eye-line')
    R['performance']='Natural arm rest-to-ready move, two-bone grip IK, 30 independent finger/thumb phalanges, head/spine/eye-line acting'


def building(name,x,y,w,d,h,facade,floors=2):
    front=y-d/2
    cube(name+' | masonry shell',(x,y,h/2),(w,h,d),facade,.065)
    cube(name+' | raised shop plinth',(x,front-.06,.28),(w+.16,.18,.42),M['concrete'],.025)
    for fl in range(floors):
        z=.95+fl*(h-1.7)/max(1,floors)
        count=max(2,int(w/1.18))
        for j in range(count):
            xx=x-w*.38+j*w*.76/max(1,count-1)
            cube(name+' | recessed window bay',(xx,front-.022,z),(.76,.075,1.12),M['concrete'],.022)
            cube(name+' | smoked glass',(xx,front-.066,z),(.58,.018,.88),M['glass'],.014)
            for dx in (-.35,.35):
                cube(name+' | vertical window jamb',(xx+dx,front-.085,z),(.045,.09,1.10),M['concrete'],.009)
            cube(name+' | window lintel',(xx,front-.09,z+.56),(.78,.12,.06),M['concrete'],.01)
            cube(name+' | cast window sill',(xx,front-.105,z-.56),(.82,.16,.075),M['concrete'],.012)
            cube(name+' | security grille horizontal',(xx,front-.12,z),(.58,.025,.025),M['metal'],.005)
            for bar in (-.20,0,.20):
                cube(name+' | security grille vertical',(xx+bar,front-.12,z),(.018,.025,.86),M['metal'],.004)
            if (j+fl)%3==0:
                ball(name+' | warm window practical',(xx,front-.08,z),(.16,.009,.21),M['warm'])
    # Ground-floor entry, rolling shutter slats, track channels and sign band.
    doorx=x-w*.26
    cube(name+' | shop entry recess',(doorx,front-.06,1.25),(1.20,.06,2.26),M['rubber'],.022)
    for slat in range(14):
        cube(name+' | metal shutter slat',(doorx,front-.105,.30+slat*.145),(1.08,.045,.045),M['tin'],.008)
    for side in (-1,1):
        cube(name+' | shutter guide',(doorx+side*.57,front-.13,1.25),(.035,.06,2.25),M['metal'],.006)
    cube(name+' | raised shop signboard',(x,front-.12,2.72),(w*.70,.16,.50),M['wood'],.035)
    # Angled fabric awning with metal supports and individual valance stripes.
    awny=front-.78
    for side in (-1,1):
        curve(name+' | awning steel arm',[(x+side*w*.43,front-.06,2.45),(x+side*w*.43,awny,2.12)],M['metal'],.024)
    cube(name+' | fabric awning',(x,front-.40,2.29),(w*.94,.86,.10),M['vest'],.035,rot=(math.radians(-8),0,0))
    for stripe in range(10):
        xx=x-w*.44+stripe*w*.098
        cube(name+' | stitched awning stripe',(xx,awny,2.20),(w*.043,.035,.10),M['warm'] if stripe%2==0 else M['cloth'],.006)
    # A projecting balcony adds a second readable architectural plane.
    if h>5.2:
        bz=min(h-.9,4.35)
        cube(name+' | balcony slab',(x,front-.48,bz),(w*.72,.92,.13),M['concrete'],.022)
        for zrail in (bz+.18,bz+.56):
            curve(name+' | balcony handrail',[(x-w*.36,front-.96,zrail),(x+w*.36,front-.96,zrail)],M['metal'],.018)
        for i in range(9):
            xx=x-w*.34+i*w*.085
            curve(name+' | balcony baluster',[(xx,front-.96,bz+.18),(xx,front-.96,bz+.56)],M['metal'],.009)
    # Exposed rainwater pipe, meter, condenser and service fins.
    px=x+w*.43
    curve(name+' | rainwater downpipe',[(px,front-.16,.36),(px,front-.16,h-.20)],M['metal'],.028)
    cube(name+' | electrical meter',(x-w*.40,front-.15,1.48),(.30,.12,.44),M['metal'],.022)
    cube(name+' | air conditioner condenser',(x+w*.32,front-.33,3.85),(.82,.58,.44),M['concrete'],.06)
    for i in range(9):
        cube(name+' | AC cooling fin',(x+w*.32-.28+i*.07,front-.64,3.85),(.014,.025,.30),M['metal'],.003)
    # Parapet, corrugated roofing ribs and rooftop water storage.
    cube(name+' | roof parapet',(x,y,h+.18),(w+.24,d+.24,.30),M['concrete'],.025)
    cube(name+' | corrugated zinc roof',(x,y,h+.34),(w+.16,d+.16,.08),M['tin'],.025)
    for k in range(max(8,int(d/.25))):
        yy=y-d*.45+k*d*.9/max(1,max(8,int(d/.25))-1)
        curve(name+' | zinc roof rib',[(x-w*.48,yy,h+.39),(x+w*.48,yy,h+.39)],M['metal'],.006)
    cube(name+' | rooftop water tank',(x+w*.24,y+.42,h+.78),(1.08,1.02,.90),M['tin'],.075)
    for side in (-1,1):
        curve(name+' | tank support',[(x+w*.24+side*.38,y+.42,h+.40),(x+w*.24+side*.38,y+.42,h+.35)],M['metal'],.012)


def rickshaw(x,y):
    # Three-wheel cycle rickshaw: twin rear wheels and one steerable front wheel.
    for side in (-1,1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.37,minor_radius=.035,major_segments=48,minor_segments=12,location=(x+side*.48,y+.30,.39),rotation=(0,math.pi/2,0))
        wheel=bpy.context.object;wheel.name='ASQ set | rickshaw rear wheel';wheel.data.materials.append(M['rubber'])
        for k in range(16):
            a=math.tau*k/16
            curve('ASQ set | rear wheel spoke',[(x+side*.48,y+.30,.39),(x+side*.48,y+.30+.34*math.cos(a),.39+.34*math.sin(a))],M['metal'],.006)
    bpy.ops.mesh.primitive_torus_add(major_radius=.34,minor_radius=.032,major_segments=48,minor_segments=12,location=(x,y-.62,.38),rotation=(math.pi/2,0,0))
    front=bpy.context.object;front.name='ASQ set | rickshaw front steering wheel';front.data.materials.append(M['rubber'])
    for k in range(16):
        a=math.tau*k/16
        curve('ASQ set | front wheel spoke',[(x,y-.62,.38),(x+.31*math.cos(a),y-.62,.38+.31*math.sin(a))],M['metal'],.006)
    cube('ASQ set | reinforced rickshaw chassis',(x,y,.57),(1.18,1.62,.13),M['metal'],.04)
    cube('ASQ set | driver saddle',(x,y-.25,.86),(.45,.56,.18),M['leather'],.08)
    cube('ASQ set | passenger seat',(x,y+.30,.92),(.83,.62,.20),M['leather'],.09)
    cube('ASQ set | passenger backrest',(x,y+.66,1.25),(.13,.58,.60),M['vest'],.06)
    cube('ASQ set | passenger footboard',(x,y-.02,.48),(.92,.74,.07),M['wood'],.025)
    # Canopy frame and cloth roof.
    for side in (-1,1):
        curve('ASQ set | rickshaw canopy support',[(x+side*.42,y+.62,1.20),(x+side*.50,y+.35,1.95),(x+side*.47,y-.48,2.02),(x+side*.39,y-.70,1.16)],M['brass'],.022)
        curve('ASQ set | rickshaw side rail',[(x+side*.42,y-.60,.92),(x+side*.42,y+.70,.92)],M['metal'],.018)
    cube('ASQ set | rickshaw canopy cloth',(x,y-.05,2.00),(1.02,1.25,.10),M['vest'],.045)
    for i in range(9):
        xx=x-.44+i*.11
        cube('ASQ set | canopy stitched stripe',(xx,y-.05,1.94),(.014,1.12,.018),M['brass'],.003)
    for side in (-1,1):
        cube('ASQ set | canopy reflector',(x+side*.38,y+.70,1.12),(.08,.025,.055),M['warm'],.008)
        curve('ASQ set | handlebar stem',[(x+side*.16,y-.78,.62),(x+side*.16,y-.94,1.05)],M['metal'],.018)
    curve('ASQ set | steering handlebar',[(x-.31,y-.94,1.05),(x,y-.94,1.08),(x+.31,y-.94,1.05)],M['metal'],.018)
    cube('ASQ set | rear mudguard',(x,y+.58,.67),(1.18,.32,.06),M['vest'],.025)
    for side in (-1,1):
        ball('ASQ set | rickshaw brass reflector',(x+side*.53,y+.67,.72),(.025,.018,.025),M['brass'])

def location():
    global BENGALI_FONT
    font_path=os.getenv('ASQ_BENGALI_FONT','')
    if font_path and os.path.isfile(font_path):
        try: BENGALI_FONT=bpy.data.fonts.load(font_path)
        except Exception as exc: R['bengali_font_error']=repr(exc)
    cube('ASQ set | wet asphalt',(0,4,-.12),(28,38,.24),M['road'],.04)
    cube('ASQ set | concrete verge',(-8,2,.015),(5,30,.16),M['concrete'],.025)
    for x in (-10.8,10.8):curve('ASQ set | road-edge paint',[(x,-12,.02),(x,16,.02)],M['brass'],.015)
    for y in range(-10,16,5):cube('ASQ set | faded lane dash',(0,y,.02),(.12,1.5,.015),M['concrete'],.01)
    cube('ASQ set | river retaining wall',(0,20,.60),(30,1.2,1.2),M['concrete'],.06)
    cube('ASQ set | monsoon river',(0,30,-.38),(50,24,.18),M['water'],.02)
    for i in range(18):
        x=-22+i*2.6;y=24+(i%4)*2;curve('ASQ set | river ripple',[(x,y,0),(x+.8,y+.08,0),(x+1.6,y,0)],M['cyan'],.007)
    cube('ASQ set | timber jetty',(0,15,.22),(7,5,.42),M['wood'],.055)
    for x in (-3,-1.5,0,1.5,3):cube('ASQ set | jetty pile',(x,15,-.65),(.2,.2,2.1),M['wood'],.03)
    building('ASQ set | west market shop',-12,6,5.8,5,5.6,M['brick'],3)
    building('ASQ set | east market shop',12,8,6.2,5.2,7.2,M['concrete'],3)
    building('ASQ set | rear warehouse',-7,20,8.5,6,8.4,M['concrete'],2)
    building('ASQ set | tea stall',8,19,5.2,4.8,4.2,M['brick'],2)
    cube('ASQ set | tea stall counter',(9,4,.64),(2,.72,1.2),M['wood'],.05)
    for i in range(6):ball('ASQ set | tea glass',(8.3+i*.25,3.58,1.27),(.05,.05,.085),M['glass'])
    for x in (-13.8,13.5):
        cube('ASQ set | utility pole',(x,4,4.8),(.18,.18,9.6),M['wood'],.03)
        for z in (7.3,7.8,8.3):curve('ASQ set | pole crossarm',[(x-1,4,z),(x+1,4,z)],M['wood'],.03)
    for z in (7.4,7.9,8.4):curve('ASQ set | overhead cable',[(-14,4,z),(0,5,z-.8),(14,4,z)],M['rubber'],.01)
    cube('ASQ set | shop sign',(9,3.48,2.5),(3.8,.12,.6),M['wood'],.035)
    cube('ASQ set | market timber name board',(-12,3.43,5.08),(4.2,.16,.62),M['wood'],.035)
    sign=text_obj('ASQ set | manually authored Bangla tea-stall sign','চায়ের দোকান',(7.6,3.405,2.39),.34,M['warm'])
    sign.rotation_euler=(math.pi/2,0,0)
    if BENGALI_FONT: sign.data.font=BENGALI_FONT
    else: sign.data.body='CHA / TEA STALL'
    market=text_obj('ASQ set | Bangla market nameplate','শরীয়তপুর বাজার',(-13.7,3.405,5.0),.28,M['gold'])
    market.rotation_euler=(math.pi/2,0,0)
    if BENGALI_FONT: market.data.font=BENGALI_FONT
    else: market.data.body='SHARIATPUR BAZAR'
    rickshaw(5.5,7)
    # Local market dressing: timber jetty planks, a hand-built sampan, tea stall clutter and vegetation.
    for i in range(22):
        xx=-3.3+i*.315
        cube('ASQ set | separate jetty deck plank',(xx,15,.455),(.275,4.70,.075),M['wood'],.012)
        curve('ASQ set | plank grain line',[(xx-.08,13.2,.497),(xx,15,.497),(xx+.06,17.1,.497)],M['leather'],.002)
    for x in (-3.0,-1.5,0,1.5,3.0):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=.12,depth=2.3,location=(x,17.7,-.22))
        pile=bpy.context.object;pile.name='ASQ set | jetty timber pile';pile.data.materials.append(M['wood'])
    # Wooden sampan hull lofted through its own cross-sections.
    boat_x,boat_y=-6.2,27.0
    profiles=[(-2.1,.025,-.15),(-1.7,.34,-.35),(-1.0,.55,-.48),(0,.62,-.52),(1.0,.55,-.48),(1.7,.34,-.35),(2.1,.025,-.15)]
    verts=[];faces=[];sides=24
    for yy,width,zbot in profiles:
        for j in range(sides):
            angle=2*math.pi*j/sides
            xx=width*math.cos(angle);zz=.08+(zbot-.08)*abs(math.sin(angle))**.72
            verts.append((boat_x+xx,boat_y+yy,zz))
    for i in range(len(profiles)-1):
        for j in range(sides):
            a=i*sides+j;b=i*sides+(j+1)%sides;faces.append((a,b,b+sides,a+sides))
    faces.extend([tuple(range(sides-1,-1,-1)),tuple((len(profiles)-1)*sides+j for j in range(sides))])
    boat_mesh=bpy.data.meshes.new('ASQ sampan hull mesh');boat_mesh.from_pydata(verts,[],faces);boat_mesh.materials.append(M['wood'])
    boat=bpy.data.objects.new('ASQ set | Shariatpur wooden sampan',boat_mesh);bpy.context.collection.objects.link(boat)
    hull=boat.modifiers.new('Hull wall thickness','SOLIDIFY');hull.thickness=.035
    for p in boat_mesh.polygons:p.use_smooth=True
    for yy in (-1.25,-.35,.55,1.25):
        cube('ASQ set | sampan bench',(boat_x,boat_y+yy,.12),(1.0,.13,.07),M['wood'],.015)
    for side in (-1,1):
        curve('ASQ set | sampan gunwale',[(boat_x+side*.22,boat_y-1.95,.10),(boat_x+side*.54,boat_y-.8,.10),(boat_x+side*.60,boat_y+.8,.10),(boat_x+side*.22,boat_y+1.95,.10)],M['brass'],.025)
        curve('ASQ set | sampan oar',[(boat_x+side*.38,boat_y-.45,.20),(boat_x+side*.85,boat_y-.10,.12),(boat_x+side*1.15,boat_y+.35,-.04)],M['wood'],.022)
    # Tea vendor's canopy, tea kettle, glasses, baskets, sacks and hand-stacked crates.
    cube('ASQ set | tea stall canopy',(8.8,4.0,2.76),(3.2,2.25,.13),M['vest'],.035)
    for side in (-1,1):
        cube('ASQ set | tea stall canopy post',(8.8+side*1.35,4.0,1.95),(.09,.09,1.75),M['wood'],.015)
    for i in range(12):
        cube('ASQ set | tea canopy seam',(7.38+i*.26,4.0,2.68),(.012,2.10,.018),M['brass'],.003)
    cube('ASQ set | tea menu board',(8.8,3.55,2.06),(1.45,.07,.46),M['wood'],.025)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.17,depth=.30,location=(8.18,3.62,1.53))
    kettle=bpy.context.object;kettle.name='ASQ set | metal tea kettle';kettle.data.materials.append(M['metal'])
    ball('ASQ set | kettle lid',(8.18,3.62,1.70),(.15,.15,.04),M['brass'])
    curve('ASQ set | kettle spout',[(8.32,3.62,1.60),(8.45,3.62,1.67),(8.54,3.62,1.76)],M['metal'],.022)
    for i in range(5):
        xx=8.75+i*.16
        bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.045,depth=.15,location=(xx,3.58,1.43))
        cup=bpy.context.object;cup.name='ASQ set | tea glass';cup.data.materials.append(M['glass'])
        curve('ASQ set | tea glass rim',[(xx+.045*math.cos(a),3.58+.045*math.sin(a),1.51) for a in [2*math.pi*k/32 for k in range(33)]],M['brass'],.004)
    for i in range(4):
        xx=-8.6+(i%2)*.58;yy=4.7+(i//2)*.55
        cube('ASQ set | hand-stacked produce crate',(xx,yy,.35),(.55,.50,.62),M['wood'],.025)
        for z in (.15,.32,.49):
            cube('ASQ set | crate front slat',(xx,yy-.26,z),(.50,.025,.022),M['metal'],.003)
    for i in range(4):
        xx=-8.0+i*.40
        ball('ASQ set | jute rice sack',(xx,5.45,.42),(.22,.24,.40),M['leather'])
        for z in (.18,.48,.68):
            curve('ASQ set | sack binding',[(xx-.16,5.25,z),(xx,5.22,z+.01),(xx+.16,5.25,z)],M['wood'],.008)
    # Road drainage, concrete kerbs and individual drain grates.
    for side in (-1,1):
        xx=side*10.8
        cube('ASQ set | raised road kerb',(xx,3,.035),(.38,34,.16),M['concrete'],.035)
        cube('ASQ set | open drain channel',(xx-side*.28,3,-.015),(.20,33,.045),M['rubber'],.008)
        for grate in range(18):
            yy=-10+grate*1.55
            cube('ASQ set | drain grate',(xx-side*.28,yy,.012),(.17,.78,.018),M['metal'],.004)
    # Riverbank handrail posts and a warm practical at the tea stall.
    for xx in (-3.2,3.2):
        bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.055,depth=.95,location=(xx,17.3,.65))
        post=bpy.context.object;post.name='ASQ set | jetty bollard';post.data.materials.append(M['metal'])
    d=bpy.data.lights.new('ASQ practical | tea stall tungsten','POINT');d.energy=180;d.color=(1.0,.38,.16);d.shadow_soft_size=.9
    light_obj=bpy.data.objects.new('ASQ practical | tea stall tungsten',d);bpy.context.collection.objects.link(light_obj);light_obj.location=(8.8,3.3,2.45)
    # Tropical roadside foliage is grouped into low-poly leaf clusters, not repeated tree spheres.
    leafmat=mat('ASQ | monsoon banana leaf',(.045,.15,.035),.78,0,80,.16)
    for plant,(px,py) in enumerate(((-16,19),(-13,23),(15,19),(18,24))):
        curve('ASQ set | banana trunk',[(px,py,.05),(px,py,.62),(px+.04,py,1.24)],M['wood'],.07)
        for leaf in range(7):
            angle=2*math.pi*leaf/7;dx=math.cos(angle);dy=math.sin(angle)
            ex=px+dx*(.9+(leaf%3)*.12);ey=py+dy*(.78+(leaf%2)*.08);ez=1.50-(leaf%3)*.10
            curve('ASQ set | banana leaf rib',[(px+.04,py,1.16),(px+dx*.35,py+dy*.30,ez+.08),(ex,ey,ez)],leafmat,.012)
            verts=[(px,py,1.18),(px+dx*.35-dy*.16,py+dy*.30+dx*.16,ez+.04),(ex,ey,ez),(px+dx*.35+dy*.16,py+dy*.30-dx*.16,ez+.04)]
            me=bpy.data.meshes.new('ASQ banana leaf mesh');me.from_pydata(verts,[],[(0,1,2,3)]);me.materials.append(leafmat)
            leaf_obj=bpy.data.objects.new('ASQ set | banana leaf',me);bpy.context.collection.objects.link(leaf_obj)
    for x,y,sx,sy in [(-6,-4,1.5,.55),(7,1,1.1,.42),(-2,10,2.2,.48),(10,-7,1,.35)]:ball('ASQ set | rain puddle',(x,y,.012),(sx,sy,.009),M['water'])
    # Batch all rain streak triangles into a single animated mesh.
    v=[];f=[]
    for i in range(1000):
        a=(i*.61803398875)%1;b=(i*.754877666)%1;c=(i*.569840291)%1;x=-15+30*a;y=-12+42*b;z=1+11*c;k=len(v)
        v.extend([(x,y,z),(x+.018,y+.04,z-.22),(x+.024,y+.045,z-.23)]);f.append((k,k+1,k+2))
    rain_mat=mat('ASQ | rain silver-blue',(.30,.43,.52),.24,.18,140,.015,.08)
    me=bpy.data.meshes.new('ASQ rain batch');me.from_pydata(v,[],f);me.materials.append(rain_mat);rain=bpy.data.objects.new('ASQ weather | rain streaks',me);bpy.context.collection.objects.link(rain)
    rain.location.z=0;rain.keyframe_insert('location',frame=1);rain.location.z=-9;rain.keyframe_insert('location',frame=FRAMES)
    fogmat=bpy.data.materials.new('ASQ weather | humid air');fogmat.use_nodes=True;n=fogmat.node_tree.nodes;n.clear();out=n.new('ShaderNodeOutputMaterial');vol=n.new('ShaderNodeVolumePrincipled');vol.inputs['Density'].default_value=.009;vol.inputs['Color'].default_value=(.28,.42,.48,1);vol.inputs['Anisotropy'].default_value=.32;fogmat.node_tree.links.new(vol.outputs['Volume'],out.inputs['Volume'])
    fog=cube('ASQ weather | atmosphere volume',(0,12,5),(36,44,18),M['cyan'],0);fog.data.materials.clear();fog.data.materials.append(fogmat)
    R['environment']='Original Shariatpur-inspired monsoon river market; fictionalized and not a surveyed replica'



def iter_action_fcurves(action):
    """Blender 5.x removed Action.fcurves; curves now live in slotted channelbags."""
    if not action:
        return
    for layer in action.layers:
        for strip in layer.strips:
            if strip.type != 'KEYFRAME':
                continue
            for bag in strip.channelbags:
                for fcurve in bag.fcurves:
                    yield fcurve


def retime_authored_animation(scene, factor):
    """Retimes the authored 24 fps blocking to the delivery frame rate without speeding it up."""
    if abs(factor-1.0) < 1e-8:
        scene.frame_start=1
        scene.frame_end=FINAL_FRAMES
        return
    for action in bpy.data.actions:
        for fcurve in iter_action_fcurves(action):
            for key in fcurve.keyframe_points:
                key.co.x *= factor
                key.handle_left.x *= factor
                key.handle_right.x *= factor
            fcurve.update()
    for marker in scene.timeline_markers:
        marker.frame=int(round(marker.frame*factor))
    scene.frame_start=1
    scene.frame_end=FINAL_FRAMES
    scene.frame_set(1)
    R['retime']={'authoring_fps':24,'delivery_fps':FPS,'factor':round(factor,4),'delivery_frames':FINAL_FRAMES}


def _append_leaf(vertices, faces, origin, angle, length, width, lift, droop):
    """Hand-modelled curved leaf blade with a raised midrib and tapered silhouette."""
    ox,oy,oz=origin
    dx,dy=math.cos(angle),math.sin(angle)
    sx,sy=-dy,dx
    base=len(vertices)
    steps=14
    for i in range(steps+1):
        t=i/steps
        envelope=max(0.0,math.sin(math.pi*t))**0.82
        half=width*envelope
        cx=ox+dx*length*t
        cy=oy+dy*length*t
        cz=oz+lift*math.sin(math.pi*t)-droop*t*t
        ridge=0.055*envelope
        vertices.extend([
            (cx+sx*half,cy+sy*half,cz-ridge*.25),
            (cx,cy,cz+ridge),
            (cx-sx*half,cy-sy*half,cz-ridge*.25)
        ])
    for i in range(steps):
        a=base+i*3
        b=base+(i+1)*3
        faces.append((a,b,b+1,a+1))
        faces.append((a+1,b+1,b+2,a+2))


def _leaf_batch(name, specifications, material):
    vertices=[];faces=[]
    for origin,angle,length,width,lift,droop in specifications:
        _append_leaf(vertices,faces,origin,angle,length,width,lift,droop)
    mesh=bpy.data.meshes.new(name+' | sculpted blade mesh')
    mesh.from_pydata(vertices,[],faces)
    mesh.materials.append(material)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    for poly in mesh.polygons: poly.use_smooth=True
    solid=obj.modifiers.new('thin natural leaf body','SOLIDIFY')
    solid.thickness=.008
    return obj


def _tapered_trunk(name, base, height, radius, lean, material, rings=12, sides=12):
    x,y,z=base
    vertices=[];faces=[]
    for ring in range(rings+1):
        t=ring/rings
        r=radius*(1-.72*t)
        cx=x+lean[0]*t
        cy=y+lean[1]*t
        for j in range(sides):
            a=math.tau*j/sides
            vertices.append((cx+r*math.cos(a),cy+r*math.sin(a),z+height*t))
    for i in range(rings):
        for j in range(sides):
            a=i*sides+j;b=i*sides+(j+1)%sides
            faces.append((a,b,b+sides,a+sides))
    faces.append(tuple(range(sides-1,-1,-1)))
    faces.append(tuple(rings*sides+j for j in range(sides)))
    mesh=bpy.data.meshes.new(name+' | tapered hand-built trunk')
    mesh.from_pydata(vertices,[],faces);mesh.materials.append(material);mesh.update()
    obj=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(obj)
    bevel=obj.modifiers.new('subtle bark smoothing','BEVEL');bevel.width=.018;bevel.segments=2
    obj.modifiers.new('weighted natural normals','WEIGHTED_NORMAL')
    return obj


def _rain_tree(name, x, y, height, spread, leafmat):
    trunk=_tapered_trunk(name+' | trunk',(x,y,0),height,.30,(.35,-.15),M['wood'],16,16)
    bark=[]
    for branch in range(7):
        angle=math.tau*branch/7
        start=(x+.25*math.cos(angle),y+.25*math.sin(angle),height*.48+branch*.045)
        mid=(x+spread*.42*math.cos(angle),y+spread*.42*math.sin(angle),height*.82)
        end=(x+spread*.78*math.cos(angle),y+spread*.78*math.sin(angle),height*.79+(branch%3)*.10)
        curve(name+' | primary branch', [start,mid,end], M['wood'], .075-(branch%3)*.008)
        for twig in range(3):
            a=angle+(twig-1)*.32
            tx=end[0]+spread*.22*math.cos(a)
            ty=end[1]+spread*.22*math.sin(a)
            tz=end[2]+.16+(twig%2)*.08
            curve(name+' | secondary branch', [end,(end[0]+.12*math.cos(a),end[1]+.12*math.sin(a),end[2]+.16),(tx,ty,tz)], M['wood'], .024)
            bark.append(((tx,ty,tz),a,spread*.42,.035,.12,.18))
    _leaf_batch(name+' | layered monsoon canopy',bark,leafmat)
    # Hundreds of manually generated leaf blades create a broken canopy edge, not a sphere.
    leaves=[]
    rng=__import__('random').Random(1700+int(abs(x)*13+abs(y)*7))
    for i in range(180):
        a=rng.random()*math.tau
        r=spread*(.28+.70*rng.random())
        ox=x+r*math.cos(a);oy=y+r*math.sin(a)
        oz=height*(.68+.22*rng.random())
        leaves.append(((ox,oy,oz),a+rng.uniform(-.7,.7),rng.uniform(.34,.78),rng.uniform(.07,.14),rng.uniform(.06,.22),rng.uniform(.03,.20)))
    _leaf_batch(name+' | individual leaf clusters',leaves,leafmat)
    return trunk


def _banana_plant(name, x, y, scale, leafmat):
    _tapered_trunk(name+' | pseudostem',(x,y,0),1.35*scale,.18*scale,(.08*scale,0),M['wood'],10,12)
    leaves=[]
    rng=__import__('random').Random(2400+int((x+30)*17+(y+30)*11))
    for i in range(13):
        a=math.tau*i/13+rng.uniform(-.16,.16)
        h=1.15*scale+rng.uniform(-.12,.16)*scale
        length=1.0*scale+rng.uniform(-.18,.26)*scale
        width=.21*scale+rng.uniform(-.035,.04)*scale
        start=(x,y,h)
        leaves.append((start,a,length,width,.23*scale,.24*scale))
        # Midrib is a separate, hand-shaped vein; blade mesh carries its own folded ridge.
        curve(name+' | raised leaf midrib',[
            (x,y,h),
            (x+math.cos(a)*length*.48,y+math.sin(a)*length*.48,h+.13*scale),
            (x+math.cos(a)*length,y+math.sin(a)*length,h-.20*scale)
        ],M['wood'],.012*scale)
    _leaf_batch(name+' | fan of folded banana leaves',leaves,leafmat)


def _bamboo_grove(name, x, y, count, leafmat):
    rng=__import__('random').Random(3300+int((x+30)*13+(y+30)*17))
    for stalk in range(count):
        px=x+rng.uniform(-.95,.95);py=y+rng.uniform(-.7,.7)
        height=rng.uniform(5.8,8.6);lean=(rng.uniform(-.35,.35),rng.uniform(-.22,.22))
        _tapered_trunk(name+f' | culm {stalk:02d}',(px,py,0),height,.075,lean,M['tin'],18,10)
        for node in range(1,9):
            z=height*node/9
            curve(name+' | raised culm node',[(px-.08,py,z),(px+.08,py,z)],M['wood'],.017)
        leaves=[]
        for branch in range(5):
            a=math.tau*branch/5+rng.uniform(-.2,.2)
            z=height*rng.uniform(.66,.94)
            leaves.append(((px,py,z),a,rng.uniform(.55,.90),.065,.16,.16))
        _leaf_batch(name+f' | leaf spray {stalk:02d}',leaves,leafmat)


def _palm(name, x, y, height, leafmat):
    _tapered_trunk(name+' | ringed palm trunk',(x,y,0),height,.22,(.55,.06),M['wood'],22,14)
    for i in range(18):
        z=height*i/19
        curve(name+' | trunk growth scar',[(x-.18+i*.006,y-.03,z),(x+.18-i*.006,y+.03,z+.025)],M['leather'],.012)
    leaves=[]
    for i in range(11):
        a=math.tau*i/11
        leaves.append(((x+.55,y+.06,height*.96),a,2.7,.17,.14,.34))
        curve(name+' | palm rachis',[
            (x+.55,y+.06,height*.96),
            (x+.55+math.cos(a)*1.2,y+.06+math.sin(a)*1.2,height*1.02),
            (x+.55+math.cos(a)*2.7,y+.06+math.sin(a)*2.7,height*.72)
        ],M['wood'],.026)
    _leaf_batch(name+' | layered pinnate fronds',leaves,leafmat)


def handmade_river_market_detail():
    """Original Bangladesh river-market dressing built as custom meshes, not a prefab kit."""
    leaf_dark=mat('ASQ | deep wet foliage',(.018,.095,.034),.86,0,95,.24)
    leaf_mid=mat('ASQ | rain-washed leaf tops',(.055,.205,.065),.72,0,110,.18)
    leaf_light=mat('ASQ | new leaf growth',(.14,.28,.075),.68,0,125,.12)
    bark=mat('ASQ | wet bark ridges',(.075,.041,.022),.88,0,145,.22)
    soil=mat('ASQ | riverbank silt',(.075,.060,.043),.94,0,70,.30)
    mud=mat('ASQ | compacted clay',(.13,.095,.062),.90,0,90,.27)
    # Tree silhouettes frame the river and lane without hiding the operator or market frontage.
    _rain_tree('ASQ | old riverside rain tree',-17.2,18.5,9.2,5.2,leaf_mid)
    _rain_tree('ASQ | opposite bazar rain tree',17.0,20.0,10.4,5.6,leaf_dark)
    _banana_plant('ASQ | west banana plant',-13.2,12.0,.92,leaf_mid)
    _banana_plant('ASQ | east banana plant',13.4,14.0,1.05,leaf_light)
    _banana_plant('ASQ | river banana plant',-14.0,29.0,1.12,leaf_dark)
    _palm('ASQ | riverbank coconut palm',-16.5,27.2,8.8,leaf_mid)
    _palm('ASQ | far bank coconut palm',16.3,29.0,9.6,leaf_dark)
    _bamboo_grove('ASQ | hand-built bamboo thicket',-14.0,4.2,7,leaf_dark)
    _bamboo_grove('ASQ | east bamboo thicket',14.3,9.5,6,leaf_mid)
    # Layered silt tongues and eroded river-edge clumps give the bank real transitions.
    for i in range(8):
        x=-12.0+i*3.4
        cube('ASQ | riverbank silt shelf',(x,20.8+(i%3)*.23,-.16),(3.0,.95,.11),soil,.10,rot=(0,0,(i%2-.5)*.06))
        for j in range(8):
            px=x+((j*37)%11)/10*1.9-.95
            py=20.35+((j*19)%7)/10*.62
            ball('ASQ | wet silt clod',(px,py,-.06),(.055,.09,.022),mud)
    # Reeds and sedges break the otherwise straight waterline.
    reed_specs=[]
    for i in range(75):
        x=-14.5+(i%25)*1.20
        y=20.9+(i//25)*.42
        a=(i*2.3999632297)%math.tau
        reed_specs.append(((x,y,.05),a,.48+(i%5)*.075,.027,.16,.12))
    _leaf_batch('ASQ | river reeds and sedges',reed_specs,leaf_dark)
    # Foreground weed mats and scattered leaf litter use linked handcrafted mesh, not loose spheres.
    rng=__import__('random').Random(42042)
    ground_specs=[]
    for i in range(180):
        x=rng.uniform(-12.3,12.3);y=rng.uniform(-9.0,18.0)
        if abs(x)<5.5 and -3<y<8: continue
        ground_specs.append(((x,y,.045),rng.random()*math.tau,rng.uniform(.16,.42),rng.uniform(.025,.065),rng.uniform(.015,.05),rng.uniform(.015,.06)))
    _leaf_batch('ASQ | fallen monsoon leaf litter',ground_specs,leaf_light)
    for x,y in [(-9,-4),(-11,7),(11,2),(9,12),(-7,16),(7,18)]:
        specs=[]
        for k in range(25):
            a=math.tau*k/25
            specs.append(((x,y,.07),a,.42+(k%4)*.08,.085,.08,.12))
        _leaf_batch(f'ASQ | ground fern clump {x}_{y}',specs,leaf_dark)
    # A sagging, insulated service line, small junction boxes and pole hardware.
    for x in (-13.8,13.5):
        for z in (7.1,7.55,8.0,8.45):
            curve('ASQ | ceramic cable insulator',[(x-.18,4,z),(x+.18,4,z)],M['glass'],.028)
            cube('ASQ | pole junction bracket',(x,4,z),(.34,.10,.06),M['metal'],.015)
    for z in (7.1,7.55,8.0,8.45):
        curve('ASQ | long sagging power cable',[(-13.8,4,z),(0,4.4,z-.80),(13.5,4,z)],M['rubber'],.013)
    # Hanging shop textiles, each cut from a custom, slightly folded sheet and moved by keyed wind.
    for i in range(5):
        x=-5.1+i*1.12
        verts=[(x,4.8,2.9),(x+.82,4.8,2.9),(x+.82,4.85,1.65),(x+.62,4.80,1.58),(x+.41,4.86,1.66),(x+.20,4.80,1.57),(x,4.85,1.65)]
        faces=[(0,1,2,3,4,5,6)]
        mesh=bpy.data.meshes.new('ASQ market textile | cut cloth')
        mesh.from_pydata(verts,[],faces);mesh.materials.append(M['cloth'])
        cloth=bpy.data.objects.new('ASQ market textile | hanging fabric',mesh);bpy.context.collection.objects.link(cloth)
        solid=cloth.modifiers.new('cloth edge thickness','SOLIDIFY');solid.thickness=.018
        sub=cloth.modifiers.new('soft textile folds','SUBSURF');sub.levels=2;sub.render_levels=2
        cloth.rotation_mode='XYZ'
        for frame,angle in [(1,0),(72,.012),(144,-.018),(216,.014),(288,0)]:
            cloth.rotation_euler.y=angle;cloth.keyframe_insert('rotation_euler',frame=frame,group='ASQ monsoon wind secondary')
    # Fine water skin: a hand-built grid with broad ripples and crosswind displacement.
    vertices=[];faces=[]
    nx,ny=64,56
    for j in range(ny+1):
        for i in range(nx+1):
            x=-24+i*48/nx;y=21+j*18/ny
            z=-.265+.035*math.sin(x*.45+y*.31)+.018*math.sin(x*1.15-y*.62)
            vertices.append((x,y,z))
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i
            faces.append((a,a+1,a+nx+2,a+nx+1))
    mesh=bpy.data.meshes.new('ASQ monsoon river | displaced grid')
    mesh.from_pydata(vertices,[],faces);mesh.materials.append(M['water']);mesh.update()
    water=bpy.data.objects.new('ASQ monsoon river | articulated water skin',mesh);bpy.context.collection.objects.link(water)
    for p in mesh.polygons:p.use_smooth=True
    for frame,offset in [(1,0),(288,math.tau)]:
        water.location.z=offset*.003
        water.keyframe_insert('location',frame=frame,group='ASQ river current')
    R['manual_art_pass']={'rain_trees':2,'banana_plants':3,'coconut_palms':2,'bamboo_stalks':13,'sculpted_leaf_blades':True,'water_grid':[nx,ny],'market_textiles':5,'ground_leaf_scatter':len(ground_specs)}


def light(name,loc,target,color,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()

def text_obj(name,text,loc,size,material,extrude=0,bevel=0,align='LEFT'):
    d=bpy.data.curves.new(name,'FONT');d.body=text;d.size=size;d.extrude=extrude;d.bevel_depth=bevel;d.bevel_resolution=3;d.align_x=align;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.data.materials.append(material);return o

def camera_and_lobby(body):
    data=bpy.data.cameras.new('ASQ cinematic spherical 40mm prime')
    cam=bpy.data.objects.new('ASQ authored cinematic camera',data);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam
    data.lens=42;data.dof.use_dof=True;data.dof.aperture_fstop=2.8
    focus=bpy.data.objects.new('ASQ | portrait focus point',None);bpy.context.collection.objects.link(focus);focus.location=(0,-.06,1.53);data.dof.focus_object=focus
    target=bpy.data.objects.new('ASQ camera target',None);bpy.context.collection.objects.link(target)
    con=cam.constraints.new('TRACK_TO');con.target=target;con.track_axis='TRACK_NEGATIVE_Z';con.up_axis='UP_Y'
    shots=[
        (1,(0,-12,3),(0,0,1.2)),
        (48,(-1.4,-9,2.6),(0,0,1.3)),
        (88,(-.55,-5.8,2),(0,-.05,1.52)),
        (136,(1.15,-4.7,2),(0,-.04,1.53)),
        # Pull out before the world-sync card; the operator must never fill the loading frame.
        (142,(-1.2,-12.8,4.2),(0,5.0,1.7)),
        (188,(-.6,-12.0,3.8),(0,7.0,1.9)),
        (192,(2.0,-11.5,3.4),(0,3.0,1.65)),
        (240,(3.7,-9,2.6),(0,1,1.55)),
        (FRAMES,(3.7,-9,2.6),(0,1,1.55))]
    for frame,loc,tgt in shots:
        cam.location=loc;cam.keyframe_insert('location',frame=frame,group='ASQ camera choreography')
        target.location=tgt;target.keyframe_insert('location',frame=frame,group='ASQ camera target')
    for f,lens in [(1,42),(70,52),(136,64),(142,40),(188,40),(192,44),(240,48),(FRAMES,48)]:
        data.lens=lens;data.keyframe_insert('lens',frame=f)
    for owner in (cam,target):
        act=owner.animation_data.action if owner.animation_data else None
        if act:
            for fc in iter_action_fcurves(act):
                for key in fc.keyframe_points:
                    key.interpolation='BEZIER'
                    key.handle_left_type='AUTO_CLAMPED'
                    key.handle_right_type='AUTO_CLAMPED'
    gold=mat('ASQ UI | champagne',(.88,.50,.17),.25,.2,80,.03,2.3)
    white=mat('ASQ UI | ivory',(.8,.87,.9),.35,0,80,0,1.1)
    muted=mat('ASQ UI | muted cyan',(.28,.45,.52),.4,0,80,0,.9)
    dark=mat('ASQ UI | deep glass',(.012,.024,.036),.28,.30,80,.02)
    dark_bsdf=dark.node_tree.nodes.get('Principled BSDF')
    if dark_bsdf and dark_bsdf.inputs.get('Alpha'):
        dark_bsdf.inputs['Alpha'].default_value=.72
    amber=mat('ASQ UI | active amber',(1,.40,.12),.28,.25,80,0,1.4)
    # A physical, extruded world title arrives after the character is revealed.
    logo=text_obj('ASQ title | extruded A-SQUARE','A-SQUARE',(-2.55,3.1,3.7),.92,M['metal'],.065,.012)
    logo.rotation_euler=(math.pi/2,0,0);logo.scale=(.001,)*3;logo.keyframe_insert('scale',frame=42)
    logo.scale=(1,)*3;logo.keyframe_insert('scale',frame=55);logo.keyframe_insert('scale',frame=76)
    logo.scale=(.001,)*3;logo.keyframe_insert('scale',frame=86)
    line=curve('ASQ title | amber light line',[(-2.5,3.08,3.45),(-.1,3.08,3.45),(2.6,3.08,3.45)],M['brass'],.018)
    line.scale=(.001,)*3;line.keyframe_insert('scale',frame=42);line.scale=(1,)*3;line.keyframe_insert('scale',frame=57);line.keyframe_insert('scale',frame=76);line.scale=(.001,)*3;line.keyframe_insert('scale',frame=86)
    def overlay(label,body,x,y,size,material,frame,exit_frame=None):
        o=text_obj(label,body,(x+.24,y,-5),size,material);o.parent=cam
        o.location=(x+.24,y,-5);o.scale=(.001,)*3;o.keyframe_insert('location',frame=max(1,frame-12));o.keyframe_insert('scale',frame=max(1,frame-12))
        o.location=(x,y,-5);o.scale=(1,)*3;o.keyframe_insert('location',frame=frame);o.keyframe_insert('scale',frame=frame)
        if exit_frame:
            o.keyframe_insert('scale',frame=exit_frame);o.location=(x-.13,y,-5);o.scale=(.001,)*3
            o.keyframe_insert('location',frame=exit_frame+8);o.keyframe_insert('scale',frame=exit_frame+8)
        return o
    def panel(label,x,y,w,h,material,frame,exit_frame=None):
        o=cube(label,(0,0,-5),(w,h,.026),material,.045);o.parent=cam
        o.location=(x+.18,y,-5);o.scale=(.001,)*3;o.keyframe_insert('location',frame=max(1,frame-10));o.keyframe_insert('scale',frame=max(1,frame-10))
        o.location=(x,y,-5);o.scale=(1,)*3;o.keyframe_insert('location',frame=frame);o.keyframe_insert('scale',frame=frame)
        if exit_frame:
            o.keyframe_insert('scale',frame=exit_frame);o.location=(x-.10,y,-5);o.scale=(.001,)*3
            o.keyframe_insert('location',frame=exit_frame+8);o.keyframe_insert('scale',frame=exit_frame+8)
        return o
    # BEAT 01 — identity mark over the live river-market scene.
    overlay('ASQ title | screen title','A-SQUARE',-1.46,.62,.35,gold,52,82)
    overlay('ASQ title | subtitle','BANGLADESH  /  OPEN-WORLD ACTION',-1.44,.40,.078,muted,58,82)
    # BEAT 02 — login panel. It exits before world-data synchronisation begins.
    panel('ASQ login | glass panel',-.98,-.02,1.92,1.08,dark,94,130)
    panel('ASQ login | amber edge',-1.90,-.02,.025,.90,amber,94,130)
    overlay('ASQ login | heading','SECURE ACCESS  /  A-SQUARE',-1.74,.35,.095,gold,96,130)
    overlay('ASQ login | profile','PLAYER 01     /     FIELD OPERATIVE',-1.74,.12,.067,white,100,130)
    overlay('ASQ login | action','TAP TO CONTINUE',-1.74,-.16,.10,white,104,130)
    overlay('ASQ login | region','REGION  /  SOUTH ASIA',-1.74,-.36,.057,muted,108,130)
    # BEAT 03 — world download / loading hierarchy, with staged progress and named systems.
    panel('ASQ loading | glass panel',0,0,2.76,.92,dark,142,184)
    panel('ASQ loading | top accent',0,.43,2.62,.018,gold,142,184)
    overlay('ASQ loading | title','WORLD DATA  /  SHARIATPUR DISTRICT',-1.23,.21,.092,white,144,184)
    overlay('ASQ loading | status','SYNCHRONIZING THE LOCAL WORLD',-1.23,.015,.065,muted,147,184)
    for i,label in enumerate(('TERRAIN','URBAN','INTERIORS','TRAFFIC')):
        overlay('ASQ loading | '+label,label,-1.22+i*.64,-.22,.052,white,150+i*2,184)
    track=cube('ASQ loading | progress track',(0,0,-5.035),(2.48,.03,.015),M['rubber'],.006);track.parent=cam;track.location=(0,-.365,-5.035)
    fill=cube('ASQ loading | progress fill',(0,0,-5.015),(2.48,.024,.012),amber,.006);fill.parent=cam
    for frame,fraction in [(142,.001),(154,.18),(168,.41),(180,.64)]:
        fill.scale=(fraction,1,1);fill.location=(-1.24+1.24*fraction,-.365,-5.015)
        fill.keyframe_insert('scale',frame=frame,group='ASQ world loading progress');fill.keyframe_insert('location',frame=frame,group='ASQ world loading progress')
    # BEAT 04 — lobby/command deck. All primary elements remain visible at the final frame.
    overlay('ASQ lobby | title','A-SQUARE',-1.58,.72,.34,gold,200)
    overlay('ASQ lobby | subtitle','BANGLADESH  /  OPEN-WORLD ACTION',-1.55,.50,.065,muted,204)
    panel('ASQ lobby | profile panel',-1.22,.10,1.32,.62,dark,208)
    overlay('ASQ lobby | profile','PLAYER 01',-1.72,.26,.11,white,210)
    overlay('ASQ lobby | class','FIELD OPERATIVE  /  LV. 08',-1.72,.07,.061,muted,214)
    overlay('ASQ lobby | rank','SILVER III  /  2,450 CR',-1.72,-.13,.067,gold,218)
    menu=panel('ASQ lobby | command panel',1.02,-.05,1.70,1.10,dark,212)
    edge=panel('ASQ lobby | command edge',.15,-.05,.022,.96,amber,212)
    overlay('ASQ lobby | play','01   PLAY  /  STORY & OPEN WORLD',.24,.34,.078,gold,216)
    overlay('ASQ lobby | Last Stand','02   LAST STAND  /  SOLO SURVIVAL',.24,.10,.058,white,224)
    overlay('ASQ lobby | Strike Front','03   STRIKE FRONT  /  SQUAD OR SOLO',.24,-.13,.058,white,232)
    overlay('ASQ lobby | secondary','LOADOUT     OPERATORS     EVENTS',.24,-.37,.051,muted,240)
    overlay('ASQ lobby | world data','SHARIATPUR DISTRICT  /  WORLD DATA  64%',.24,-.60,.051,muted,246)
    data_track=cube('ASQ lobby | download track',(.99,-.76,-5.035),(1.32,.020,.014),M['rubber'],.004);data_track.parent=cam;data_track.location=(.99,-.76,-5.035)
    data_fill=cube('ASQ lobby | download fill',(.99,-.76,-5.015),(1.32,.015,.012),amber,.004);data_fill.parent=cam
    for frame,fraction in [(242,.001),(260,.64),(288,.64)]:
        data_fill.scale=(fraction,1,1);data_fill.location=(.33+.66*fraction,-.76,-5.015)
        data_fill.keyframe_insert('scale',frame=frame,group='ASQ lobby world data');data_fill.keyframe_insert('location',frame=frame,group='ASQ lobby world data')
    overlay('ASQ lobby | footer','WORLD MAP     SOCIAL     SETTINGS',.13,-1.04,.05,muted,252)
    # Editorial camera language: a wide world establish, hero/title angle, then a
    # short hand/weapon insert before returning to the UI master camera.
    scene=bpy.context.scene
    def cut_camera(name,loc,aim,lens,dof=False):
        cd=bpy.data.cameras.new(name+' | lens')
        ob=bpy.data.objects.new(name,cd);bpy.context.collection.objects.link(ob)
        ob.location=loc;cd.lens=lens
        con=ob.constraints.new('TRACK_TO');con.track_axis='TRACK_NEGATIVE_Z';con.up_axis='UP_Y'
        tgt=bpy.data.objects.new(name+' | aim',None);bpy.context.collection.objects.link(tgt)
        tgt.location=aim;tgt.hide_render=True;tgt.hide_viewport=True
        con.target=tgt
        if dof:
            cd.dof.use_dof=True;cd.dof.aperture_fstop=2.4
            focus=bpy.data.objects.new(name+' | focus',None);bpy.context.collection.objects.link(focus)
            focus.location=aim;focus.hide_render=True;focus.hide_viewport=True
            cd.dof.focus_object=focus
        return ob,tgt
    establish_cam,establish_target=cut_camera('CAM_01_RIVER_ESTABLISH',(0,-18,5.0),(0,8,1.65),32,False)
    insert_cam,insert_target=cut_camera('CAM_03_OPERATOR_HAND_INSERT',(.96,-2.45,1.86),(-.08,-.45,1.28),78,True)
    for frame,loc,aim in [
        (82,(.96,-2.45,1.86),(-.08,-.45,1.28)),
        (87,(.84,-2.25,1.78),(-.10,-.42,1.29)),
        (93,(.68,-2.02,1.68),(-.10,-.39,1.30))
    ]:
        insert_cam.location=loc;insert_cam.keyframe_insert('location',frame=frame,group='ASQ editorial insert camera')
        insert_target.location=aim;insert_target.keyframe_insert('location',frame=frame,group='ASQ editorial insert focus')
    for owner in (insert_cam,insert_target):
        act=owner.animation_data.action if owner.animation_data else None
        if act:
            for fc in iter_action_fcurves(act):
                for key in fc.keyframe_points:
                    key.interpolation='BEZIER';key.handle_left_type='AUTO_CLAMPED';key.handle_right_type='AUTO_CLAMPED'
    for name,frame,shot_camera in [
        ('CUT_01_RIVER_ESTABLISH',1,establish_cam),
        ('CUT_02_HERO_TITLE',42,cam),
        ('CUT_03_HAND_WEAPON_INSERT',82,insert_cam),
        ('CUT_04_LOGIN_UI_MASTER',94,cam)
    ]:
        old=scene.timeline_markers.get(name)
        if old:scene.timeline_markers.remove(old)
        mk=scene.timeline_markers.new(name,frame=frame);mk.camera=shot_camera
    for name,frame in [('A_SQUARE_TITLE',52),('LOGIN',94),('WORLD_LOADING',142),('LOBBY',200)]:
        old=scene.timeline_markers.get(name)
        if old:scene.timeline_markers.remove(old)
        scene.timeline_markers.new(name,frame=frame)
    scene.camera=cam
    R['camera_edit']=[
        {'cut':'river establish','frame':1,'camera':'CAM_01_RIVER_ESTABLISH','lens_mm':32},
        {'cut':'hero/title reveal','frame':42,'camera':'ASQ authored cinematic camera','lens_mm':'animated 42-68'},
        {'cut':'hand/weapon insert','frame':82,'camera':'CAM_03_OPERATOR_HAND_INSERT','lens_mm':78},
        {'cut':'login and lobby UI master','frame':94,'camera':'ASQ authored cinematic camera','lens_mm':'animated 68-48'}
    ]
    R['sequence_beats']=[{'name':'identity/title','frames':[1,88]},{'name':'login','frames':[94,138]},{'name':'world_loading','frames':[142,192]},{'name':'lobby','frames':[200,FRAMES]}]
    R['lobby_hierarchy']='Player/rank; primary Play; separate Last Stand (solo) and Strike Front (squad or solo); world download; secondary navigation'
    return cam

def gpu_setup(scene):
    if os.getenv('ASQ_RENDER_DEVICE','GPU').upper()=='CPU':scene.cycles.device='CPU';R['gpu']='CPU forced';return
    try:
        prefs=bpy.context.preferences.addons['cycles'].preferences; chosen=None
        for backend in ('OPTIX','CUDA'):
            try:
                prefs.compute_device_type=backend;prefs.get_devices();devices=list(prefs.devices);usable=[d for d in devices if d.type in ('OPTIX','CUDA')]
                if usable:
                    for d in devices:d.use=d in usable
                    chosen=(backend,[{'name':d.name,'type':d.type,'enabled':d.use} for d in devices]);break
            except Exception:pass
        if chosen:scene.cycles.device='GPU';R['gpu_backend']=chosen[0];R['gpu_devices']=chosen[1]
        else:scene.cycles.device='CPU';R['gpu']='No CUDA/OptiX device exposed; CPU fallback'
    except Exception as e:scene.cycles.device='CPU';R['gpu_setup_error']=repr(e)


def render_character_isolated_review(body, rig):
    """Render the actual rigged hero alone so anatomy/rig failures cannot hide in the set."""
    scene = bpy.context.scene
    original_objects = set(bpy.data.objects)
    original_visibility = {obj: obj.hide_render for obj in bpy.data.objects}
    original_camera = scene.camera
    original_world = scene.world
    original_frame = scene.frame_current
    original_render = {
        "engine": scene.render.engine, "resolution_x": scene.render.resolution_x,
        "resolution_y": scene.render.resolution_y, "resolution_percentage": scene.render.resolution_percentage,
        "filepath": scene.render.filepath, "film_transparent": scene.render.film_transparent,
        "motion_blur": scene.render.use_motion_blur, "samples": scene.cycles.samples,
        "denoise": scene.cycles.use_denoising, "device": scene.cycles.device,
    }
    actor_objects = {body, rig}
    actor_objects.update(obj for obj in bpy.data.objects if obj.parent == rig)
    temporary_world = None
    output = OUT / "character_isolated_review.png"

    def aimed_rotation(origin, target):
        return (Vector(target) - Vector(origin)).to_track_quat("-Z", "Y").to_euler()

    def area_light(name, location, target, energy, color, size):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.color = color
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(name, data)
        scene.collection.objects.link(obj)
        obj.location = location
        obj.rotation_euler = aimed_rotation(location, target)
        return obj

    try:
        for obj in bpy.data.objects:
            obj.hide_render = obj not in actor_objects
        for obj in actor_objects:
            obj.hide_render = False

        camera_data = bpy.data.cameras.new("ASQ diagnostic | full-body 55mm")
        camera = bpy.data.objects.new("ASQ diagnostic | full-body camera", camera_data)
        scene.collection.objects.link(camera)
        camera.location = (1.65, -5.6, 1.88)
        camera_data.lens = 55
        camera.rotation_euler = aimed_rotation(camera.location, (0.0, 0.0, 0.82))
        scene.camera = camera

        bpy.ops.mesh.primitive_plane_add(size=5.0, location=(0.0, 0.0, -0.015))
        floor = bpy.context.object
        floor.name = "ASQ diagnostic | neutral grounding plane"
        floor.data.materials.append(M["concrete"])

        area_light("ASQ diagnostic | soft key", (-2.8, -3.2, 3.9), (0.0, 0.0, 0.9), 1150, (1.0, 0.86, 0.72), 3.2)
        area_light("ASQ diagnostic | cool fill", (3.0, -2.0, 2.2), (0.0, 0.0, 0.9), 700, (0.62, 0.78, 1.0), 3.0)
        area_light("ASQ diagnostic | rim", (0.0, 2.4, 3.0), (0.0, 0.0, 1.0), 950, (0.42, 0.68, 1.0), 2.0)

        temporary_world = bpy.data.worlds.new("ASQ diagnostic | neutral studio")
        temporary_world.use_nodes = True
        background = temporary_world.node_tree.nodes.get("Background")
        background.inputs["Color"].default_value = (0.055, 0.065, 0.078, 1.0)
        background.inputs["Strength"].default_value = 0.45
        scene.world = temporary_world

        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = max(16, int(os.getenv("ASQ_CHARACTER_REVIEW_SAMPLES", "24")))
        scene.cycles.use_denoising = True
        scene.render.resolution_x = 900
        scene.render.resolution_y = 1200
        scene.render.resolution_percentage = 100
        scene.render.film_transparent = False
        scene.render.use_motion_blur = False
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGBA"
        scene.render.image_settings.color_depth = "8"
        scene.frame_set(max(1, FINAL_FRAMES - 24))
        scene.render.filepath = str(output)
        bpy.ops.render.render(write_still=True)

        armature_modifiers = [
            modifier.object.name for modifier in body.modifiers
            if modifier.type == "ARMATURE" and modifier.object is not None
        ]
        R["character_diagnostic"] = {
            "image": output.name,
            "purpose": "isolated anatomy, wardrobe, rig and silhouette review; not an approved final character",
            "pose_frame": scene.frame_current,
            "body_vertices": len(body.data.vertices),
            "body_polygons": len(body.data.polygons),
            "body_vertex_groups": len(body.vertex_groups),
            "body_armature_modifier_targets": armature_modifiers,
            "body_dimensions_m": [round(value, 4) for value in body.dimensions],
            "rig_bones": len(rig.data.bones),
            "rig_bound_object_count": len(actor_objects),
            "rig_bound_mesh_count": sum(1 for obj in actor_objects if obj.type == "MESH"),
            "render_resolution": "900x1200",
            "render_samples": scene.cycles.samples,
        }
        print("ASQUARE_CHARACTER_DIAGNOSTIC=" + json.dumps(R["character_diagnostic"]), flush=True)
    finally:
        scene.camera = original_camera
        scene.world = original_world
        for obj, hidden in original_visibility.items():
            if obj.name in bpy.data.objects:
                obj.hide_render = hidden
        for obj in list(bpy.data.objects):
            if obj not in original_objects:
                bpy.data.objects.remove(obj, do_unlink=True)
        for datablock in list(bpy.data.cameras):
            if datablock.name.startswith("ASQ diagnostic |"):
                bpy.data.cameras.remove(datablock)
        for datablock in list(bpy.data.lights):
            if datablock.name.startswith("ASQ diagnostic |"):
                bpy.data.lights.remove(datablock)
        if temporary_world is not None and temporary_world.users == 0:
            bpy.data.worlds.remove(temporary_world)
        scene.render.engine = original_render["engine"]
        scene.render.resolution_x = original_render["resolution_x"]
        scene.render.resolution_y = original_render["resolution_y"]
        scene.render.resolution_percentage = original_render["resolution_percentage"]
        scene.render.filepath = original_render["filepath"]
        scene.render.film_transparent = original_render["film_transparent"]
        scene.render.use_motion_blur = original_render["motion_blur"]
        scene.cycles.samples = original_render["samples"]
        scene.cycles.use_denoising = original_render["denoise"]
        scene.cycles.device = original_render["device"]
        scene.frame_set(original_frame)

def main():
    t=time.time();bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    mats();body,rig=make_human()
    R['hero_geometry']={
        'body_dimensions_m':[round(v,4) for v in body.dimensions],
        'body_location':[round(v,4) for v in body.location],
        'body_scale':[round(v,4) for v in body.scale],
        'body_vertices':len(body.data.vertices),
        'rig_dimensions_m':[round(v,4) for v in rig.dimensions],
        'rig_scale':[round(v,4) for v in rig.scale],
        'head_bone_length_m':round(rig.data.bones.get('mixamorig:Head').length,4) if rig.data.bones.get('mixamorig:Head') else None
    }
    wardrobe(body,rig);animate(rig);location();handmade_river_market_detail();camera_and_lobby(body)
    s=bpy.context.scene;retime_authored_animation(s,FRAME_SCALE);s.frame_start=1;s.frame_end=FINAL_FRAMES;s.render.fps=FPS;s.render.engine='CYCLES';s.cycles.samples=SAMPLES;s.cycles.use_denoising=True;s.cycles.preview_samples=8;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3
    dimensions={'1080P':(1920,1080),'4K':(3840,2160),'8K':(7680,4320)}
    if RESOLUTION not in dimensions: raise ValueError('ASQ_RESOLUTION must be 1080P, 4K or 8K')
    s.render.resolution_x,s.render.resolution_y=dimensions[RESOLUTION];s.render.resolution_percentage=max(25,min(int(os.getenv('ASQ_RESOLUTION_PERCENT','100')),100));s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16' if RESOLUTION=='8K' else '8';s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - High Contrast'
    w=bpy.data.worlds.new('ASQ | blue-hour monsoon') if not bpy.data.worlds else bpy.data.worlds[0];s.world=w;w.use_nodes=True;bg=w.node_tree.nodes.get('Background');bg.inputs['Color'].default_value=(.018,.032,.052,1);bg.inputs['Strength'].default_value=.28
    light('ASQ light | moonlit river key',(0,-4,8),(0,0,1.1),(.32,.56,.82),3200,7);light('ASQ light | warm shop bounce',(-9,1,4),(0,0,1.4),(1,.39,.16),1900,5);light('ASQ light | cyan rim',(5,3,5),(0,0,1.2),(.12,.55,.78),2600,3);light('ASQ light | face key',(-2,-3,3),(0,0,1.6),(.95,.72,.52),800,2);light('ASQ light | wet street',(1,-1,4),(0,3,0),(.15,.38,.54),1200,5)
    gpu_setup(s)
    R['camera_samples']=[]
    for sample_frame in (1,120,360,498,720):
        s.frame_set(sample_frame)
        c=s.camera
        R['camera_samples'].append({
            'frame':sample_frame,
            'camera':c.name if c else None,
            'location_world':[round(v,4) for v in c.matrix_world.translation] if c else None,
            'lens_mm':round(c.data.lens,3) if c else None,
            'focus_distance':round(c.data.dof.focus_distance,4) if c and c.data.dof.use_dof else None
        })
    R['ui_panels']=[
        {'name':o.name,'dimensions':[round(v,3) for v in o.dimensions],'location':[round(v,3) for v in o.location],'scale':[round(v,3) for v in o.scale]}
        for o in bpy.data.objects if any(k in o.name.lower() for k in ('profile panel','command panel','login | glass','loading | glass'))
    ]
    (OUT/'frames').mkdir(exist_ok=True);s.render.filepath=str(OUT/'frames'/'asquare_');s.frame_set(1)
    blend=OUT/'ASquare_Intro_Production.blend';bpy.ops.wm.save_as_mainfile(filepath=str(blend));R.update({'blend_file':str(blend),'resolution':f'{s.render.resolution_x}x{s.render.resolution_y}','resolution_percent':s.render.resolution_percentage,'delivery_fps':FPS,'delivery_frames':FINAL_FRAMES,'delivery_seconds':round(FINAL_FRAMES/FPS,3),'setup_seconds':round(time.time()-t,1)})
    (OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2));print('ASQUARE_SCENE_BUILD_REPORT='+json.dumps(R),flush=True)
    if os.getenv('ASQ_REVIEW_STILLS','0')=='1':
        s.render.engine=os.getenv('ASQ_REVIEW_ENGINE','CYCLES')
        if s.render.engine=='CYCLES':
            s.cycles.samples=max(4,int(os.getenv('ASQ_REVIEW_SAMPLES','8')))
            s.cycles.use_denoising=True
            s.cycles.device='CPU'
        s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
        s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
        samples=sorted(set([1,max(1,FINAL_FRAMES//2),FINAL_FRAMES]))
        for sample_frame in samples:
            s.frame_set(sample_frame)
            s.render.filepath=str(OUT/f'review_frame_{sample_frame:04d}.png')
            bpy.ops.render.render(write_still=True)
        R['review_stills']=samples
        render_character_isolated_review(body, rig)
        (OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2))
    if os.getenv('ASQ_BUILD_ONLY','0')=='1':
        R['build_only']=True
        (OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2))
        print('ASQUARE_BUILD_ONLY_COMPLETE='+json.dumps(R),flush=True)
        return
    start=int(os.getenv('ASQ_START_FRAME','1'));end=min(FINAL_FRAMES,int(os.getenv('ASQ_END_FRAME',str(FINAL_FRAMES))))
    skipped=0
    for frame in range(start,end+1):
        frame_path=OUT/'frames'/f'asquare_{frame:04d}.png'
        if os.getenv('ASQ_RESUME','1')=='1' and frame_path.is_file() and frame_path.stat().st_size>1500:
            skipped+=1
        else:
            s.frame_set(frame);s.render.filepath=str(frame_path);bpy.ops.render.render(write_still=True)
        if frame%12==0 or frame==end:print(f'ASQ_RENDER_PROGRESS {frame}/{end} (reused {skipped})',flush=True)
    R.update({'rendered_range':[start,end],'skipped_existing_frames':skipped,'render_complete':start==1 and end==FINAL_FRAMES,'elapsed_seconds':round(time.time()-t,1)});(OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2));print('ASQUARE_FINAL_REPORT='+json.dumps(R),flush=True)

if __name__=='__main__':
    try:main()
    except Exception:(OUT/'scene_build_error.txt').write_text(traceback.format_exc());raise
