# лаборатория первой сцены. lab.py масштаб проб файл камера(0 общий, 1 стол крупно)
import sys,os;sys.path.insert(0,'/home/claude/z');CAM=int(sys.argv[4]);sys.argv=[sys.argv[0]]+sys.argv[1:4]
from lib3d import *
steel=noise(mat('st',(.30,.33,.37),.28,.9),sc=3,c0=(.22,.25,.29),c1=(.42,.46,.50),bump=.05,bd=.01);dark=mat('dk',(.03,.035,.045),.4,.6)
wall=noise(mat('wl',(.60,.68,.74),.35,.05,coat=.3),sc=1.6,c0=(.42,.50,.57),c1=(.62,.70,.76),bump=.04,bd=.01);white=mat('wt',(.80,.84,.87),.25,.0,coat=.5)
floor=noise(mat('fl',(.4,.45,.5),.14,.1,coat=.6),sc=1.2,c0=(.22,.27,.32),c1=(.36,.42,.47),bump=.05,bd=.01)
gl=mat('gl',(.88,1,.96),.01,0,1,ior=1.3);blue=mat('bl',(.4,.8,1),em=(.35,.75,1),es=6);lamp=mat('lm',(1,1,1),em=(.85,.95,1),es=9);red=mat('rd',(1,.05,.02),em=(1,.035,.015),es=9)
liq=mat('lq',(.01,.22,.03),.2,em=(.04,.75,.08),es=.55);cl_=[mat('l%d'%i,c,.15,em=c,es=.5) for i,c in enumerate(((.05,.4,.9),(.9,.35,.05),(.6,.1,.8),(.9,.8,.1)))]
porc=mat('pr',(.95,.94,.90),.12,coat=.8);tea=mat('te',(.45,.15,.02),.06,em=(.5,.16,.02),es=.35);gold=mat('gd',(.95,.65,.18),.2,1.);paper=mat('pp',(.92,.92,.88),.7);scr=mat('sc',(.01,.05,.04),.15,em=(.02,.30,.18),es=.6);grn=mat('gn',(.2,1,.4),em=(.25,1,.45),es=3)
random.seed(6)
box(0,4,-.06,14,14,.12,floor,0);box(0,4,4.36,14,14,.12,white,0)
for x in range(-7,8,1): box(x,4,.002,.02,14,.004,dark,0)
for y in range(-3,11,1): box(0,y,.002,14,.02,.004,dark,0)
box(0,9.6,2.15,14,.3,4.3,wall,0);box(-6.2,4,2.15,.3,14,4.3,wall,0);box(6.2,4,2.15,.3,14,4.3,wall,0)
for x in(-3.2,0,3.2):
    for y in(1.2,4.6,8.): box(x,y,4.27,1.9,.5,.06,lamp,.01);box(x,y,4.29,2.05,.65,.05,steel,.01)
# стеклянная дверь сзади слева по центру: коридор за ней
box(0,9.42,1.55,2.7,.12,3.1,dark,.02);box(0,9.36,1.5,2.3,.05,2.8,blue,.0);box(0,9.30,1.5,2.36,.05,2.86,gl,.0)
for sx in(-1.28,1.28): box(sx,9.28,1.55,.22,.22,3.2,steel,.03)
box(0,9.28,3.15,2.8,.24,.24,steel,.03);box(0,9.2,3.42,1.1,.12,.24,red,.03);box(0,9.24,1.5,.10,.10,2.8,steel,.02)
for i in range(7): box(-1.3+.43*i,9.14,3.02,.22,.03,.09,mat('y%d'%i,(.95,.62,.03),.4),.0,(0,.6,0))
# колба-реактор справа сзади и слева
for x in(-4.4,4.4):
    lathe(x,8.2,0,[(1.05,0),(1.1,.1),(1.05,.55),(.95,.62)],steel,56);lathe(x,8.2,.62,[(.78,0),(.78,2.5)],liq,48);lathe(x,8.2,.62,[(.90,0),(.90,2.5)],gl,48,cap=False);lathe(x,8.2,3.1,[(1.0,0),(1.08,.1),(1.0,.45)],steel,56);tube([(x,8.2,3.5),(x*.9,8.4,4.0),(x*.5,8.9,4.2),(0,9.2,4.2)],.09,gold)
    for j in range(24): a=random.uniform(3.6,5.8);ball(x+.74*math.cos(a),8.2+.74*math.sin(a),random.uniform(.8,3.),random.uniform(.02,.06),grn)
