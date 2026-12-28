# sc.py <что> <масштаб> <проб> <файл> — места «Закулисья»
import os
import sys; WHAT=sys.argv[1]; sys.argv=[sys.argv[0]]+sys.argv[2:]
exec(open('/home/claude/zak/lib3d.py').read())
W_,HH=3.3,3.7
def wallm(n,dir_='Y'):
    wall=mat(n,(.72,.52,.13),.8); noise(wall,(1,1,1),2.2,6,(.68,.54,.09),(.86,.71,.18),.12,.01)
    T=wall.node_tree;K=T.links;b=T.nodes['Principled BSDF'];g=nd(wall,'ShaderNodeNewGeometry')
    wv=nd(wall,'ShaderNodeTexWave',wave_type='BANDS',bands_direction=dir_);wv.inputs['Scale'].default_value=2.6;K.new(g.outputs['Position'],wv.inputs['Vector'])
    src=b.inputs['Base Color'].links[0].from_socket;mx=nd(wall,'ShaderNodeMixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=.30;K.new(src,mx.inputs[1]);K.new(wv.outputs[0],mx.inputs[2])
    sx=nd(wall,'ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],sx.inputs[0]);mr=nd(wall,'ShaderNodeMapRange');mr.inputs['From Min'].default_value=.1;mr.inputs['From Max'].default_value=1.1;K.new(sx.outputs['Z'],mr.inputs[0])
    m2=nd(wall,'ShaderNodeMixRGB');K.new(mr.outputs[0],m2.inputs[0]);m2.inputs[1].default_value=(.38,.26,.05,1);K.new(mx.outputs[0],m2.inputs[2]);K.new(m2.outputs[0],b.inputs['Base Color']);return wall
wall=wallm('wall');wallx=wallm('wallx','X')
carp=mat('carp',(.42,.29,.10),.95);noise(carp,(1,1,1),3,12,(.30,.22,.065),(.50,.40,.15),.6,.03)
ceil=mat('ceil',(.70,.60,.36),.9);noise(ceil,(1,1,1),9,8,(.62,.53,.28),(.76,.68,.42),.25,.01);rail=mat('rail',(.55,.47,.28),.6);skirt=mat('sk',(.50,.36,.09),.55)
_L={}
def lamp(x,y,p,sx=1.1,sy=2.2,z=HH,e=170,col=(1,.95,.70)):
    k=round(p,2)
    if k not in _L:_L[k]=mat(f'l{k}',(1,1,1),.4,em=(1,.95,.72),es=max(.02,p*9))
    box(x,y,z+.04,sx,sy,.05,_L[k],.01)
    if p>.02: area(x,y,z-.02,sx,sy,p*e,col)
def area(x,y,z,sx,sy,e,col,rot=None):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z)
    if rot:o.rotation_euler=rot
def shell(y0,y1,x=20):
    c=(y0+y1)/2;L=y1-y0
    box(0,c,-.05,2*x,L,.1,carp,0);box(0,c,HH+.12,2*x,L,.1,ceil,0)
    for i in range(-12,13): box(i*1.2,c,HH+.045,.05,L,.04,rail,0)
    y=math.ceil(y0/1.2)*1.2
    while y<y1: box(0,y,HH+.045,2*x,.05,.04,rail,0);y+=1.2
def walls(plan):
    for s_,q in plan:
        for a,b in q: box(s_*(W_+.2),(a+b)/2,HH/2,.4,b-a,HH,wall,.02);box(s_*(W_-.02),(a+b)/2,.11,.05,b-a,.22,skirt,.01);box(s_*(W_+3.4),(a+b)/2,HH/2,.3,b-a+3,HH,wall,0)
def cam(loc,tgt,lens=25,ortho=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=400
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=loc;t=Vector(tgt)-Vector(loc);o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();s.camera=o;return o
def world(c,k):
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1);w.node_tree.nodes['Background'].inputs[1].default_value=k
def out(W,H,f=OUT):
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.06
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.35;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.filepath=f;bpy.ops.render.render(write_still=True)
world((.02,.015,.004),.35)
if WHAT.startswith('hall'):                                         # hall3 — все лампы, hall2, hall1 — гаснут из глубины
    shell(-6,44)
    walls(((-1,((-5,4.4),(6.6,12),(14.4,19.4),(21.6,26.6),(28.8,43))),(1,((-5,1.2),(3.6,9.8),(12,17),(19.4,24.4),(26.4,43)))));box(0,43,HH/2,9,.4,HH,wallx,0)
    P={'3':(1.3,1,.95,.9,.9,.85,.8,.8),'2':(1.3,.95,.10,0,0,0,0,0),'1':(1.1,0,0,0,0,0,0,0)}[WHAT[4]]
    for i,p in enumerate(P): lamp(0,-1.8+4.8*i,p)
    cam((0,-4.4,1.25),(0,12,1.75));out(2560,1440)
if WHAT=='run':                                                    # круг погони: шаг 4,8 м = 18 кадров
    T=4.8;shell(-14,70)
    walls(((-1,[(-14.4+k*T,-14.4+k*T+3.1) for k in range(18)]),(1,[(-16.8+k*T,-16.8+k*T+3.1) for k in range(18)])))
    for i in range(-3,14): lamp(0,i*T,1)
    c=cam((0,-4.4,1.25),(0,12,1.75))
    N=18
    for k in range(N):
        f=f'/home/claude/zak/r/run{k:02d}.jpg'
        if os.path.exists(f): continue
        c.location.y=-4.4-T*k/N+4.8;out(1920,1080,f)
if WHAT=='side':                                                   # длинная стена, вид сбоку
    box(0,-2,-.05,60,20,.1,carp,0);box(0,.2,HH+.12,60,3.2,.1,ceil,0)
    x=-20
    for w,g in ((9,2.4),(13,2.4),(8,2.4),(12,0)): box(x+w/2,1.2,HH/2,w,.4,HH,wallx,.02);box(x+w/2,.98,.11,w,.05,.22,skirt,.01);box(x+w+g/2,4.2,HH/2,g+4,.3,HH,wallx,0);x+=w+g
    for i in range(-16,17): box(i*1.2,.2,HH+.045,.05,3.2,.04,rail,0)
    for i in range(-4,5): lamp(i*4.8,-.5,.75,2.2,.9);area(i*4.8,-5,6,2,2,75,(1,.95,.70))
    c=cam((0,-14,5.0),(0,0,1.42),25,30.);out(5760,1080)
if WHAT=='top':                                                    # лабиринт сверху, без потолка
    box(0,0,-.05,60,40,.1,carp,0);random.seed(5)
    M=[l for l in open('/home/claude/zak/maze.txt').read().split('\n') if l]
    C=2.;H0=len(M);W0=len(M[0]);top=mat('tp',(.16,.12,.04),.9)
    for j,l in enumerate(M):
        for i,q in enumerate(l):
            x=(i-W0/2+.5)*C;y=(H0/2-j-.5)*C
            if q=='#': box(x,y,1.1,C,C,2.2,wall if (i+j)%2 else wallx,0);box(x,y,2.22,C,C,.06,top,0)
            elif (i*3+j*5)%7==0: area(x,y,4.2,1.2,1.2,120,(1,.95,.70))
    area(0,0,22,40,26,4200,(1,.93,.66));cam((0,-7.,27),(0,-.4,0),25);out(2560,1440)
if WHAT=='shop':                                                   # бесконечный супермаркет
    fl=mat('fl',(.80,.83,.86),.12,coat=.4);noise(fl,(1,1,1),1.5,3,(.74,.78,.82),(.86,.88,.90));wh=mat('wh',(.85,.87,.90),.4);gr=mat('gr',(.60,.63,.68),.6);red=mat('rd',(.80,.03,.03),.4);ye=mat('ye',(1,.75,.05),.4,em=(1,.70,.03),es=.6)
    box(0,60,-.05,80,150,.1,fl,0);box(0,60,6.3,80,150,.1,gr,0);random.seed(3)
    cs=[(.85,.05,.05),(1,.45,.03),(1,.78,.05),(.10,.55,.16),(.04,.30,.75),(.45,.10,.60),(.95,.35,.55),(.10,.65,.70),(.95,.93,.88),(.35,.18,.08)];CM=[mat(f'c{i}',c,.35,coat=.3) for i,c in enumerate(cs)]
    ME={}
    def goods(M,k):                                               # полоса коробок одной сеткой
        me=bpy.data.meshes.new('g');v=[];f=[];mi=[]
        y=0
        while y<5.8:
            w=random.choice((.22,.28,.34));c=random.randrange(len(CM));rep=random.randint(2,5)
            for _ in range(rep):
                if y+w>5.9:break
                h=random.choice((.42,.50,.56)) if _==0 else h
                for st in (0,) :
                    a=len(v);v+=[(q*.21,y+r*(w-.03),t*h) for q in(-1,1) for r in(0,1) for t in(0,1)];f+=[(a,a+1,a+3,a+2),(a+4,a+6,a+7,a+5),(a,a+4,a+5,a+1),(a+2,a+3,a+7,a+6),(a+1,a+5,a+7,a+3)];mi+=[c]*5
                y+=w
            y+=.03
        me.from_pydata(v,[],f);[me.materials.append(m) for m in CM]
        for p,m in zip(me.polygons,mi):p.material_index=m
        return me
    G=[goods(None,k) for k in range(10)]
    for sx in (-22.5,-16.5,-10.5,-4.5,4.5,10.5,16.5,22.5):
        for r in range(18):
            y=2+r*7.4
            box(sx,y+3,1.75,.12,6,3.5,wh,0);box(sx,y+3,.12,1.5,6,.24,gr,0)
            for z in (.24,.92,1.60,2.28,2.96):
                box(sx,y+3,z,1.4,6,.04,wh,0);[box(sx+q*.72,y+3,z-.03,.02,6,.10,ye if z<3 else red,0) for q in(-1,1)]
                for q in(-1,1): o=link('g',random.choice(G));o.location=(sx+q*.42,y+.06,z+.02);o.scale=(1,1,1 if random.random()<.5 else -1) if 0 else (1,1,1)
    for i in range(24):
        for x in (-13.5,-7.5,0,7.5,13.5): 
            k='lx' 
            if k not in _L:_L[k]=mat('lx',(1,1,1),.4,em=(.93,.97,1),es=7)
            box(x,1+i*5.4,6.2,.5,4,.05,_L[k],0)
            if i<9 or x==0: area(x,1+i*5.4,6.1,.5,4,150,(.93,.97,1))
    # таблички «$0» висят на прутах
    def sign(x,y,z,t,m,sz=1.5):
        c=bpy.data.curves.new('t','FONT');c.body=t;c.size=sz;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.02;o=link('t',c);o.location=(x,y-.09,z);o.rotation_euler=(1.5708,0,0);c.materials.append(m)
    sg=mat('sg',(.85,.04,.04),.35)
    for y,x in ((9,-2.3),(9,2.3),(20,0),(33,-2.),(33,2.),(48,0)):
        box(x,y,4.55,2.9,.1,1.35,sg,.05);sign(x,y,4.55,'$0' if x else 'FREE',wh,1.15 if x else 1.0);[box(x+q*1.2,y,5.7,.03,.03,1.1,gr,0) for q in(-1,1)]
    world((.5,.55,.6),.12);cam((0,-4.6,1.55),(0,14,2.15),22);out(2560,1440)
