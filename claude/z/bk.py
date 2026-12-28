exec(open('/home/claude/can/lib3d.py').read())
# --- жёлтый коридор
W_,HH,L=3.3,3.7,46
wall=mat('wall',(.72,.52,.13),.8); noise(wall,(1,1,1),2.2,6,(.66,.53,.10),(.84,.70,.20),.12,.01)
T=wall.node_tree;K=T.links;b=T.nodes['Principled BSDF']
# обои: тонкие вертикальные полосы + пятна сырости у пола
wv=nd(wall,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='Y');wv.inputs['Scale'].default_value=2.6;g=nd(wall,'ShaderNodeNewGeometry');K.new(g.outputs['Position'],wv.inputs['Vector'])
src=b.inputs['Base Color'].links[0].from_socket;mx=nd(wall,'ShaderNodeMixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=.30;K.new(src,mx.inputs[1]);K.new(wv.outputs[0],mx.inputs[2])
sx=nd(wall,'ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],sx.inputs[0]);mr=nd(wall,'ShaderNodeMapRange');mr.inputs['From Min'].default_value=.1;mr.inputs['From Max'].default_value=1.1;K.new(sx.outputs['Z'],mr.inputs[0])
m2=nd(wall,'ShaderNodeMixRGB');K.new(mr.outputs[0],m2.inputs[0]);m2.inputs[1].default_value=(.36,.25,.05,1);K.new(mx.outputs[0],m2.inputs[2]);K.new(m2.outputs[0],b.inputs['Base Color'])
carp=mat('carp',(.42,.29,.10),.95);noise(carp,(1,1,1),3,12,(.30,.22,.065),(.50,.40,.15),.6,.03)
ceil=mat('ceil',(.70,.60,.36),.9);noise(ceil,(1,1,1),9,8,(.62,.51,.28),(.76,.66,.42),.25,.01);rail=mat('rail',(.55,.47,.28),.6);skirt=mat('sk',(.46,.30,.07),.55)
box(0,L/2-4,-.05,40,L+8,.1,carp,0)
box(0,L/2-4,HH+.12,40,L+8,.1,ceil,0)
for i in range(-12,13): box(i*1.2,L/2-4,HH+.045,.05,L+8,.04,rail,0)
for j in range(int((L+8)/1.2)): box(0,-4+j*1.2,HH+.045,30,.05,.04,rail,0)
# стены кусками, между ними тёмные проходы
for s_ in (-1,1):
    y=-5.;k=0
    for ln,gap in ((9.4,2.2),(5.4,2.4),(5.,2.2),(5.,2.2),(14,0)) if s_<0 else ((6.2,2.4),(6.2,2.2),(5.,2.4),(5.,2.),(14,0)):
        box(s_*(W_+.2),y+ln/2,HH/2,.4,ln,HH,wall,.02); box(s_*(W_-.02),y+ln/2,.11,.05,ln,.22,skirt,.01)
        box(s_*(W_+3.2),y+ln+gap/2,HH/2,.3,gap+6,HH,wall,0); y+=ln+gap
box(0,L-1,HH/2,9,.4,HH,wall,0)
# лампы: ближние горят, дальше тускнеют и гаснут
def lamp(x,y,p):
    M=mat(f'l{x}{y}',(1,1,1),.4,em=(1,.93,.66),es=max(.02,p*9)); box(x,y,HH+.04,1.1,2.2,.05,M,.01)
    if p>.02:
        l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=1.1;l.size_y=2.2;l.energy=p*170;l.color=(1,.95,.70);o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,HH-.02)
for y,p in ((-1.8,1.3),(3.,.85),(7.8,.14),(12.6,.0),(17.4,.0),(22.2,.0),(27,.0)):
    lamp(0,y,p)
# --- Тень: большой чёрный шар-сгусток, белые глаза, длинные руки по стенам
bl=mat('bl',(.004,.004,.006),.75); eye=mat('eye',(1,1,1),.3,em=(1,1,.94),es=5.); pup=mat('pup',(0,0,0),.4); SY=11.6
B0=ball(0,SY,1.75,1.85,bl,(1.18,.9,1.02),64)
random.seed(8)
for i in range(46):                                               # рваные клочья дыма по краю
    a=random.uniform(-.35,3.5);r=1.80;p0=(math.cos(a)*r*1.16,SY+.1,1.75+math.sin(a)*r);q=random.uniform(.25,.75);d=a+random.uniform(-.5,.5)
    tube([p0,(p0[0]+math.cos(d)*q*.6,SY+.1,p0[2]+math.sin(d)*q*.6),(p0[0]+math.cos(d+.5)*q,SY+.1,p0[2]+math.sin(d+.5)*q)],random.uniform(.05,.14),bl)
for sg,rr in ((-1,.52),(1,.60)):
    ball(sg*.74,SY-1.50,2.42,rr,eye,(1,.35,1.05)); ball(sg*.66,SY-1.74,2.30,.085,pup)
    box(sg*.80,SY-1.80,2.42+rr*.92,1.6,.12,.62,bl,.05,(0,sg*-.38,0))
TT=mat('tt',(1,.98,.9),.3,em=(1,.97,.85),es=1.6)
for i in range(13):
    x=(i-6)*.155;zz=1.42+.045*(abs(i-6)**1.35)*.62;h=.20 if i%2 else .27
    lathe(x,SY-1.60-.16+abs(x)**2*.18,zz,[(.075,0),(.045,-h*.55),(.004,-h)],TT,12)
def arm(P,r=.13,sc=1.,rot=0.):
    tube(P,r,bl);x,y,z=P[-1]
    for k in range(4):                                            # пальцы
        a=rot+(k-1.5)*.42;tube([(x,y,z),(x+math.sin(a)*.42*sc,y-.42*sc*math.cos(a)*.5,z+.42*sc*math.cos(a)),(x+math.sin(a)*.62*sc,y-.75*sc,z+.62*sc*math.cos(a)-.12)],.062*sc,bl)
arm([(-1.4,SY,1.8),(-2.6,SY-1.6,2.9),(-3.0,SY-4.2,2.5),(-3.05,SY-6.4,2.1)],.15,1.35,-.2)
arm([(1.4,SY,1.8),(2.6,SY-1.6,3.0),(3.0,SY-3.6,2.8),(3.05,SY-5.2,2.6)],.15,1.35,.2)
arm([(-1.2,SY,.8),(-2.,SY-2.4,.35),(-1.7,SY-5.2,.18)],.13,1.1,0)
arm([(1.2,SY,.8),(2.1,SY-2.0,.5),(1.9,SY-4.4,.18)],.13,1.1,0)
# туман тёплый в глубине убран: чёрная глубина держит глаза
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.015,.004,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
cam=bpy.data.cameras.new('c');cam.lens=25;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);co.location=(.0,-4.4,1.25)
t=Vector((0,12,1.75))-co.location;co.rotation_euler=t.to_track_quat('-Z','Y').to_euler();s.camera=co
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=int(SC*100)
s.cycles.samples=SPP;s.cycles.use_denoising=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.35
s.render.filepath=OUT;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