# шкафы с полками по бокам
for sg in(-1,1):
    for y in(1.6,4.2,6.4):
        X=sg*5.75;box(X,y,.5,.9,2.1,1.0,white,.03);box(X-sg*.02,y,1.03,.98,2.16,.07,steel,.02)
        for q in(-.5,.5): box(X-sg*.47,y+q,.5,.03,.94,.84,white,.02);box(X-sg*.50,y+q*.25,.6,.03,.05,.3,steel,.01)
        for z in(1.75,2.45): 
            box(X+sg*.18,y,z,.55,2.0,.05,steel,.01)
            for j in range(6):
                yy=y-.8+j*.32;m=random.choice(cl_+[liq]);h=random.uniform(.16,.34);lathe(X+sg*.1,yy,z+.03,[(.075,0),(.075,h)],m,20);lathe(X+sg*.1,yy,z+.03,[(.10,0),(.10,h+.05),(.05,h+.12),(.05,h+.2)],gl,20,cap=False)
        box(X-sg*.1,y+.1,1.42,.06,.9,.6,dark,.02);box(X-sg*.14,y+.1,1.42,.02,.82,.52,scr,.0)
        for j in range(6): box(X-sg*.16,y-.22+random.uniform(0,.1),1.24+j*.07,.01,random.uniform(.15,.5),.018,grn,.0)
# главный стол спереди
TY=.4;box(0,TY,.86,5.6,1.25,.10,white,.03);box(0,TY,.79,5.5,1.15,.06,steel,.02)
for x in(-2.5,2.5): box(x,TY,.4,.18,1.0,.8,steel,.03)
box(-1.75,TY+.1,.96,.95,.24,.10,steel,.02);box(-1.75,TY+.1,1.22,.95,.24,.05,steel,.02)
for sx in(-2.2,-1.3): box(sx,TY+.1,1.08,.05,.24,.3,steel,.01)
for j in range(6): x=-2.12+j*.148;m=[liq,cl_[0],liq,cl_[2],cl_[1],liq][j];lathe(x,TY+.1,.98,[(.035,0),(.038,.03),(.038,.24)],m,18);lathe(x,TY+.1,.97,[(.05,0),(.05,.44),(.06,.45)],gl,18,cap=False)
def cup(x,y,z,k=1):                                                 # чашка чая с блюдцем
    lathe(x,y,z,[(.02*k,0),(.13*k,.012*k),(.21*k,.035*k)],porc,48);lathe(x,y,z+.03*k,[(.07*k,0),(.075*k,.02*k),(.125*k,.10*k),(.14*k,.19*k)],porc,48,cap=False);lathe(x,y,z+.17*k,[(.128*k,0),(.128*k,.004*k)],tea,48);lathe(x,y,z+.215*k,[(.139*k,0),(.142*k,.008*k)],gold,48,cap=False)
    tube([(x+.13*k,y,z+.18*k),(x+.21*k,y,z+.185*k),(x+.225*k,y,z+.12*k),(x+.17*k,y,z+.075*k),(x+.10*k,y,z+.08*k)],.013*k,porc)
cup(1.55,TY-.12,.91,1.35)
box(2.2,TY+.05,.925,.42,.56,.02,paper,.0,(0,0,.2));box(2.24,TY+.02,.94,.42,.56,.012,paper,.0,(0,0,-.1));box(-.55,TY+.32,1.2,.75,.05,.5,dark,.02);box(-.55,TY+.29,1.2,.69,.02,.44,scr,0);box(-.55,TY+.35,.95,.1,.1,.1,steel,.01)
for j in range(5): box(-.68+random.uniform(0,.1),TY+.275,1.06+j*.07,random.uniform(.15,.42),.01,.018,grn,0)
def area(x,y,z,e,c,sz,rot):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
area(0,-2.5,3.6,130,(.95,.97,1),3,(math.radians(55),0,0));area(0,5,4.1,120,(.85,.94,1),4,(0,0,0))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.07,.09,1)
c=bpy.data.cameras.new('c');c.lens=(23,40,24)[CAM];o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=((.3,-3.6,1.95),(.95,-1.70,1.62),(.15,1.35,.95))[CAM];t=Vector(((0,6,1.55),(.95,2.2,.88),(0,9,1.28))[CAM])-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();s.camera=o
if CAM==1: c.dof.use_dof=True;c.dof.focus_distance=2.0;c.dof.aperture_fstop=1.6
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=7;s.cycles.transparent_max_bounces=8
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.1
s.render.image_settings.file_format='PNG';s.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
