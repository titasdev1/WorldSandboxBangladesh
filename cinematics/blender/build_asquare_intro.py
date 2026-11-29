"""Original A-Square Blender cinematic. Requires Blender 5.2+ and MPFB 2.0.18 source.
Creates an MPFB anatomical character + Mixamo rig, authored costume/set, animated camera,
hand-keyed performance and title/lobby reveal. No commercial-game assets are copied.
"""
from __future__ import annotations
import bpy, json, math, os, sys, time, traceback
from pathlib import Path
from mathutils import Vector

OUT=Path(os.getenv('ASQ_OUTPUT','/kaggle/working/A-Square-Cinematic')).resolve(); OUT.mkdir(parents=True,exist_ok=True)
FRAMES=max(48,min(int(os.getenv('ASQ_FRAMES','192')),288)); SAMPLES=max(8,min(int(os.getenv('ASQ_SAMPLES','24')),96)); FPS=24
R={'blender':bpy.app.version_string,'frames':FRAMES,'fps':FPS,'samples':SAMPLES,'engine':'Cycles'}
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
    tex=n.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value=noise; tex.inputs['Detail'].default_value=3
    ramp=n.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color=(*(v*.8 for v in color),1); ramp.color_ramp.elements[1].color=(*(min(1,v*1.15+.006) for v in color),1)
    coord=n.new('ShaderNodeTexCoord'); l.new(coord.outputs['Generated'],tex.inputs['Vector']); l.new(tex.outputs['Fac'],ramp.inputs['Fac']); l.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.012; l.new(tex.outputs['Fac'],b.inputs['Height']); l.new(b.outputs[0],bs.inputs['Normal'])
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
    world=o.matrix_world.copy();o.parent=rig;o.parent_type='BONE';o.parent_bone=bone;o.matrix_world=world

def make_human():
    src=os.getenv('MPFB_SOURCE',''); sys.path.insert(0,src) if src else None
    try:
        import mpfb
        if getattr(mpfb, 'MPFB_CONTEXTUAL_INFORMATION', None) is None:
            mpfb.register()
        from mpfb.services.humanservice import HumanService
        from mpfb.services.targetservice import TargetService
    except Exception as first_error:
        try:
            import bl_ext.blender_org.mpfb as mpfb
            if getattr(mpfb, 'MPFB_CONTEXTUAL_INFORMATION', None) is None:
                mpfb.register()
            from bl_ext.blender_org.mpfb.services.humanservice import HumanService
            from bl_ext.blender_org.mpfb.services.targetservice import TargetService
        except Exception as second_error:
            raise RuntimeError(f'MPFB initialization failed: {first_error!r}; extension fallback failed: {second_error!r}')
    macro=TargetService.get_default_macro_info_dict(); macro.update({'gender':.82,'age':.30,'muscle':.67,'weight':.46,'height':.55,'race':{'asian':.92,'caucasian':.04,'african':.04}})
    body=HumanService.create_human(mask_helpers=True,detailed_helpers=True,extra_vertex_groups=True,feet_on_ground=True,scale=.1,macro_detail_dict=macro)
    rig=HumanService.add_builtin_rig(body,'mixamo',import_weights=True)
    if rig is None: raise RuntimeError('MPFB failed to generate Mixamo-compatible rig')
    body.name='ASQ_HERO_ANATOMICAL_MESH'; rig.name='ASQ_HERO_DEFORM_RIG'; body.data.materials.clear();body.data.materials.append(M['skin'])
    for p in body.data.polygons:p.use_smooth=True
    R.update({'character':'MPFB full anatomical mesh','rig':'MPFB Mixamo-compatible rig','vertex_count':len(body.data.vertices)})
    return body,rig

