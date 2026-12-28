# pr.py — проба «Лазерный туннель». pr.py s лист.jpg t… | r от до папка(полный путь)
import sys;ARG=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/home/claude/z/re')
from kash import *
import odet as OQ,json,wave,core
import pes_rig as PR
from pes_rig import Buf,ss,mix as mx
PB='/home/claude/pr/';W,H=1920,1080;size(W,H);PR.W,PR.H=W,H;s_=math.sin
FC=PB+'fc/';os.makedirs(FC,exist_ok=True);import kash;kash.FC=FC
# ---------- шар на прозрачном слое
def paste4(bg,im,M,k=1.,dark=0.,al=1.):
    h,w=im.shape[:2];q=(np.array([(0,0),(w,0),(w,h),(0,h)],float)@M[:,:2].T)+M[:,2];x0,y0=np.maximum(np.floor(q.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+1,(W,H))
    if x1<=x0 or y1<=y0: return bg
    N=M.copy();N[:,2]-=(x0,y0);d=abs(M[0,0])+abs(M[0,1]);v=cv2.warpAffine(im,N.astype(np.float32),(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if d<.7 else cv2.INTER_LINEAR)*al;r=bg[y0:y1,x0:x1];a=v[...,3:];r*=1-a;r[...,:3]+=v[...,:3]*(1-dark);r[...,3:]+=a;return bg
OQ.paste=paste4
def ld(n): a=np.array(Image.open(A2+f'od_{n}.png')).astype(np.float32)/255;a[...,:3]*=a[...,3:];return a
KA=ld('kaska');AV=ld('avto');KU=ld('kulak')
def tint(a,m,gog=None):                                             # каска своей страны, стёкла очков своего цвета
    A=a[...,3:];c=a[...,:3]/np.maximum(A,1e-3);org=np.clip((c[...,:1]-c[...,2:3]-.32)/.12,0,1);g=c.mean(2,keepdims=True);b=np.clip((g*.55+c*.45)*np.array(m,np.float32)*1.0,0,1)
    if gog is not None: c2=np.clip(c[...,:1]*np.array(gog,np.float32),0,1)
    else: c2=c
    return np.concatenate([(b*(1-org)+c2*org)*A,A],2).astype(np.float32)
CL=dict(us=((1.08,1.10,.92),None),gb=((.70,.86,1.45),(1,.86,.25)),br=((.75,1.38,.62),(1,.9,.1)),au=((1.75,1.45,.95),(.35,.85,1)),ca=((1.45,.86,.78),(1,.35,.3)),de=((1.05,1.08,1.18),(.35,1,.45)))
Zr=np.zeros((400,200,4),np.float32);_p=OD['probka'];_q=cv2.resize(_p,None,fx=.60,fy=.52,interpolation=cv2.INTER_AREA);_n=np.zeros_like(_p);_x0=int(40-40*.60);_n[2:2+_q.shape[0],_x0:_x0+_q.shape[1]]=_q;OD['probka']=_n
for k in('star','perko0','perko1'): OD[k]=Zr
for n,(m,g_) in CL.items(): OD['k_'+n]=tint(KA,m,g_);HAT[n]=('k_'+n,320,340,.93,-.56)
_h,_w=KA.shape[:2];_X,_Y=np.meshgrid(np.arange(_w),np.arange(_h));_c=_Y-(170-.10*(_X-320));_e=np.exp(-(_c/8.)**2)[...,None]*np.array([1.,.45,.1])
def half(top): a=OD['k_ca']*np.clip((-_c if top else _c)/2,0,1).astype(np.float32)[...,None];a=a.copy();a[...,:3]=np.minimum(a[...,:3]+_e*a[...,3:],1);return a.astype(np.float32)
OD['k_ca2']=half(False);CAP=half(True);GUN={n:tint(AV,m) for n,(m,_) in CL.items()}
def put(b,im,cx,cy,k,an=0.,ax=None,fl=1):
    h,w=im.shape[:2];co,si=math.cos(an)*k,math.sin(an)*k;M=np.array([[co*fl,-si],[si*fl,co]]);ax=ax or(w/2,h/2);return paste4(b,im,np.c_[M,np.array([cx,cy])-M@np.array(ax,float)])
def ST(t,v=1.,up=0.): return dict(hat=.05*s_(t*5)*v,hatb=.1*s_(t*6)*v,p0=.12*s_(t*7)*v,p1=.12*s_(t*7.6+1)*v,p2=.12*s_(t*6.4+2)*v,p3=.12*s_(t*7.2+3)*v,p4=.12*s_(t*6.8+4)*v,p5=.12*s_(t*7.9+5)*v,p6=.1*s_(t*7+6)*v,puch=0,k0=0,k1=0,up=up,ur=0,wy=1.5*s_(t*7)*v)
GK=dict(us=(1.,1.,1),gb=(1.22,.86,-1),br=(1.25,1.25,1),au=(.86,1.12,-1),ca=(.52,.62,1),de=(.8,.9,-1))
def hero(n,g,t,x,y,r,h=0.,sq=0.,rot=0.,gun=1,ga=0.,gx=0.,gy=0.,S=None,cut=False,b=None):
    """→ слой 4 канала. gun: 1 держит автомат, 0 без него"""
    b=np.zeros((H,W,4),np.float32) if b is None else b
    if n=='ca': HAT['ca']=(('k_ca2' if cut else 'k_ca'),320,340,.93,-.56)
    b=OQ.odet(b,n,g,int(t*30),x,y,r,h,sq,rot,S or ST(t),shade=0)
    if gun:
        a,c_,fl=GK[n];k=r/300*.60;cy=y-h-r*(1-sq)+r*(.70+gy);cx=x+r*(gx-.06*fl);an=(.10+ga)*fl+rot+.02*s_(t*5+x);b=put(b,GUN[n],cx,cy,k*a,an,(470,160),fl)
        f=lambda u,v:(cx+(u*math.cos(an)-v*math.sin(an)*1)*k*a*fl,cy+(u*math.sin(an)*fl+v*math.cos(an))*k*a)
        for u,v,q in((-150,20,.0),(130,95,.25)): X,Y=f(u,v);b=put(b,KU,X,Y,r/300*.62,an+q*fl,None,fl)
    return b
# ---------- речь
V={}
for l in json.load(open(PB+'v/lines.json',encoding='utf8'))['lines']:
    w_=wave.open(PB+'v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));e_=np.convolve(e_,[.25,.5,.25],'same');V[l['n']]=np.clip(e_/(np.percentile(e_,92)+1e-6),0,1)
AT={1:.70,2:5.35,3:8.10,4:13.05,5:15.80,6:20.95,7:22.75,8:24.42,9:25.80,10:30.45,11:33.05}
def tk(g,n,t,mw=0.,amp=.34):                                       # рот по громкости
    g=dict(g);i=(t-AT[n])*30
    if 0<=i<len(V[n])-1: e=V[n][int(i)]*(1-i%1)+V[n][int(i)+1]*(i%1);g['cl']=.05+amp*float(e);g['cu']=-.03*float(e);g['mc']=g.get('mc',0)*.4;g['mw']=max(.17,g.get('mw',.2)*.9)+mw+.05*float(e);g['my']=.27;g['te']=.06;g['to']=.4
    return g
A=lambda b=CALM,**k:dict(b,**k)
BRAVE=dict(CALM,U=.17,D=.17,by=-.27,bt=.10,ba=0,bw=.09,mw=.22,mc=-.04,ps=.11)
PAN=dict(SCARE,U=.27,D=.26,ps=.05,cl=.34,mw=.26,my=.27)
def blink(g,t,sd=0): u=(t*.42+sd)%1;return dict(g,lid=1.,U=g['U']*.25,D=g['D']*.4) if u<.045 else g
# ---------- место
BG0=np.array(Image.open(Z+'re/tun.png').convert('RGB').resize((W,H))).astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);VG_=1-.50*np.clip((((XX-960)/1120)**2+((YY-540)/720)**2),0,1.3)[...,None];RD=np.exp(-(((XX-1000)/560)**2+((YY-520)/360)**2))[...,None]
gr=lambda d:565+1429/d
def P3(X,Z_,d): return np.array([1020-130/d+X*1123/d-Z_*18/d,gr(d)-Z_*1123/d+X*-10/d])
nz=lambda t,s=0:.5*s_(t*12.9+s)+.3*s_(t*31.7+s*2)+.2*s_(t*57+s*3)
def place(t,al,li=1.):                                              # al 0 спокойно … 1 тревога
    p=.72+.28*s_(t*6.0);a=BG0*np.array([.80,.92,1.0])*.92;b=BG0*np.array([1.05,.70,.70])*.62+RD*np.array([150,14,8])*.6*p+np.array([16,1,1])*p;return ((a*(1-al)+b*al)*li).astype(np.float32)
def beams(f,L,w=5.,k=1.,gl=1.):
    if not L: return f
    s=np.zeros((H,W,3),np.uint8);co=np.zeros_like(s)
    for a,b in L:
        if not(np.isfinite(a).all() and np.isfinite(b).all()): continue
        p,q=[(int(np.clip(v[0],-4000,6000)*16),int(np.clip(v[1],-4000,5000)*16)) for v in(a,b)];cv2.line(s,p,q,(255,34,20),max(1,int(w*2.4)),cv2.LINE_AA,4);cv2.line(co,p,q,(255,225,205),max(1,int(w*.9)),cv2.LINE_AA,4)
    sm=cv2.resize(s,(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);G=cv2.GaussianBlur(sm,(0,0),3+w*.12)*1.25+cv2.GaussianBlur(sm,(0,0),14+w*.3)*1.9
    return f+(cv2.resize(G,(W,H))*gl+s.astype(np.float32)+co)*k
def grid(d,n=6,jit=0.):                                             # косая сетка в плоскости d
    L=[];Hh=3.4;w=2.55
    for i in range(-5,n+5):
        for sg in(1,-1):
            x0=-w+2*w*i/n;pts=[]
            for z in np.linspace(0,Hh,60):
                x=x0+sg*z*.95
                if -w<=x<=w: pts.append((x,z))
            if len(pts)>4: L.append((P3(*pts[0],d),P3(*pts[-1],d)))
    return L
def cam(f,z,cx,cy,dx=0.,dy=0.):
    hw,hh=960/z,540/z;cx=min(max(cx+dx,hw),W-hw);cy=min(max(cy+dy,hh),H-hh);return cv2.warpAffine(f,np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(W,H),flags=cv2.INTER_LINEAR if z<1.02 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def bb(a,p=0):
    c=a[::4,::4]>.003;y=np.where(c.any(1))[0];x=np.where(c.any(0))[0]
    if len(y)==0: return None
    return max(0,y[0]*4-4-p),min(H,y[-1]*4+8+p),max(0,x[0]*4-4-p),min(W,x[-1]*4+8+p)
def shad(f,L):
    for x,y,a,b,k in L:
        x0,x1,y0,y1=[int(v) for v in(max(0,x-a-60),min(W,x+a+60),max(0,y-b-60),min(H,y+b+60))]
        if x1-x0<8 or y1-y0<8: continue
        s=np.zeros(((y1-y0)//4+1,(x1-x0)//4+1),np.float32);cv2.ellipse(s,(int((x-x0)/4),int((y-y0)/4)),(max(1,int(a/4)),max(1,int(b/4))),0,0,360,k,-1);f[y0:y1,x0:x1]*=1-cv2.resize(cv2.GaussianBlur(s,(0,0),4),(x1-x0,y1-y0))[...,None]
    return f
def refl(f,B,gy,k=.22):
    q=bb(B[...,3])
    if q is None or gy>H-6: return f
    y0,y1,x0,x1=q;g0=int(gy)+1;g1=min(H,g0+300);ys=(2*gy+6-np.arange(g0,g1)).astype(int);ok=(ys>=0)&(ys<H);r=np.zeros((g1-g0,x1-x0,4),np.float32);r[ok]=B[ys[ok],x0:x1];h_,w_=r.shape[:2];r=cv2.resize(cv2.GaussianBlur(cv2.resize(r,(max(1,w_//3),max(1,h_//3))),(0,0),2,sigmaY=3.7),(w_,h_));fd=(k*np.clip(1-(np.arange(g0,g1)-gy)/300.,0,1))[:,None,None].astype(np.float32);R=f[g0:g1,x0:x1];f[g0:g1,x0:x1]=R*(1-r[...,3:]*fd)+r[...,:3]*255*fd;return f
def comp(f,B,al=0.,off=8,rk=1.,dk=1.,front=0.):                     # al — тревога: красный свет по краю; front — красный свет в лицо
    q=bb(B[...,3],off*3)
    if q is None: return f
    y0,y1,x0,x1=q;B=B[y0:y1,x0:x1];a=B[...,3];up=cv2.GaussianBlur(np.roll(a,off,0),(0,0),off*.6);rim=(np.clip(a-up,0,1)*a)[...,None];C=B[...,:3]*(255*(np.array([.97,1.,1.03])*(1-al)+np.array([1.03,.90,.89])*al)*dk).astype(np.float32)
    if front: C=C*(1-.40*front)+C*np.array([1.25,.42,.38],np.float32)*.62*front+B[...,3:]*np.array([60,4,2],np.float32)*front
    C=C+rim*((np.array([90,130,150])*(1-al)*.8+np.array([225,42,26])*al)*rk).astype(np.float32);f=np.asarray(f,np.float32);f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-B[...,3:])+C;return f
FL=lambda f:np.clip(f*VG_,0,255)
def dver(f,d,u,li):                                                 # стальная дверь: две створки сходятся, u 0…1
    if u<=0: return f
    B=Buf((1,0,0))
    def fn(c):
        for sg in(-1,1):
            e=sg*2.6*(1-u);P=[P3(sg*2.6,0,d),P3(e,0,d),P3(e,3.45,d),P3(sg*2.6,3.45,d)];c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.close_path();g=cairo.LinearGradient(*P[0],*P[1]);g.add_color_stop_rgb(0,.16,.18,.21);g.add_color_stop_rgb(1,.34,.37,.41);c.set_source(g);c.fill_preserve();c.set_source_rgb(.05,.05,.07);c.set_line_width(4);c.stroke()
            for j in range(9):
                z0=j*.40;q=[P3(e,z0,d),P3(e+sg*.34,z0+.20,d),P3(e+sg*.34,z0+.40,d),P3(e,z0+.20,d)];c.move_to(*q[0]);[c.line_to(*v) for v in q[1:]];c.close_path();c.set_source_rgb(.95,.70,.06);c.fill()
            for z0 in(.7,1.7,2.7): q=[P3(sg*2.4,z0,d),P3(e+sg*.55,z0,d)];c.move_to(*q[0]);c.line_to(*q[1]);c.set_source_rgb(.09,.10,.12);c.set_line_width(5);c.stroke()
            for z0 in(.35,1.2,2.2,3.1):
                for x0 in(1.1,2.2): p=P3(sg*x0*u+sg*2.6*(1-u)*.5+e*.3,z0,d);c.arc(*p,3.2,0,7);c.set_source_rgb(.55,.58,.62);c.fill()
    B.draw(fn);return f*(1-B.B[...,3:])+B.B[...,:3]*255*li
# ---------- сцены
def SQ(t,al,walk=0.,duck=0.,L=(),Ld=99.,over={},li=1.,door=0.,dd=11.,skip=(),laska=None):
    """отряд в туннеле лицом к нам"""
    f=place(t,al,li);f=dver(f,dd,door,li*(1-.25*al));R_=[('au',5.0,-2.32),('ca',4.75,2.18),('de',4.6,.60),('br',4.05,1.36),('gb',3.95,-1.44),('us',3.15,-.34)];done=False
    for i,(n,d,X) in enumerate(R_):
        d=d+walk
        if Ld>=d and not done: 
            if L: f=beams(f,L,max(1.5,17/Ld)*1.0);done=True
        elif Ld>=d: pass
        if n in skip: continue
        x,y=P3(X,0,d);r=600/d;ph=t*7.2+i*1.7;hop=abs(s_(ph))*.09 if walk or al==0 and t<4 else .012*(1+s_(t*3+i));dk=duck(n) if callable(duck) else duck;g,kw=over.get(n,(blink(BRAVE,t,i*.17),{}));kw=dict(kw)
        f=shad(f,[(x,y,r*1.05,r*.2,.6)]);b=hero(n,g,t,x,y,r,h=hop*2*r*(1-dk),sq=.05*(1-abs(s_(ph)))*(1 if t<4 else .3)+.42*dk,rot=.07*s_(ph)*(1 if t<4 else .25),**kw);f=refl(f,b,y);f=comp(f,b,al,max(3,int(r*.045)),dk=1-.05*max(0,d-3.5))
    if L and not done: f=beams(f,L,max(2,17/Ld))
    return f
def close(t,al,items,z=1.7,cx=960,cy=560,L=(),Ld=9.,li=1.,front=0.,bl=3.2,door=1.,dd=11.,rk=1.):
    f=place(t,al,li);f=dver(f,dd,door,li*(1-.25*al))
    if L: f=beams(f,L,max(1.5,17/Ld))
    f=cam(f,z,cx,cy);f=cv2.GaussianBlur(f,(0,0),bl)
    for b,x,y,r in items: f=shad(f,[(x,y,r*1.05,r*.2,.55)]) if y<H+60 else f;f=comp(f,b,al,max(4,int(r*.045)),rk,front=front)
    return f
def spin(f,fn): B=Buf((1,0,0));B.draw(fn);return f*(1-B.B[...,3:])+B.B[...,:3]*255
def sh(t,t0,a,k=7): d=t-t0;return a*math.exp(-d*k)*np.array([s_(d*90),s_(d*113+1)]) if d>0 else np.zeros(2)
BK=None;DOG=None
def bok():
    global BK
    if BK is None: BK=cv2.imread(Z+'re/bok.png')[...,::-1].astype(np.float32)
    return BK
def panel(t,al,x0,li=1.):                                           # стена с пультом сбоку
    f=bok()[60:60+720,x0:x0+1280].copy();f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur(f,(0,0),1.2);p=.72+.28*s_(t*6);return (f*(1-al)+(f*np.array([1.,.62,.62])*.8+np.array([26,2,1])*p)*al)*li
def scene(t):
    al=ss(t,10.0,10.15)*(1-ss(t,29.35,29.5));k=lambda n,g,**q:(g,q)
    if t<5.25:
        w=1.7*(1-ss(t,-.4,3.9))+.0;o=dict(us=(tk(blink(BRAVE,t),1,t),dict(ga=.05,gy=.12,gx=.05)),gb=(blink(A(BRAVE,px=.8*s_(t*1.6),yaw=.35*s_(t*1.6)),t,.3),{}),br=(blink(A(BRAVE,px=.7*s_(t*1.3+2),yaw=.3*s_(t*1.3+2)),t,.5),{}),ca=(A(WORRY,px=.6*s_(t*2.6),yaw=.3*s_(t*2.6)),{}),au=(blink(A(SMIRK,px=-.4),t,.7),{}),de=(blink(A(px=.4,by=-.3),t,.2),{}))
        if t>4.32:                                                  # вздрогнули, обернулись
            u=ss(t,4.32,4.45);o={n:(A(PAN,yaw=(-.5 if i%2 else .5)*ss(t,4.5,4.75),px=-.8 if i%2 else .8,cl=.22),{}) for i,n in enumerate(('us','gb','br','ca','au','de'))}
        jp=lambda n:-.0
        f=SQ(t,al,w,0.,over=o,door=ss(t,3.98,4.28)**2);q=sh(t,4.28,26);return cam(f,mx(1.16,1.34,ss(t,0,4.2)),985,mx(640,655,ss(t,0,4)),*q)
    if t<7.95:                                                      # Канада у кнопки
        u=t-5.25;g=tk(A(WORRY,U=.24,D=.22,px=mx(.9,-.3,ss(u,.9,1.3)),yaw=mx(.35,-.05,ss(u,.9,1.3)),cl=.0),2,t);sh_=.012*s_(t*31)*(u<2.4)
        x,y,r=930+300*sh_,985,285;L=[]
        for n,xx,rr,px in(('gb',330,205,.9),('br',1610,215,-.9)): L.append((hero(n,blink(A(CALM,U=.17,D=.12,by=-.28,bt=.08,px=px,yaw=px*.5,mw=.18,mc=-.06),t,xx),t,xx,900,rr,h=5*s_(t*3+xx),gun=0),xx,900,rr))
        b=hero('ca',g,t,x,y,r,h=8*abs(s_(t*5)),rot=.03*s_(t*4),gun=0);hp=ss(u,.35,.8);b=put(b,KU,mx(1322,1140,hp),mx(560,820,hp),.92,mx(-.5,.25,hp),None,-1);b=put(b,KU,700,840,.92,-.25+.05*s_(t*9),None,1)
        f=close(t,al,L,1.75,1120,520)
        def btn(c):                                                 # красная кнопка на стойке, ещё светится
            c.rectangle(1300,600,150,520);c.set_source_rgb(.17,.19,.23);c.fill_preserve();c.set_source_rgb(.05,.05,.07);c.set_line_width(7);c.stroke();c.save();c.translate(1375,600);c.scale(1,.42);c.arc(0,0,104,0,7);c.restore();c.set_source_rgb(.95,.72,.08);c.fill_preserve();c.set_source_rgb(.05,.05,.07);c.stroke()
            dn=26*(1-hp*.0);c.save();c.translate(1375,578+dn*.4);c.scale(1,.5);c.arc(0,0,66,0,7);c.restore();c.set_source_rgb(.95,.12,.08);c.fill_preserve();c.set_source_rgb(.2,.0,.0);c.set_line_width(6);c.stroke()
            for r_,a_ in((150,.10),(105,.16)): c.arc(1375,580,r_*(1+.1*s_(t*14)),0,7);c.set_source_rgba(1,.2,.1,a_);c.fill()
        f=spin(f,btn);f=shad(f,[(x,y,r,r*.2,.5)]);f=comp(f,b,al,12);return cam(f,1.02+.05*u/2.7,960,560)
    if t<10.0 or 24.25<=t<25.65:                                    # Германия у пульта
        q=t<10;f=panel(t,al,1010 if q else 1010);u=t-7.95 if q else t-24.25;v=1. if q else 1.9
        def scr(c):                                                 # монитор: бегущие строки и полоска
            c.rectangle(1240,700,70,200);c.set_source_rgb(.12,.14,.17);c.fill();c.rectangle(950,205,670,520);c.set_source_rgb(.15,.17,.21);c.fill_preserve();c.set_source_rgb(.04,.04,.06);c.set_line_width(10);c.stroke();c.rectangle(976,230,618,470);c.set_source_rgb(.02,.07,.05);c.fill()
            for j in range(7): c.rectangle(1010,250+j*52,(120+330*abs(s_(t*3.1*v+j*1.9))),15);c.set_source_rgba(.45,1,.55,.85);c.fill()
            c.rectangle(1000,640,560,34);c.set_source_rgba(1,1,1,.25);c.fill();pr=ss(t,8,10)*.12 if q else .55+.33*ss(t,24.25,25.6);c.rectangle(1000,640,560*pr,34);c.set_source_rgba(1,.25,.12,.95);c.fill()
        f=spin(f,scr);g=tk(A(BRAVE,yaw=.42,px=.75 if (t*1.1)%1<.7 else -.2,U=.19) if q else A(PAN,yaw=.38,px=.8,cl=.12,bt=.06,by=-.36),3 if q else 8,t);x,y,r=690,1010,292;f=shad(f,[(x,y,r,r*.2,.5)]);b=hero('de',g,t,x,y,r,h=4*abs(s_(t*8*v)),rot=.03*s_(t*6*v),gun=0)
        for j,(xx,yy,fl) in enumerate(((1010,770,1),(1150,800,-1))): b=put(b,KU,xx+26*s_(t*13*v+j*2),yy+30*abs(s_(t*15*v+j*1.6)),.95,.1*s_(t*11*v+j),None,fl)
        def kb(c):
            c.move_to(900,880);c.line_to(1330,860);c.line_to(1400,960);c.line_to(880,985);c.close_path();c.set_source_rgb(.15,.17,.21);c.fill_preserve();c.set_source_rgb(.04,.04,.06);c.set_line_width(7);c.stroke()
            for a in range(8):
                for d in range(3): c.rectangle(925+a*52+d*-4,884+d*30-a*2,38,18);c.set_source_rgb(*((.35,1,.45) if (int(t*12*v)*7+a*3+d)%11==0 else (.40,.45,.52)));c.fill()
        f=spin(f,kb);f=comp(f,b,al,12);z=1.03+.06*u/2 if q else 1.10+.05*u;return cam(f,z,900,590,*(sh(t,24.25,0) if q else (3*nz(t*2,1),3*nz(t*2,4))))
    if t<12.45:                                                     # первый луч: на уровне голов
        u=t-10.0;bd=mx(12.,1.02,min(1,max(0,(t-10.75)/1.05))**1.0) if t>10.55 else 99;Zb=.93;hit=lambda n:0.
        L=[(P3(-2.55,Zb,bd),P3(2.55,Zb,bd))] if 10.55<t<11.86 else []
        def dk(n): e=dict(us=11.18,gb=11.12,br=11.16,au=11.22,de=11.05,ca=11.36)[n];a=ss(t,e,e+.14)*(1-ss(t,11.95,12.3));return a*(.62 if n=='ca' else 1.)
        o={}
        for i,n in enumerate(('us','gb','br','ca','au','de')):
            back=ss(t,10.35,10.6)*(1-ss(t,11.85,12.1));sd=(-1 if i%2 else 1);o[n]=(A(PAN,yaw=.55*sd*back,px=.9*sd*back,cl=.12+.2*ss(t,10.9,11.1),by=-.42),dict(cut=(n=='ca' and t>11.40)))
        f=SQ(t,al,0.,dk,L,bd if L else 99,o,door=1.)
        if t>11.40:                                                 # срезанный верх каски летит
            d=t-11.40;x,y=P3(2.18,0,4.75);r=126;b=np.zeros((H,W,4),np.float32);b=put(b,CAP,x-30*d,y-r*1.75-230*d+520*d*d,r/300*1.0*.93,-2.2*d*0+.5*s_(d*9));f=comp(f,b,al,5)
        if t>10.0: f=f*(1+.5*max(0,1-abs(t-10.02)/.08))
        return cam(f,1.24+.10*ss(t,10.9,11.6),985,650,*(sh(t,11.72,12)+np.array([2*nz(t*2,1),2*nz(t*2,3)])*ss(t,10.5,11.6)))
    if t<15.45:                                                     # Канада без верха каски
        u=t-12.45;g=A(WORRY,U=.25,D=.23,py=-.9*(1-ss(u,.55,.8)),px=.1,cl=0) if t<13.05 else tk(A(PAN if t<14.35 else WORRY,cl=.05,px=0 if t<14.4 else -.5,py=-.4 if t<14.2 else .3),4,t);x,y,r=960,990,290;b=hero('ca',g,t,x,y,r,h=6*abs(s_(t*6)),rot=.03*s_(t*5),gun=0,cut=True)
        b=put(b,KU,mx(560,700,ss(u,.3,.7)),mx(860,470,ss(u,.3,.7))+6*s_(t*9),.95,mx(0,-.5,ss(u,.3,.7)),None,1);b=put(b,KU,mx(1360,1225,ss(u,.3,.7)),mx(860,470,ss(u,.3,.7))+6*s_(t*8),.95,mx(0,.5,ss(u,.3,.7)),None,-1);f=close(t,al,[(b,x,y,r)],1.8,1230,560)
        def smk(c):                                                 # дымок над срезом
            for j in range(9): q=(t*.7+j/9)%1;c.arc(960+40*s_(j*2.1+t*2)+(j-4)*26,410-170*q,9+26*q,0,7);c.set_source_rgba(.8,.78,.76,.22*(1-q)*(1 if q>.05 else 0));c.fill()
        f=spin(f,smk);return cam(f,1.03+.09*ss(u,0,2.6),960,mx(480,560,ss(u,.5,1.2)))
    if t<20.85:                                                     # Австралия и второй луч
        u=t-15.45;x,y,r=960,1000,292;cutT=19.12;bd=mx(12.,.9,min(1,max(0,(t-17.4)/(cutT-17.4)))**1.6) if t>17.2 else 99;L=[(P3(X,0,bd),P3(X,3.4,bd)) for X in(-1.7,-.62,-.31,0.,.31,.62,1.7)] if 17.2<t<cutT-.02 else []
        g=tk(A(SMIRK,yaw=.10*s_(t*2),px=.3*s_(t*1.4),U=.17,D=.13),5,t,.03) if t<cutT+.02 else A(SMIRK,U=.17,D=.13,px=0,yaw=0) if t<19.75 else A(WIDE,U=.24,D=.23,ps=.05,px=(.9 if s_(t*9)>0 else -.9) if t>20.1 else 0,cl=.10,yaw=0)
        b=hero('au',g,t,x,y,r,h=5*abs(s_(t*4)) if t<cutT else 0,rot=.035*s_(t*3)*(t<cutT),gun=0,S=ST(t,1.6 if t<cutT else .3))
        if t<cutT: b=put(b,KU,650,770+8*s_(t*5),.95,-.3+.2*s_(t*3),None,1);b=put(b,KU,1265,800,.95,.3,None,-1)
        f=close(t,al,[],1.7,960,560,L if bd>2.2 else (),bd);
        if t<cutT+.15 or t<19.9:
            f=shad(f,[(x,y,r,r*.2,.5)]);f=comp(f,b,al,13)
            if bd<=2.2 and L: f=beams(f,[(np.array([960+q*r*1.0,-20]),np.array([960+q*r*1.0,1100])) for q in(-.58,-.2,.2,.58)] ,mx(7,20,ss(t,cutT-.25,cutT)),1.0,.8)
            if cutT<t<19.9:                                         # тонкие светящиеся разрезы
                a=mx(1,.35,ss(t,cutT,cutT+.5));f=f+np.minimum(beams(np.zeros((H,W,3),np.float32),[(np.array([960+q*r,420]),np.array([960+q*r,1000])) for q in(-.58,-.2,.2,.58)],1.1,a,.35),255)*b[...,3:]
        else: f=dolki(f,b,x,y,r,t-19.9,al)
        f=f*(1+.7*max(0,1-abs(t-cutT)/.06));return cam(f,1.02+.10*ss(u,0,3.4),960,580,*sh(t,cutT,10))
    if t<22.2:                                                      # Бразилия кричит
        u=t-20.85;b=hero('br',tk(A(PAN,U=.29,D=.27,cl=.10,mw=.30,by=-.5,bt=-.14),6,t,.04,.46),t,960,1005,294,h=10*abs(s_(t*11)),rot=.04*s_(t*15),gun=0,S=ST(t*1.6,2.5));b=put(b,KU,600,560+8*s_(t*21),.98,-.7,None,1);b=put(b,KU,1320,560+8*s_(t*19),.98,.7,None,-1);f=close(t,al,[(b,960,1005,294)],1.8,1150,560)
        def dr(c):
            for j in range(10): q=(t*1.9+j*.31)%1;sd=1 if j%2 else -1;X=960+sd*(210+260*q);Y=560-160*q+420*q*q+(j%5)*22;c.save();c.translate(X,Y);c.rotate(sd*.8);c.scale(1,1.6);c.arc(0,0,11*(1-q*.4),0,7);c.restore();c.set_source_rgba(.62,.88,1,1-q);c.fill()
        return cam(spin(f,dr),1.04+.16*ss(u,0,.35)+.05*u,960,600,5*nz(t*2.2,1),5*nz(t*2.2,5))
    if t<24.25:                                                     # пошла вся сетка
        gd=mx(10.6,6.4,ss(t,22.2,24.3));o={n:(A(PAN,yaw=.5*sd,px=.9*sd,cl=.2+.1*s_(t*9+j)),dict(cut=n=='ca')) for j,(n,sd) in enumerate((('gb',-1),('br',1),('ca',1),('de',1)))};lk=t>22.6;o['us']=(tk(A(PAN,yaw=-.5 if not lk else .35,px=-.9 if not lk else .8,cl=.1),7,t,.05,.44),{})
        f=SQ(t,al,-.35*ss(t,22.2,24.2),0.,grid(gd),gd,o,door=1.,skip=('au','de'));return cam(f,1.28+.14*ss(t,22.6,23.2),975,650,4*nz(t*2,1),4*nz(t*2,3))
    if t<26.85:                                                     # Британия, сетка за спиной
        u=t-25.65;gd=mx(4.4,3.1,u/1.2);b=hero('gb',tk(A(PAN,cl=.1,px=-.2,by=-.45),9,t,.05,.44),t,900,1005,292,h=6*abs(s_(t*13)),rot=.04*s_(t*14),gun=0);b=put(b,KU,1235,650+7*s_(t*17),.98,.3,None,-1);b=put(b,KU,560,850,.95,-.2,None,1)
        return cam(close(t,al,[(b,900,1005,292)],1.5,960,470,grid(gd),gd,bl=1.6,rk=1.4),1.03+.06*u,940,570,6*nz(t*2.4,1),6*nz(t*2.4,5))
    if t<30.1:                                                      # сетка у самых глаз США
        u=t-26.85;q=ss(u,0,2.35);zf=mx(.62,1.,q);r=292*zf;x,y=960,mx(860,985,q);off=t>29.38;fr=ss(u,.5,2.3)*(not off)
        g=A(PAN,U=.30,D=.29,ps=.045,px=0,cl=mx(.22,.10,q),py=.15,sx=0) if not off else A(PAN,U=.29,D=.28,ps=.06,cl=.04,mw=.2);g['roll']=0;b=hero('us',g,t,x,y,r,h=0,rot=.02*s_(t*21)*(1-.7*q),gun=0,S=ST(t,.4));back=.10*q
        f=close(t,al,[],mx(1.35,1.8,q),960,560,li=mx(1,.75,al),bl=2.5+q*2);f=shad(f,[(x,y,r,r*.2,.5)]);f=comp(f,b,al,12,front=.85*fr)
        if not off:
            sp=mx(520,265,q);LL=[]
            for j in range(-7,8):
                for sg in(1,-1): c0=np.array([960+j*sp,540]);v=np.array([sg*.66,1.])*1500;LL.append((c0-v,c0+v))
            fk=1. if t<29.1 else (1 if s_(t*140)>-.2 else .15);f=beams(f,LL,mx(4,11,q),fk*mx(.85,1,q),mx(.8,.55,q))
        f=f*(1-.35*off);d=(1-off)*mx(2,9,q);return cam(f,1.03,960,560,d*nz(t*2.6,1),d*nz(t*2.6,5))
    if t<31.55:                                                     # тишина, шёпот
        u=t-30.1;L=[]
        for n,xx,yy,rr,g in(('ca',1640,905,190,A(WORRY,lid=1,U=.02,D=-.02)),('br',340,930,205,A(WORRY,px=.6,U=.22)),('gb',1230,985,258,tk(A(WORRY,px=-.7,yaw=-.28,cl=.0),10,t,0,.20)),('us',700,1000,282,A(WORRY,px=.75 if t>30.9 else 0,yaw=.15 if t>30.9 else 0,U=.25,D=.23,cl=.05+.05*s_(t*9)))): L.append((hero(n,g,t,xx,yy,rr,h=0,sq=.025*(1+s_(t*8+xx)),gun=0,cut=True),xx,yy,rr))
        return cam(close(t,0.,L,1.6,960,560,li=.55,rk=.6)*.84,1.04+.03*u,960,580)
    return final(t)
def dolki(f,b,x,y,r,u,al):                                          # ровные дольки, внутри апельсин
    C=(-1.6,-.58,-.2,.2,.58,1.6);cy=y-r
    for i in range(4,-1,-1):
        a=ss(u,.05+.05*(4-i),.85+.05*(4-i));ph=a*(.10+.085*i)-.0;dx=(i-2)*r*.34*a;c0,c1=C[i],C[i+1];m=(np.clip((XX-(x+c0*r))/1.5+.5,0,1)*np.clip(((x+c1*r)-XX)/1.5+.5,0,1))[...,None];px,py=x+(c0+c1)/2*r if abs(c0)<1.1 and abs(c1)<1.1 else x+(c1 if c0<-1 else c0)*r,y
        co,si=math.cos(ph),math.sin(ph);M=np.float32([[co,-si,px+dx-co*px+si*py],[si,co,py-si*px-co*py]]);q=cv2.warpAffine((b*m).astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR);f=comp(f,q,al,10)
        if abs(c1)<1:
            hh=r*math.sqrt(1-c1*c1)*.985;w=hh*.42*a;cx_=x+c1*r;
            def cit(c):
                c.save();c.transform(cairo.Matrix(co,si,-si,co,float(M[0,2]),float(M[1,2])));c.translate(cx_,cy);c.scale(max(w,.5)/hh,1);c.arc(0,0,hh,0,7);c.set_source_rgb(.09,.16,.42);c.fill();c.arc(0,0,hh*.93,0,7);c.set_source_rgb(1,.96,.84);c.fill()
                for k in range(9):
                    a0=k*.698+.05;c.move_to(hh*.09*math.cos(a0+.3),hh*.09*s_(a0+.3));c.arc(0,0,hh*.85,a0,a0+.60);c.close_path();c.set_source_rgb(1,.60,.10);c.fill_preserve();c.set_source_rgb(1,.78,.35);c.set_line_width(4);c.stroke()
                    for j in range(4): aa=a0+.1+.13*j;rr=hh*(.35+.13*((j*3+k)%4));c.arc(rr*math.cos(aa),rr*s_(aa),hh*.022,0,7);c.set_source_rgb(1,.86,.5);c.fill()
                c.restore()
            if a>.03: f=spin(f,cit)
    return f
def final(t):                                                       # пёс из темноты
    global DOG
    import pes_ani as PA
    if DOG is None: DOG=PR.Pes('D')
    PR.W,PR.H=W,H
    u=t-31.55;zz=1.28;x0=2050;f=bok()[:,x0:x0+W].copy()*np.array([.62,.55,.62]);GY=872.;K=.80
    st=ss(t,35.75,36.45);wx=mx(110,300,st);roar=ss(t,36.55,36.8);lp=ss(t,37.30,37.80);tr=nz(t*2.2,2)
    ph=(t-35.75)/.7*2*math.pi if st<1 else 0;stp=lambda q:max(0,s_(ph+q))*(0<st<1);X0=0.
    feet=[(X0-545+34*stp(0),-40*stp(0),.28),(X0-625+34*stp(3.14),-40*stp(3.14),.28),(X0+95+34*stp(3.14),-40*stp(3.14),.2),(X0+15+34*stp(0),-40*stp(0),.2)]
    q=PA.pose((X0+3*tr,-375+5*s_(t*3)-30*lp),.05-.10*lp,.18-.15*lp,mx(.03,.40,roar),mx(.12,-.16,roar)+.012*tr,mx(.28+.04*tr,1.08+.05*tr,roar),feet,ear=-.6,lid=mx(1.,.22,ss(t,32.05,32.35))*(1-.7*roar),look=(.8,.15),glow=1.+.3*s_(t*8),swing=.5*s_(t*7),droop=.9);q['t']=t
    S=K*(1+.12*lp);bx=wx+40*lp;by=GY;B=DOG.render((S,bx,by),q)
    dark=np.clip((XX-mx(700,760,st))/420,0,1);dark=(dark*dark*(3-2*dark))[...,None];dark=mx(dark,1.,st*.85);f=f*(.06+.94*dark)
    L=[('br',1720,835,150,A(PAN,yaw=-.5,px=-.95,cl=.05)),('gb',1470,880,176,A(PAN,yaw=-.45,px=-.95,cl=.04+.3*roar)),('us',1150,925,205,tk(A(PAN,yaw=-.40,px=-.95,U=.27,cl=.0+.34*roar),11,t,0,.17))]
    if t<33.0: L=[(n,x,y,r,A(WORRY,U=.23,D=.21,yaw=mx(.0,-.42,ss(t,32.1+.12*j,32.35+.12*j)),px=mx(.2,-.95,ss(t,32.1+.12*j,32.35+.12*j)))) for j,(n,x,y,r,g) in enumerate(L)]
    lit=mx(.10,1.,st);D=B.copy();f=shad(f,[(wx-150,GY+4,430*S,40*S,.6)]);f1=comp(f,D,.9,12,rk=lit,dk=lit)
    e=np.clip(np.minimum(B[...,:1],B[...,1:2])-B[...,2:3]-.25,0,1)*2.2+np.clip(B[...,1:2]-np.maximum(B[...,:1],B[...,2:3])-.2,0,1)*2.;e=np.clip(e,0,1);f=f1*(1-e)+B[...,:3]*255*e;G=cv2.resize(cv2.GaussianBlur(cv2.resize(e,(W//4,H//4)),(0,0),10),(W,H))[...,None];f+=G*np.array([120,190,40])*(.8+.3*s_(t*8))*ss(t,32.0,32.3) if t>32 else 0
    if t<32.0: f=np.where(XX[...,None]<700,f*.4,f)
    for j,(n,x,y,r,g) in enumerate(L): x+=(55*st+45*roar)*(1+(2-j)*0+.0*j);f=shad(f,[(x,y,r,r*.2,.55)]);b=hero(n,g,t,x,y,r,h=3*abs(s_(t*20+j))*(t>32.6),rot=.10*roar+.02*s_(t*26+j)*(t>32.6),gun=n!='us' or 1,ga=.05);f=comp(f,b,mx(.0,.55,st),9,dk=.80)
    hx,hy=DOG.hp(880,560);hx,hy=hx*S+bx,hy*S+by
    z=mx(1.07,1.22,ss(t,33.0,35.6))*(1-st)+mx(1.07,1.20,roar)*st;cx=mx(960,1060,ss(t,33.,35.6))*(1-st)+mx(930,860,roar)*st;cy=mx(600,640,ss(t,33,35.6))
    z=z*(1+2.6*lp**2);cx,cy=mx(cx,hx,min(1,lp*1.6)),mx(cy,hy,min(1,lp*1.6));cy=min(cy,1034-540/z);v=np.array([tr,nz(t*2.7,6)])*(12*roar)/z;v[1]=min(v[1],0);return cam(f,z,cx,cy,*v)*(1-ss(t,37.80,37.88))
T=38.1
def frame(t): return FL(scene(t)).astype(np.uint8)
if __name__=='__main__':
    sys.argv=ARG;cv2.setNumThreads(1)
    if ARG[1]=='s':
        import time;L=[]
        for x in ARG[3:]: t0=time.time();L.append(cv2.resize(frame(float(x)),(800,450),interpolation=cv2.INTER_AREA));print(x,round(time.time()-t0,1),end=' ',flush=True)
        if len(L)%2: L.append(L[-1]*0)
        cv2.imwrite(ARG[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)])[...,::-1],[1,88])
    else:
        a,b,o=int(ARG[2]),int(ARG[3]),ARG[4];os.makedirs(o,exist_ok=True)
        for i in range(a,b):
            f=f'{o}/{i:04d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',frame(i/30)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
