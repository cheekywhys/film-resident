# pes_ani.py вид(A|G) s лист.jpg t… | вид r от до папка — 5 с: бег, занос, рык, прыжок, пасть крупно
from pes_rig import *
FPS=30;T_=5.2;K=.72;GY=872.;V=2800.;f0=1.9
def spd(t): return V if t<1.7 else V*(1-(t-1.7)/.5)**1.3 if t<2.2 else 0. if t<3.5 else 1750*math.sin(math.pi*min(1,(t-3.5)/.62))**.6 if t<4.12 else 0.
_t=np.arange(0,T_+.1,1/480.);_X=np.cumsum([spd(x) for x in _t])/480.-2100
X=lambda t:float(np.interp(t,_t,_X))
_c=[];
for i,t in enumerate(_t):                                          # камера ждёт пса, потом ведёт
    d=_X[i]+130;_c.append(160*math.log1p(math.exp(min(60,d/160.))))
_c=np.array(_c);k=np.ones(97)/97;_c=np.convolve(np.pad(_c,48,'edge'),k,'valid')
cam=lambda t:float(np.interp(t,_t,_c))
it=lambda u,a,b:float(np.interp(u,a,b))
def gallop(t):
    ph=(t*f0+.15)%1;x=X(t);F=[]
    for i,(o,rx) in enumerate(((0,-545),(.13,-575),(.50,30),(.64,0))):
        p=(ph-o)%1;A=199;st=.27;hind=i<2
        if p<st: u=p/st;fx=A-2*A*u;fy=0;an=it(u,(0,.65,1),(.05,.35,1.25))
        else: u=(p-st)/(1-st);e=u*u*(3-2*u);fx=-A+2*A*e-(110*math.sin(math.pi*min(1,u*1.6)) if u<.62 else 0)+(90*math.sin(math.pi*max(0,(u-.4)/.6)) if u>.4 else 0);fy=-(175 if hind else 200)*math.sin(math.pi*u)**.85;an=it(u,(0,.25,.6,.85,1),(1.5,2.4,1.5,.1,.05))
        F.append((x+rx+fx,fy,an))
    w=2*math.pi
    return dict(sh=(x,-430-50*math.sin(w*(ph-.30))),th=.01+.12*math.sin(w*(ph-.42)),flex=.06+.44*math.cos(w*(ph-.95)),nk=.14+.10*math.sin(w*(ph-.2)),hd=.06+.08*math.sin(w*(ph-.55)),jaw=.55+.20*math.sin(w*ph),feet=F,tail=(-.10+.22*math.sin(w*(ph-.3)),.35*math.sin(w*(ph-.55))),ear=-.45+.12*math.sin(w*ph*1),swing=-1.3,droop=.15,lid=.10,look=(.6,.1),glow=.75)
def pose(sh,th,flex,nk,hd,jaw,feet,**k):
    q=dict(sh=sh,th=th,flex=flex,nk=nk,hd=hd,jaw=jaw,feet=feet,tail=(.1,.1),ear=0.,swing=0.,droop=1.,lid=.15,look=(.5,.2),glow=.8);q.update(k);return q
def bl(a,b,u):
    if u<=0: return a
    if u>=1: return b
    o={}
    for k_ in a:
        if k_=='feet': o[k_]=[tuple(mix(p,r,u) for p,r in zip(x,y)) for x,y in zip(a[k_],b[k_])]
        elif isinstance(a[k_],tuple): o[k_]=tuple(mix(p,r,u) for p,r in zip(a[k_],b[k_]))
        else: o[k_]=mix(a[k_],b[k_],u)
    return o