def wardrobe(body,rig):
    # Profile-built vest shell follows torso bone; layered details provide readable close-up silhouette.
    def shell(name,levels,material,bone='mixamorig:Spine2'):
        v=[];f=[];N=48
        for z,rx,ry in levels:
            for j in range(N):
                a=2*math.pi*j/N;v.append((rx*math.cos(a),ry*math.sin(a),z))
        for k in range(len(levels)-1):
            for j in range(N):a=k*N+j;b=k*N+(j+1)%N;f.append((a,b,b+N,a+N))
        f.extend([tuple(range(N-1,-1,-1)),tuple((len(levels)-1)*N+j for j in range(N))])
        me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(material);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
        solid=o.modifiers.new('fabric thickness','SOLIDIFY');solid.thickness=.018;sub=o.modifiers.new('tailored smoothing','SUBSURF');sub.levels=1
        for p in me.polygons:p.use_smooth=True
        bone_parent(o,rig,bone);return o
    shell('ASQ | tailored field jacket',[(.88,.19,.105),(1.04,.235,.13),(1.22,.275,.145),(1.40,.285,.14),(1.53,.22,.115),(1.58,.13,.085)],M['cloth'])
    shell('ASQ | layered field vest',[(1.0,.24,.145),(1.16,.28,.16),(1.38,.282,.15),(1.48,.22,.125)],M['vest'])
    bone='mixamorig:Spine2'
    o=curve('ASQ | jacket centre zip',[(0,-.16,1.02),(0,-.17,1.20),(0,-.16,1.38),(0,-.13,1.48)],M['metal'],.009);bone_parent(o,rig,bone)
    for side in (-1,1):
        strap=cube('ASQ | shoulder webbing',(side*.145,-.10,1.42),(.055,.04,.34),M['leather'],.018,rot=(0,0,side*.14));bone_parent(strap,rig,bone)
        for z in (1.12,1.29):
            pouch=cube('ASQ | stitched utility pouch',(side*.165,-.16,z),(.12,.067,.115),M['vest'],.026);bone_parent(pouch,rig,bone)
            flap=cube('ASQ | pouch flap',(side*.165,-.20,z+.02),(.115,.016,.04),M['leather'],.009);bone_parent(flap,rig,bone)
            snap=ball('ASQ | brass fastener',(side*.165,-.213,z+.02),(.009,.006,.009),M['brass']);bone_parent(snap,rig,bone)
    belt=curve('ASQ | double-stitched utility belt',[(.22*math.cos(a),.12*math.sin(a),.94) for a in [2*math.pi*i/48 for i in range(48)]],M['leather'],.027,True);bone_parent(belt,rig,'mixamorig:Hips')
    buckle=cube('ASQ | machined belt buckle',(0,-.14,.94),(.12,.025,.075),M['brass'],.014);bone_parent(buckle,rig,'mixamorig:Hips')
    pack=cube('ASQ | compact field pack',(0,.16,1.24),(.34,.18,.48),M['cloth'],.07);bone_parent(pack,rig,bone)
    radio=cube('ASQ | shoulder radio',(.23,-.10,1.36),(.075,.055,.14),M['metal'],.016);bone_parent(radio,rig,bone)
    for z in (1.32,1.36,1.40):
        led=ball('ASQ | radio LED',(.23,-.133,z),(.009,.005,.009),M['cyan']);bone_parent(led,rig,bone)
    hair=ball('ASQ | close-cut hair cap',(0,0,1.63),(.205,.19,.13),M['hair']);bone_parent(hair,rig,'mixamorig:Head')
    for x in (-.18,.18):
        side=ball('ASQ | sideburn',(x,-.004,1.54),(.034,.12,.095),M['hair']);bone_parent(side,rig,'mixamorig:Head')
    eye=mat('ASQ | eye ivory',(.42,.34,.25),.18,0,150,.02);iris=mat('ASQ | iris',(.035,.018,.012),.15,.05,150,.01)
    brow=mat('ASQ | brow hair',(.028,.018,.014),.72,0,180,.04)
    nose=ball('ASQ | nose bridge',(0,-.178,1.555),(.036,.050,.074),M['skin']);bone_parent(nose,rig,'mixamorig:Head')
    nose=ball('ASQ | nose tip',(0,-.216,1.535),(.038,.035,.027),M['skin']);bone_parent(nose,rig,'mixamorig:Head')
    lip=curve('ASQ | upper lip', [(-.043,-.205,1.485),(0,-.213,1.478),(.043,-.205,1.485)],M['leather'],.006);bone_parent(lip,rig,'mixamorig:Head')
    lip=curve('ASQ | lower lip', [(-.035,-.204,1.47),(0,-.211,1.466),(.035,-.204,1.47)],M['skin'],.007);bone_parent(lip,rig,'mixamorig:Head')
    for side in (-1,1):
        brow_obj=curve('ASQ | shaped eyebrow',[(side*.035,-.185,1.635),(side*.070,-.197,1.651),(side*.112,-.185,1.638)],brow,.012);bone_parent(brow_obj,rig,'mixamorig:Head')
    for x in (-.065,.065):
        a=ball('ASQ | eye',(x,-.17,1.59),(.032,.018,.017),eye);bone_parent(a,rig,'mixamorig:Head')
        b=ball('ASQ | iris',(x,-.187,1.59),(.012,.007,.012),iris);bone_parent(b,rig,'mixamorig:Head')
    for side in (-1,1):
        foot_bone='mixamorig:LeftFoot' if side>0 else 'mixamorig:RightFoot'
        hand_bone='mixamorig:LeftHand' if side>0 else 'mixamorig:RightHand'
        boot=cube('ASQ | reinforced field boot',(side*.105,-.055,.075),(.19,.34,.15),M['rubber'],.05);bone_parent(boot,rig,foot_bone)
        palm=ball('ASQ | reinforced glove palm',(side*.66,-.035,1.39),(.075,.075,.055),M['leather']);bone_parent(palm,rig,hand_bone)
        glove=cube('ASQ | glove cuff',(side*.66,-.01,1.39),(.105,.11,.09),M['leather'],.025);bone_parent(glove,rig,hand_bone)
    # Original fictional prop. It is aligned with the character's forward axis (-Y)
    # and follows the chest so it stays composed during the authored hand performance.
    for name,loc,size,material,bevel in [
        ('rubber stock',(0,.27,1.27),(.105,.24,.11),M['rubber'],.03),
        ('machined receiver',(0,.055,1.27),(.13,.28,.12),M['metal'],.025),
        ('handguard',(0,-.22,1.27),(.105,.29,.095),M['vest'],.022),
        ('barrel',(0,-.51,1.27),(.038,.31,.038),M['metal'],.01),
        ('optic',(0,.045,1.39),(.10,.10,.065),M['glass'],.018),
        ('magazine',(0,.075,1.13),(.085,.12,.20),M['rubber'],.02),
        ('top rail',(0,-.15,1.355),(.034,.33,.022),M['brass'],.008),
        ('front sight',(0,-.43,1.36),(.045,.04,.065),M['metal'],.009)]:
        obj=cube('ASQ prop | '+name,loc,size,material,bevel);bone_parent(obj,rig,bone)
    sling=curve('ASQ prop | fabric sling',[(-.17,.19,1.42),(-.22,.15,1.08),(0,.21,.98),(.20,.18,1.39)],M['leather'],.014);bone_parent(sling,rig,bone)
    R['wardrobe']='Original field jacket, layered vest, webbing, pouches, belt, pack, radio, boots, gloves and prop'

