# места сцены 2. m2.py масштаб проб файл что(gorod|vert|salon|shahta|vhod)
import sys,os;sys.path.insert(0,'/home/claude/z');Q=sys.argv[4];sys.argv=[sys.argv[0]]+sys.argv[1:4]
from lib3d import *
random.seed(5);cam=dict(loc=(0,-5,1.5),to=(0,5,1.5),lens=24);EX=.2;wc=(.02,.03,.05);RES=(1920,1080);ortho=0
def area(x,y,z,e,c,sz,rot=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
steel=noise(mat('st',(.10,.12,.15),.34,.9),sc=3,c0=(.055,.07,.09),c1=(.17,.20,.24),bump=.08,bd=.01);dark=mat('dk',(.025,.03,.04),.45,.6);yel=mat('ye',(.95,.62,.03),.45);red=mat('rd',(1,.05,.02),em=(1,.035,.015),es=12);wh=mat('wh',(1,1,1),em=(.75,.9,1),es=7)
conc=noise(mat('cn',(.3,.31,.33),.75),sc=2.0,c0=(.13,.14,.155),c1=(.27,.28,.29),bump=.22,bd=.02)
if Q=='gorod':
    M=bpy.data.materials.new('win');M.use_nodes=True;N=M.node_tree.nodes;K=M.node_tree.links;bs=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');ad=N.new('ShaderNodeMath');cb=N.new('ShaderNodeCombineXYZ');br=N.new('ShaderNodeTexBrick');rp=N.new('ShaderNodeValToRGB');K.new(g.outputs['Position'],sp.inputs[0]);K.new(sp.outputs[0],ad.inputs[0]);K.new(sp.outputs[1],ad.inputs[1]);K.new(ad.outputs[0],cb.inputs[0]);K.new(sp.outputs[2],cb.inputs[1]);K.new(cb.outputs[0],br.inputs['Vector'])
    br.offset=0;br.inputs['Color1'].default_value=(0,0,0,1);br.inputs['Color2'].default_value=(1,1,1,1);br.inputs['Mortar'].default_value=(0,0,0,1);br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.07;br.inputs['Brick Width'].default_value=.42;br.inputs['Row Height'].default_value=.36
    e=rp.color_ramp.elements;e[0].position=.52;e[0].color=(.004,.006,.012,1);e[1].position=.56;e[1].color=(1,.52,.16,1);q=rp.color_ramp.elements.new(.84);q.color=(1,.80,.45,1);q=rp.color_ramp.elements.new(.95);q.color=(.55,.8,1,1);K.new(br.outputs['Color'],rp.inputs[0]);K.new(rp.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1.7;bs.inputs['Base Color'].default_value=(.03,.04,.06,1);bs.inputs['Roughness'].default_value=.35
    roof=mat('rf',(.02,.025,.035),.7);road=mat('ro',(.012,.013,.018),.3);lampo=mat('lo',(1,.6,.2),em=(1,.48,.12),es=9);lw=mat('lw',(1,1,.9),em=(1,.95,.8),es=12);lr=mat('lr',(1,.1,.05),em=(1,.06,.03),es=10);white=mat('wt',(.75,.8,.85),.3)
    box(0,60,-.05,260,260,.1,road,0)
    for i in range(-17,18):
        for j in range(-3,27):
            x,y=i*4.6,j*4.6+2
            if abs(i)<=1 and 5<=j<=6: continue
            d=math.hypot(x,y-28);h=random.uniform(1.4,4.2)+max(0,9-d*.32)*random.uniform(.3,1.25)
            if abs(x+.12*(29-y))<9 and -2<y<40: h=min(h,random.uniform(1.,2.3) if y<27 else 5.)
            n=random.choice((1,1,2))
            for k in range(n): w=3.3/n;xx=x+(k-(n-1)/2)*3.4/n;hh=h*(1 if k==0 else random.uniform(.5,.95));box(xx,y,hh/2,w*.94,random.uniform(2.5,3.3),hh,M,0);box(xx,y,hh+.03,w*.96,3.0,.10,roof,0)
            if h>7.5: box(x,y,h+.6,.05,.05,1.3,steel,0);ball(x,y,h+1.3,.10,lr)
    for i in range(-17,18):
        for j in range(0,150): 
            if random.random()<.62: ball(i*4.6+2.3+random.choice((-.24,.24)),j*.92-8,.07,.055,random.choice((lampo,lw,lampo,lr)))
    for j in range(-3,27):
        for i in range(170):
            if random.random()<.55: ball(i*.92-78,j*4.6+4.3+random.choice((-.24,.24)),.07,.055,random.choice((lampo,lw,lampo,lr)))
    # башня корпорации с площадкой и шахтой
    box(0,29.6,2.6,9.2,9.2,5.2,white,.1);box(0,29.6,5.5,7.4,7.4,.6,steel,.05);lathe(0,29.6,5.8,[(3.1,0),(3.1,.12)],dark,64);lathe(0,29.6,5.93,[(2.6,0),(2.6,.02)],yel,64);lathe(0,29.6,5.95,[(2.3,0),(2.3,.02)],dark,64);lathe(0,29.6,5.97,[(1.1,0),(1.1,.03)],mat('h',(.1,1,.4),em=(.1,1,.25),es=5),48)
    for k in range(12): a=k*.5236;ball(3.0*math.cos(a),29.6+3.0*math.sin(a),6.0,.13,lr)
    for z in(1.2,2.4,3.6,4.8): box(0,24.95,z,8.6,.05,.10,mat('gl%d'%int(z*10),(.2,1,.5),em=(.1,1,.35),es=4),0)
    area(0,29,16,900,(.6,.8,1),6);area(-40,10,40,9000,(.35,.45,.9),30,(0,-.6,0))
    cam=dict(loc=(-7,-17,20),to=(.5,30,3.2),lens=26);EX=.55;wc=(.018,.026,.060)
if Q=='vert':
    ol=noise(mat('ol',(.12,.15,.09),.42,.3,coat=.3),sc=1.5,c0=(.075,.10,.060),c1=(.15,.185,.10),bump=.03,bd=.01);glass=mat('gs',(.03,.08,.11),.05,.4,coat=1.)
    ball(0,0,0,1,ol,(2.6,1.05,1.15),64);ball(1.25,0,.12,1,glass,(1.55,.93,.98),64);box(-.2,0,-.35,3.6,1.8,1.2,ol,.35);box(-4.0,0,.45,4.4,.42,.46,ol,.18,(0,-.05,0));box(-6.1,0,1.15,.75,.12,1.6,ol,.05,(0,-.35,0));box(-5.9,0,.55,.7,1.7,.09,ol,.03);box(-.35,0,1.25,2.2,1.0,.55,ol,.2);lathe(-.2,0,1.5,[(.16,0),(.13,.5),(.2,.55),(.2,.68)],steel,24)
    box(-.35,-1.02,-.05,1.55,.10,1.25,dark,.06);box(-.35,-1.0,-.05,1.35,.12,1.05,mat('inn',(1,.5,.2),em=(1,.32,.10),es=1.6),.05)
    for y in(-.85,.85): tube([(1.9,y,-1.25),(1.6,y,-1.52),(-.2,y,-1.55),(-1.9,y,-1.5)],.055,steel);tube([(.9,y*.75,-.8),(.95,y,-1.52)],.045,steel);tube([(-1.2,y*.75,-.8),(-1.2,y,-1.52)],.045,steel)
    ball(2.45,0,-.62,.14,mat('fr',(1,1,1),em=(1,.97,.85),es=22));ball(-6.2,0,1.95,.09,red);ball(0,-.4,-1.02,.08,red);box(1.9,-.62,-.75,.9,.13,.13,dark,.03);tube([(2.0,-.62,-.75),(2.95,-.62,-.75)],.045,dark)
    tb=mat('t',(.85,.85,.8),.5);box(-1.7,-.93,.05,.62,.04,.62,tb,.02);ball(-1.7,-.96,.05,.2,mat('gg',(.1,.7,.2),.4),(1,.2,1))
    area(3,-5,5,420,(.65,.78,1),4,(math.radians(48),0,.5));area(-4,-4,-3,120,(1,.5,.2),4,(math.radians(130),0,-.5));area(-6,3,4,260,(.4,.55,1),3,(math.radians(-60),0,-.6))
    cam=dict(loc=(2.6,-12.4,.9),to=(-1.6,0,.15),lens=40);EX=.35
if Q=='salon':
    wall=noise(mat('wl',(.16,.19,.15),.5,.3),sc=2.,c0=(.075,.095,.075),c1=(.17,.20,.15),bump=.06,bd=.01);seat=noise(mat('se',(.35,.10,.05),.8),sc=6,c0=(.25,.07,.03),c1=(.42,.14,.06),bump=.2,bd=.01);nite=mat('ni',(.02,.03,.07),.05,em=(.05,.08,.20),es=1.);fl=noise(mat('ff',(.1,.11,.12),.35,.6),sc=2,c0=(.05,.055,.06),c1=(.13,.14,.15),bump=.1,bd=.01)
    box(0,5,-.05,4.8,16,.1,fl,0);box(0,5,3.35,4.8,16,.1,wall,0)
    for y in range(-2,13): box(0,y*.5+.2,.012,4.2,.05,.03,steel,.005)
    for sg in(-1,1):
        box(sg*2.4,5,1.7,.12,16,3.5,wall,0)
        for k in range(7):
            y=-.2+k*1.35;box(sg*2.28,y,1.7,.22,.16,3.4,steel,.03);box(sg*1.35,y,3.18,2.0,.16,.16,steel,.03,(0,sg*.32,0));box(sg*2.3,y+.68,2.05,.10,.78,.62,dark,.08);box(sg*2.26,y+.68,2.05,.06,.66,.50,nite,.10)
            for j in range(3): box(sg*2.14,y+.35+j*.33,1.2,.02,.05,.9,seat,.0)
        box(sg*1.92,4,.52,.72,9.6,.12,seat,.05);box(sg*1.60,4,.26,.06,9.6,.45,steel,.01)
        tube([(sg*1.5,-2,2.95),(sg*1.5,10,2.95)],.035,yel)
    box(0,9.3,1.7,4.8,.15,3.5,wall,0);box(0,9.2,1.45,1.7,.1,2.6,dark,.08);box(0,9.14,1.95,1.45,.08,1.2,mat('kb',(.05,.1,.2),em=(.10,.20,.45),es=1.6),.05)
    for j in range(16): box(-.62+(j%8)*.177,9.08,1.05+(j//8)*.14,.09,.03,.07,random.choice((mat('a%d'%j,(0,1,0),em=random.choice(((.1,1,.3),(1,.4,.05),(1,.05,.03))),es=7),)),0)
    for y in(1.2,4.2,7.2): box(0,y,3.24,.9,.22,.07,red if y!=4.2 else wh,.02)
    box(0,8.9,3.0,.7,.1,.22,red,.02)
    area(0,2,3.1,26,(1,.24,.12),1.4);area(0,6,3.1,24,(1,.20,.10),1.4);area(0,-1.5,2.9,48,(.70,.82,1),1.6,(math.radians(40),0,0));area(0,4,3.1,18,(.8,.9,1),1)
    cam=dict(loc=(0,-2.9,1.75),to=(0,7,1.25),lens=22);EX=1.35
if Q=='shahta':                                                     # один пролёт, повторяется по вертикали: высота 5.4
    ortho=9.6
    box(0,1.6,0,12,.3,8,conc,0)
    for k in range(-2,3):
        z=k*5.4
        for sg in(-1,1): box(sg*3.7,.5,z,.5,2.2,.35,steel,.04)
        box(0,1.35,z,8,.22,.40,steel,.04);box(0,1.22,z,7.6,.05,.09,yel,.01)
        for sg in(-1,1): box(sg*2.55,1.32,z+2.7,.32,.18,1.15,dark,.04);box(sg*2.55,1.22,z+2.7,.16,.06,.95,wh if sg>0 else red,.02)
        for j in range(12): box(-1.2,1.05,z+j*.45,.9,.06,.06,steel,.01)
        box(1.1,1.4,z+1.6,1.0,.12,.7,dark,.04);box(1.1,1.33,z+1.6,.8,.05,.5,yel,.02)
    for x in(-1.65,-.75): box(x,1.05,0,.07,.07,20,steel,.01)
    for sg in(-1,1):
        box(sg*4.3,.4,0,.9,2.6,20,conc,0)
        for x,r in((3.35,.10),(3.08,.06)): tube([(sg*x,1.2,-10),(sg*x,1.2,10)],r,steel if r>.08 else yel)
    area(0,-4,0,330,(.75,.86,1),6,(math.radians(90),0,0))
    cam=dict(loc=(0,-10,0),to=(0,5,0),lens=50);EX=.35
if Q=='vhod':
    fl=noise(mat('fl',(.06,.07,.09),.18,.4),sc=1.,c0=(.045,.05,.06),c1=(.13,.14,.155),bump=.10,bd=.012)
    box(0,5,-.06,16,18,.12,fl,0);box(0,9.4,2.7,16,.3,5.4,conc,0);box(-6.6,5,2.7,.3,18,5.4,conc,0);box(6.6,5,2.7,.3,18,5.4,conc,0);box(0,8.0,5.5,16,3,.2,dark,0)
    for x in(-6.2,-3.5,3.5,6.2): box(x,9.15,2.7,.5,.5,5.4,steel,.05)
    for i,x in enumerate((-4.9,1.55,5.0)):                              # двери: слева, две справа
        w=1.9 if i else 2.0;box(x,9.2,1.55,w+.5,.25,3.3,steel,.05);box(x,9.05,1.5,w,.18,3.0,dark,.04)
        for z in(.7,1.5,2.3): box(x,8.94,z,w*.86,.05,.12,steel,.01)
        for j in range(6): box(x-w/2+.2+j*w/6,8.92,.16,.16,.03,.07,yel,0,(0,.6,0))
        box(x,9.02,3.4,.7,.1,.18,red if i!=2 else mat('gr',(.1,1,.3),em=(.1,1,.25),es=9),.02);box(x+w/2+.45,8.95,1.45,.26,.08,.42,dark,.02);box(x+w/2+.45,8.9,1.52,.18,.03,.16,mat('ek%d'%i,(.1,1,.5),em=(.1,1,.4),es=4),0)
    lathe(-1.75,8.98,2.5,[(1.05,0),(1.05,.08)],dark,64,rot=(math.radians(90),0,0));lathe(-1.75,8.88,2.5,[(.92,0),(.92,.03)],mat('kg',(.1,.8,.3),em=(.08,.9,.25),es=1.7),64,rot=(math.radians(90),0,0));lathe(-1.75,8.84,2.5,[(.70,0),(.70,.03)],dark,64,rot=(math.radians(90),0,0));box(-1.75,8.80,2.5,.18,.04,1.15,mat('kk',(.1,.8,.3),em=(.08,.9,.25),es=1.7),.02,(0,.6,0));box(-1.75,8.80,2.5,.18,.04,1.15,mat('k2',(.1,.8,.3),em=(.08,.9,.25),es=1.7),.02,(0,-.6,0))
    box(3.4,6.4,.10,6.2,.7,.22,conc,.03);[box(.6+j*.55,6.03,.12,.28,.03,.10,yel,0,(0,.7,0)) for j in range(11)]       # та самая ступенька
    for sg in(-1,1): tube([(sg*5.9,-3,4.7),(sg*5.9,9,4.7)],.14,steel);tube([(sg*5.5,-3,4.95),(sg*5.5,9,4.95)],.07,yel)
    box(-5.7,5.2,.5,1.2,1.2,1.0,noise(mat('ya',(.3,.22,.1),.7),sc=4,c0=(.14,.12,.07),c1=(.25,.21,.12),bump=.2),.04);box(-5.5,5.3,1.3,.8,.8,.6,noise(mat('yb',(.3,.22,.1),.7),sc=4,c0=(.10,.13,.09),c1=(.18,.21,.14),bump=.2),.04)
    for x in(-3,0,3): box(x,4.5,5.15,.22,2.0,.08,wh,.02)
    area(0,1.5,5.0,260,(.8,.9,1),2.5);area(0,-1.8,3.5,150,(.85,.92,1),3,(math.radians(60),0,0));area(4.5,7.5,4.2,60,(1,.25,.12),1.5)
    cam=dict(loc=(.1,-1.6,1.25),to=(0,9,1.95),lens=22);EX=.85
OF=noise(mat('ow',(.5,.55,.58),.6,.0),sc=1.5,c0=(.30,.35,.38),c1=(.44,.49,.52),bump=.05,bd=.01) if Q in('ofis','stol3') else None
if Q in('ofis','stol3'):
    fl=noise(mat('fo',(.1,.12,.14),.22,.1,coat=.5),sc=1.1,c0=(.085,.10,.115),c1=(.17,.19,.21),bump=.07,bd=.01);wood=noise(mat('wd',(.4,.25,.12),.4,coat=.3),scale=(1,9,9),sc=3,c0=(.24,.13,.06),c1=(.42,.25,.12),bump=.05,bd=.01);part=noise(mat('pt',(.15,.25,.32),.9),sc=8,c0=(.10,.19,.25),c1=(.17,.28,.35),bump=.2,bd=.01);pap=mat('pp',(.85,.86,.83),.8);blk=mat('bk',(.03,.035,.045),.35)
    scr=[mat('s%d'%i,c,.2,em=c,es=e) for i,(c,e) in enumerate((((.10,.45,.9),1.7),((.1,.8,.4),1.4),((.9,.15,.08),1.6),((.08,.12,.2),.5)))];cer=mat('ce',(.92,.92,.90),.15,coat=.7);cof=mat('cf',(.10,.035,.01),.05,coat=1.);leaf=mat('lf',(.05,.22,.06),.5)
    box(0,5,-.05,13,18,.1,fl,0);box(0,10.6,1.7,13,.2,3.6,OF,0);box(-6.2,5,1.7,.2,18,3.6,OF,0);box(6.2,5,1.7,.2,18,3.6,OF,0);box(0,5,3.52,13,18,.1,OF,0)
    for x in range(-6,7,1): box(x*1.0,5,3.46,.03,18,.03,steel,0)
    for y in range(-3,14,1): box(0,y,3.46,13,.03,.03,steel,0)
    for x,y,on in((-3.,2.5,1),(3.,2.5,0),(-3.,6.5,0),(3.,6.5,1),(0,9.2,1)): box(x,y,3.44,1.6,.55,.05,wh if on else dark,.01)
    box(.5,4.5,3.43,1.7,1.35,.05,steel,.01);box(.5,4.5,3.40,1.45,1.1,.04,mat('hole',(0,0,0),.9),0)
    for j in range(7): box(.5,4.02+j*.16,3.385,1.45,.05,.04,steel,0,(.5,0,0))
    # окно в лабораторию
    box(0,10.45,1.75,5.4,.12,1.75,dark,.03);box(0,10.38,1.75,5.1,.05,1.5,mat('gw',(.02,.18,.05),.1,em=(.03,.30,.07),es=1.),0)
    for x in(-1.7,0,1.7): lathe(x,10.2,.95,[(.42,0),(.42,1.55)],mat('kq%d'%int(x*10),(.02,.3,.05),.1,em=(.10,1,.18),es=1.3),32)
    for x in(-2.7,-.9,.9,2.7): box(x,10.33,1.75,.08,.08,1.7,steel,.01)
    def desk(x,y,rz=0,k=0):
        c_,s__=math.cos(rz),math.sin(rz);T=lambda a,b:(x+a*c_-b*s__,y+a*s__+b*c_)
        box(*T(0,0),.74,1.9,.85,.06,wood,.02,(0,0,rz));[box(*T(a,0),.36,.06,.75,.72,steel,.01,(0,0,rz)) for a in(-.88,.88)];box(*T(0,.62),.85,2.1,.07,1.7,part,.03,(0,0,rz));box(*T(0,.62),1.72,2.12,.09,.05,steel,.01,(0,0,rz))
        for a in((-.42,.42) if k%2 else (0.05,)): box(*T(a,.2),1.18,.72,.05,.46,blk,.02,(0,0,rz+.1*a));box(*T(a,.168),1.18,.66,.02,.40,scr[(k+int(a>0))%4],0,(0,0,rz+.1*a));box(*T(a,.24),.86,.1,.08,.24,blk,.01,(0,0,rz))
        box(*T(-.1,-.15),.785,.55,.18,.025,blk,.01,(0,0,rz+.05))
        for j in range(5): box(*T(random.uniform(-.8,.8),random.uniform(-.3,.2)),.775+j*.003,.21,.29,.003,pap,0,(0,0,random.uniform(0,3)))
        for j in range(4): box(*T(-.75+j*.42,.575),1.3+.1*(j%2),.18,.01,.22,random.choice((pap,yel,pap)),0,(0,0,rz))
    if Q=='ofis':
        for i,(x,y) in enumerate(((-4.6,2.6),(-4.6,5.0),(-4.6,7.6),(4.6,2.6),(4.6,5.0),(4.6,7.6),(-1.9,8.6),(1.9,8.6))): desk(x,y,(1.571 if x<-3 else -1.571 if x>3 else 0),i)
        for i in range(60): box(random.uniform(-3.4,3.4),random.uniform(-.8,8),.008+i*.0002,.21,.29,.003,pap,0,(0,0,random.uniform(0,3)))
        tube([(-2.6,5.9,.42),(-2.2,6.2,.35),(-1.9,6.3,.30)],.06,steel);box(-2.75,5.8,.38,.6,.62,.12,blk,.05,(1.2,.2,.4));box(-3.0,5.7,.62,.12,.6,.7,blk,.05,(.3,.9,.4))
        lathe(-5.6,9.7,0,[(.28,0),(.36,.55),(.38,.6)],mat('pot',(.5,.2,.1),.7),32);[ball(-5.6+.32*math.cos(j*.9),9.7+.3*math.sin(j*.9),.85+j*.10,.24,leaf,(1,.35,1.5)) for j in range(9)]
        box(5.6,9.8,.55,.42,.42,1.1,cer,.03);lathe(5.6,9.8,1.1,[(.17,0),(.19,.1),(.19,.42),(.08,.5)],mat('wtr',(.4,.7,.95),.05,em=(.15,.35,.6),es=.4),28)
        area(-3,2.5,3.3,70,(.80,.92,1),1.4);area(3,6.5,3.3,60,(.80,.92,1),1.4);area(0,9.2,3.3,40,(.8,.95,1),1.4);area(0,-2.2,3.0,60,(.75,.86,1),2.5,(math.radians(50),0,0));area(0,9.6,1.8,45,(.2,1,.35),3,(math.radians(-90),0,0))
        cam=dict(loc=(0,-3.2,1.45),to=(0,7,1.55),lens=22);EX=.75
    else:
        desk(0,0,0,1);lathe(.62,-.18,.77,[(.055,0),(.062,.01),(.065,.115)],cer,48,cap=False);lathe(.62,-.18,.77,[(.055,0),(.055,.004)],cer,48);lathe(.62,-.18,.865,[(.062,0),(.062,.002)],cof,48);tube([(.684,-.18,.86),(.725,-.18,.855),(.735,-.18,.825),(.72,-.18,.80),(.682,-.18,.795)],.009,cer)
        for j in range(5): box(random.uniform(-.7,.4),-.25+random.uniform(-.1,.1),.79+j*.003,.21,.29,.003,pap,0,(0,0,random.uniform(0,3)))
        lathe(.25,-.28,.774,[(.075,0),(.09,.012)],cer,40);tube([(.22+.035*math.cos(a*.5),-.28+.035*math.sin(a*.5),.80) for a in range(11)],.018,mat('don',(.75,.42,.14),.5));tube([(.22+.035*math.cos(a*.5),-.28+.035*math.sin(a*.5),.812) for a in range(11)],.0145,mat('gl2',(.95,.35,.55),.2,coat=.6))
        area(-1.4,-1.6,2.2,30,(.85,.93,1),1.0,(math.radians(40),0,-.5));area(1.5,.2,1.7,8,(.3,1,.5),.8,(0,1.0,0));box(0,3,1.2,9,.1,5,OF,0)
        cam=dict(loc=(.50,-1.05,1.13),to=(.45,.1,.86),lens=42);EX=1.15
if Q=='razvilka':
    fl=noise(mat('fl',(.06,.07,.09),.18,.4),sc=1.,c0=(.045,.05,.06),c1=(.13,.14,.155),bump=.10,bd=.012);blue=mat('bz',(.1,.4,1),em=(.08,.40,1),es=8)
    box(0,5,-.06,18,20,.12,fl,0);box(0,5,4.1,18,20,.2,dark,0);box(-7,3,2,.3,18,4.2,conc,0);box(7,3,2,.3,18,4.2,conc,0)
    box(0,8.2,2,3.4,2.2,4.2,conc,.1)
    for sg,cl in((-1,red),(1,blue)):
        for k in range(6):
            y=7.4+k*2.;x=sg*(3.9+k*.35)
            for q in(-1,1): box(x+q*2.05,y,2,.4,.35,4.1,steel,.04);box(x+q*1.80,y,2,.05,.08,3.3,cl,.005)
            box(x,y,3.9,4.4,.35,.4,steel,.04)
        box(sg*4.6,19,2,8,.2,4.2,mat('hz%d'%sg,(0,0,0),em=((.5,.03,.02) if sg<0 else (.02,.14,.5)),es=.35),0)
        box(sg*1.0,7.05,2.75,1.15,.08,.62,dark,.03);box(sg*1.0+sg*.02,7.0,2.75,.62,.04,.13,cl,.0);box(sg*1.0+sg*.27,6.99,2.84,.32,.04,.12,cl,0,(0,sg*.75,0));box(sg*1.0+sg*.27,6.99,2.66,.32,.04,.12,cl,0,(0,-sg*.75,0))
    lathe(0,7.02,1.55,[(.62,0),(.62,.06)],dark,64,rot=(math.radians(90),0,0));lathe(0,6.94,1.55,[(.52,0),(.52,.03)],mat('kg',(.1,.8,.3),em=(.08,.9,.25),es=1.4),64,rot=(math.radians(90),0,0));lathe(0,6.9,1.55,[(.38,0),(.38,.03)],dark,64,rot=(math.radians(90),0,0));[box(0,6.86,1.55,.11,.04,.62,mat('kk%d'%int(a*10),(.1,.8,.3),em=(.08,.9,.25),es=1.4),.02,(0,a,0)) for a in(.6,-.6)]
    for sg in(-1,1): tube([(sg*6.5,-3,3.5),(sg*6.5,14,3.5)],.12,steel);tube([(sg*6.2,-3,3.75),(sg*6.2,14,3.75)],.06,yel)
    for x,y in((-2.5,3.5),(2.5,3.5)): box(x,y,3.96,1.6,.24,.06,wh,.02)
    area(0,1.5,3.8,190,(.82,.91,1),2.5);area(0,-2,3,110,(.85,.92,1),3,(math.radians(60),0,0));area(-4.5,9,3.4,120,(1,.12,.06),2);area(4.5,9,3.4,120,(.12,.4,1),2)
    cam=dict(loc=(0,-2.6,1.35),to=(0,8,1.65),lens=22);EX=.6
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*wc,1)
c=bpy.data.cameras.new('c');c.lens=cam['lens'];o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=cam['loc'];t=Vector(cam['to'])-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();s.camera=o
if ortho: c.type='ORTHO';c.ortho_scale=ortho
c.clip_end=400
s.render.film_transparent=Q in('vert','gorod');s.render.resolution_x,s.render.resolution_y=RES;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=6
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=EX
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
