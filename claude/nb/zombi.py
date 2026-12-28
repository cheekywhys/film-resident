# zombi.py — учёные-зомби: наш шар + гниль на флаге, халат, руки, вещи. from zombi import *
import sys;sys.path.insert(0,'/home/claude/z/re')
import hashlib,json as js
try: import bystro
except Exception: pass
from shariki import *
import core,film as _F2
import pes_rig as PR
from pes_rig import Buf,curve,R as Rt,ss
ZA='/home/claude/z/anim2/od_%s.png'
def ztex(n): a=PR.prem(np.array(Image.open(ZA%n)));return [a,cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
ZT={n:ztex(n) for n in('z_halat0','z_halat1','z_halat2','z_ruka0','z_ruka1','z_volosy','z_ochki','z_bint','z_kolba','z_shpric')}
ZN=('es','ar','ge','isl','kr')
_r=np.random.default_rng(4)
def rot_sheet(n,k):                                                # флаг выцвел, позеленел, пошёл пятнами и трещинами
    a=core.SHEET[n].astype(np.float32)/255;h,w=a.shape[:2];r=np.random.default_rng(k)
    ns=lambda s:(lambda q:(q-q.min())/(q.max()-q.min()))(cv2.GaussianBlur(cv2.resize(r.random((max(4,h//s),max(4,w//s))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC),(0,0),s*.35))
    l=a.mean(2,keepdims=True);g=np.array([.60,.70,.36],np.float32);a=a*.60+(l*.75+.14)*g*.55;m=ns(90);q=np.clip((m-.60)/.03,0,1)[...,None];a=a*(1-q*.75)+np.array([.25,.33,.12],np.float32)*q*.75*(.7+.6*ns(12)[...,None]);e=np.exp(-((m-.60)/.012)**2)[...,None];a=a*(1-.55*e)
    m=ns(60);q=np.clip((m-.72)/.03,0,1)[...,None];a=a*(1-q*.7)+np.array([.33,.10,.17],np.float32)*q*.7;a*=(.86+.22*ns(7)[...,None])
    I=(np.clip(a,0,1)*255).astype(np.uint8).copy()
    for _ in range(16):                                            # светящиеся трещины
        x,y=r.uniform(0,w),r.uniform(h*.2,h*.8);an=r.uniform(0,6.28);P=[(x,y)]
        for i in range(r.integers(3,6)): an+=r.uniform(-.8,.8);x+=h*.05*math.cos(an);y+=h*.05*math.sin(an);P.append((x,y))
        P=(np.array(P)*8).astype(np.int32)
        for wd,c in((.020,(24,70,18)),(.012,(87,240,58)),(.004,(235,255,185))): cv2.polylines(I,[P],False,c,max(1,int(h*wd)),cv2.LINE_AA,3)
    K_=w/(2*math.pi) if w>h*1.6 else h/math.pi;D_=np.zeros((h,w),np.float32)
    for sg in(-1,1): cv2.ellipse(D_,(int(w/2+sg*.36*K_),int(h/2-.10*K_)),(int(.30*K_),int(.31*K_)),0,0,360,1,-1)
    D_=cv2.GaussianBlur(D_,(0,0),K_*.05)[...,None]*.72;I=(I*(1-D_)+np.array([46,18,40])*D_).astype(np.uint8);core.SHEET[n]=I
for i,n in enumerate(ZN): rot_sheet(n,i+3)
_F2.BR.update({n:(['#7f9350','#a3b56e','#55662f'],c,('#3a4022','#7a8450')) for n,c in zip(ZN,(('#e0d83a','#fbffb0','#8a7a10'),('#e8a02a','#ffe89a','#8a4a10'),('#c8e04a','#f8ffc0','#5a7a1a'),('#e05a2a','#ffc09a','#7a1a08'),('#d8e8b0','#ffffff','#7a8a50'))) })
FC='/home/claude/nb/fc/';os.makedirs(FC,exist_ok=True);ME={}
def zface(n,g,var):
    g={k:round(round(v/s)*s,3) if isinstance(v,(int,float)) else v for k,v in g.items() for s in[{'yaw':.10,'pitch':.10,'roll':.10,'cl':.08,'mw':.05,'px':.25,'py':.25}.get(k,.03)]};key=hashlib.md5(js.dumps([n,sorted(g.items()),var]).encode()).hexdigest()
    if key not in ME:
        f=FC+key+'.npy'
        if os.path.exists(f): a=np.load(f)
        else: _F2._F.clear();im,R_,S_=sprite(n,g,var*8+3,False);im=im.copy();c_=im[...,:3];mx=c_.max(2,keepdims=True);sa=(mx-c_.min(2,keepdims=True));wq=np.clip((mx-.62)/.2,0,1)*np.clip((.16-sa)/.08,0,1);im[...,:3]=c_*(1-wq)+c_*np.array([1.,.93,.50])*wq;a=(np.clip(im,0,1)*255).astype(np.uint8);a=cv2.resize(a,None,fx=280/R_,fy=280/R_,interpolation=cv2.INTER_AREA) if abs(R_-280)>1 else a;np.save(f+f'.{os.getpid()}.npy',a);os.replace(f+f'.{os.getpid()}.npy',f)
        if len(ME)>160: ME.clear()
        b=PR.np.ascontiguousarray(a.astype(np.float32)/255);ME[key]=[b,cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
    return ME[key]
Z0=dict(CALM,U=.17,D=.15,tilt=.16,ps=.045,lid=.75,by=-.30,bt=.17,ba=.0,bw=.09,mw=.30,mc=-.05,cu=-.05,cl=.36,my=.20,te=.0,to=.12)
ZT['zub']=ztex('b_zub')
def zombi(B,i,g,t,x,y,r,rot=0.,sq=0.,hands=(),dark=1.):
    """B — Buf в экранных точках (M=(1,0,0)), i — номер учёного 0…4, x,y — пол, hands [(u,v,угол,рука0/1,отражение)] в радиусах"""
    n=ZN[i];im=zface(n,dict(Z0,**g),int(t*7)%2);wy=1-sq;wx=1/max(.45,wy)**.6;k=r/280.;O=np.array([x,y-r*wy]);S=im[0].shape[0]
    P=lambda u,v:O+Rt((u*r*wx,v*r*wy),rot)
    yw=g.get('yaw',0);pp=lambda u,v,z=.0:P(u*math.cos(yw)+z*math.sin(yw),v)
    def put(nm,piv,u,v,an=0.,s=1.,fl=1,z=.6): B.rigid(ZT[nm],piv,pp(u,v,z),rot+an,k*s,dark,wx*fl,wy)
    if i in(0,2): put('z_volosy',(450,610),0,0,0,1.0,z=0)
    if i==3: put('z_kolba',(135,262),-.12,-.90,.18+.03*math.sin(t*5),.80,z=0)
    B.rigid(im,(S/2,S/2),O,rot,k,dark,wx,wy)
    put(f'z_halat{i%3}',(330,60),0,.13,0,.985,z=.10)
    mw,cl_,my=[dict(Z0,**g)[q] for q in('mw','cl','my')];mx_=dict(Z0,**g).get('mx',0)
    if cl_>.12:                                                      # кривые клыки
        for j,(u,l,a) in enumerate(((-.78,.55,.18),(-.42,1.05,.06),(-.08,.6,-.05),(.28,.75,.08),(.62,1.1,-.12),(.88,.45,-.2))): put('zub',(44,8),mx_+u*mw*1.12,my*1.24+.035+abs(u)*.03,a+.05*math.sin(i*3+j),.30*l*min(1.25,.55+cl_*1.5),z=.8)
        for j,(u,l,a) in enumerate(((-.6,.7,.1),(-.1,.95,-.1),(.45,.8,.12))): put('zub',(44,8),mx_+u*mw*.95,my*1.24+cl_*1.02-abs(u)*cl_*.35+.03,math.pi+a,.28*l*min(1.25,.5+cl_*1.5),z=.8)
    if i==1: put('z_bint',(300,120),0,-.66,-.10,.98,z=.05)
    if i==0: put('z_ochki',(250,90),.02,-.17,.14,.88)
    if i==4: put('z_shpric',(300,63),.62,-.52,2.3+.04*math.sin(t*7),.66,z=0)
    for u,v,an,h,fl in hands: q=P(u,v);B.rigid(ZT[f'z_ruka{h}'],(60,120),q,(rot+an) if fl>0 else (rot-an+math.pi),k*.86,dark,1,1 if fl>0 else -1)
    # слюна и нить изо рта
    def f(c):
        z=k
        for j,(u,v,l) in enumerate(((-.10,.40,.34),(.12,.46,.22))):
            a=pp(u,v,.8);e=a+np.array([8*z*math.sin(t*4+j+i),(l+.06*math.sin(t*3+j*2+i))*r]);w=8*z;c.move_to(a[0]-w,a[1]);c.curve_to(a[0]-w*.3,a[1]+(e[1]-a[1])*.5,e[0]-w*.5,e[1]-w*2,e[0]-w*1.3,e[1]);c.arc_negative(e[0],e[1],w*1.3,math.pi,0);c.curve_to(e[0]+w*.5,e[1]-w*2,a[0]+w*.3,a[1]+(e[1]-a[1])*.5,a[0]+w,a[1]);c.close_path();c.set_source_rgb(.42*dark,.92*dark,.22*dark);c.fill_preserve();c.set_source_rgb(.07,.2,.05);c.set_line_width(3*z);c.stroke()
    B.draw(f)
if __name__=='__main__':
    import time
    B=Buf((1,0,0));t0=time.time();G=[dict(yaw=.0),dict(yaw=.3,cl=.42,px=.4),dict(yaw=-.3,cl=.24,mw=.36,D=.10),dict(U=.25,D=.22,ps=.035,cl=.50,lid=0),dict(yaw=.2,cl=.30,tilt=-.1)]
    for i in range(5): zombi(B,i,G[i],1.,210+375*i,880 if i%2 else 940,170,rot=(-.1,.1,-.15,.05,.12)[i],hands=[(.82,.42,-.5,0,1),(-.82,.46,-.5,1,-1)] if i!=3 else [(.86,.15,-1.0,0,1),(-.86,.15,-1.0,0,-1)])
    print(time.time()-t0);im=(B.B[...,:3]+(1-B.B[...,3:])*np.array([.25,.28,.33]))*255;cv2.imwrite('/tmp/zz.jpg',im[430:1080].astype(np.uint8)[...,::-1])