def animate(rig):
    P=rig.pose.bones
    seq={
    'mixamorig:Head':[(1,(0,0,0)),(56,(0,.04,.03)),(108,(0,-.08,.05)),(156,(0,.05,-.03)),(192,(0,.03,0))],
    'mixamorig:Spine':[(1,(0,0,0)),(64,(0,0,-.025)),(124,(0,0,.035)),(192,(0,0,0))],
    'mixamorig:Spine1':[(1,(0,0,0)),(82,(.04,0,-.03)),(138,(0,0,.04)),(192,(0,0,0))}
    for name,keys in seq.items():
        if name not in P:continue
        pb=P[name];pb.rotation_mode='XYZ'
        for frame,rot in keys:pb.rotation_euler=rot;pb.keyframe_insert('rotation_euler',frame=frame,group='ASQ performance')
    for frame,angle in [(1,0),(65,0),(118,math.radians(-8)),(160,math.radians(-4)),(192,0)]:
        rig.rotation_euler.z=angle;rig.keyframe_insert('rotation_euler',frame=frame,index=2)
    # Two-bone IK gives the arms actual grip targets instead of leaving the MPFB
    # mannequin in its default T-pose or keying arbitrary local Euler rotations.
    def make_target(name,points,display='SPHERE'):
        ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob)
        ob.empty_display_type=display;ob.empty_display_size=.055;ob.hide_render=True;ob.parent=rig
        for frame,loc in points:
            ob.location=loc;ob.keyframe_insert('location',frame=frame,group='ASQ grip choreography')
        return ob
    right_target=make_target('ASQ IK | right hand grip',[
        (1,(-.65826,.01768,1.4071)),(72,(-.65826,.01768,1.4071)),
        (122,(-.15,.045,1.275)),(158,(-.15,.045,1.275)),(192,(-.15,.045,1.275))])
    left_target=make_target('ASQ IK | left support hand',[
        (1,(.65844,.01486,1.39337)),(72,(.65844,.01486,1.39337)),
        (122,(.15,-.225,1.275)),(158,(.15,-.225,1.275)),(192,(.15,-.225,1.275))])
    right_pole=make_target('ASQ IK | right elbow pole',[
        (1,(-.42,.16,1.40)),(72,(-.42,.16,1.40)),(122,(-.37,.17,1.18)),(192,(-.37,.17,1.18))],'CIRCLE')
    left_pole=make_target('ASQ IK | left elbow pole',[
        (1,(.42,.16,1.40)),(72,(.42,.16,1.40)),(122,(.37,.17,1.18)),(192,(.37,.17,1.18))],'CIRCLE')
    for bone,target,pole in [
        ('mixamorig:RightForeArm',right_target,right_pole),
        ('mixamorig:LeftForeArm',left_target,left_pole)]:
        if bone not in P: raise RuntimeError('Required MPFB IK bone is missing: '+bone)
        ik=P[bone].constraints.new('IK');ik.name='ASQ | authored two-bone grip IK'
        ik.target=target;ik.pole_target=pole;ik.chain_count=2;ik.iterations=64;ik.use_stretch=False
    R['performance']='Head/spine performance plus two-bone IK hand choreography and root turn'

