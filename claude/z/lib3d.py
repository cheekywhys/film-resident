import bpy,math,random,sys
from mathutils import Vector
random.seed(4)
SC,SPP,OUT=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES'
def link(n,me): o=bpy.data.objects.new(n,me);s.collection.objects.link(o);return o
def mat(n,col=(1,1,1),r=.5,m=0,t=0,em=None,es=0,ior=1.45,coat=0,sss=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=r;I['Metallic'].default_value=m;I['IOR'].default_value=ior;I['Transmission Weight'].default_value=t;I['Coat Weight'].default_value=coat
    if sss: I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.02,.01,.005)
    if em: I['Emission Color'].default_value=(*em,1);I['Emission Strength'].default_value=es
    return M
def nd(M,t,**k):
    n=M.node_tree.nodes.new(t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def noise(M,scale=(1,1,1),sc=5,det=8,c0=None,c1=None,bump=.0,bd=.02,lo=.3,hi=.7,island=False,var=.0):
    T=M.node_tree;L=T.links;b=T.nodes['Principled BSDF'];tc=nd(M,'ShaderNodeNewGeometry');mp=nd(M,'ShaderNodeMapping');mp.inputs['Scale'].default_value=scale;L.new(tc.outputs['Position'],mp.inputs[0])
    n=nd(M,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;L.new(mp.outputs[0],n.inputs['Vector']);out=None
    if c0:
        r=nd(M,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[1].position=hi;r.color_ramp.elements[0].color=(*c0,1);r.color_ramp.elements[1].color=(*c1,1);L.new(n.outputs[0],r.inputs[0]);out=r.outputs[0]
        if island:
            h=nd(M,'ShaderNodeHueSaturation');g=nd(M,'ShaderNodeNewGeometry');mr=nd(M,'ShaderNodeMapRange');mr.inputs['To Min'].default_value=1-var;mr.inputs['To Max'].default_value=1+var;L.new(g.outputs['Random Per Island'],mr.inputs[0]);L.new(mr.outputs[0],h.inputs['Value']);L.new(out,h.inputs['Color']);out=h.outputs[0]
        L.new(out,b.inputs['Base Color'])
    if bump: B=nd(M,'ShaderNodeBump');B.inputs['Strength'].default_value=bump;B.inputs['Distance'].default_value=bd;L.new(n.outputs[0],B.inputs['Height']);L.new(B.outputs[0],b.inputs['Normal'])
    return M
def box(x,y,z,w,d,h,M,bev=.01,rot=None):
    a,b,c=w/2,d/2,h/2;v=[(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);o=link('b',me);o.location=(x,y,z);me.materials.append(M)
    if rot:o.rotation_euler=rot
    if bev: q=o.modifiers.new('v','BEVEL');q.width=bev;q.segments=3
    return o
def lathe(x,y,z,prof,M,n=48,sq=0,sc=1,rot=None,cap=True):
    v=[];f=[]
    for r,h in prof:
        for i in range(n):
            a=6.28318*i/n;k=1
            if sq: k=1/max(abs(math.cos(a)),abs(math.sin(a)));k=1+(min(k,1.28)-1)*sq
            v.append((r*k*math.cos(a+.785*(sq>0))*sc,r*k*math.sin(a+.785*(sq>0))*sc,h*sc))
    m=len(prof)
    for j in range(m-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    if cap: f.append(tuple(range(n))[::-1]);f.append(tuple((m-1)*n+i for i in range(n)))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);o=link('l',me);o.location=(x,y,z);me.materials.append(M)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    if rot:o.rotation_euler=rot
    return o
_SP={}
def ball(x,y,z,r,M,sc=(1,1,1),n=32):   # шар: одна сетка на материал, быстро для сотен штук
    k=(n,M.name)
    if k not in _SP:
        m=n//2;v=[(0,0,1)]+[(math.sin(math.pi*a/m)*math.cos(6.28318*b/n),math.sin(math.pi*a/m)*math.sin(6.28318*b/n),math.cos(math.pi*a/m)) for a in range(1,m) for b in range(n)]+[(0,0,-1)];e=len(v)-1
        f=[(0,1+b,1+(b+1)%n) for b in range(n)]+[(1+(a-1)*n+b,1+a*n+b,1+a*n+(b+1)%n,1+(a-1)*n+(b+1)%n) for a in range(1,m-1) for b in range(n)]+[(e,1+(m-2)*n+(b+1)%n,1+(m-2)*n+b) for b in range(n)]
        me=bpy.data.meshes.new('sp');me.from_pydata(v,[],f);me.materials.append(M)
        for p in me.polygons:p.use_smooth=True
        _SP[k]=me
    o=link('sp',_SP[k]);o.location=(x,y,z);o.scale=(r*sc[0],r*sc[1],r*sc[2]);return o
def tube(pts,r,M):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;p=c.splines.new('NURBS');p.points.add(len(pts)-1);p.use_endpoint_u=True;p.order_u=3
    for i,q in enumerate(pts):p.points[i].co=(*q,1)
    o=link('c',c);c.materials.append(M);return o
# ---- материалы
BR=noise(mat('brick',r=.85),sc=14,c0=(.23,.06,.03),c1=(.55,.19,.09),bump=.6,bd=.012,island=True,var=.42)
MO=noise(mat('mortar',r=.95),sc=40,c0=(.20,.13,.09),c1=(.36,.26,.19),bump=.6)
ST=noise(mat('stucco',r=.8),sc=5,c0=(.62,.42,.25),c1=(.86,.70,.50),bump=.45,bd=.03)
SOOT=noise(mat('soot',r=.95),sc=9,c0=(.015,.008,.006),c1=(.10,.035,.018),bump=.8,bd=.03)
WD=noise(mat('wood',r=.45,coat=.25),scale=(1.2,14,14),sc=3.2,c0=(.10,.035,.012),c1=(.36,.16,.06),bump=.25,bd=.006)
WDL=noise(mat('logs',r=.8),scale=(8,8,1.5),sc=7,c0=(.10,.05,.025),c1=(.42,.25,.13),bump=.8,bd=.02)
CU=noise(mat('copper',col=(.95,.42,.20),r=.22,m=1),sc=30,bump=.04,bd=.004)
BRS=mat('brass',(.93,.62,.22),.2,1);IR=mat('iron',(.03,.03,.035),.42,.9);GL=mat('glass',(1,1,1),.0,0,1,ior=1.5)
MB=noise(mat('marble',r=.14,coat=.4),sc=2.2,det=14,c0=(.45,.42,.40),c1=(.93,.90,.85),lo=.36,hi=.52)
def brickwall(hole=None,M=None,zt=5.2,x0=-2.6,x1=2.6,yo=0):
    v=[];f=[];bw,bh,g=.235,.072,.013;j=0;z=0
    while z<zt:
        x=x0-(j%2)*.124
        while x<x1:
            cx,cz=x+bw/2,z+bh/2
            if not(hole and hole(cx,cz)):
                a=len(v);d=random.uniform(.028,.05);t=random.uniform(-.004,.004)
                for i,k,l in[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]:
                    e=.005*l;v.append((x+(e if i==0 else bw-e),yo-d*l+t*l*(i*2-1),z+(e if k==0 else bh-e)))
                f+=[(a+4,a+5,a+6,a+7),(a,a+1,a+5,a+4),(a+1,a+2,a+6,a+5),(a+2,a+3,a+7,a+6),(a+3,a,a+4,a+7)]
            x+=bw+g
        z+=bh+g;j+=1
    me=bpy.data.meshes.new('w');me.from_pydata(v,[],f);me.materials.append(M or BR);w=link('w',me);q=w.modifiers.new('v','BEVEL');q.width=.007;q.segments=2;return w
def arch(R0,R1,y0,y1,zc,M,n=60,down=0):
    P=[]
    for r in(R0,R1):
        L=[(-r,-down)]+[(-r*math.cos(math.pi*i/n),r*math.sin(math.pi*i/n)) for i in range(n+1)]+[(r,-down)];P.append(L)
    m=n+3;v=[(x,y,zc+z) for y in(y0,y1) for L in P for x,z in L];f=[]
    for i in range(m-1):
        a,b,c,d=i,i+1,m+i+1,m+i;f+=[(a,b,c,d),(2*m+a,2*m+d,2*m+c,2*m+b),(a,2*m+a,2*m+b,b),(d,c,2*m+c,2*m+d)]
    me=bpy.data.meshes.new('a');me.from_pydata(v,[],f);me.materials.append(M);o=link('a',me);return o
def flame(x,y,z,h,w,col,st):
    M=bpy.data.materials.new('fl');M.use_nodes=True;T=M.node_tree;T.nodes.clear();e=T.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=st;t=T.nodes.new('ShaderNodeBsdfTransparent');mx=T.nodes.new('ShaderNodeMixShader');lw=T.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;ou=T.nodes.new('ShaderNodeOutputMaterial');T.links.new(lw.outputs['Facing'],mx.inputs[0]);T.links.new(e.outputs[0],mx.inputs[1]);T.links.new(t.outputs[0],mx.inputs[2]);T.links.new(mx.outputs[0],ou.inputs[0])
    pr=[(w*math.sin(math.pi*min(1,(u/20)**.62))*(1-u/20)**.35+.001,h*u/20) for u in range(21)];o=lathe(x,y,z,pr,M,24);ph=random.random()*6
    for q in o.data.vertices:k=q.co.z/h;q.co.x+=.07*math.sin(k*5+ph)*k;q.co.y+=.04*math.cos(k*4+ph)*k
# ---- полки и бутылки
def shelf(x0,x1,z):
    box((x0+x1)/2,-.17,z-.025,x1-x0,.27,.05,WD,.008)
    for x in(x0+.13,x1-.13):tube([(x,-.03,z-.05),(x,-.03,z-.28),(x,-.10,z-.24),(x,-.26,z-.05)],.011,IR)
LQ=lambda n,c:mat(n,c,0,0,1,ior=1.36)
WH=LQ('whisky',(.95,.36,.04));WR=LQ('wine',(.30,.004,.02));OIL=LQ('oil',(.78,.66,.06));WHG=LQ('w2',(.80,.20,.015))
GG=mat('gglass',(.10,.36,.12),0,0,1,ior=1.5);DG=mat('dglass',(.03,.13,.05),.02,0,1,ior=1.5)
PAP=noise(mat('paper',r=.75),sc=60,c0=(.72,.60,.42),c1=(.88,.78,.60));BLK=mat('blk',(.02,.02,.025),.35);RED=mat('red',(.45,.015,.02),.35,coat=.6);CORK=noise(mat('cork',r=.9),sc=60,c0=(.35,.2,.1),c1=(.6,.4,.22));GOLD=mat('gold',(1,.70,.25),.18,1);WHT=mat('wax',(.8,.76,.68),.5)
def label(x,y,z,r,h,M,ang=1.5,trim=GOLD):
    n=20;v=[];f=[]
    for k in(0,1):
        for i in range(n+1):a=-1.5708-ang/2+ang*i/n;v.append((r*math.cos(a),r*math.sin(a),k*h))
    f=[(i,i+1,n+2+i,n+1+i) for i in range(n)];me=bpy.data.meshes.new('lb');me.from_pydata(v,[],f);o=link('lb',me);o.location=(x,y,z);me.materials.append(M)
    if trim:
        for q,t in((.08,.03),(.89,.03),(.45,.16)):
            me2=bpy.data.meshes.new('t');me2.from_pydata([(a*1.004,b*1.004,(q+(t if c>0 else 0))*h) for a,b,c in v],[],f);o2=link('t',me2);o2.location=(x,y,z);me2.materials.append(trim)
def decanter(x,y,z,k=1,L=WH):   # гранёный графин
    lathe(x,y,z,[(.052,0),(.058,.006),(.058,.13),(.05,.15),(.02,.165),(.018,.19),(.024,.196)],GL,64,1,k);lathe(x,y,z,[(.047,.012),(.050,.016),(.050,.105)],L,64,1,k)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.028*k,location=(x,y,z+.222*k));bpy.context.object.data.materials.append(GL)
def whisky(x,y,z,k=1,lab=PAP,capm=GOLD,L=WHG,sq=0):
    lathe(x,y,z,[(.040,0),(.044,.006),(.044,.17),(.038,.195),(.018,.215),(.017,.262)],GL,56,sq,k);lathe(x,y,z,[(.037,.01),(.040,.014),(.040,.168),(.034,.19),(.013,.212)],L,56,sq,k)
    lathe(x,y,z,[(.021,.258),(.021,.305),(.018,.309)],capm,40,0,k);label(x,y,z+.045*k,.0455*k*(1.0 if not sq else 1.03),.095*k,lab,1.9)
def wine(x,y,z,k=1,lab=PAP,cap=RED,g=DG):
    lathe(x,y,z,[(.034,0),(.038,.005),(.038,.185),(.030,.212),(.0145,.238),(.0135,.30)],g,48,0,k);lathe(x,y,z,[(.034,.01),(.0345,.18),(.026,.205),(.010,.235)],WR,40,0,k)
    lathe(x,y,z,[(.0158,.235),(.0155,.303),(.013,.306)],cap,40,0,k);label(x,y,z+.05*k,.0388*k,.09*k,lab,2.0)
def jar(x,y,z,k,fill):
    lathe(x,y,z,[(.05,0),(.055,.005),(.055,.15),(.045,.168),(.045,.176)],GL,48,0,k);lathe(x,y,z,[(.049,.176),(.049,.198),(.045,.202)],BRS,48,0,k);fill(x,y,z,k)
def fpasta(x,y,z,k):
    M=mat('ps',(.86,.55,.16),.5,sss=.2)
    for i in range(150):
        a=random.random()*6.28;r=.043*math.sqrt(random.random())*k;o=lathe(x+r*math.cos(a),y+r*math.sin(a),z+(.012+.13*random.random())*k,[(.0045,0),(.006,.004),(.006,.022),(.0045,.026)],M,10,0,k,(random.random()*3,random.random()*3,0))
def folive(x,y,z,k):
    M=mat('ol',(.16,.22,.03),.25,coat=.5);M2=mat('ol2',(.10,.03,.04),.25,coat=.5)
    for i in range(70):a=random.random()*6.28;r=.041*math.sqrt(random.random())*k;ball(x+r*math.cos(a),y+r*math.sin(a),z+(.014+.125*random.random())*k,.0105*k,random.choice([M,M,M2]),(1,1,1.25),12)
def fchili(x,y,z,k):
    M=mat('ch',(.62,.02,.01),.2,coat=.7)
    for i in range(46):a=random.random()*6.28;r=.036*math.sqrt(random.random())*k;ball(x+r*math.cos(a),y+r*math.sin(a),z+(.02+.115*random.random())*k,.009*k,M,(.8,.8,2.4),12).rotation_euler=(random.random(),random.random(),0)
TM=mat('tom',(.72,.03,.012),.12,coat=.9,sss=.25);LF=mat('leaf',(.05,.20,.03),.5);GA=noise(mat('garlic',r=.45,sss=.3),scale=(1,1,.2),sc=60,c0=(.80,.70,.62),c1=(.95,.90,.84))
def string(x,z0,n,kind):
    tube([(x,-.13,z0+.35),(x,-.13,z0),(x,-.13,z0-n*.085)],.006,WDL)
    for i in range(n*3):
        a=i*2.3;zz=z0-i*.028;X=x+.052*math.cos(a);YY=-.15+.045*math.sin(a)
        if kind=='t':ball(X,YY,zz,.041,TM,(1,1,.9));[ball(X+.012*math.cos(c),YY+.012*math.sin(c),zz+.036,.009,LF,(1.6,.5,.3),8) for c in(0,2,4)]
        else:lathe(X,YY,zz-.03,[(.001,0),(.024,.004),(.037,.024),(.030,.045),(.010,.062),(.006,.095)],GA,16,rot=(random.uniform(-.5,.5),random.uniform(-.5,.5),0))
def area(loc,to,e,sz,c):
    L=bpy.data.lights.new('a','AREA');L.energy=e;L.size=sz;L.color=c;o=link('a',L);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=True;return o
def shoot(wc=(.20,.13,.12),ws=.35,ex=.35,sky=None):
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(*wc,1);W.node_tree.nodes['Background'].inputs[1].default_value=ws
    if sky: sky(W)
    # ---- камера: пиксель в пиксель холст 1400x2700 из ang_bg
    C=bpy.data.cameras.new('c');C.sensor_fit='HORIZONTAL';C.sensor_width=36;C.lens=54;o=link('c',C);o.location=(0,-6,1.10);o.rotation_euler=(math.pi/2,0,0);s.camera=o
    C.dof.use_dof=False
    s.render.resolution_x=1400;s.render.resolution_y=2700;s.render.resolution_percentage=int(SC*100);c=s.cycles;c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.max_bounces=12;c.transmission_bounces=12;c.transparent_max_bounces=12;c.sample_clamp_indirect=4;c.caustics_refractive=True;c.caustics_reflective=False
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=ex
    s.render.threads_mode='AUTO';s.render.image_settings.file_format='PNG';s.render.filepath=OUT;bpy.ops.render.render(write_still=True)

def hide(o):   # свет есть, самой лампы в кадре и в стекле не видно
    o.visible_camera=False;o.visible_transmission=False;o.visible_glossy=False;return o
def plight(loc,e,c,r=.08):
    L=bpy.data.lights.new('p','POINT');L.energy=e;L.color=c;L.shadow_soft_size=r;o=link('p',L);o.location=loc;return o
def strip(x,y,z,w,e,c,ax=math.pi*.93):
    L=bpy.data.lights.new('s','AREA');L.shape='RECTANGLE';L.size=w;L.size_y=.02;L.energy=e;L.color=c;o=link('s',L);o.location=(x,y,z);o.rotation_euler=(ax,0,0);return o
def sun(e,rot,c,a=.03):
    L=bpy.data.lights.new('sun','SUN');L.energy=e;L.color=c;L.angle=a;o=link('sun',L);o.rotation_euler=rot;return o
def poly(P,y,M,d=.02,bev=.004):   # плоская фигура (x,z), толщина d к зрителю
    n=len(P);v=[(x,y,z) for x,z in P]+[(x,y-d,z) for x,z in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=link('p',me);me.materials.append(M)
    if bev:q=o.modifiers.new('v','BEVEL');q.width=bev;q.segments=2;q.limit_method='ANGLE'
    return o
def cloth(x0,x1,z0,z1,y,M,folds=6,amp=.04,n=90,m=30,gather=0,side=0):   # ткань складками
    v=[];f=[]
    for j in range(m+1):
        u=j/m;k=1-gather*math.exp(-((u-.42)/.16)**2)
        for i in range(n+1):
            t=i/n;xx=lerp(x0,x1,t) if not gather else (x0 if side<0 else x1)+((x1-x0)*t if side<0 else -(x1-x0)*(1-t))*k
            v.append((xx,y+amp*math.sin(t*folds*6.283+.5*math.sin(u*3))*(.55+.45*u),lerp(z1,z0,u)))
    for j in range(m):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('cl');me.from_pydata(v,[],f);o=link('cl',me);me.materials.append(M)
    for p in me.polygons:p.use_smooth=True
    q=o.modifiers.new('s','SOLIDIFY');q.thickness=.006;return o
lerp=lambda a,b,t:a+(b-a)*t
def planks(y0,y1,M,w=.19,x0=-4,x1=4,z=0):
    i=0;x=x0
    while x<x1:
        y=y0+random.random()*1.2
        while y>y1:
            l=random.uniform(1.0,1.9)
            if y-l<y0:box(x+w/2,(min(y,y0)+y-l)/2,z-.015,w-.004,min(y,y0)-y+l-.004,.03,M,.004)
            y-=l
        x+=w;i+=1
def flat(n,c,r=.6,**k):return mat(n,c,r,**k)
def woodm(n,a,b,scale=(1.2,14,14),r=.45,coat=.2,sc=3.2,bump=.25,isl=0):return noise(mat(n,r=r,coat=coat),scale=scale,sc=sc,c0=a,c1=b,bump=bump,bd=.006,island=isl>0,var=isl)
def shell(col,edge,ed=.13):   # столбы по краям холста: стык соседних мест
    for sx in(-1,1):
        box(sx*2.0,-.16,2.6,ed*2,.30,5.4,col,.012);box(sx*2.0,-.17,.12,ed*2+.08,.36,.24,edge,.012);box(sx*2.0,-.17,3.9,ed*2+.07,.35,.10,edge,.012)
def emis(n,c,e):return mat(n,c,.5,em=c,es=e)
def glowpaper(n,c,e):   # бумага, просвеченная изнутри
    return mat(n,c,.8,em=c,es=e)
def flag3(x,y,z,w,h,f):f(x,y,z,w,h)
