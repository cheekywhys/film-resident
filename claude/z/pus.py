# etaj2.py <место> <масштаб> <проб> <файл> — этажи 2–11. Общие помощники берутся из etaj.py
import sys; _b=sys.argv[:]; sys.argv=[_b[0],'нет']+_b[2:]
exec(open('/home/claude/zak/etaj.py').read()); WHAT=_b[1]; random.seed(12)
from mathutils import noise as NZ
def shoot2(ex=.3,wc=(.5,.55,.7),ws=.3,look='AgX - Punchy',b=6):
    world(wc,ws);r=s.render;r.resolution_x=2560;r.resolution_y=1440;r.resolution_percentage=int(SC*100);c=s.cycles;c.samples=SPP;c.use_denoising=True;c.max_bounces=b;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.sample_clamp_direct=20
    v=s.view_settings;v.view_transform='AgX';v.look=look;v.exposure=ex;r.image_settings.file_format='JPEG';r.image_settings.quality=95;r.filepath=OUT;bpy.ops.render.render(write_still=True)
def quad(p,M,uv=((0,0),(1,0),(1,1),(0,1))): return link('q',mesh(p,[(0,1,2,3)],M,[list(uv)]))
def panel(x,y,z,w,h,M,fr=None,d=.06):                              # табличка лицом к камере (−Y)
    if fr: box(x,y+d/2+.003,z,w+.05,d,h+.05,fr,.012)
    return quad([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],M)
def sidepanel(x,y,z,w,h,M,sx):                                     # на боковой стене; sx=-1 левая стена (смотрит в +X)
    a,b=(y-w/2,y+w/2) if sx<0 else (y+w/2,y-w/2);return quad([(x,a,z-h/2),(x,b,z-h/2),(x,b,z+h/2),(x,a,z+h/2)],M)
def spot(loc,to,e,c,ang=.9,bl=.4,r=.1):
    L=bpy.data.lights.new('sp','SPOT');L.energy=e;L.color=c;L.spot_size=ang;L.spot_blend=bl;L.shadow_soft_size=r;o=link('sp',L);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def grp(x,y,z,a,O,k=1,rx=0,ry=0):
    E=bpy.data.objects.new('e',None);s.collection.objects.link(E);E.location=(x,y,z);E.rotation_euler=(rx,ry,a);E.scale=(k,)*3
    for o in O:o.parent=E
    return E
def yceil(z,x0,x1,y0,y1,step=2.4,e=0,lampy=(),col_=(1,.93,.66)):   # знакомый жёлтый потолок с лампами высоко над местом
    M=noise(mat('yc',(.7,.6,.36),.95),(1,1,1),30,3,(.42,.33,.13),(.74,.62,.32),.5,.02,.36,.6);R=mat('yr',(.52,.44,.24),.5);box((x0+x1)/2,(y0+y1)/2,z+.1,x1-x0,y1-y0,.1,M,0);x=x0
    while x<=x1: box(x,(y0+y1)/2,z+.03,.07,y1-y0,.07,R,0);x+=step
    y=y0
    while y<=y1: box((x0+x1)/2,y,z+.03,x1-x0,.07,.07,R,0);y+=step
    for x,y in lampy: lamp(x,y,1,2.0,2.0,z-.02,e,col_)
