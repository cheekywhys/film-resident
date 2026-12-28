# вид сбоку: длинная стена лаборатории, ортокамера (фон можно прокручивать). bok.py проб файл
import sys;SPP=sys.argv[1];OUTF=sys.argv[2];sys.argv=['x','1',SPP,OUTF];sys.path.insert(0,'/home/claude/z')
src=open('/home/claude/z/re/tun.py').read().split("for k in range(12):")[0].split("W_,H_=5.6,3.7")[1]
from lib3d import *
import os
W_,H_=5.6,3.7
exec(src.split("box(0,14,-.06")[0])
LEN=27.
box(LEN/2,-2,-.06,LEN+12,7,.12,floor,0);box(LEN/2,1.9,H_/2+.4,LEN+12,.2,H_+.8,dark,0)
random.seed(3)
for k in range(13):
    x=-1.2+k*2.4
    box(x,1.45,H_/2,.34,.5,H_,steel,.03);box(x,1.16,H_/2,.08,.03,H_*.8,red if k%2 else wh,.005)
    c=x+1.2;box(c,1.6,.32,2.06,.5,.64,steel,.03);box(c,1.6,H_-.36,2.06,.5,.72,panel,.03)
    for j in range(5): box(x+.42+j*.39,1.33,.60,.22,.02,.07,yel,.004,(0,.6,0))
    if k%3!=2:
        lathe(c,1.5,.64,[(.44,0),(.44,1.98)],liq,40);lathe(c,1.5,.64,[(.52,0),(.52,1.98)],gl,48,cap=False)
        for z in(.66,2.60): lathe(c,1.5,z,[(.60,0),(.62,.05),(.60,.12)],steel,40)
        for j in range(22): ball(c+random.uniform(-.36,.36),1.05,random.uniform(.85,2.5),random.uniform(.015,.05),bub)
        ball(c,1.03,1.35+.1*math.sin(k*2),.22,sil,(1,.3,1));ball(c+.05,1.02,1.68,.10,sil,(1,.4,1))
    else:
        box(c,1.55,1.62,2.0,.3,1.98,panel,.03);box(c,1.38,1.62,1.5,.03,1.4,dark,.02);box(c,1.35,1.95,1.1,.02,.06,red,0)
        for j in range(4): box(c,1.35,1.25+j*.14,1.1-.2*(j%2),.02,.03,bub,0)
for q,r,m in((3.55,.07,steel),(3.35,.045,yel),(3.2,.055,steel)): tube([(-6,1.2,q),(13,1.2,q),(33,1.2,q)],r,m)
for i in range(160): x,y=random.uniform(-3,30),random.uniform(-3,1);m=random.uniform(.03,.10);box(x,y,.03,m,m*.6,.012,gl if i%3 else steel,0,(random.uniform(-.4,.4),random.uniform(-.4,.4),random.uniform(0,3)))
def area(x,y,z,e,c,sx,rot):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sx;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
for i in range(6): area(1+i*5,-3.5,4.2,190,(.75,.86,1),3,(math.radians(48),0,0));area(3.4+i*4.8,.2,3.6,60,(1,.08,.05),1.2,(0,0,0))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=LEN-1;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);a=math.radians(13);o.location=(LEN/2-.0,-20*math.cos(a),1.02+20*math.sin(a));o.rotation_euler=(math.pi/2-a,0,0);s.camera=o
s.render.resolution_x=5700;s.render.resolution_y=int(1080*1.0);s.render.resolution_percentage=100;s.cycles.samples=int(SPP);s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=8
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.45
s.render.image_settings.file_format='PNG';s.render.filepath=os.path.abspath(OUTF);bpy.ops.render.render(write_still=True)
