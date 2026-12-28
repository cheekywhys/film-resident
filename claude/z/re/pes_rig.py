# pes_rig.py — скелет пса. A — кисть, G — детали из Gemini. rig(вид) → класс Pes; кадр: frame(t,вид)
import numpy as np,cv2,cairo,ctypes,json,math,os,sys,glob
from PIL import Image
D='/home/claude/z/re/';A2='/home/claude/z/anim2/od_d_%s.png';W,H=1920,1080
Lb=ctypes.CDLL(D+'mesh.so');fp=ctypes.POINTER(ctypes.c_float);ip=ctypes.POINTER(ctypes.c_int);p_=lambda a:a.ctypes.data_as(fp)
N=('tors','nogap','nogaz','hvost','golova','chelust','uhob','uhod','yazyk')
def prem(a): a=a.astype(np.float32)/255;a[...,:3]*=a[...,3:];return a
def load(kind):
    T={n:np.array(Image.open((A2.replace('od_d_','od_e_') if kind=='D' else A2)%n)) for n in N}
    if kind=='G':
        J=json.load(open(D+'listy.json'));sh={1:cv2.imread(D+'gem1.png')[...,::-1],2:cv2.imread(D+'gem2.png')[...,::-1]}
        for n,q in J.items():
            I=sh[q['l']];f=I.shape[1]/1920.;m=14;x0,y0=int((q['x']-m)*f),int((q['y']-m)*f);x0,y0=max(0,x0),max(0,y0);c=I[y0:int((q['y']+q['h']+m)*f),x0:int((q['x']+q['w']+m)*f)].copy()
            s=1/(f*q['s']);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);g=np.pad(c,((3,3),(3,3),(0,0)),constant_values=255);wh=(g.min(2)>206).astype(np.uint8)
            nl,lb=cv2.connectedComponents(wh,connectivity=4);bgm=(lb==lb[0,0]).astype(np.uint8);al=1-bgm;n2,l2,st,_=cv2.connectedComponentsWithStats(al);keep=np.isin(l2,[i for i in range(1,n2) if st[i,4]>max(1500,.10*st[1:,4].max())]).astype(np.uint8)
            keep=cv2.erode(keep,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(keep.astype(np.float32),(0,0),.9)[3:-3,3:-3];X=(x0/f-q['x'])/q['s']+q['b'][0];Y=(y0/f-q['y'])/q['s']+q['b'][1]
            base=T[n];h,w=base.shape[:2];M=np.float32([[1,0,X],[0,1,Y]]);k=cv2.warpAffine(c,M,(w,h),borderValue=(20,16,24));ka=cv2.warpAffine(a,M,(w,h));T[n]=np.dstack([k,np.clip(ka*255,0,255)]).astype(np.uint8)
    O={}
    for n in N:
        a=prem(T[n]);O[n]=[a,cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
    return O
ss=lambda x,a=0.,b=1.:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
mix=lambda a,b,u:a+(b-a)*u
R=lambda v,a:np.array([v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a)])
class Buf:
    def __init__(s,M): s.B=np.zeros((H,W,4),np.float32);s.M=M            # M: мир → экран (масштаб, сдвиг)
    def sc(s,P): return np.asarray(P,np.float64)*s.M[0]+np.array(s.M[1:])
    def mesh(s,tex,P,UV,I,dark=1.,col=None):
        P=s.sc(P).astype(np.float32).copy();lvl=0 if s.M[0]*1.>.62 else 1;t=tex[lvl];UV=(np.asarray(UV,np.float32)*(1 if lvl==0 else .5)).astype(np.float32).copy(order='C')
        lo=np.floor(P.min(0)).astype(int)-1;hi=np.ceil(P.max(0)).astype(int)+2;lo=np.maximum(lo,0);hi=np.minimum(hi,(W,H))
        if (hi<=lo).any(): return
        w,h=hi-lo;b=np.zeros((h,w,4),np.float32);P=(P-lo).astype(np.float32).copy(order='C');I=np.asarray(I,np.int32).copy(order='C');t=np.ascontiguousarray(t);Lb.tri(p_(t),t.shape[1],t.shape[0],p_(P),p_(UV),I.ctypes.data_as(ip),len(I),p_(b),int(w),int(h))
        if col is not None: b[...,:3]=b[...,:3]*(1-.0)*dark*np.array(col,np.float32)
        elif dark!=1: b[...,:3]*=dark
        r=s.B[lo[1]:hi[1],lo[0]:hi[0]];q=np.ascontiguousarray(r);Lb.over(p_(q),p_(b),ctypes.c_long(int(w*h)));s.B[lo[1]:hi[1],lo[0]:hi[0]]=q
    def rigid(s,tex,piv,at,an,k=1.,dark=1.,sx=1.,sy=1.):
        h,w=tex[0].shape[:2];q=np.array([(0,0),(w,0),(w,h),(0,h)],float);P=[np.array(at)+R(((x-piv[0])*k*sx,(y-piv[1])*k*sy),an) for x,y in q];s.mesh(tex,P,q,[(0,1,2),(0,2,3)],dark)
    def strip(s,tex,ax,u0,u1,cen,dark=1.,n=44,flip=1,wd=1.,vmax=None):          # cen(u) → точка, угол
        h=tex[0].shape[0];us=np.linspace(u0,u1,n);P=[];U=[];vs=(0,ax*.5,ax,ax+(h-ax)*.5,h-1)
        for u in us:
            c,a=cen(u);nr=np.array([-math.sin(a),math.cos(a)])
            for v in vs: P.append(c+nr*(v-ax)*flip*wd);U.append((u,v))
        m=len(vs);I=[]
        for i in range(n-1):
            for j in range(m-1): a_=i*m+j;I+=[(a_,a_+1,a_+m),(a_+1,a_+m+1,a_+m)]
        s.mesh(tex,P,U,I,dark)
    def draw(s,fn):
        sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(sf);fn(c);a=np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4)
        ys=np.where(a[...,3].any(1))[0]
        if len(ys)==0: return
        y0,y1=ys[0],ys[-1]+1;q=np.ascontiguousarray(a[y0:y1][...,[2,1,0,3]].astype(np.float32)/255);b=np.ascontiguousarray(s.B[y0:y1]);Lb.over(p_(b),p_(q),ctypes.c_long(q.shape[0]*W));s.B[y0:y1]=b