def building(name,x,y,w,d,h,facade,floors=2):
    cube(name+' | masonry shell',(x,y,h/2),(w,h,d),facade,.055)
    for fl in range(floors):
        z=.65+fl*(h-.8)/max(1,floors-1)
        for j in range(max(2,int(w/1.1))):
            xx=x-w*.38+j*w*.76/max(1,max(2,int(w/1.1))-1)
            cube(name+' | concrete window reveal',(xx,y-d/2-.02,z),(.43,.035,.55),M['concrete'],.018)
            cube(name+' | smoked window glass',(xx,y-d/2-.045,z),(.34,.012,.42),M['glass'],.012)
            cube(name+' | cast sill',(xx,y-d/2-.07,z-.29),(.49,.10,.045),M['concrete'],.012)
            if (j+fl)%3==0:ball(name+' | warm window light',(xx,y-d/2-.052,z),(.07,.008,.15),M['warm'])
    for dx in (-w*.47,w*.47):cube(name+' | parapet',(x+dx,y,h+.17),(.1,d+.1,.34),M['concrete'],.018)
    cube(name+' | corrugated roof',(x,y,h+.33),(w+.15,d+.15,.08),M['tin'],.02)
    for k in range(int(d/.22)):
        yy=y-d*.46+k*d*.92/max(1,int(d/.22)-1);curve(name+' | zinc rib',[(x-w*.48,yy,h+.38),(x+w*.48,yy,h+.38)],M['metal'],.006)
    cube(name+' | faded awning',(x,y-d/2-.32,.95),(w*.94,.68,.10),M['vest'],.025,rot=(math.radians(-7),0,0))

def rickshaw(x,y):
    for side in (-1,1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.37,minor_radius=.035,major_segments=40,minor_segments=10,location=(x+side*.4,y,.39),rotation=(math.pi/2,0,0));o=bpy.context.object;o.name='ASQ set | rickshaw wheel';o.data.materials.append(M['rubber'])
        for i in range(12):
            a=math.tau*i/12;curve('ASQ set | wheel spoke',[(x+side*.4,y,.39),(x+side*.4+.34*math.cos(a),y,.39+.34*math.sin(a))],M['metal'],.007)
    cube('ASQ set | rickshaw chassis',(x,y,.55),(1.25,.2,.12),M['metal'],.04)
    cube('ASQ set | cushioned passenger seat',(x,y-.08,.83),(.73,.40,.18),M['leather'],.09)
    for side in (-1,1):curve('ASQ set | curved hood frame',[(x+side*.31,y,.5),(x+side*.38,y-.06,1.15),(x+side*.4,y+.06,1.35)],M['brass'],.018)
    ball('ASQ set | painted rickshaw hood',(x,y+.03,1.42),(.62,.44,.13),M['vest'])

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

