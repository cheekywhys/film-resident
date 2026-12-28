# зал босса: круглый высокий зал, колонны-колбы, мостики, разбитая главная колба. zal.py масштаб проб файл
import sys,os;sys.path.insert(0,'/home/claude/z');sys.argv=[sys.argv[0]]+sys.argv[1:]
from lib3d import *
steel=noise(mat('st',(.10,.12,.15),.34,.9),sc=3,c0=(.055,.07,.09),c1=(.17,.20,.24),bump=.08,bd=.01);dark=mat('dk',(.025,.03,.04),.4,.7)
panel=noise(mat('pn',(.55,.62,.68),.28,.1,coat=.4),sc=2.2,c0=(.20,.25,.30),c1=(.42,.50,.56),bump=.05,bd=.01)
floor=noise(mat('fl',(.06,.07,.09),.12,.5),sc=1.0,c0=(.03,.04,.055),c1=(.10,.12,.15),bump=.10,bd=.012)
red=mat('rd',(1,.05,.02),em=(1,.035,.015),es=14);wh=mat('wh',(1,1,1),em=(.55,.85,1),es=5);gl=mat('gl',(.80,1,.90),.02,0,1,ior=1.2)
liq=mat('lq',(.01,.16,.03),.3,em=(.02,.55,.06),es=.26);bub=mat('bb',(.6,1,.5),.2,em=(.5,1,.35),es=2.4);sil=mat('sl',(.01,.05,.02),.8);yel=mat('ye',(.95,.62,.03),.45)
random.seed(4);RR=9.5;HH=9.;CY=9.
box(0,8,-.06,30,34,.12,floor,0);box(0,8,HH+.06,30,34,.12,dark,0)
N=15
for k in range(N):
    a=math.radians(-28+236*k/(N-1));x,y=RR*math.cos(a),CY+RR*math.sin(a);rz=a+math.pi/2
    box(x*1.10,CY+(y-CY)*1.10,HH/2,4.4,.3,HH,dark,0,(0,0,rz));am=a+math.radians(236/(N-1)/2);xm,ym=RR*math.cos(am),CY+RR*math.sin(am)
    box(x,y,HH/2,.55,.7,HH,steel,.05,(0,0,rz));xi,yi=(RR-.38)*math.cos(a),CY+(RR-.38)*math.sin(a);box(xi,yi,HH/2,.09,.05,HH*.86,red if k%2 else wh,.005,(0,0,rz))
    if k<N-1:
        for z0 in(0,4.5):                                                  # два яруса колб
            box(xm,ym,z0+.35,3.1,1.0,.7,steel,.05,(0,0,am+math.pi/2));lathe(xm,ym,z0+.7,[(.86,0),(.86,2.75)],liq,40);lathe(xm,ym,z0+.7,[(1.0,0),(1.0,2.75)],gl,44,cap=False)
            for z in(.70,3.38): lathe(xm,ym,z0+z,[(1.14,0),(1.18,.09),(1.14,.2)],steel,44)
            bx,by=(RR-.82)*math.cos(am),CY+(RR-.82)*math.sin(am)
            for j in range(16): ball(bx+random.uniform(-.4,.4)*math.sin(am),by+random.uniform(-.4,.4)*math.cos(am),z0+random.uniform(.95,3.2),random.uniform(.02,.07),bub)
            ball(bx,by,z0+1.85,.40,sil,(.8,.8,1.05));ball(bx,by,z0+2.35,.17,sil)
    xw,yw=(RR-1.1)*math.cos(am),CY+(RR-1.1)*math.sin(am);box(xw,yw,4.42,4.0,1.9,.14,steel,.02,(0,0,am+math.pi/2))   # мостик и перила
    for zz in(4.95,5.4): xr,yr=(RR-2.0)*math.cos(am),CY+(RR-2.0)*math.sin(am);box(xr,yr,zz,3.6,.06,.06,yel if zz>5 else steel,.01,(0,0,am+math.pi/2))
    xe,ye=(RR-2.05)*math.cos(am),CY+(RR-2.05)*math.sin(am);box(xe,ye,4.42,3.5,.05,.13,red,.01,(0,0,am+math.pi/2))
lathe(0,CY+1.2,0,[(3.5,0),(3.4,.30),(3.0,.42)],steel,72);lathe(0,CY+1.2,.42,[(2.95,0),(2.95,.03)],liq,72)               # помост босса, лужа слизи
for k in range(20):
    a=k*2*math.pi/20;h=random.uniform(.3,1.6);box(2.95*math.cos(a),CY+1.2+2.95*math.sin(a),.4+h/2,.9,.05,h,gl,.0,(random.uniform(-.12,.12),random.uniform(-.2,.2),a+math.pi/2))
lathe(0,CY+1.2,HH-.3,[(3.3,0),(3.4,.12),(3.3,.3)],steel,64);lathe(0,CY+1.2,HH-.7,[(2.7,0),(2.8,.12),(2.7,.4)],dark,64);tube([(2.55*math.cos(q*.2618),CY+1.2+2.55*math.sin(q*.2618),HH-.74) for q in range(25)],.10,red)
for k in range(10):
    a=k*.628+.2;tube([(3*math.cos(a),CY+1.2+3*math.sin(a),HH-.4),(4.8*math.cos(a),CY+1.2+4.8*math.sin(a),HH-1.4),(RR*.93*math.cos(a),CY+RR*.93*math.sin(a),HH-.6)],.10,steel if k%3 else yel)
for i in range(130): x,y=random.uniform(-6,6),random.uniform(.6,8);m=random.uniform(.04,.16);box(x,y,.03,m,m*.6,.014,gl if i%3 else steel,.0,(random.uniform(-.4,.4),random.uniform(-.4,.4),random.uniform(0,3)))
def area(x,y,z,e,c,sz,rot):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
area(0,-2.5,6.5,650,(.80,.88,1),4,(math.radians(55),0,0));area(0,CY,8.2,900,(1,.12,.06),4,(0,0,0));area(-6,5,7,260,(1,.10,.05),3,(0,.4,0));area(6,5,7,260,(.5,.8,1),3,(0,-.4,0))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1)
c=bpy.data.cameras.new('c');c.lens=20;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(.5,-4.2,1.9);t=Vector((-.1,10,3.3))-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',math.radians(-3));s.camera=o
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=8
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.15
s.render.image_settings.file_format='PNG';s.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