def curve(nodes,anchor,at):                                         # угол по длине → осевая линия; nodes [(s,угол)]
    S=np.linspace(-20,1130,231);x=[a for a,b in nodes];y=[b for a,b in nodes];th=np.interp(S,x,y);k=np.ones(15)/15;th=np.convolve(np.pad(th,7,mode='edge'),k,'valid');d=S[1]-S[0];X=np.cumsum(np.cos(th))*d;Y=np.cumsum(np.sin(th))*d;X-=np.interp(anchor,S,X)-at[0];Y-=np.interp(anchor,S,Y)-at[1]
    return lambda u:(np.array([np.interp(u,S,X),np.interp(u,S,Y)]),float(np.interp(u,S,th)))
def leg(root,toe,paw,u0,j1,j2,ut,bend):                             # палец в точке toe, лапа под углом paw
    L1,L2,L3=j1-u0,j2-j1,ut-j2;tg=np.array(toe,float)
    for it in range(4):
        an=tg-R((L3,0),paw);d=an-root;l=min(np.hypot(*d),(L1+L2)*.995);l=max(l,abs(L1-L2)+8);b=math.atan2(d[1],d[0]);ca=(L1*L1+l*l-L2*L2)/(2*L1*l);a1=b+bend*math.acos(max(-1,min(1,ca)));k=root+R((L1,0),a1);an2=root+R((l,0),b);a2=math.atan2(an2[1]-k[1],an2[0]-k[0])
        A=np.unwrap([a1,a2]);A=np.r_[A,A[1]+((paw-A[1]+math.pi)%(2*math.pi)-math.pi)]
        c=curve([(0,A[0]),(j1-58,A[0]),(j1+58,A[1]),(j2-24,A[1]),(j2+24,A[2]),(ut+60,A[2])],u0,root);e=np.array(toe)-c(ut)[0]
        tg=tg+e*.8
    return c
