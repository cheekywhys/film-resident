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
if WHAT=='ochered':
    cob=noise(mat('road',(.05,.05,.06),.12,coat=.5),(1,1,1),.8,7,(.018,.020,.028),(.060,.062,.075),.0);v=[];f=[]
    for i in range(-26,27):                                        # мокрая брусчатка
        for j in range(-14,176):
            a=len(v);x=i*.30+(j%2)*.15;y=j*.24;h=random.uniform(-.012,.012);g=.012;e=.03
            v+=[(x+g,y+g,h-.02),(x+.30-g,y+g,h-.02),(x+.30-g,y+.24-g,h-.02),(x+g,y+.24-g,h-.02),(x+g+e,y+g+e,h+.012),(x+.30-g-e,y+g+e,h+.012),(x+.30-g-e,y+.24-g-e,h+.012),(x+g+e,y+.24-g-e,h+.012)];f+=[(a+4,a+5,a+6,a+7)]+[(a+q,a+(q+1)%4,a+4+(q+1)%4,a+4+q) for q in range(4)]
    link('rd',mesh(v,f,cob));wat=mat('wat',(.02,.025,.035),.02,coat=1);box(0,30,-.055,60,110,.1,wat,0)
    pav=noise(mat('pav',(.2,.2,.21),.22,coat=.4),(1,1,1),3,8,(.10,.10,.115),(.21,.21,.225),.2,.01)
    for sx in(-1,1):
        for j in range(-3,44):
            for i in range(3): box(sx*(4.55+i*.95),j*.98,.07+random.uniform(-.004,.004),.93,.96,.14,pav,.015)
        box(sx*4.0,20,.075,.16,46,.17,noise(mat('kerb',(.3,.3,.3),.3),(1,1,1),5,5,(.22,.22,.23),(.36,.36,.36)),.02)
    BR2=noise(mat('bk2',(.3,.1,.06),.7),(1,1,1),9,6,(.20,.055,.035),(.42,.15,.085),.4,.01,island=True,var=.35);BR3=noise(mat('bk3',(.3,.2,.1),.7),(1,1,1),9,6,(.36,.25,.13),(.56,.42,.24),.4,.01,island=True,var=.3);cream=mat('crm',(.74,.70,.60),.5);glw=mat('glw',(1,.75,.35),.3,em=(1,.62,.22),es=2.6);gdk=mat('gdk',(.03,.045,.07),.05,coat=1);curt=mat('cur',(.80,.55,.40),.7,em=(1,.55,.25),es=.8)
    DC=[col('d%d'%i,c,.18,.8) for i,c in enumerate(((.45,.01,.02),(.01,.05,.30),(.01,.16,.07),(.03,.03,.035),(.55,.30,.02)))]
    def brickface(x,y0,y1,z0,z1,sx,M):                             # кладка на боковой стене (лицо к улице)
        v=[];f=[];w,h,g=.24,.085,.012;z=z0;j=0
        while z<z1:
            y=y0-(j%2)*.12
            while y<y1:
                a=len(v);ya,yb=max(y,y0),min(y+w-g,y1)
                if yb-ya>.03: X=x-sx*random.uniform(.02,.034);v+=[(X,ya,z),(X,yb,z),(X,yb,z+h-g),(X,ya,z+h-g),(x,ya,z),(x,yb,z),(x,yb,z+h-g),(x,ya,z+h-g)];f+=[(a,a+1,a+2,a+3),(a+3,a+2,a+6,a+7),(a,a+3,a+7,a+4),(a+1,a+5,a+6,a+2)]
                y+=w
            z+=h;j+=1
        link('bf',mesh(v,f,M))
    def house(sx,y0,w,i):
        X=sx*7.3;M=BR2 if i%2==0 else BR3;box(X+sx*2.0,y0+w/2,4,4.0,w,8,mat('mo%d%d'%(sx,i),(.16,.13,.11),.9),0);brickface(X,y0,y0+w,.75,8,sx,M);box(X-sx*.02,y0+w/2,.38,.16,w,.76,cream,.02);box(X-sx*.05,y0+w/2,4.05,.18,w,.16,cream,.02);box(X-sx*.10,y0+w/2,8,.36,w,.24,cream,.03)
        yd=y0+w*.76;D_=DC[(i*2+(sx>0))%5]                          # дверь с порогом, колоннами и окошком
        for q in range(2): box(X-sx*(.5-.22*q),yd,.10+.14*q,.5,1.5,.16,cream,.02)
        box(X-sx*.05,yd,1.55,.12,1.02,2.3,D_,.02);[box(X-sx*.12,yd+a*.24,b,.03,.36,.62,D_,.03) for a in(-1,1) for b in(.95,1.75)];ball(X-sx*.16,yd+.36,1.45,.035,GOLD,(1,1,1),12);[box(X-sx*.20,yd+a*.66,1.6,.18,.16,2.6,cream,.03) for a in(-1,1)];box(X-sx*.24,yd,2.98,.40,1.62,.20,cream,.03);box(X-sx*.05,yd,2.55,.06,.94,.40,glw,.01);sidepanel(X-sx*.125,yd,2.2,.30,.15,pic('hn%d%d'%(sx,i),'n%d'%(4+i%2),.4),sx)
        for fl_ in(0,1):
            for a in((.28,) if fl_==0 else (.26,.74)):
                yy=y0+w*a;z=2.0 if fl_==0 else 5.6;lit=random.random()<.62;box(X-sx*.01,yy,z,.10,1.2,1.75,glw if lit else gdk,0)
                if lit: [box(X-sx*.07,yy+q*.46,z,.02,.26,1.7,curt,.03) for q in(-1,1)]
                [box(X-sx*.09,yy+q,z,.05,.05,1.75,cream,.005) for q in(-.6,-.2,.2,.6)];[box(X-sx*.09,yy,z+q,.05,1.2,.05,cream,.005) for q in(-.87,-.3,.3,.87)];box(X-sx*.14,yy,z-.96,.30,1.42,.12,cream,.02)
                if fl_==0: box(X-sx*.26,yy,z-.80,.24,1.1,.20,mat('bx',(.05,.04,.03),.6),.02);[ball(X-sx*.26,yy-.5+.1*q,z-.64+random.uniform(0,.06),.075,random.choice(FLW),(1,1,.9),10) for q in range(11)]
        [box(X-sx*.95,yy_,.62,.03,.03,1.0,IRN,0) for yy_ in [y0+.1+.14*q for q in range(int(w*.52/.14))]];box(X-sx*.95,y0+.1+w*.26,1.1,.05,w*.52,.05,IRN,.01)
    FLW=[mat('fw%d'%i,c,.6,sss=.1) for i,c in enumerate(((.75,.03,.06),(.85,.25,.40),(.9,.85,.8),(.06,.28,.05),(.05,.22,.05)))]
    for i in range(8): house(-1,.4+i*5.2,5.2,i);house(1,-1.4+i*5.2,5.2,i+1)
    def lampp(x,y):                                                # чугунный фонарь
        lathe(x,y,.14,[(.17,0),(.18,.10),(.12,.20),(.10,.7),(.06,.85),(.045,1.1),(.04,3.0),(.08,3.05),(.05,3.15),(.09,3.3)],IRN,20);lathe(x,y,3.44,[(.12,0),(.21,.48)],mat('lg2',(1,.8,.5),.25,em=(1,.60,.22),es=9),6,cap=False);[tube([(x+.125*math.cos(a*1.0472),y+.125*math.sin(a*1.0472),3.44),(x+.215*math.cos(a*1.0472),y+.215*math.sin(a*1.0472),3.92)],.013,IRN) for a in range(6)];lathe(x,y,3.92,[(.26,0),(.20,.08),(.07,.25),(.02,.34)],IRN,20);plight((x,y-.05,3.4),260,(1,.62,.28),.2)
    for y in(3.2,10.5,18,26,34): lampp(-4.45,y)
    for y in(6.4,14.5,22,30): lampp(4.45,y)
    rdp=col('rdp',(.52,.008,.012),.18,.9)                           # телефонная будка и почтовый ящик
    def booth(x,y):
        box(x,y,.20,1.06,1.06,.16,IRN,.02);[box(x+a*.46,y+b*.46,1.42,.12,.12,2.3,rdp,.02) for a in(-1,1) for b in(-1,1)];box(x,y,2.62,1.08,1.08,.26,rdp,.03);box(x,y,2.80,1.0,1.0,.12,rdp,.05);ball(x,y,2.78,.52,rdp,(1,1,.34),24);T_=pic('telp','tel',.4,0,em=1.6);quad([(x-.40,y-.555,2.54),(x+.40,y-.555,2.54),(x+.40,y-.555,2.70),(x-.40,y-.555,2.70)],T_)
        for sd in range(3):
            for q in range(4): z=.55+.5*q; box(x+(0 if sd==0 else (sd*2-3)*.47),y-.47 if sd==0 else y,z,.80 if sd==0 else .05,.05 if sd==0 else .80,.05,rdp,.005)
            for q in(-.14,.14): box(x+(q if sd==0 else (sd*2-3)*.47),y-.47 if sd==0 else y+q,1.45,.035,.035,1.9,rdp,.004)
        box(x,y+.42,1.45,.8,.04,1.9,mat('bw',(1,.9,.7),.5,em=(1,.80,.5),es=1.1),0);box(x,y+.32,1.45,.30,.14,.46,IRN,.02);plight((x,y,2.3),45,(1,.85,.6),.15)
    _n=set(bpy.data.objects);booth(5.35,4.2);BOOTH=[o for o in bpy.data.objects if o not in _n];lathe(-5.0,.9,.14,[(.30,0),(.30,.12),(.26,.14),(.26,1.25),(.32,1.28),(.33,1.36),(.27,1.45),(.05,1.54)],rdp,36);box(-5.0,.635,1.25,.30,.03,.06,IRN,.005)
    # очередь: серые незнакомцы под зонтами, загибается дугой и уходит в туман
    gb=mat('gb',(.16,.18,.22),.45,coat=.3);um=[mat('um%d'%i,c,.4,coat=.3) for i,c in enumerate(((.015,.015,.02),(.02,.03,.07),(.015,.015,.02),(.09,.01,.02)))];bh=mat('bh',(.012,.012,.016),.35,coat=.3)
    def waiter(x,y,a,i):
        r=.44+.07*math.sin(i*2.7);UH=.16*(i%3)+(.10 if i%2 else 0);ball(x,y,r-.01,r,gb,(1,1,.98),28);z=2*r-.10;lathe(x,y,z,[(.36,0),(.37,.02),(.25,.035),(.25,.16),(.19,.27),(.05,.32)],bh,28)
        
        if i%5==3: return
        hx_,hy_=x+(.10 if i%2 else -.12),y+.10;tube([(hx_+.40,hy_,.5),(hx_+.34,hy_,1.0),(hx_,hy_,1.55+UH),(hx_,hy_,2.02+UH)],.016,IRN);U=um[i%4];v=[];f=[];n=8
        for j in range(7):
            t=j/6
            for k in range(n*4): q=6.28318*k/(n*4);R_=.66*math.sin(t*1.5)*(1-.10*abs(math.sin(q*n/2))*t);v.append((hx_+R_*math.cos(q),hy_+R_*math.sin(q),1.50+UH+.42*math.cos(t*1.5)-.05*(1-abs(math.sin(q*n/2)))*t))
        m=n*4;f=[(j*m+k,j*m+(k+1)%m,(j+1)*m+(k+1)%m,(j+1)*m+k) for j in range(6) for k in range(m)];link('u',mesh(v,f,U,sm=True))
    P=[(-2.55+(0 if t<.35 else 4.6*math.sin(min(1.57,(t-.35)*2.4))),2.9+t*29) for t in [i/20 for i in range(21)]]
    _n=set(bpy.data.objects)
    # верёвочные столбики
    Q=[(-1.55,1.7+i*1.75) for i in range(5)]
    for i,(x,y) in enumerate(Q):
        lathe(x,y,0,[(.20,0),(.20,.03),(.05,.06),(.035,.10),(.035,.92),(.06,.95),(.045,1.02)],GOLD,24)
        if i: a,b=Q[i-1],(x,y);tube([(a[0],a[1],.88),(a[0],(a[1]*2+b[1])/3,.70),(a[0],(a[1]+b[1]*2)/3,.70),(b[0],b[1],.88)],.032,mat('rp',(.38,.01,.03),.7))
    lathe(-2.95,1.75,0,[(.22,0),(.22,.03),(.04,.06),(.035,1.45)],IRN,24);panel(-2.95,1.70,1.72,1.25,.42,pic('qh','queue',.4,.2,em=.35),IRN)
    FG=[o for o in bpy.data.objects if o not in _n];fogm=mat('f',(.10,.13,.20),1,em=(.10,.13,.20),es=.45);box(0,43,5,40,.1,14,fogm,0)
    yceil(9.2,-10,10,-6,44,2.4,430,[(0,2),(0,9.2),(0,16.4),(0,23.6),(0,30.8),(0,38)],(.75,.85,1))
    CAMQ=((.55,-4.9,1.62),(-.25,12,1.95),23)
    exec(open(Z+'och_extra.py').read())
