import bpy,math,random,sys
from mathutils import Vector
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
class NT:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.n=s.m.node_tree.nodes; s.l=s.m.node_tree.links; s.b=next(x for x in s.n if x.type=='BSDF_PRINCIPLED')
    def add(s,t,**k):
        x=s.n.new(t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def math(s,op,a,b=None):
        x=s.add('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l.new(v,x.inputs[i])
        return x.outputs[0]
def fabric(name,col,length,bar=None,stripes=0):
    t=NT(name);uv=t.add('ShaderNodeUVMap');sep=t.add('ShaderNodeSeparateXYZ');t.l.new(uv.outputs[0],sep.inputs[0]);U,V=sep.outputs[0],sep.outputs[1]
    # twill weave and stitching rows, in metres
    a=t.math('SINE',t.math('MULTIPLY',t.math('ADD',U,V),2*math.pi/.0011)); b=t.math('SINE',t.math('MULTIPLY',t.math('SUBTRACT',U,V),2*math.pi/.0011))
    weave=t.math('MULTIPLY',t.math('ADD',a,b),.25)
    row=t.math('ABSOLUTE',t.math('SINE',t.math('MULTIPLY',V,math.pi/.0045))); groove=t.math('SUBTRACT',1,t.math('POWER',t.math('SUBTRACT',1,row),6))
    dash=t.math('MULTIPLY',t.math('GREATER_THAN',t.math('SINE',t.math('MULTIPLY',U,2*math.pi/.0035)),-.45),t.math('LESS_THAN',row,.13))
    h=t.math('ADD',t.math('MULTIPLY',weave,.22),t.math('ADD',groove,t.math('MULTIPLY',dash,.55)))
    nz=t.add('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=55;nz.inputs['Detail'].default_value=8
    tc=t.add('ShaderNodeTexCoord');t.l.new(tc.outputs['Object'],nz.inputs['Vector'])
    bump=t.add('ShaderNodeBump');bump.inputs['Strength'].default_value=.75;bump.inputs['Distance'].default_value=.0006;t.l.new(h,bump.inputs['Height'])
    b2=t.add('ShaderNodeBump');b2.inputs['Strength'].default_value=.35;b2.inputs['Distance'].default_value=.002;t.l.new(nz.outputs[0],b2.inputs['Height']);t.l.new(bump.outputs[0],b2.inputs['Normal']);t.l.new(b2.outputs[0],t.b.inputs['Normal'])
    def mix(fac,x,y):
        m=t.add('ShaderNodeMix',data_type='RGBA');i=[q for q in m.inputs if q.type=='RGBA'];f=m.inputs[0]
        if isinstance(fac,(int,float)): f.default_value=fac
        else: t.l.new(fac,f)
        for s,v in((i[0],x),(i[1],y)):
            if isinstance(v,tuple): s.default_value=(*v,1)
            else: t.l.new(v,s)
        return next(o for o in m.outputs if o.type=='RGBA')
    dark=tuple(c*.62 for c in col); lite=tuple(min(1,c*1.12+.012) for c in col)
    ramp=t.add('ShaderNodeMapRange');ramp.inputs[1].default_value=.35;ramp.inputs[2].default_value=.7;t.l.new(nz.outputs[0],ramp.inputs[0])
    c=mix(ramp.outputs[0],dark,lite)
    if bar:
        inb=t.math('MULTIPLY',t.math('GREATER_THAN',U,length-.16),t.math('LESS_THAN',U,length-.055)); c=mix(inb,c,bar)
        for k in range(stripes):
            p=length-.15+k*.018; c=mix(t.math('MULTIPLY',t.math('GREATER_THAN',U,p),t.math('LESS_THAN',U,p+.009)),c,(.78,.77,.73))
    t.l.new(c,t.b.inputs['Base Color']);t.b.inputs['Roughness'].default_value=.88
    t.b.inputs['Sheen Weight'].default_value=.35;t.b.inputs['Sheen Roughness'].default_value=.45;t.b.inputs['Specular IOR Level'].default_value=.25
    return t.m
def roll(name,col,loc,L=2.1,tail=.13,rot=0,seed=0,bar=(.012,.012,.014),stripes=0,W=.042,th=.0036):
    rnd=random.Random(seed);p=th*1.12;r0=.006;N=1500;ph=[rnd.uniform(0,6.28) for _ in range(6)]
    pts=[];ang=0;s=0;ds=L/N;cx=cy=None;k=0
    for i in range(N+1):
        s=i*ds
        if s<L-tail:
            r=r0+p*ang/(2*math.pi); rr=r*(1+.012*math.sin(2*ang+ph[0])+.008*math.sin(3*ang+ph[1]));x,y=rr*math.cos(ang),rr*math.sin(ang);pts.append((x,y));ang+=ds/max(r,.004)
        else:
            if cx is None:
                (x0,y0),(x1,y1)=pts[-2],pts[-1];h=math.atan2(y1-y0,x1-x0);cx,cy=x1,y1;q=0
            q=(s-(L-tail))/tail;h+=ds*(9*(1-q)**2-7*q*q);cx+=ds*math.cos(h);cy+=ds*math.sin(h);pts.append((cx,cy))
    M=10;v=[];uvs=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(N,i+1)];d=Vector((b[0]-a[0],b[1]-a[1])).normalized();n=Vector((-d.y,d.x));u=i*ds
        lift=.0009*math.sin(u*31+ph[2])+.0007*math.sin(u*83+ph[3])
        ring=[]
        for j in range(M+1): ring.append((th/2*(1-.55*abs(2*j/M-1)**6),j/M))
        for j in range(M,-1,-1): ring.append((-th/2*(1-.55*abs(2*j/M-1)**6),j/M))
        for o,z in ring:
            v.append((x+n.x*o,y+n.y*o,max(.0003,.001+z*W+lift*(.3+z))));uvs.append((u,z*W))
    R=2*(M+1);f=[(i*R+j,(i+1)*R+j,(i+1)*R+(j+1)%R,i*R+(j+1)%R) for i in range(N) for j in range(R)]
    f+=[tuple(range(R)),tuple(range(N*R,(N+1)*R))]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);ul=me.uv_layers.new()
    for lp in me.loops: ul.data[lp.index].uv=uvs[lp.vertex_index]
    for pl in me.polygons: pl.use_smooth=True
    me.materials.append(fabric(name,col,L,bar,stripes));o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler[2]=rot;bpy.context.collection.objects.link(o);return o
def mat_floor():
    t=NT('mat');tc=t.add('ShaderNodeTexCoord');sep=t.add('ShaderNodeSeparateXYZ');t.l.new(tc.outputs['Object'],sep.inputs[0]);X,Y=sep.outputs[0],sep.outputs[1]
    # woven tatami imprint
    a=t.math('ABSOLUTE',t.math('SINE',t.math('MULTIPLY',X,math.pi/.0052)));c=t.math('SINE',t.math('ADD',t.math('MULTIPLY',Y,2*math.pi/.011),t.math('MULTIPLY',t.math('FLOOR',t.math('DIVIDE',X,.0052)),math.pi)))
    h=t.math('MULTIPLY',t.math('POWER',a,.6),t.math('ADD',.7,t.math('MULTIPLY',c,.3)))
    bp=t.add('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.0009;t.l.new(h,bp.inputs['Height']);t.l.new(bp.outputs[0],t.b.inputs['Normal'])
    nz=t.add('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=10;nz.inputs['Roughness'].default_value=.65;t.l.new(tc.outputs['Object'],nz.inputs['Vector'])
    r=t.add('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.75;r.inputs[3].default_value=.34;r.inputs[4].default_value=.62;t.l.new(nz.outputs[0],r.inputs[0]);t.l.new(r.outputs[0],t.b.inputs['Roughness'])
    cr=t.add('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.030,.034,.042,1);cr.color_ramp.elements[1].color=(.058,.064,.076,1);t.l.new(nz.outputs[0],cr.inputs[0]);t.l.new(cr.outputs[0],t.b.inputs['Base Color'])
    for y0,x0 in((-1.62,-1.62),(.385,-1.62),(-1.62,.385),(.385,.385)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x0+1,y0+1,-.02));o=bpy.context.object;o.scale=(2,2,.04);bpy.ops.object.transform_apply(location=True,scale=True)
        b=o.modifiers.new('b','BEVEL');b.width=.006;b.segments=5;o.data.materials.append(t.m)
        for pl in o.data.polygons: pl.use_smooth=True
def light(loc,target,size,power,col):
    d=bpy.data.lights.new('a','AREA');d.size=size;d.energy=power;d.color=col;o=bpy.data.objects.new('a',d);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
def build():
    reset();mat_floor()
    roll('blue',(.012,.075,.42),(0,0,0),rot=2.55,seed=3,stripes=2)
    roll('white',(.72,.70,.65),(-.105,.17,0),rot=2.9,seed=5,stripes=3)
    roll('purple',(.105,.018,.21),(.095,.20,0),rot=.2,seed=8,stripes=1)
    roll('brown',(.105,.040,.014),(-.075,.37,0),rot=2.8,seed=9)
    roll('black',(.010,.010,.011),(.085,.42,0),rot=.3,seed=12,bar=(.42,.012,.012))
    light((-.9,1.1,.95),(0,.05,0),.6,34,(1,.80,.58));light((1.2,-.5,1.1),(0,0,0),1.0,13,(.62,.78,1));light((.1,-.9,1.5),(0,0,0),.9,9,(1,.95,.9))
    r=random.Random(4)
    for i in range(22):
        m=NT('g%d'%i);m.b.inputs['Emission Color'].default_value=(*r.choice([(1,.68,.34),(1,.80,.55),(.55,.74,1)]),1);m.b.inputs['Emission Strength'].default_value=r.uniform(10,40)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r.uniform(.02,.04),location=(r.uniform(-1.1,1.1),r.uniform(3.2,4.6),r.uniform(.02,.75)));bpy.context.object.data.materials.append(m.m)
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.10,.13,.19,1);bg.inputs[1].default_value=.4
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);bpy.context.collection.objects.link(cam);sc=bpy.context.scene;sc.camera=cam;cd.lens=52;cd.sensor_fit='VERTICAL';cd.sensor_height=36
    cd.dof.use_dof=True;cd.dof.aperture_fstop=5.0;cd.dof.aperture_blades=7
    return sc,cam
def aim(cam,pos,tgt,focus):
    cam.location=pos;cam.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler();fw=(Vector(tgt)-Vector(pos)).normalized();cam.data.dof.focus_distance=(Vector(focus)-Vector(pos)).dot(fw)
def settings(sc,w,h,spp):
    sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=spp;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=5
    sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.resolution_percentage=100;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;sc.render.image_settings.file_format='PNG'