def light(name,loc,target,color,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()

def text_obj(name,text,loc,size,material,extrude=0,bevel=0,align='LEFT'):
    d=bpy.data.curves.new(name,'FONT');d.body=text;d.size=size;d.extrude=extrude;d.bevel_depth=bevel;d.bevel_resolution=3;d.align_x=align;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.data.materials.append(material);return o

def camera_and_lobby(body):
    data=bpy.data.cameras.new('ASQ cinematic 48mm prime');cam=bpy.data.objects.new('ASQ authored camera',data);bpy.context.collection.objects.link(cam);bpy.context.scene.camera=cam;data.lens=48;data.dof.use_dof=True;data.dof.aperture_fstop=2.8
    focus=bpy.data.objects.new('ASQ | portrait focus point',None);bpy.context.collection.objects.link(focus);focus.location=(0,-.06,1.53);data.dof.focus_object=focus
    target=bpy.data.objects.new('ASQ camera target',None);bpy.context.collection.objects.link(target);con=cam.constraints.new('TRACK_TO');con.target=target;con.track_axis='TRACK_NEGATIVE_Z';con.up_axis='UP_Y'
    shots=[(1,(0,-12,3),(0,0,1.2)),(48,(-1.4,-9,2.6),(0,0,1.3)),(72,(-.55,-5.8,2),(0,-.05,1.52)),(120,(1.15,-4.7,2),(0,-.04,1.53)),(156,(4.2,-8.5,2.9),(0,1.3,1.7)),(FRAMES,(3.7,-9,2.6),(0,1,1.55))]
    for frame,loc,tgt in shots:
        cam.location=loc;cam.keyframe_insert('location',frame=frame);target.location=tgt;target.keyframe_insert('location',frame=frame)
    for f,lens in [(1,42),(70,52),(120,68),(156,48),(FRAMES,48)]:data.lens=lens;data.keyframe_insert('lens',frame=f)
    gold=mat('ASQ UI | champagne',(.88,.50,.17),.25,.2,80,.03,2.3);white=mat('ASQ UI | ivory',(.8,.87,.9),.35,0,80,0,1.1);muted=mat('ASQ UI | muted cyan',(.28,.45,.52),.4,0,80,0,.9)
    logo=text_obj('ASQ title | extruded A-SQUARE','A-SQUARE',(-2.55,3.1,3.7),.92,M['metal'],.065,.012);logo.rotation_euler=(math.pi/2,0,0);logo.scale=(.001,)*3;logo.keyframe_insert('scale',frame=128);logo.scale=(1,)*3;logo.keyframe_insert('scale',frame=158)
    curve('ASQ title | amber light line',[(-2.5,3.08,3.45),(-.1,3.08,3.45),(2.6,3.08,3.45)],M['brass'],.018)
    def overlay(label,body,x,y,size,material,frame):
        o=text_obj(label,body,(x+.32,y,-5),size,material);o.parent=cam
        o.location=(x+.32,y,-5);o.keyframe_insert('location',frame=max(1,frame-12))
        o.scale=(.001,)*3;o.keyframe_insert('scale',frame=max(1,frame-12))
        o.location=(x,y,-5);o.keyframe_insert('location',frame=frame)
        o.scale=(1,)*3;o.keyframe_insert('scale',frame=frame)
    overlay('A-SQUARE UI title','A-SQUARE',-1.47,.62,.36,gold,142)
    overlay('A-SQUARE UI subtitle','BANGLADESH  /  OPEN-WORLD ACTION',-1.45,.40,.085,muted,146)
    overlay('A-SQUARE UI profile','PLAYER 01  /  LV. 08',-1.45,.24,.095,white,148)
    overlay('A-SQUARE UI rank','SILVER III  /  2,450 CR',-1.45,.08,.073,muted,150)
    # Camera-space menu rail makes the primary action legible against the live scene.
    play_panel=cube('ASQ UI | primary play panel',(.92,-.12,-5.12),(2.55,.34,.025),M['glass'],.055)
    play_panel.parent=cam;play_panel.location=(.92,-.12,-5.12)
    play_edge=cube('ASQ UI | play accent edge',(-.34,-.12,-5.095),(.045,.25,.018),M['gold'],.018)
    play_edge.parent=cam;play_edge.location=(-.34,-.12,-5.095)
    overlay('A-SQUARE UI play','01   PLAY  /  STORY & OPEN WORLD',-.16,-.12,.15,gold,152)
    overlay('A-SQUARE UI Last Stand','02   LAST STAND  /  SOLO SURVIVAL',-.16,-.35,.085,white,155)
    overlay('A-SQUARE UI Strike Front','03   STRIKE FRONT  /  SQUAD OR SOLO',-.16,-.55,.085,white,158)
    bar=cube('ASQ UI | world-data track',(.75,-.88,-5.08),(1.82,.022,.015),M['metal'],.006)
    bar.parent=cam;bar.location=(.75,-.88,-5.08)
    fill=cube('ASQ UI | animated world-data fill',(.75,-.88,-5.055),(1.82,.034,.012),M['gold'],.008)
    fill.parent=cam;fill.location=(.75,-.88,-5.055);fill.scale.x=.001;fill.keyframe_insert('scale',frame=148)
    fill.scale.x=.64;fill.keyframe_insert('scale',frame=161)
    overlay('A-SQUARE UI world data','WORLD DATA   •   SHARIATPUR DISTRICT   •   64% READY',-.16,-.73,.07,muted,161)
    overlay('A-SQUARE UI footer','LOADOUT     OPERATORS     EVENTS     SETTINGS',-.16,-1.08,.064,muted,164)
    R['lobby_hierarchy']='Profile/rank; primary Play; separate Last Stand and Strike Front; world download; secondary navigation'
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

def main():
    t=time.time();bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    mats();body,rig=make_human();wardrobe(body,rig);animate(rig);location();camera_and_lobby(body)
    s=bpy.context.scene;s.frame_start=1;s.frame_end=FRAMES;s.render.fps=FPS;s.render.engine='CYCLES';s.cycles.samples=SAMPLES;s.cycles.use_denoising=True;s.cycles.preview_samples=8;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
    s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=75;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8';s.render.use_motion_blur=True;s.render.motion_blur_shutter=.32;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('ASQ | blue-hour monsoon') if not bpy.data.worlds else bpy.data.worlds[0];s.world=w;w.use_nodes=True;bg=w.node_tree.nodes.get('Background');bg.inputs['Color'].default_value=(.018,.032,.052,1);bg.inputs['Strength'].default_value=.28
    light('ASQ light | moonlit river key',(0,-4,8),(0,0,1.1),(.32,.56,.82),3200,7);light('ASQ light | warm shop bounce',(-9,1,4),(0,0,1.4),(1,.39,.16),1900,5);light('ASQ light | cyan rim',(5,3,5),(0,0,1.2),(.12,.55,.78),2600,3);light('ASQ light | face key',(-2,-3,3),(0,0,1.6),(.95,.72,.52),800,2);light('ASQ light | wet street',(1,-1,4),(0,3,0),(.15,.38,.54),1200,5)
    gpu_setup(s);(OUT/'frames').mkdir(exist_ok=True);s.render.filepath=str(OUT/'frames'/'asquare_');s.frame_set(1)
    blend=OUT/'ASquare_Intro_Production.blend';bpy.ops.wm.save_as_mainfile(filepath=str(blend));R.update({'blend_file':str(blend),'resolution':'960x540','setup_seconds':round(time.time()-t,1)})
    (OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2));print('ASQUARE_SCENE_BUILD_REPORT='+json.dumps(R),flush=True)
    start=int(os.getenv('ASQ_START_FRAME','1'));end=min(FRAMES,int(os.getenv('ASQ_END_FRAME',str(FRAMES))))
    skipped=0
    for frame in range(start,end+1):
        frame_path=OUT/'frames'/f'asquare_{frame:04d}.png'
        if os.getenv('ASQ_RESUME','1')=='1' and frame_path.is_file() and frame_path.stat().st_size>1500:
            skipped+=1
        else:
            s.frame_set(frame);s.render.filepath=str(frame_path);bpy.ops.render.render(write_still=True)
        if frame%12==0 or frame==end:print(f'ASQ_RENDER_PROGRESS {frame}/{end} (reused {skipped})',flush=True)
    R.update({'rendered_range':[start,end],'skipped_existing_frames':skipped,'render_complete':start==1 and end==FRAMES,'elapsed_seconds':round(time.time()-t,1)});(OUT/'scene_build_report.json').write_text(json.dumps(R,indent=2));print('ASQUARE_FINAL_REPORT='+json.dumps(R),flush=True)

if __name__=='__main__':
    try:main()
    except Exception:(OUT/'scene_build_error.txt').write_text(traceback.format_exc());raise
