# тоннель лаборатории: колбы, рёбра, мокрый пол, красная тревога. tun.py масштаб пробы файл
import sys,os;sys.path.insert(0,'/home/claude/z');sys.argv=[sys.argv[0]]+sys.argv[1:]
from lib3d import *
W_,H_=5.6,3.7
steel=noise(mat('st',(.10,.12,.15),.34,.9),sc=3,c0=(.055,.07,.09),c1=(.17,.20,.24),bump=.08,bd=.01)
dark=mat('dk',(.025,.03,.04),.4,.7)
panel=noise(mat('pn',(.55,.62,.68),.28,.1,coat=.4),sc=2.2,c0=(.34,.41,.47),c1=(.62,.70,.76),bump=.05,bd=.01)
floor=noise(mat('fl',(.06,.07,.09),.12,.5),sc=1.4,c0=(.03,.04,.055),c1=(.10,.12,.15),bump=.10,bd=.01)
red=mat('rd',(1,.05,.02),em=(1,.035,.015),es=16);wh=mat('wh',(1,1,1),em=(.55,.85,1),es=5)
gl=mat('gl',(.80,1,.90),.02,0,1,ior=1.2);
liq=mat('lq',(.01,.16,.03),.3,em=(.02,.55,.06),es=.75);bub=mat('bb',(.6,1,.5),.2,em=(.5,1,.35),es=2.2);sil=mat('sl',(.01,.05,.02),.8)
yel=mat('ye',(.95,.62,.03),.45)
box(0,14,-.06,W_+.6,34,.12,floor,0);box(0,14,H_+.06,W_+.6,34,.12,dark,0)
for k in range(12):
    y=.5+k*2.4
    for sg in(-1,1):
        x=sg*W_/2
        box(x+sg*.30,y+1.2,H_/2,.16,2.4,H_,dark,0)
        box(x-sg*.02,y,H_/2,.42,.34,H_,steel,.03)                         # ребро
        box(x-sg*.24,y,H_/2,.03,.07,H_*.80,red if k%2 else wh,.005)        # полоса света
        box(x+sg*.05,y+1.2,.32,.40,2.06,.64,steel,.03);box(x+sg*.05,y+1.2,H_-.36,.40,2.06,.72,panel,.03)
        for j in range(5): box(x-sg*.165,y+.42+j*.39,.60,.02,.22,.07,yel,.004,(.6,0,0))
        if k%3!=2 or k>5:                                                   # колба
            lathe(x+sg*.05,y+1.2,.64,[(.44,0),(.44,1.98)],liq,36);lathe(x+sg*.05,y+1.2,.64,[(.52,0),(.52,1.98)],gl,40,cap=False)
            for z in(.66,2.60): lathe(x+sg*.05,y+1.2,z,[(.60,0),(.62,.05),(.60,.12)],steel,40)
            for j in range(14): ball(x-sg*.40+sg*random.uniform(0,.05),y+1.2+random.uniform(-.24,.24),random.uniform(.85,2.5),random.uniform(.015,.045),bub)
            ball(x-sg*.27,y+1.2,1.45+.1*math.sin(k*2),.20,sil,(.7,1,1));ball(x-sg*.29,y+1.2,1.72,.09,sil)
        else: box(x+sg*.0,y+1.2,1.62,.30,2.0,1.98,panel,.03);box(x-sg*.16,y+1.2,1.62,.03,1.5,1.4,dark,.02);box(x-sg*.18,y+1.2,1.9,.02,1.1,.06,red,.0)
    box(0,y,H_-.10,W_,.34,.36,steel,.03)
    box(0,y+1.2,H_-.05,1.3,.5,.08,red if k%2==0 else dark,.02)
    box(0,y,.012,W_-.5,.10,.03,steel,.008)
for sg in(-1,1):
    for q,r in((.62,.07),(.82,.045),(1.0,.055)): tube([(sg*(W_/2-q),-1,H_-.24),(sg*(W_/2-q),14,H_-.24),(sg*(W_/2-q),29,H_-.24)],r,steel if q!=.82 else yel)
random.seed(8)
for i in range(70):                                                         # осколки на полу
    x,y=random.uniform(-2.3,2.3),random.uniform(1.5,10);m=random.uniform(.04,.13);box(x,y,.03,m,m*.6,.012,gl if i%3 else steel,.0,(random.uniform(-.4,.4),random.uniform(-.4,.4),random.uniform(0,3)))
def area(x,y,z,e,c,sz,rot):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
area(0,-1.2,3.0,150,(.80,.88,1),2.4,(math.radians(62),0,0));area(0,7,3.4,150,(1,.10,.06),2,(0,0,0));area(0,13,3.4,140,(1,.08,.05),2,(0,0,0));area(0,4,3.5,55,(.7,.85,1),1.8,(0,0,0))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1)
c=bpy.data.cameras.new('c');c.lens=21;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(.35,-1.1,1.25);t=Vector((-.35,10,1.55))-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',math.radians(-4));s.camera=o
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=8
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.5
s.render.image_settings.file_format='PNG';s.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