KH=.66
class Pes:
    def __init__(s,kind): s.T=load(kind);s.drop=[[0.,0.] for _ in range(5)];s.pt=None
    def render(s,M,q):
        """q: sh(точка плеча), th наклон, flex дуга спины, nk подъём шеи, hd угол головы, jaw 0…1.1, feet[4] (x,y,угол), t, tail, ear, glow, lid, look"""
        B=Buf(M);T=s.T;sh=np.array(q['sh'],float);th=q['th'];fl=q['flex'];nk=q['nk']
        sp=curve([(0,th-fl*1.05),(180,th-fl*.8),(420,th),(640,th+fl*.35),(740,th+fl*.25),(880,th-nk*.75),(1060,th-nk)],700,sh);s.sp=sp
        hip=sp(150)[0]+R((0,28),sp(150)[1]);sho=sp(715)[0]+R((0,52),sp(715)[1]);t=q['t'];F=q['feet']
        r0,a0=sp(66);wv=q['tail'];tl=curve([(0,a0+math.pi+wv[0]),(150,a0+math.pi+wv[0]+wv[1]*.6),(420,a0+math.pi+wv[0]+wv[1]*1.5)],20,r0+R((6,-26),a0));B.strip(T['hvost'],72,0,440,tl,.92,30)
        LG=[]
        for i,(x,y,pw) in enumerate(F):
            hind=i<2;far=i%2==0;rt=(hip if hind else sho)+np.array([22 if far else -6,-8 if far else 6]);LG.append(leg(rt,(x,y-(22 if far else 0)),pw,64 if hind else 60,250 if hind else 214,388 if hind else 400,520 if hind else 490,-1 if hind else 1))
        for i in(0,2): B.strip(T['nogaz' if i<2 else 'nogap'],110,4,585 if i<2 else 555,LG[i],.50,40,-1)
        B.strip(T['tors'],230,20,1070,sp,1.,70)
        s.cracks(B,sp,q)
        for i in(1,3): B.strip(T['nogaz' if i<2 else 'nogap'],110,4,585 if i<2 else 555,LG[i],1.,40,-1)
        nc,na=sp(985);hd=q['hd'];at=nc;hp=lambda x,y:at+R(((x-430)*KH,(y-440)*KH),hd);s.hp=hp;jr=-(1-q['jaw'])*.62;jp=lambda x,y:hp(*(np.array((600,560))+R((x-600,y-560),jr)))
        B.rigid(T['uhod'],(530,235),hp(520,235),hd+q['ear']*1.1,KH,.62)
        def mouth(c):
            P=[hp(*v) for v in((560,545),(640,545),(740,500),(860,455),(1000,436))]+[jp(*v) for v in((985,752),(880,750),(760,694),(660,640),(575,640))];P=[B.sc(v) for v in P];c.move_to(*P[0]);[c.line_to(*v) for v in P[1:5]];m=B.sc(hp(800,575));c.curve_to(*(P[4]*.45+m*.55),*(P[5]*.45+m*.55),*P[5]);[c.line_to(*v) for v in P[6:]];c.close_path();a,b=B.sc(hp(600,560)),B.sc(hp(1000,600));g=cairo.LinearGradient(*a,*b);g.add_color_stop_rgb(0,.05,.005,.02);g.add_color_stop_rgb(.6,.26,.03,.09);g.add_color_stop_rgb(1,.36,.05,.12);c.set_source(g);c.fill()
        if q['jaw']>.12: B.draw(mouth)
        if q['jaw']>.2:
            r=jp(650,650);ja=hd+jr;o=min(1,q['jaw']);dr=q.get('droop',1.);wv_=math.sin(t*15)*.42+q['swing']*-.5;ty=curve([(0,ja+.62),(110,ja+.45),(215,ja+.12),(300,mix(ja-.05,.95,dr)+wv_*.6),(420,mix(ja+.05,1.35,dr)+wv_*1.5)],10,r);B.strip([x for x in T['yazyk']],64,0,465,lambda u:ty(u*.86),1.,30,wd=KH*1.05)
        B.rigid(T['chelust'],(600,560),hp(600,560),hd+jr,KH);B.rigid(T['golova'],(430,440),at,hd,KH);B.rigid(T['uhob'],(430,300),hp(430,290),hd+q['ear'],KH*1.02)
        s.face(B,q,hp,jp);return B.B
    def glow(s,c,P,w,g):
        for lw,col in((w*3.4,(.25,1,.15,.10*g)),(w*2.1,(.25,1,.15,.22*g)),(w*1.25,(.06,.30,.05,.9)),(w*.85,(.30,.95,.18,1)),(w*.36,(.92,1,.72,.55+.45*g))):
            c.move_to(*P[0]);[c.line_to(*v) for v in P[1:]];c.set_line_width(lw);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*col);c.stroke()
    def cracks(s,B,sp,q):
        g=q['glow'];tp=lambda x,y:(lambda c,a:B.sc(c+R((0,y-230),a)))(*sp(x))
        def f(c):
            for L in([(560,190),(600,240),(590,300),(650,350)],[(600,240),(668,232),(712,262)],[(300,180),(340,220),(400,206)],[(340,220),(330,274)],[(840,220),(890,196),(930,214)]):
                X=np.array([tp(*v) for v in L]);u=np.linspace(0,len(L)-1,22);k=np.arange(len(L));X=np.c_[np.interp(u,k,X[:,0]),np.interp(u,k,X[:,1])];X=np.c_[np.convolve(np.pad(X[:,0],2,'edge'),np.ones(5)/5,'valid'),np.convolve(np.pad(X[:,1],2,'edge'),np.ones(5)/5,'valid')];s.glow(c,X,11*B.M[0],g)
        B.draw(f)
    def face(s,B,q,hp,jp):
        z=B.M[0]*KH;g=q['glow'];S=lambda x,y:tuple(B.sc(hp(x,y)))
        def f(c):
            for L in([(400,470),(470,430),(540,470),(560,540)],[(470,430),(456,350),(500,290)],[(764,340),(820,376),(900,366)]):
                X=np.array([S(*v) for v in L]);u=np.linspace(0,len(L)-1,22);k=np.arange(len(L));X=np.c_[np.interp(u,k,X[:,0]),np.interp(u,k,X[:,1])];X=np.c_[np.convolve(np.pad(X[:,0],2,'edge'),np.ones(5)/5,'valid'),np.convolve(np.pad(X[:,1],2,'edge'),np.ones(5)/5,'valid')];s.glow(c,X,13*z,g)
            for x,y,r in((420,560,24),(476,604,15),(866,412,14)):
                a=S(x,y);c.arc(*a,r*z*1.5,0,7);c.set_source_rgba(.25,1,.15,.22*g);c.fill();c.arc(*a,r*z,0,7);c.set_source_rgb(.06,.22,.05);c.fill();c.arc(*a,r*z*.78,0,7);c.set_source_rgb(.32,.93,.2);c.fill();c.arc(*S(x-r*.3,y-r*.35),r*z*.25,0,7);c.set_source_rgb(.95,1,.8);c.fill()
            # глаз
            E=[(562,316),(612,284),(686,302),(714,342),(650,358),(592,352)];c.move_to(*S(*E[0]))
            c.curve_to(*S(590,286),*S(660,278),*S(712,342));c.curve_to(*S(680,366),*S(590,366),*S(562,316));c.close_path();pth=c.copy_path();a,b=S(640,284),S(640,362);gr=cairo.LinearGradient(*a,*b);gr.add_color_stop_rgb(0,1,.72,.05);gr.add_color_stop_rgb(.55,1,.86,.12);gr.add_color_stop_rgb(1,1,.30,.04);c.set_source(gr);c.fill()
            c.save();c.append_path(pth);c.clip();lx,ly=q['look'];x,y=S(646+lx*26,322+ly*8);c.save();c.translate(x,y);c.rotate(q['hd']);c.scale(q.get('pup',1.)*9*z,31*z);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.06,.01,.02);c.fill();c.arc(*S(620+lx*20,304),7*z,0,7);c.set_source_rgb(1,1,.95);c.fill()
            if q['lid']>.02: l=q['lid'];c.move_to(*S(540,270));c.line_to(*S(740,270));c.line_to(*S(740,282+84*l));c.line_to(*S(540,282+70*l));c.close_path();c.set_source_rgb(.13,.11,.17);c.fill()
            c.restore();c.append_path(pth);c.set_source_rgb(.09,.07,.12);c.set_line_width(5.5*z);c.stroke()
            for k_,(rr,al) in enumerate(((95,.05),(60,.09))): c.arc(*S(640,322),rr*z,0,7);c.set_source_rgba(1,.75,.1,al*g);c.fill()
            # слюна тянется и раскачивается
            if q['jaw']>.25:
                V=((960,545,1.),(842,530,.62),(1004,505,.8))
                for i,(x,y,l) in enumerate(V):
                    a=np.array(S(x,y));ln=(70+50*math.sin(q['t']*2.3+i*2)+40*q['jaw'])*l*z*1.25;sw=q['swing']*ln*.9+6*z*math.sin(q['t']*9+i);e=a+np.array([sw,ln]);n=np.array([1,0]);w0=5*z
                    c.move_to(*(a-n*w0));c.curve_to(*(a+[sw*.15,ln*.4]-n*w0*.6),*(e-[sw*.2,ln*.3]-n*w0*.5),*(e-[10*z,4*z]));c.arc_negative(e[0],e[1],10.5*z,math.pi,0);c.curve_to(*(e-[sw*.2,ln*.3]+n*w0*.5),*(a+[sw*.15,ln*.4]+n*w0*.6),*(a+n*w0));c.close_path();c.set_source_rgb(.42,.95,.22);c.fill_preserve();c.set_source_rgb(.07,.20,.05);c.set_line_width(2.6*z);c.stroke();c.arc(e[0]-3*z,e[1]-1*z,3.2*z,0,7);c.set_source_rgb(.94,1,.8);c.fill()
        B.draw(f)
