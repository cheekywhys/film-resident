# места сцен 5-12. m4.py масштаб проб файл что(gorod|vert|salon|shahta|vhod)
import sys,os;sys.path.insert(0,'/home/claude/z');Q=sys.argv[4];sys.argv=[sys.argv[0]]+sys.argv[1:4]
from lib3d import *
random.seed(5);cam=dict(loc=(0,-3.2,1.45),to=(0,7,1.55),lens=22);EX=.2;wc=(.02,.03,.05);RES=(1920,1080);ortho=0
def area(x,y,z,e,c,sz,rot=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=sz;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=rot
steel=noise(mat('st',(.10,.12,.15),.34,.9),sc=3,c0=(.055,.07,.09),c1=(.17,.20,.24),bump=.08,bd=.01);dark=mat('dk',(.025,.03,.04),.45,.6);yel=mat('ye',(.95,.62,.03),.45);red=mat('rd',(1,.05,.02),em=(1,.035,.015),es=12);wh=mat('wh',(1,1,1),em=(.75,.9,1),es=7)
conc=noise(mat('cn',(.3,.31,.33),.75),sc=2.0,c0=(.13,.14,.155),c1=(.27,.28,.29),bump=.22,bd=.02)

flo=lambda c0,c1,ro=.18:noise(mat('fl',(.06,.07,.09),ro,.3),sc=1.,c0=c0,c1=c1,bump=.09,bd=.012)
RX=math.radians(90)
def knob(x,y,z,r,m): lathe(x,y,z,[(r,0),(r,.03)],m,64,rot=(RX,0,0))
def emb(x,y,z,k=1.):
    kg=mat('kg',(.1,.8,.3),em=(.08,.9,.25),es=1.5);knob(x,y,z,.62*k,dark);knob(x,y-.06,z,.52*k,kg);knob(x,y-.10,z,.38*k,dark);[box(x,y-.15,z,.11*k,.04,.62*k,kg,.02,(0,a,0)) for a in(.6,-.6)]
ice=noise(mat('ice',(.62,.82,.95),.12,.0,coat=1.),sc=2.5,c0=(.42,.66,.84),c1=(.82,.94,1.),bump=.25,bd=.03);snow=noise(mat('sn',(.9,.95,1),.8),sc=5,c0=(.72,.82,.92),c1=(.95,.98,1),bump=.5,bd=.04)
if Q in('moroz','dver5'):
    wl=noise(mat('wl',(.5,.6,.68),.4,.4),sc=1.6,c0=(.22,.31,.38),c1=(.46,.58,.66),bump=.08,bd=.01);cy=mat('cy',(.3,.8,1),em=(.25,.75,1),es=6)
if Q=='moroz':
    box(0,4,-.05,14,18,.1,flo((.16,.22,.27),(.42,.52,.60),.13),0);box(0,10,2,14,.3,4.4,wl,0);box(0,4,4.1,14,18,.2,wl,0)
    for sg in(-1,1):
        box(sg*6.2,4,2,.3,18,4.4,wl,0)
        for k in range(8): box(sg*6.0,-2+k*1.7,2,.14,.10,4.2,steel,.02)
        for z in(.25,3.3): box(sg*5.0,4,z,1.9,13,.12,steel,.03)
        for k in range(6):
            y=-.4+k*2.;box(sg*4.1,y-1.,1.8,.12,.12,3.1,steel,.03);box(sg*4.08,y,3.42,.1,1.5,.05,cy,0)
        tube([(sg*3.4,-3,3.85),(sg*3.4,10,3.85)],.16,steel);tube([(sg*2.95,-3,3.92),(sg*2.95,10,3.92)],.08,cy if sg>0 else yel)
        for k in range(26): lathe(sg*(3.4+random.uniform(-.14,.14)),-2+k*.46,3.72,[(.055,0),(.035,-random.uniform(.1,.3)),(0,-random.uniform(.4,.75))],ice,10)
        for k in range(14): ball(sg*random.uniform(4.4,6.0),random.uniform(-1,9.5),0,random.uniform(.25,.6),snow,(1.4,1.,.35))
    box(0,9.75,1.75,3.3,.25,3.6,steel,.1);box(0,9.6,1.7,2.6,.2,3.2,wl,.12);[box(sg*1.45,9.5,1.7,.14,.12,3.2,yel,.02) for sg in(-1,1)];knob(0,9.42,2.25,.52,steel);knob(0,9.36,2.25,.42,mat('dk2',(.02,.03,.05),.08));tube([(.75+.26*math.cos(a*.4),9.35,1.2+.26*math.sin(a*.4)) for a in range(17)],.035,yel);[box(.75,9.36,1.2,.05,.05,.5,yel,.01,(0,a,0)) for a in(0,1.05,2.1)];box(0,9.55,3.75,1.1,.12,.24,cy,.02)
    box(-3.3,9.6,1.7,1.0,.25,1.3,dark,.05);box(-3.3,9.45,1.95,.78,.05,.45,mat('pn',(.1,.6,1),em=(.10,.55,1),es=2.),.01);box(-3.3,9.42,1.35,.30,.1,.30,mat('kn',(1,.2,.1),em=(1,.12,.05),es=3.),.04)
    emb(3.35,9.75,2.4,.9)
    for i in range(8): ball(random.uniform(-3,3),random.uniform(5,9.4),0,random.uniform(.15,.4),snow,(1.6,1,.22))
    for y in(1.,5.,8.5): box(0,y,3.98,3.0,.22,.06,wh,.02)
    area(0,1.5,3.8,170,(.72,.90,1),2.5);area(0,-2.,3,110,(.80,.93,1),3,(math.radians(60),0,0));area(0,7,3.8,130,(.65,.88,1),2.5);EX=.55;wc=(.05,.09,.13)
if Q=='dver5':
    box(0,4,-.05,14,18,.1,flo((.045,.05,.06),(.13,.14,.155)),0);box(0,2.6,2,14,.3,4.6,conc,0);box(0,1,4.2,14,18,.2,dark,0)
    box(0,2.4,1.75,3.9,.3,3.7,steel,.1);box(0,2.2,1.72,3.2,.25,3.35,wl,.14);knob(0,2.07,1.85,1.02,steel);knob(0,2.02,1.85,.86,mat('dk2',(.02,.05,.08),.05,em=(.05,.20,.32),es=.8));[ball(.94*math.cos(a*.524),2.02,1.85+.94*math.sin(a*.524),.05,yel) for a in range(12)]
    tube([(1.32,1.98,1.2),(1.32,1.90,1.35),(1.32,1.90,2.0),(1.32,1.98,2.15)],.05,yel);[box(sg*1.8,2.2,1.72,.12,.12,3.4,yel,.02) for sg in(-1,1)]
    for k in range(20): ball(random.uniform(-1.6,1.6),2.08,3.38+random.uniform(-.05,.05),random.uniform(.06,.16),snow,(1.5,.5,1));lathe(random.uniform(-1.6,1.6),2.02,3.33,[(.045,0),(0,-random.uniform(.15,.5))],ice,8)
    for k in range(16): ball(random.uniform(-1.8,1.8),1.9,0,random.uniform(.1,.24),snow,(1.6,1,.3))
    for sg in(-1,1): tube([(sg*2.9,2.3,0),(sg*2.9,2.3,4.2)],.12,steel);tube([(sg*3.3,2.3,0),(sg*3.3,2.3,4.2)],.07,yel);box(sg*4.6,2.3,2.2,1.3,.12,.9,dark,.04);box(sg*4.6,2.22,2.2,1.1,.05,.7,cy if sg<0 else red,.02)
    area(0,-1.4,3.8,150,(.8,.9,1),2.5,(math.radians(35),0,0));area(0,1.2,3.6,60,(.4,.8,1),1.5);EX=.5
if Q=='voda':
    M=mat('wt',(.01,.06,.05),.04,.0,coat=1.);noise(M,sc=1.6,c0=(.004,.030,.026),c1=(.012,.075,.060),bump=.55,bd=.07);box(0,10,-.05,30,40,.1,M,0)
    box(0,17,3,30,.4,7,conc,0);box(0,8,5.6,30,30,.3,dark,0)
    for sg in(-1,1):
        box(sg*8.5,8,3,.4,30,7,conc,0)
        for k in range(5): y=.8+k*3.4;box(sg*5.2,y,2.8,.95,.95,6,conc,.08);box(sg*5.2,y-.5,1.6,1.0,.05,.22,yel,.01);box(sg*5.2,y-.5,3.0,.18,.06,1.1,red if k%2 else wh,.02)
        tube([(sg*4.1,-3,5.0),(sg*4.1,17,5.0)],.25,steel);tube([(sg*3.4,-3,5.2),(sg*3.4,17,5.2)],.10,yel);[box(sg*7.9,3+k*3.2,2.1,.2,1.6,1.3,mat('gz%d'%k,(.1,.8,.3),em=(.06,.75,.18),es=1.1),.04) for k in range(4)]
    box(0,15.2,.35,7,3.4,.8,conc,.06);[box(-3.2+k*.58,13.46,.55,.3,.05,.14,yel,0,(0,.7,0)) for k in range(12)];box(0,16.7,2.3,3.0,.3,3.6,steel,.08);box(0,16.5,2.2,2.4,.1,3.1,mat('ex',(.8,.95,1),em=(.65,.88,1),es=2.2),.02);box(0,16.4,4.35,1.2,.12,.3,mat('gr',(.1,1,.3),em=(.1,1,.25),es=9),.02)
    area(0,2,5.2,300,(.55,.85,1),3);area(0,-2,3.5,160,(.7,.9,1),3,(math.radians(55),0,0));area(0,14,4.8,320,(.75,.92,1),3);area(-5,8,4.8,160,(1,.15,.08),2);EX=.75
if Q=='yashik':
    wd=noise(mat('wd',(.4,.25,.12),.6),scale=(1,7,7),sc=2.5,c0=(.26,.15,.07),c1=(.47,.30,.15),bump=.15,bd=.02)
    box(0,0,0,2.6,1.7,.95,wd,.03)
    for z in(-.42,.42): [box(0,y,z,2.68,.10,.16,wd,.02) for y in(-.86,.86)]
    for x in(-1.25,0,1.25): box(x,-.88,0,.20,.08,1.0,wd,.02);box(x,0,.5,.2,1.75,.06,wd,.02)
    for x in(-.62,.62): box(x,-.87,0,.55,.02,.42,yel,.01);box(x,-.885,0,.30,.02,.10,dark,0,(0,.6,0));box(x,-.885,0,.30,.02,.10,dark,0,(0,-.6,0))
    area(-2,-3,4,220,(.75,.92,1),2.5,(math.radians(35),0,-.4));area(3,-2,2,60,(1,.4,.2),2,(math.radians(60),0,.7));cam=dict(loc=(0,-6.5,1.6),to=(0,0,0),lens=62);RES=(1200,800);EX=.4
if Q=='obryv':                                                      # край шахты: пол на z=1.35, ниже стена в темноту
    box(0,8,1.25,16,12,.2,flo((.045,.05,.06),(.13,.14,.155)),0);box(0,2.3,-5,16,.6,12.3,conc,0);box(0,13,4,16,.3,6,conc,0);box(0,8,6.4,16,14,.2,dark,0)
    [box(-7.3+k*.72,1.97,1.18,.40,.05,.20,yel,0,(0,.7,0)) for k in range(21)];box(0,1.98,1.36,16,.12,.08,steel,.02)
    for sg in(-1,1):
        box(sg*7,8,4,.3,12,6,conc,0);tube([(sg*3.9,1.8,1.0),(sg*3.9,1.8,-12)],.16,steel);tube([(sg*4.4,1.8,1.0),(sg*4.4,1.8,-12)],.08,yel);[box(sg*2.6,1.94,-1.2-k*2.6,.22,.10,1.0,red,.02) for k in range(3)];[box(sg*6.8,4+k*2.6,4,.1,.2,3.4,red if k%2 else wh,.02) for k in range(4)]
    for k in range(4): box(0,1.93,-.4-k*2.6,16,.12,.3,steel,.03)
    box(0,12.8,3,3,.2,3.4,steel,.08);box(0,12.65,2.95,2.4,.1,2.9,dark,.05);box(0,12.6,4.9,1.1,.1,.24,red,.02)
    area(0,5,6.1,260,(.8,.9,1),3);area(0,-3,4.5,150,(.75,.88,1),3,(math.radians(62),0,0));area(0,-1,-4,60,(1,.2,.1),3,(math.radians(100),0,0));cam=dict(loc=(0,-6.2,1.35),to=(0,3,1.05),lens=26);EX=.6
if Q in('med','dverM'):
    til=noise(mat('ti',(.7,.8,.8),.25,coat=.4),sc=1.2,c0=(.42,.54,.55),c1=(.66,.78,.78),bump=.03,bd=.01);tq=mat('tq',(.05,.45,.42),.4);gls=mat('gs',(.6,.95,.9),.3,em=(.30,.75,.68),es=1.3)
    box(0,4,-.05,14,18,.1,flo((.16,.21,.22),(.34,.42,.43),.12),0)
if Q=='med':
    box(0,8.6,2,14,.3,4.4,til,0);box(0,4,4.05,14,18,.2,til,0)
    for sg in(-1,1): box(sg*6,4,2,.3,18,4.4,til,0);box(sg*5.82,4,1.05,.06,18,.22,tq,0)
    box(0,8.42,1.05,14,.06,.22,tq,0)
    for k in range(9): box(0,-3+k*1.4,.004,12,.02,.006,dark,0)
    for k in range(9): box(-5.6+k*1.4,3,.004,.02,14,.006,dark,0)
    # сейф с дозой
    box(0,8.25,1.95,2.3,.5,2.2,steel,.10);box(0,8.02,1.95,1.9,.1,1.8,dark,.06);box(0,7.98,1.95,1.7,.05,1.6,mat('sf',(.4,1,.8),em=(.30,1,.75),es=1.5),.03);box(0,7.7,.95,2.5,.7,.12,steel,.03);box(0,7.8,.45,2.2,.5,.9,til,.04)
    box(0,8.35,3.5,.35,.08,1.0,mat('kr',(1,.1,.1),em=(1,.06,.05),es=3.),.01);box(0,8.35,3.5,1.0,.08,.35,mat('kr2',(1,.1,.1),em=(1,.06,.05),es=3.),.01)
    for x in(-3.6,3.6):
        box(x,8.2,.55,2.2,.7,1.1,til,.04);box(x,8.2,2.6,2.2,.4,1.4,til,.04);box(x,7.98,2.6,2.0,.03,1.2,mat('gl%d'%int(x),(.3,.6,.6),.08,em=(.12,.35,.35),es=.8),.01)
        for j in range(7): lathe(x-.85+j*.28,7.9,1.1,[(.08,0),(.08,.22),(.04,.27),(.04,.33)],mat('b%d%d'%(int(x),j),random.choice(((.9,.3,.15),(.2,.6,.9),(.9,.75,.2),(.4,.8,.4))),.2,coat=.6),20)
    # кушетка слева, лампа, ширма справа
    box(-4.2,4.2,.75,1.2,2.6,.18,tq,.07);box(-4.2,5.2,.92,.9,.5,.16,mat('pw',(.9,.95,.95),.8),.08);[tube([(-4.2+a,4.2+b,0),(-4.2+a,4.2+b,.7)],.04,steel) for a in(-.5,.5) for b in(-1.1,1.1)];tube([(-5.3,4.6,0),(-5.3,4.6,2.6),(-4.6,4.4,2.9)],.04,steel);lathe(-4.5,4.35,2.72,[(.40,0),(.30,.2),(0,.24)],steel,40);box(-4.5,4.35,2.70,.4,.4,.02,wh,0)
    tube([(5.0,3.4,0),(5.0,3.4,2.2)],.04,steel);box(5.0,3.4,2.0,.4,.06,.04,steel,0);ball(4.85,3.4,1.75,.13,mat('kap',(.5,.9,1),.1,em=(.2,.6,.7),es=.6),(1,1,1.5))
    for x,y in((-2.4,1.5),(2.4,1.5),(-2.4,6),(2.4,6)): box(x,y,3.93,1.6,.5,.05,wh,.02)
    area(0,1.5,3.7,150,(.90,.98,1),2.5);area(0,6,3.7,130,(.88,1,.97),2.5);area(0,-2.2,3,90,(.9,.97,1),3,(math.radians(60),0,0));EX=.25;wc=(.08,.10,.11)
if Q=='dverM':                                                      # снаружи: дверь с большим матовым стеклом
    box(0,2.8,2,14,.3,4.6,conc,0);box(0,1,4.2,14,18,.2,dark,0);box(0,2.6,1.75,4.4,.3,3.7,steel,.08);box(0,2.45,1.72,3.9,.16,3.35,tq,.05);box(0,2.38,1.85,3.3,.06,2.6,gls,.02);tube([(1.8,2.3,1.4),(1.8,2.22,1.45),(1.8,2.22,2.1),(1.8,2.3,2.15)],.045,yel)
    box(0,2.5,3.75,.9,.1,.26,red,.02)
    for sg in(-1,1): tube([(sg*3.2,2.5,0),(sg*3.2,2.5,4.2)],.12,steel);tube([(sg*3.55,2.5,0),(sg*3.55,2.5,4.2)],.06,yel);box(sg*5,2.5,2.2,1.5,.1,1.0,dark,.04);box(sg*5,2.43,2.2,1.3,.04,.8,mat('ps%d'%sg,(.1,.4,.4),em=(.05,.30,.28),es=1.),.02)
    area(0,-1.4,3.8,120,(.8,.9,1),2.5,(math.radians(35),0,0));area(0,1.6,2,70,(.4,1,.9),2.4,(math.radians(-90),0,0));EX=.5
if Q=='ekran':                                                      # стена экранов: 5×3, центр каждого x=(-2..2)*1.62, z=1.35+j*1.0, 1.46×.84, y=8
    box(0,4,-.05,14,18,.1,flo((.03,.035,.05),(.09,.10,.13),.14),0);box(0,8.5,2.4,14,.3,5,conc,0);box(0,4,4.7,14,18,.2,dark,0)
    box(0,8.25,2.35,8.6,.3,3.3,dark,.06)
    for i in range(5):
        for j in range(3): box((i-2)*1.62,8.04,1.35+j*1.,1.54,.14,.92,steel,.03);box((i-2)*1.62,7.95,1.35+j*1.,1.46,.03,.84,mat('sc%d%d'%(i,j),(.05,.1,.15),.1,em=(.10,.30,.42),es=.8),0)
    box(0,6.6,.42,6.8,1.1,.84,steel,.06);box(0,6.35,.93,6.8,.9,.08,dark,.03,(.22,0,0))
    for k in range(60): box(random.uniform(-3.2,3.2),6.35+random.uniform(-.3,.3),.99,.10,.06,.03,mat('kb%d'%k,(.1,.1,.1),em=random.choice(((.1,1,.4),(1,.4,.08),(.2,.6,1),(1,.08,.05),(.9,.9,1))),es=random.choice((0.4,3.))),.005)
    for sg in(-1,1):
        box(sg*6,4,2.4,.3,18,5,conc,0)
        for k in range(4):
            y=.6+k*1.9;box(sg*5.3,y,1.4,1.1,1.5,2.8,dark,.05)
            for j in range(9): box(sg*4.73,y-.45+(j%3)*.45,.5+j*.26,.03,.10,.05,mat('ld%d%d%d'%(sg,k,j),(.1,1,.3),em=random.choice(((.1,1,.35),(.2,.6,1),(1,.35,.05))),es=6),0)
        tube([(sg*4.2,-3,4.4),(sg*4.2,8.4,4.4)],.12,steel);tube([(sg*3.8,-3,4.5),(sg*3.8,8.4,4.5)],.07,yel)
    for x in(-2.8,2.8): box(x,2,4.56,1.8,.24,.06,wh,.02)
    area(0,7.4,2.6,110,(.35,.75,1),5,(math.radians(-90),0,0));area(0,1.2,4.4,110,(.75,.88,1),2.5);area(0,-2.2,3,70,(.85,.92,1),3,(math.radians(60),0,0));EX=.6
if Q=='lift':
    box(0,4,-.05,16,18,.1,flo((.045,.05,.06),(.13,.14,.155)),0);box(0,5.6,2.4,16,.3,5,conc,0);box(0,4,4.7,16,18,.2,dark,0)
    box(0,5.4,1.8,4.0,.3,3.9,steel,.08)
    for sg in(-1,1):
        box(sg*.82,5.22,1.65,1.60,.12,3.2,noise(mat('ld%d'%sg,(.4,.43,.47),.25,.8),sc=2,c0=(.20,.22,.26),c1=(.38,.41,.46),bump=.05,bd=.01),.03);[box(sg*(.35+.32*j),5.14,1.65,.03,.04,2.9,steel,0) for j in range(4)];box(sg*1.72,5.15,1.8,.1,.12,3.5,yel,.02)
        for k in range(4): box(sg*(3.0+k*1.5),5.35,2.4,.35,.35,4.8,steel,.05)
        tube([(sg*4.4,-3,4.3),(sg*4.4,5.4,4.3)],.14,steel)
    box(0,5.18,3.95,1.5,.12,.5,dark,.03);box(0,5.1,3.95,1.35,.04,.36,mat('tb',(1,.1,.05),em=(.6,.03,.02),es=1.2),0)
    box(2.35,5.1,1.55,.42,.14,.9,dark,.04);knob(2.35,5.0,1.72,.12,mat('kn',(1,.8,.2),em=(1,.6,.10),es=5));knob(2.35,5.0,1.38,.12,steel)
    emb(-3.75,5.3,2.3,1.);box(0,3.4,4.56,2.4,.3,.06,wh,.02)
    area(0,2.6,4.4,150,(.85,.93,1),2.);area(0,-2.2,3.2,80,(.8,.9,1),3,(math.radians(60),0,0));area(3.4,4.4,3.5,50,(1,.2,.1),1.5);EX=.55
if Q=='vorota':                                                     # большой проём 5×3.6 на y=6, за ним клеть подъёмника
    box(0,6,-.05,20,24,.1,flo((.03,.035,.04),(.11,.11,.12),.13),0);[box(sg*6.9,6.2,2.8,8.8,.6,6,conc,0) for sg in(-1,1)];box(0,6.2,4.9,6,.6,2.4,conc,0);box(0,6,5.8,20,24,.2,dark,0)
    for sg in(-1,1):
        box(sg*2.75,5.9,1.9,.55,.6,4.0,steel,.06);[box(sg*2.75,5.57,.4+k*.62,.50,.05,.20,yel,0,(0,.6*sg,0)) for k in range(6)];box(sg*3.25,5.8,3.3,.22,.12,.5,red,.03);[(lathe(sg*(4.6+k*1.9),5.2,.3,[(.55,0),(.55,2.6)],mat('kl%d%d'%(sg,k),(.05,.6,.1),.08,em=(.02,.30,.04),es=.6,coat=1.),40),lathe(sg*(4.6+k*1.9),5.2,0,[(.66,0),(.66,.32),(.58,.36)],steel,40),lathe(sg*(4.6+k*1.9),5.2,2.85,[(.58,0),(.68,.05),(.68,.6),(.3,.9)],steel,40),ball(sg*(4.6+k*1.9),4.78,1.5,.26,mat('em%d%d'%(sg,k),(.01,.05,.01),.6),(1,.5,1.35)),[ball(sg*(4.6+k*1.9)+random.uniform(-.35,.35),4.72,.6+random.random()*2,random.uniform(.03,.07),mat('pz',(.6,1,.6),em=(.4,1,.4),es=2.)) for j in range(9)]) for k in range(3)]
        tube([(sg*5,-3,5.3),(sg*5,5.8,5.3)],.18,steel)
    box(0,5.85,3.95,6.1,.5,.45,steel,.05);[box(-2.6+k*.58,5.57,3.95,.30,.05,.30,yel,0,(0,.7,0)) for k in range(10)]
    wh2=mat('w2',(.7,.9,1),em=(.55,.80,1),es=4)
    box(0,14,2.8,12,.3,6,conc,0);box(0,10.6,.10,4.4,4.0,.2,steel,.04);[box(x,8.7,.22,.3,.05,.12,yel,0,(0,.7,0)) for x in(-1.9,-1.3,-.7,-.1,.5,1.1,1.7)]
    for sx in(-2.1,2.1):
        for y in(8.8,12.5): box(sx,y,2.7,.16,.16,5.4,steel,.02)
        for k in range(4): box(sx,10.6,.9+k*.0+k*1.2,.06,3.6,.08,yel,.01)
    [box(x,12.6,2.6,.06,.06,5,steel,0) for x in(-1.4,-.7,0,.7,1.4)];box(0,13.8,3.4,3,.1,.24,wh2,.02);box(3.2,8.6,.75,.34,.34,1.5,steel,.04);knob(3.2,8.38,1.3,.14,mat('kn',(.1,1,.3),em=(.1,1,.25),es=6))
    area(0,1,5.4,200,(1,.45,.35),3);area(0,-2.2,3.6,120,(.85,.9,1),3,(math.radians(60),0,0));area(0,10.5,5.3,420,(.70,.88,1),3);area(-6,3,3,90,(.2,1,.3),2.);EX=.55
if Q=='ulica':
    M=bpy.data.materials.new('win');M.use_nodes=True;N=M.node_tree.nodes;K=M.node_tree.links;bs=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');ad=N.new('ShaderNodeMath');cb=N.new('ShaderNodeCombineXYZ');br=N.new('ShaderNodeTexBrick');rp=N.new('ShaderNodeValToRGB');K.new(g.outputs['Position'],sp.inputs[0]);K.new(sp.outputs[0],ad.inputs[0]);K.new(sp.outputs[1],ad.inputs[1]);K.new(ad.outputs[0],cb.inputs[0]);K.new(sp.outputs[2],cb.inputs[1]);K.new(cb.outputs[0],br.inputs['Vector'])
    br.offset=0;br.inputs['Color1'].default_value=(0,0,0,1);br.inputs['Color2'].default_value=(1,1,1,1);br.inputs['Mortar'].default_value=(0,0,0,1);br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.07;br.inputs['Brick Width'].default_value=.42;br.inputs['Row Height'].default_value=.36
    e=rp.color_ramp.elements;e[0].position=.52;e[0].color=(.004,.006,.012,1);e[1].position=.56;e[1].color=(1,.52,.16,1);q=rp.color_ramp.elements.new(.84);q.color=(1,.80,.45,1);q=rp.color_ramp.elements.new(.95);q.color=(.55,.8,1,1);K.new(br.outputs['Color'],rp.inputs[0]);K.new(rp.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1.7;bs.inputs['Base Color'].default_value=(.03,.04,.06,1);bs.inputs['Roughness'].default_value=.35
    br.inputs['Brick Width'].default_value=1.5;br.inputs['Row Height'].default_value=1.6;br.inputs['Mortar Size'].default_value=.36;bs.inputs['Emission Strength'].default_value=1.1;bs.inputs['Base Color'].default_value=(.10,.09,.10,1);bs.inputs['Roughness'].default_value=.7;e[0].position=.60;e[1].position=.63
    asf=noise(mat('as',(.05,.05,.055),.32),sc=2.2,c0=(.022,.022,.026),c1=(.07,.068,.07),bump=.2,bd=.02);trt=noise(mat('tr',(.2,.2,.2),.7),sc=2,c0=(.09,.09,.10),c1=(.19,.18,.18),bump=.2,bd=.02);white=mat('wt',(.6,.6,.6),.6)
    box(0,60,-.05,200,200,.1,asf,0);[box(0,k*3.2,.004,.18,1.5,.01,white,0) for k in range(20)]
    for sg in(-1,1):
        box(sg*8.2,40,.10,5,100,.2,trt,.03)
        for k in range(9):
            y=5+k*8.5;hh=random.uniform(9,20);box(sg*(12.2+random.uniform(0,.8)),y,hh/2,7.4,8.2,hh,M,.05);box(sg*8.45,y,3.6,.5,7.4,.35,steel,.03)
            box(sg*8.42,y,1.7,.25,6.2,2.7,mat('vt%d%d'%(sg,k),(.1,.1,.1),.15,em=random.choice(((1,.45,.12),(.2,.05,.03),(.12,.3,.45),(1,.3,.06))),es=random.choice((.15,.9,1.6))),.03)
            if k: tube([(sg*6.1,y-2,0),(sg*6.1,y-2,5.6),(sg*5.0,y-2,6.0)],.08,steel);ball(sg*4.95,y-2,5.9,.18,mat('fo%d%d'%(sg,k),(1,.8,.5),em=(1,.62,.25),es=14 if (k+sg)%3 else .2))
    # магазин фейерверков справа
    box(8.6,8.2,2.0,1.4,6.8,3.8,mat('sh',(.55,.05,.06),.4),.05);box(7.85,8.2,1.55,.12,5.9,2.3,mat('sv',(1,.8,.5),.2,em=(1,.62,.28),es=1.5),.02);box(7.6,8.2,3.55,.35,6.6,1.0,mat('vv',(.12,.02,.05),.4),.05)
    for k in range(18): lathe(7.55,5.7+k*.29,.42,[(.10,0),(.10,random.uniform(.6,1.2)),(0,1.5)],mat('rk%d'%k,random.choice(((.9,.1,.1),(.95,.8,.1),(.1,.4,.9),(.1,.7,.3))),.4),14)
    def car(x,y,rz,col,fl=0):
        m=mat('c%d'%int(x*10+y),col,.3,.4,coat=.6);c_,s__=math.cos(rz),math.sin(rz);T=lambda a,b:(x+a*c_-b*s__,y+a*s__+b*c_);q=(3.14 if fl else 0,0,rz);z=lambda v:(1.55-v) if fl else v
        box(*T(0,0),z(.62),1.9,4.3,.62,m,.18,q);box(*T(0,-.2),z(1.15),1.6,2.1,.62,mat('gs',(.02,.03,.04),.08),.2,q)
        for a in(-.92,.92):
            for b in(-1.4,1.4): lathe(*T(a,b),z(.36),[(.36,-.12),(.36,.12)],dark,24,rot=(0,RX,rz))
    car(-4.6,7.5,.5,(.5,.08,.05));car(4.3,13.,-.8,(.10,.20,.42));car(-3.9,17,1.3,(.55,.45,.1),1);car(2.6,24,.3,(.4,.42,.45));car(-1.6,31,1.7,(.3,.05,.05))
    for k in range(70): box(random.uniform(-6,6),random.uniform(-1,28),.04,random.uniform(.05,.35),random.uniform(.05,.3),random.uniform(.03,.2),conc,.02,(random.random(),random.random(),random.random()*3))
    box(0,95,9,30,10,18,mat('ba',(.7,.75,.8),.4),.2);[box(0,89.9,2+k*2.4,29,.1,.35,mat('gz',(.1,1,.35),em=(.1,1,.3),es=3),0) for k in range(7)]
    for x,y,e_ in((-6.5,9,900),(6,16,900),(-3,20,1200),(4,33,2500),(-8,40,3000)): area(x,y,2.4,e_,(1,.33,.06),2,(0,0,0));area(x,y,.6,e_*.5,(1,.36,.07),2,(3.14,0,0))
    area(0,-2,7,500,(.45,.58,1),5,(math.radians(40),0,0));area(0,40,30,9000,(.5,.35,.6),30);EX=.35;wc=(.055,.035,.055)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*wc,1)
c=bpy.data.cameras.new('c');c.lens=cam['lens'];o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=cam['loc'];t=Vector(cam['to'])-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler();s.camera=o
if ortho: c.type='ORTHO';c.ortho_scale=ortho
c.clip_end=400
s.render.film_transparent=Q in('yashik','auto');s.render.resolution_x,s.render.resolution_y=RES;s.render.resolution_percentage=int(SC*100);s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=6
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=EX
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=os.path.abspath(OUT);bpy.ops.render.render(write_still=True)