IRN=mat('irn',(.018,.018,.022),.38,.6)
# ============ этаж 2: Британия, дождь и бесконечная очередь
if WHAT=='pustynya':
    sand=noise(mat('sand',(.8,.5,.2),.95),(1,1,1),1.2,9,(.66,.37,.12),(.90,.60,.26),.25,.02);T=sand.node_tree;b=T.nodes['Principled BSDF'];w=nd(sand,'ShaderNodeTexWave',bands_direction='Y');w.inputs['Scale'].default_value=1.7;w.inputs['Distortion'].default_value=5;w.inputs['Detail'].default_value=2;w.inputs['Detail Scale'].default_value=.7;g=nd(sand,'ShaderNodeNewGeometry');T.links.new(g.outputs['Position'],w.inputs['Vector']);bp=nd(sand,'ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.05;T.links.new(w.outputs[0],bp.inputs['Height']);T.links.new(bp.outputs[0],b.inputs['Normal'])
    def hz(x,y): d=max(0,min(1,(y-7)/8));e=max(0,min(1,(abs(x)-5.5)/6));return .9*max(d,e)*(1+.9*math.sin(x*.33+y*.12)+.5*math.sin(x*.19-y*.31+1))+.05*NZ.noise(Vector((x*.5,y*.5,0)))
    n1,n2=180,170;v=[(-24+48*i/n1,-8+36*j/n2) for j in range(n2+1) for i in range(n1+1)];link('s',mesh([(x,y,hz(x,y)) for x,y in v],[(j*(n1+1)+i,j*(n1+1)+i+1,(j+1)*(n1+1)+i+1,(j+1)*(n1+1)+i) for j in range(n2) for i in range(n1)],sand,sm=True))
    SK=pic('sky','sky',.75,0,em=.55);Y=26.;SKY=lambda x0,x1,u0,u1:quad([(x0,Y,-1),(x1,Y,-1),(x1,Y,13),(x0,Y,13)],SK,((u0,0),(u1,0),(u1,1),(u0,1)));SKY(-19,19,0,1)
    [quad([(sx*19,-9 if sx<0 else Y,-1),(sx*19,Y if sx<0 else -9,-1),(sx*19,Y if sx<0 else -9,13),(sx*19,-9 if sx<0 else Y,13)],SK,((0,0),(.8,0),(.8,1),(0,1))) for sx in(-1,1)]
    wp=pic('wps','wall',.8,0);wp.node_tree.nodes  # под отставшим небом — знакомые обои
    def tear(x,z,w,h,seed):
        rn=random.Random(seed);n=26;pt=[];[pt.append((x+w*.5*math.cos(6.283*i/n)*(1+rn.uniform(-.22,.22)),z+h*.5*math.sin(6.283*i/n)*(1+rn.uniform(-.22,.22)))) for i in range(n)];link('t',mesh([(a,Y-.03,b_) for a,b_ in pt],[tuple(range(n))],wp,[[((a-x)/2.2+.5,(b_-z)/2.2+.5) for a,b_ in pt]]))
        N=16;m=[];
        for j in range(N+1):
            t=j/N
            for i in range(9): u=i/8;an=t*2.5;R_=h*.36;m.append((x-w*.42+w*.84*u,Y-.05-R_*(1-math.cos(an)),z+h*.46-h*.9*0-R_*math.sin(an)*.8-t*h*.62))
        o=link('p',mesh(m,[(j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i) for j in range(N) for i in range(8)],mat('bk%d'%seed,(.82,.80,.72),.9),sm=True));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
    _t=set(s.objects);tear(-11.6,7.6,2.9,2.5,3);tear(3.6,9.3,2.6,2.1,5)
    for x in(-12.67,-6.33,0,6.33,12.67): box(x,Y-.02,6,.035,.02,14,mat('seam',(.45,.62,.70),.8),0)
    TEAR=[o for o in s.objects if o not in _t];n0=set(s.objects);yceil(12.9,-19,19,-9,26,2.4)
    for o in set(s.objects)-n0: o.visible_shadow=False
    CEIL=[o for o in s.objects if o not in n0];area(0,8,12.6,30,26,2000,(1,.93,.74));_t=set(s.objects)
    # «солнце» — слишком круглое и слишком внимательное (зрачок рисуется позже кодом)
    sun_m=mat('sn',(1,.9,.6),.4,em=(1,.80,.38),es=14);lathe(7.4,Y-.30,9.4,[(.02,0),(1.25,.01),(1.25,.16),(.02,.17)],sun_m,64,rot=(1.5708,0,0));lathe(7.4,Y-.20,9.4,[(1.25,0),(1.42,.02),(1.42,.14),(1.25,.16)],mat('srm',(.35,.33,.30),.4,.7),64,rot=(1.5708,0,0),cap=False);tube([(7.4,Y-.2,10.8),(7.5,Y-.2,12),(7.3,Y-.2,13)],.05,IRN)
    LAMP=[o for o in s.objects if o not in _t]
    stn=noise(mat('stn',(.7,.5,.25),.9),(1,1,1),3,9,(.52,.34,.14),(.82,.58,.28),.5,.03,island=True,var=.18);PX,PY,B0=-3.6,16.5,7.6;v=[];f=[];lv=17
    for k in range(lv):
        hw=B0*(1-k/lv)+.25;h=.46;z=k*h-.3;m=max(2,int(hw*2/.95))
        for sd in range(4):
            for i in range(m):
                a=len(v);x0,x1=-hw+2*hw*i/m+.014,-hw+2*hw*(i+1)/m-.014;d=random.uniform(-.03,.03)
                for zz in(z+.012,z+h-.012):
                    for x,y in((x0,-hw-d),(x1,-hw-d),(x1,-hw+.7),(x0,-hw+.7)):
                        for _ in range(sd): x,y=-y,x
                        v.append((PX+x,PY+y,zz))
                f+=[(a,a+1,a+5,a+4),(a+4,a+5,a+6,a+7),(a+1,a+2,a+6,a+5),(a+3,a,a+4,a+7)]
    for k in range(lv): hw=B0*(1-k/lv)+.25;box(PX,PY,k*.46-.3+.22,2*hw-.5,2*hw-.5,.45,stn,0)
    o=link('py',mesh(v,f,stn));q=o.modifiers.new('v','BEVEL');q.width=.03;q.segments=2
    ys=PY-B0-.75;stl=mat('stl',(.62,.63,.66),.22,1);gm=mat('gm',(.9,.62,.18),.25,.9)
    box(PX,ys+.75,1.35,3.0,1.6,3.1,stn,.05);box(PX,ys+.75,3.05,3.5,1.8,.34,stn,.05);[box(PX+q*.52,ys-.08,1.25,1.02,.06,2.35,stl,.01) for q in(-1,1)];box(PX,ys-.12,1.25,.02,.03,2.35,IRN,0);[box(PX+q*1.13,ys-.10,1.27,.16,.14,2.5,gm,.03) for q in(-1,1)];box(PX,ys-.10,2.56,2.42,.14,.20,gm,.03)
    box(PX,ys-.12,2.86,.9,.08,.26,IRN,.02);am=mat('am',(1,.4,.05),.3,em=(1,.35,.03),es=7);link('ar',mesh([(PX-.16,ys-.17,2.78),(PX+.16,ys-.17,2.78),(PX,ys-.17,2.96)],[(0,1,2)],am));box(PX+1.36,ys-.10,1.25,.17,.05,.32,stl,.02);[ball(PX+1.36,ys-.13,1.25+q,.035,am,(1,.5,1),12) for q in(-.07,.07)]
    LIFTD=[o for o in s.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] in(stl,gm,am) or (o.type=='MESH' and o.data.materials and o.data.materials[0]==IRN and o not in LAMP)]
    # пальмы, камень по имени Кевин, кувшины
    trk=noise(mat('trk',(.3,.18,.08),.9),(1,1,6),4,6,(.17,.09,.035),(.42,.27,.12),.6,.03);lf=mat('plf',(.05,.26,.05),.45,coat=.2);lf2=mat('plf2',(.10,.34,.06),.45,coat=.2)
    def palm(x,y,H_,a,k=1):
        z0=hz(x,y)-.1;P_=[(x+.9*k*math.sin(a)*(t**1.7),y+.3*(t**1.7),z0+H_*t) for t in [i/14 for i in range(15)]]
        for i in range(14): p,q=P_[i],P_[i+1];lathe(p[0],p[1],p[2],[(.20*k*(1-.35*i/14),0),(.25*k*(1-.35*i/14),H_/14*.92),(.17*k*(1-.35*i/14),H_/14)],trk,14)
        T_=P_[-1]
        for j in range(13):
            an=j*.4833*1+random.uniform(-.1,.1);L_=2.2*k*random.uniform(.85,1.1);v=[];f=[];up=random.uniform(.25,.75);sp=[]
            for i in range(17): t=i/16;sp.append((T_[0]+L_*t*math.cos(an),T_[1]+L_*t*math.sin(an),T_[2]+L_*(up*t-1.15*t*t)))
            for i in range(1,17):
                p=sp[i];w=.42*k*math.sin(math.pi*min(1,.10+.93*i/16))**.7
                for sd in(-1,1): a_=len(v);ex,ey=-math.sin(an)*sd,math.cos(an)*sd;c_,s_=math.cos(an),math.sin(an);v+=[p,(p[0]+c_*.10*k,p[1]+s_*.10*k,p[2]-.01),(p[0]+ex*w+c_*.26*k,p[1]+ey*w+s_*.26*k,p[2]-.20*k)];f.append((a_,a_+1,a_+2))
            link('pl',mesh(v,f,lf if j%2 else lf2));tube(sp[::4],.02*k,lf2)
        for i in range(6): ball(T_[0]+.16*k*math.cos(i),T_[1]+.16*k*math.sin(i),T_[2]-.12*k,.10*k,trk,(1,1,1.1),12)
    palm(5.6,7.6,4.6,.9,1.05);palm(7.0,9.2,3.6,-.6,.9);palm(-10.8,10.5,4.2,-.8,1.)
    rk=noise(mat('rk',(.4,.3,.2),.9),(1,1,1),2.4,9,(.24,.165,.10),(.52,.37,.22),.7,.05)
    def rock(x,y,r,sd,sc_=(1.25,1,.85)):
        n=36;v=[];f=[]
        for a in range(n//2+1):
            for b_ in range(n): t=math.pi*a/(n//2);p=6.28318*b_/n;q=Vector((math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)));k=r*(1+.42*NZ.noise(q*1.5+Vector((sd,sd,sd)))+.16*NZ.noise(q*4+Vector((sd,0,0))));v.append((x+q.x*k*sc_[0],y+q.y*k*sc_[1],hz(x,y)+r*.45+q.z*k*sc_[2]))
        link('r',mesh(v,[(a*n+b_,a*n+(b_+1)%n,(a+1)*n+(b_+1)%n,(a+1)*n+b_) for a in range(n//2) for b_ in range(n)],rk,sm=True))
    rock(4.0,3.0,.62,4);rock(5.2,3.5,.24,9);rock(-6.8,5.2,.38,7)
    for x,y,k in((-6.0,7.3,1.1),(-5.2,7.0,.8)): lathe(x,y,hz(x,y)-.05,[(.10,0),(.24,.15),(.30,.40),(.22,.66),(.11,.78),(.12,.90),(.16,.94)],noise(mat('jg',(.6,.22,.08),.6),(1,1,1),6,5,(.45,.15,.05),(.70,.28,.10)),32,0,k)
    for o in s.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==SK: o.visible_shadow=False
    sun(3.4,(.80,.42,.25),(1,.86,.62),.03);area(0,4,12,14,14,900,(.75,.88,1))
    cam((0,-5.2,1.75),(.2,12,2.85),23);exec(open(Z+'pus_extra.py').read())