XS=X(2.6);XL=X(4.6)
def state(t):
    x=X(t);n=math.sin
    skid=pose((x-40,-345),-.13,.20,.55,.06,.75,[(x-440,0,.2),(x-500,0,.2),(x+265,0,.0),(x+205,0,.0)],tail=(-.5,-.3),ear=-.3,swing=1.1,droop=.4,look=(.8,.2),glow=.9)
    br=n(t*7.5);tr=n(t*61)*.6+n(t*83)*.4;st=[(XS-560,0,.28),(XS-640,0,.28),(XS+95,0,.2),(XS+20,0,.2)]
    g=ss(t,2.45,2.75);growl=pose((XS+4*br,-388+7*br+2*tr*g),.07+.004*tr,.16+.02*br,mix(.45,.02,g),.10+.010*tr*g,mix(.55,.30,g)+.035*tr*g+.03*br,st,tail=(.35-.5*g,.25*n(t*5)),ear=mix(0,-.62,g),lid=mix(.1,.34,g),look=(.7,.25),glow=.75+.25*n(t*9))
    cr=pose((XS-70,-285),.13,.36,.02,.02,.35,st,tail=(-.2,.1),ear=-.7,lid=.30,look=(.9,0),glow=1.1)
    u=min(1,max(0,(t-3.5)/.62));h=300*4*u*(1-u);up=mix(-.20,.20,u)
    fly=pose((x,-425-h),up,-.20+.34*max(0,u-.55)/.45,.26,mix(-.16,.16,u),mix(.7,1.12,ss(u,.1,.5)),[(x-900+330*ss(u,.45,1),-h*.75-40*(1-u),mix(2.2,.5,u)),(x-960+330*ss(u,.45,1),-h*.70-20*(1-u),mix(2.1,.5,u)),(x+330-60*u,-h*.95-95*(1-u),-.15),(x+395-60*u,-h*1.0-130*(1-u),-.2)],tail=(.1-.3*u,.4*n(t*8)),ear=-.6,swing=-1.2,droop=.1,lid=0,look=(.8,0),glow=1.2)
    fe=[(XL-540,0,.28),(XL-620,0,.28),(XL+150,0,.15),(XL+70,0,.15)]
    ld=pose((XL-10,-300),.12,.28,.15,.12,.5,fe,ear=-.2,swing=.8,look=(.6,.2))
    jt=t-4.38;ch=lambda a,b:1. if a<=jt<b else 0.
    jw=it(jt,(0,.10,.16,.30,.36,.50,.60,.82),(.95,1.05,.05,.95,.05,.6,1.15,1.10));ro=ss(jt,.5,.62)
    en=pose((XL+3*tr*ro,-380+5*tr*ro),.03,.12,.34,mix(.04,-.20,ro)+(.10*(1-jw))*(1-ro)+.018*tr*ro,jw+.05*tr*ro,fe,tail=(.2,.3*n(t*6)),ear=-.55,lid=mix(.18,.05,ro),look=(.75,.05),glow=.9+.5*ro+.15*n(t*20),swing=.8*n(t*11)*(1-.5*ro),droop=.75)
    q=gallop(t);q=bl(q,skid,ss(t,1.66,1.86));q=bl(q,growl,ss(t,2.16,2.45));q=bl(q,cr,ss(t,3.18,3.40))
    if t>3.44: q=bl(q,fly,ss(t,3.44,3.60))
    if t>4.02: q=bl(q,ld,ss(t,4.04,4.14))
    if t>4.18: q=bl(q,en,ss(t,4.18,4.38))
    q['t']=t;return q
BG=None
def bgw():
    global BG
    BG=np.clip(cv2.imread(D+'bok.png')[...,::-1].astype(np.float32)*np.array([.80,.52,.54]),0,255).astype(np.uint8);return BG
BO=1130.
rng=np.random.default_rng(5);SP=[(rng.uniform(-90,90),rng.uniform(100,1500),rng.uniform(150,1000),rng.uniform(.15,.45),rng.uniform(1.78,2.2),rng.uniform(2.5,6)) for _ in range(110)]
PIL=[]
def view(t,q,P):
    z=1.06+.60*ss(t,2.35,3.0)-.62*ss(t,3.22,3.62)+.95*ss(t,4.22,4.55)+.06*ss(t,4.9,5.15)
    c=cam(t);cx=c*K+BO;cy=540.;x,y=q['sh'];hx,hy=(x+430)*K+BO,GY+(y-60)*K
    a=ss(t,2.35,3.0)*(1-ss(t,3.22,3.62));b=ss(t,4.22,4.55);w=max(a,b);tx=hx+(20 if b>a else -20);ty=hy+30;cx,cy=mix(cx,tx,w),mix(cy,ty,w)
    amp=22*math.exp(-(t-4.10)*9)*(t>4.10)+10*ss(t,4.9,5.0)+5*ss(t,2.6,2.8)*(1-ss(t,3.1,3.2));cx+=amp*math.sin(t*97);cy+=amp*math.sin(t*121+1)
    hw,hh=960/z,540/z;return z,min(max(cx,hw),5700-hw),min(max(cy,hh),1036-hh)
def sub(t,P):
    q=state(t);z,cx,cy=view(t,q,P);M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(BG,M,(W,H),flags=cv2.INTER_LINEAR if z<1.02 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    s=K*z;ox,oy=(BO-cx)*z+960,(GY-cy)*z+540;B=P.render((s,ox,oy),q);x,y=q['sh'];gy=oy
    f=bg.astype(np.float32)
    hgt=max(0,-425-y)/300.;sh=np.zeros((H//4,W//4),np.float32);cv2.ellipse(sh,(int(((x-240)*s+ox)/4),int((gy+6*z)/4)),(max(1,int(470*s/4*(1-.25*hgt))),max(1,int(46*s/4))),0,0,360,.62*(1-.55*min(1,hgt)),-1)
    for fx,fy,_ in q['feet']:
        if fy>-60: cv2.ellipse(sh,(int(((fx-30)*s+ox)/4),int((gy+4*z)/4)),(int(80*s/4),max(1,int(18*s/4))),0,0,360,.9*(1+fy/60),-1)
    sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),4*z),(W,H));f*=1-sh[...,None]
    ys=2*gy+10*z-np.arange(H);lo=int(max(0,gy+2))                  # отражение в мокром полу
    if lo<H:
        r=np.zeros((H-lo,W,4),np.float32);src=ys[lo:].astype(int);ok=(src>=0)&(src<H);r[ok]=B[src[ok]];r=cv2.GaussianBlur(r,(0,0),5*z,sigmaY=9*z);fd=np.linspace(.34,.05,H-lo)[:,None,None];f[lo:]=f[lo:]*(1-r[...,3:]*fd)+r[...,:3]*255*fd*np.array([1.1,.85,.85])
    a=B[...,3];up=cv2.GaussianBlur(np.roll(a,int(9*z),0),(0,0),5*z);rim=np.clip(a-up,0,1)*a;C=B[...,:3]*255*np.array([1.05,.97,.98]);C+=rim[...,None]*np.array([235,52,34]);low=np.clip((np.arange(H)-(gy-190*z))/(200*z),0,1)[:,None,None];C*=1-.22*low
    f=f*(1-B[...,3:])+C
    gl=np.clip(B[...,1:2]-np.maximum(B[...,:1],B[...,2:3])-.2,0,1)+.6*np.clip(np.minimum(B[...,:1],B[...,1:2])-B[...,2:3]-.55,0,1);gl=cv2.GaussianBlur(cv2.resize(gl,(W//4,H//4)),(0,0),8*z);f+=cv2.resize(gl,(W,H))[...,None]*np.array([70,255,40])*(.8+.5*q['glow'])
    if 1.76<t<2.75 or 4.08<t<4.55:                                   # искры из-под когтей
        def fn(c):
            for dx,vx,vy,lf,t0,w in SP:
                if t>3: t0=4.09+(t0-1.78)*.22
                d=t-t0
                if 0<d<lf: kx=vx*(1.1 if t<3 else dx/45);px=(X(t0)+(230 if t<3 else 110)+dx+kx*d)*s+ox;py=(-vy*d+1100*d*d)*s+gy;vx_=kx;vy_=-vy+2200*d;l=min(.026,d*.5)*s;c.move_to(px,py);c.line_to(px-vx_*l,py-vy_*l);c.set_source_rgba(1,.75-.4*d/lf,.2,1-d/lf);c.set_line_width(w*z);c.set_line_cap(1);c.stroke()
        U=Buf((1,0,0));U.draw(fn);f=f*(1-U.B[...,3:])+U.B[...,:3]*255
    for px,w in PIL:                                                # стойки на переднем плане, размыты
        sx=(px+BO-cx-(cx-BO)*.55+300)*z+960
        if -400<sx<W+400: u=np.abs(np.arange(W)-sx)/(w*z);m=np.clip(1.25-u,0,1);m=(m*m*(3-2*m))[None,:,None]*.93;f=f*(1-m)+np.array([13,11,16])*m
    return f
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.42*np.clip((((XX-960)/1150)**2+((YY-540)/760)**2),0,1.3)[...,None]
def frame(t,P,n=1): 
    f=sub(t,P) if n==1 else sum(sub(t+(i-(n-1)/2)/FPS*.5/n,P) for i in range(n))/n
    return np.clip(f*VG,0,255).astype(np.uint8)
if __name__=='__main__':
    P=Pes(sys.argv[1]);bgw();cv2.setNumThreads(1)
    if sys.argv[2]=='s':
        L=[cv2.resize(frame(float(t),P),(800,450),interpolation=cv2.INTER_AREA) for t in sys.argv[4:]];r=[np.hstack(L[i:i+2]) for i in range(0,len(L)-1,2)];cv2.imwrite(sys.argv[3],np.vstack(r)[...,::-1],[1,88])
    else:
        a,b,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];os.makedirs(o,exist_ok=True)
        for i in range(a,b): t=i/FPS;cv2.imwrite(f'{o}/{i:04d}.jpg',frame(t,P,3 if t<2.2 or 3.4<t<4.2 else 1)[...,::-1],[1,95])
