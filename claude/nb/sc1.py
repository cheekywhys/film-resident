# sc1.py — сцена 1 «Колба». sc1.py s лист.jpg t… | r от до папка(полный путь)
import sys;ARGU=sys.argv[:];sys.argv=['x']
import os;os.chdir('/home/claude/nb')
from shariki import *
import core,film as FM
CH_=np.array(Image.open('/home/claude/nb/anim2/ch.png')).astype(np.float32)/255;CH_=(np.clip(juicy(np.clip(white(CH_[...,:3]),0,1)),0,1)*255+.5).astype(np.uint8)
HE={n:core.SHEET[n].copy() for n in('es','ar','isl')}
import mon as MO
from mon import *
import zombi as ZO,json,wave
s_=math.sin;W,H=1920,1080
for a,b in(('es','ezh'),('ar','azh'),('isl','ilh')): core.SHEET[b]=HE[a];FM.BR[b]=dict(ezh=(['#d8323a','#f0686a','#9a1a22'],('#5a3a1c','#b98a4a','#2a1a0c'),('#1f1826','#5d4a6a')),azh=(['#8ccbf0','#b5e0fa','#4f9fd0'],('#5a3a1c','#b98a4a','#2a1a0c'),('#1f1826','#5d4a6a')),ilh=(['#3f78c8','#7aa8e8','#1c4688'],('#3f8fd0','#a8e0ff','#1a4a78'),('#7a5a2a','#c8a060')))[b]
core.SHEET['shh']=CH_;core.SHEET['szh']=CH_.copy();FM.BR['shh']=(['#d8323a','#f0686a','#9a1a22'],('#5f8f6a','#b8e0b0','#254a2c'),('#d9d9de','#ffffff'));ZO.rot_sheet('szh',21);FM.BR['szh']=(['#7f9350','#a3b56e','#55662f'],('#e8c02a','#fff09a','#8a5a10'),('#c9c9c0','#f4f4ea'))
WHO=dict(es=('ezh','es',0),ar=('azh','ar',1),isl=('ilh','isl',2),ch=('shh','szh',0))
FCH='/home/claude/s1/fc/';os.makedirs(FCH,exist_ok=True);MH={}
QST={'yaw':.08,'pitch':.08,'roll':.08,'cl':.05,'mw':.04,'px':.2,'py':.2,'U':.03,'D':.03}
def qg(g): return {k:round(round(v/QST.get(k,.03))*QST.get(k,.03),3) if isinstance(v,(int,float)) else v for k,v in g.items()}
def hf(n,g,var):
    g=qg(g);key=hashlib.md5(js.dumps([n,sorted(g.items(),key=str),var]).encode()).hexdigest()
    if key not in MH:
        f=FCH+key+'.npy'
        if os.path.exists(f): a=np.load(f)
        else:
            FM._F.clear();im,R_,S_=sprite(n,g,var*8+3,False);im=im.copy();q=n in('es','ar','isl','szh')
            if q: c_=im[...,:3];mx_=c_.max(2,keepdims=True);sa=mx_-c_.min(2,keepdims=True);wq=np.clip((mx_-.62)/.2,0,1)*np.clip((.16-sa)/.08,0,1);im[...,:3]=c_*(1-wq)+c_*np.array([1.,.90,.34])*wq
            a=(np.clip(im,0,1)*255).astype(np.uint8);a=cv2.resize(a,None,fx=280/R_,fy=280/R_,interpolation=cv2.INTER_AREA) if abs(R_-280)>1 else a;np.save(f+f'.{os.getpid()}.npy',a);os.replace(f+f'.{os.getpid()}.npy',f)
        if len(MH)>90: MH.clear()
        MH[key]=PR.np.ascontiguousarray(a.astype(np.float32)/255)
    return MH[key]
_g=np.random.default_rng(8)
def nois(n,s,sd=0): g=np.random.default_rng(sd);a=cv2.GaussianBlur(cv2.resize(g.random((n//s+2,n//s+2)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC),(0,0),s*.35);return (a-a.min())/(a.max()-a.min())
NM={}
def imask(S,inf):                                                  # пятна гнили расползаются ото рта
    if S not in NM: yy,xx=np.mgrid[0:S,0:S].astype(np.float32);d=np.hypot((xx-S/2)/280,(yy-S/2-90)/280);NM[S]=np.clip(.62*d/1.3+.55*nois(S,46,3)+.18*nois(S,12,4)-.12,0,1.3)
    q=(inf*1.25-NM[S])/.05;return np.clip(q,0,1)[...,None],np.exp(-((q-.5)/.9)**2)[...,None]*(0<inf<1)
def tex(n,g,t,inf=0.):
    a,b,_=WHO[n];v=int(t*7)%2
    if inf<=0: q=hf(a,g,v)
    elif inf>=1: q=hf(b,g,v)
    else:
        q0,q1=hf(a,g,v),hf(b,g,v);m,e=imask(q0.shape[0],inf);q=q0*(1-m)+q1*m;q[...,:3]=np.minimum(q[...,:3]+e*q[...,3:]*np.array([.18,.75,.10],np.float32),q[...,3:])
    q=np.ascontiguousarray(q.astype(np.float32));return [q,cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
def clean(i):                                                      # халат без грязи
    a=np.array(Image.open(ZA%f'z_halat{i}')).astype(np.float32);c=a[...,:3];mx_,mn=c.max(2),c.min(2);h,w=mx_.shape;yy,xx=np.mgrid[0:h,0:w];sat=(mx_-mn)/np.maximum(mx_,1);g=(c[...,1]>c[...,2]*1.25)&(sat>.22)&~((c[...,0]>225)&(c[...,1]>150));g=cv2.dilate(g.astype(np.uint8),np.ones((5,5)))[...,None];wh=np.array([232,234,230])+(nois(max(h,w),24,i)[:h,:w,None]-.5)*22;a[...,:3]=np.where(g>0,wh,c);b=PR.prem(a.clip(0,255).astype(np.uint8));return [b,cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
HAL=[clean(i) for i in range(3)];GLV=[PR.prem(np.array(Image.open('/home/claude/nb/anim2/od_hvat.png')))];GLV.append(cv2.resize(GLV[0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def ochki(c,P,k,rot):                                              # целые круглые очки
    for u in(-.36,.36): x,y=P(u,-.17);c.arc(x,y,.31*k,0,7);c.set_source_rgba(.75,.95,1,.13);c.fill_preserve();c.set_source_rgb(.12,.10,.16);c.set_line_width(.045*k);c.stroke();c.move_to(x-.16*k,y+.02*k);c.line_to(x-.02*k,y-.17*k);c.set_source_rgba(1,1,1,.65);c.set_line_width(.035*k);c.stroke()
    a,b=P(-.06,-.20),P(.06,-.20);c.move_to(*a);c.line_to(*b);c.set_source_rgb(.12,.10,.16);c.set_line_width(.045*k);c.stroke()
def kon(c,x,y,k,an=0.):                                            # золотой шахматный конь на цепочке
    c.save();c.translate(x,y);c.rotate(an);c.scale(k,k);c.move_to(-.45,1);c.line_to(.5,1);c.line_to(.42,.72);c.curve_to(.5,.2,.62,-.5,.05,-.95);c.line_to(-.02,-1.15);c.line_to(-.18,-.92);c.curve_to(-.45,-.8,-.55,-.5,-.85,-.22);c.line_to(-.72,.02);c.line_to(-.45,-.05);c.curve_to(-.2,-.1,-.12,-.12,-.1,-.05);c.curve_to(-.15,.3,-.5,.4,-.4,.72);c.close_path();c.set_source_rgb(.98,.74,.20);c.fill_preserve();c.set_source_rgb(.25,.12,.03);c.set_line_width(.13);c.set_line_join(1);c.stroke();c.arc(-.18,-.52,.08,0,7);c.fill();c.move_to(.28,.5);c.curve_to(.36,.1,.36,-.3,.12,-.7);c.set_source_rgb(1,.93,.55);c.set_line_width(.09);c.stroke();c.restore()
def sci(B,n,g,t,x,y,r,rot=0.,sq=0.,inf=0.,hands=(),zh=(),kn=0):
    """учёный: hands — белые перчатки (u,v,угол,размер,отраж), zh — зелёные лапы"""
    im=tex(n,g,t,inf);S=im[0].shape[0];wy=1-sq;wx=1/max(.45,wy)**.6;k=r/280.;O=np.array([x,y-r*wy]);P=lambda u,v:O+Rt((u*r*wx,v*r*wy),rot);yw,pi=g.get('yaw',0),g.get('pitch',0)
    pp=lambda u,v,z=.0:P(u*math.cos(yw)+z*s_(yw),v+z*s_(pi)*.6);put=lambda T,piv,u,v,an=0.,s=1.,fl=1,z=.6:B.rigid(T,piv,pp(u,v,z),rot+an,k*s,1.,wx*fl,wy)
    if n=='ch': put(BT['z_volosy'],(450,610),0,0,.03*s_(t*5),1.0,z=0)
    B.rigid(im,(S/2,S/2),O,rot,k,1.,wx,wy);hi=WHO[n][2];put(ZO.ZT[f'z_halat{hi}'] if inf>.6 else HAL[hi],(330,60),0,.13,0,.985,z=.10)
    if inf>.5:
        q=ss(inf,.5,1.);mw,cl_,my=[g.get(a,b) for a,b in(('mw',.2),('cl',.1),('my',.2))]
        for j,(u,l,a) in enumerate(((-.78,.55,.18),(-.42,1.05,.06),(-.08,.6,-.05),(.28,.75,.08),(.62,1.1,-.12),(.88,.45,-.2))): put(ZO.ZT['zub'],(44,8),u*mw*1.12,my*1.24+.035+abs(u)*.03,a,.30*l*q*min(1.25,.55+cl_*1.5),z=.8)
        for j,(u,l,a) in enumerate(((-.6,.7,.1),(-.1,.95,-.1),(.45,.8,.12))): put(ZO.ZT['zub'],(44,8),u*mw*.95,my*1.24+cl_*1.02-abs(u)*cl_*.35+.03,math.pi+a,.28*l*q*min(1.25,.5+cl_*1.5),z=.8)
    if n in('es','ch'): B.draw(lambda c:ochki(c,lambda u,v:pp(u,v,.55),r,rot)) if inf<.8 else put(BT['z_ochki'],(250,90),.02,-.17,.1,.88)
    if kn:
        def ce(c): a,b,m=pp(-.40,.50,.7),pp(.40,.50,.7),pp(.02+.05*s_(t*4),.74,.8);c.move_to(*a);c.curve_to(*(a+(0,.12*r)),*(m-(.1*r,.02*r)),*m);c.curve_to(*(m+(.1*r,-.02*r)),*(b+(0,.12*r)),*b);c.set_source_rgb(.85,.62,.16);c.set_line_width(.022*r);c.stroke();kon(c,m[0],m[1]+.13*r,.13*r,.18*s_(t*4))
        B.draw(ce)
    for u,v,an,q,fl in hands: X=P(u,v);B.rigid(GLV,(110,110),X,rot+an,k*q,1.,fl,1)
    for u,v,an,h,fl in zh: X=P(u,v);B.rigid(ZO.ZT[f'z_ruka{h}'],(60,120),X,(rot+an) if fl>0 else (rot-an+math.pi),k*.86,1.,1,1 if fl>0 else -1)
    return P
# ---------- речь
V={}
for l in json.load(open('/home/claude/s1/v/lines.json',encoding='utf8'))['lines']:
    if l['ch']!=1: continue
    w_=wave.open('/home/claude/s1/v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));V[l['n']]=np.clip(np.convolve(e_,[.25,.5,.25],'same')/(np.percentile(e_,92)+1e-6),0,1)
AT={12:4.95,13:6.55,14:9.45,15:13.45,16:16.55,17:26.15,18:33.2}
def tk(g,n,t,amp=.34,mw=0.):
    g=dict(g);i=(t-AT[n])*30
    if 0<=i<len(V[n])-1: e=V[n][int(i)]*(1-i%1)+V[n][int(i)+1]*(i%1);g['cl']=.05+amp*float(e);g['mc']=g.get('mc',0)*.4;g['mw']=max(.17,g.get('mw',.2)*.9)+mw+.05*float(e);g['my']=.27;g['te']=.06;g['to']=.4
    return g
A=lambda b=CALM,**k:dict(b,**k)
def bl(g,t,sd=0): return dict(g,lid=1.,U=g['U']*.25,D=g['D']*.4) if (t*.42+sd)%1<.045 else g
HOLD=dict(CALM,U=.29,D=.27,ps=.06,by=-.44,bt=-.10,cl=0,mw=.09,mc=-.02,my=.26)
# ---------- место
ld=lambda n:np.array(Image.open('/home/claude/z/re/'+n).convert('RGB').resize((W,H))).astype(np.float32)
_ex=lambda a,b:a if os.path.exists('/home/claude/z/re/'+a) else b
POL,STOL=ld(_ex('lab_c2.png','../../ud/lab2.png')),ld(_ex('lab_c1.png','../../ud/lab1.png'));GY=1.0
def grade(f,al,t,li=1.):                                            # тревога: красный свет ходит по комнате
    p=.5+.5*s_(t*6.3);x=960+900*s_(t*3.1);sp=np.exp(-((XX-x)/420)**2)[...,None];r=f*np.array([.98,.40,.38])*(.52+.10*p)+np.array([42,3,2])*(.5+.6*p)+sp*np.array([85,8,4])*(.35+f/255);return ((f*(1-al)+r*al)*li).astype(np.float32)
DV=(770,1150,267,738)
def shutter(f,u,al):                                               # стальная ставня падает на дверь
    if u<=0: return f
    B=Buf((1,0,0));x0,x1,y0,y1=DV;yb=y0+(y1-y0)*u
    def fn(c):
        c.rectangle(x0-8,y0,x1-x0+16,yb-y0);c.clip();n=9;h=(y1-y0)/n
        for i in range(n+1): y=yb-h*(i+1);g=cairo.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,.44,.47,.51);g.add_color_stop_rgb(.8,.24,.26,.30);g.add_color_stop_rgb(1,.08,.09,.11);c.rectangle(x0-8,y,x1-x0+16,h);c.set_source(g);c.fill()
        for i in range(12): c.move_to(x0-8+i*36,yb);c.line_to(x0+10+i*36,yb);c.line_to(x0-8+i*36+36,yb-34);c.line_to(x0-26+i*36+36,yb-34);c.close_path();c.set_source_rgb(.95,.68,.05);c.fill()
        c.reset_clip()
    B.draw(fn);k=np.array([1.,1-.55*al,1-.55*al])*(1-.35*al);return f*(1-B.B[...,3:])+B.B[...,:3]*255*k
def til(n,m,sd):                                                    # шум без швов
    g=np.random.default_rng(sd).random((m,m)).astype(np.float32);a=cv2.resize(np.tile(g,(3,3)),(3*n,3*n),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),n/m*.35)[n:2*n,n:2*n];return (a-a.min())/(a.max()-a.min())
N1,N2=til(1024,7,11),til(1024,16,12)
POLS=shutter(POL.copy(),1.,0.)
def fog(f,m,t,k=1.,al=0.,sc=1.,bi=0.):                                   # зелёный туман: два слоя шума ползут навстречу
    M=lambda dx,dy,s:np.float32([[1/s,0,dx],[0,1.7/s,dy]]);h2,w2=H//2,W//2
    a=cv2.warpAffine(N1,M(t*40,t*13,2.*sc),(w2,h2),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP);b=cv2.warpAffine(N2,M(300-t*62,t*22,1.7*sc),(w2,h2),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP)
    q=cv2.resize(np.clip((a*.75+b*.55-.38+bi)*2.1,0,1),(W,H))*np.clip(m,0,1);q=np.clip(q*k,0,.93)[...,None];col=np.array([92,214,62])*(1-.25*al)+np.array([40,-60,-20])*al;return f*(1-q)+q*(col*(.75+.45*cv2.resize(a,(W,H))[...,None]))
def luzha(c,x,y,a,t):
    if a<=2: return
    for q,cl_ in((1.,(.05,.30,.05)),(.95,(.22,.86,.16)),(.62,(.50,1,.36))): c.save();c.translate(x,y);c.scale(1,.24);c.new_path();[c.line_to(a*q*(1+.12*s_(4*w+1)+.09*s_(9*w)+.015*s_(t*5+3*w))*math.cos(w),a*q*(1+.12*s_(4*w+1)+.09*s_(9*w)+.015*s_(t*5+3*w))*s_(w)) for w in np.linspace(0,6.283,70)];c.close_path();c.restore();c.set_source_rgb(*cl_);c.fill()
    for j in range(7): u=(t*.7+j*.37)%1;c.arc(x+a*.7*s_(j*2.3),y+a*.13*math.cos(j*3.1),(4+12*u)*(u<.93),0,7);c.set_source_rgba(.8,1,.6,1-u*.6);c.fill()
def osk(c,x,y,sd=3,n=16,k=1.):
    g=np.random.default_rng(sd)
    for _ in range(n): a=g.uniform(0,6.28);d=g.uniform(60,260)*k;X,Y=x+d*math.cos(a),y+d*.24*s_(a);m=g.uniform(8,26)*k;c.move_to(X,Y-m*.7);c.line_to(X+m,Y);c.line_to(X-m*.6,Y+m*.3);c.close_path();c.set_source_rgba(.80,.97,.93,.75);c.fill_preserve();c.set_source_rgb(.25,.45,.42);c.set_line_width(2);c.stroke()
def kolba(c,x,y,k,an,t,lv=.60):                                     # колба: стекло, жижа плещется
    def body(e=0): c.new_path();c.move_to(-.20-e,-1.15);c.line_to(-.20-e,-.42);c.curve_to(-.24-e,-.2,-.86-e,.62,-.88-e,.80);c.curve_to(-.9-e,1.02+e,-.7,1.05+e,-.6,1.05+e);c.line_to(.6,1.05+e);c.curve_to(.7,1.05+e,.9+e,1.02+e,.88+e,.80);c.curve_to(.86+e,.62,.24+e,-.2,.20+e,-.42);c.line_to(.20+e,-1.15);c.close_path()
    c.save();c.translate(x,y);c.rotate(an);c.scale(k,k)
    for q,a in((.35,.06),(.18,.10)): body(q*.5);c.set_source_rgba(.4,1,.3,a);c.set_line_width(q);c.stroke()
    body();c.set_source_rgba(.78,.97,.92,.30);c.fill();body();c.save();c.clip();c.rotate(-an*.82);yy=1.05-1.6*lv;c.new_path();c.move_to(-3,3)
    for i in range(41): u=-1.6+3.2*i/40;c.line_to(u,yy+.10*s_(u*4+t*7)+.05*s_(u*9-t*11))
    c.line_to(3,3);c.close_path();g=cairo.LinearGradient(0,yy,0,1.2);g.add_color_stop_rgb(0,.55,1,.35);g.add_color_stop_rgb(.35,.20,.88,.14);g.add_color_stop_rgb(1,.05,.50,.06);c.set_source(g);c.fill()
    for j in range(12): u=(t*.55+j*.19)%1;c.arc(.62*s_(j*2.4),1.0-u*(1.0-yy)*.95,.03+.05*((j*3)%4)/4,0,7);c.set_source_rgba(.85,1,.6,.85);c.fill()
    c.restore();body();c.set_source_rgb(.10,.20,.22);c.set_line_width(.075);c.set_line_join(1);c.stroke();c.save();c.scale(1,.35);c.arc(0,-1.17/.35,.25,0,7);c.restore();c.set_source_rgba(.85,1,.97,.9);c.fill_preserve();c.set_source_rgb(.10,.20,.22);c.set_line_width(.07);c.stroke()
    c.move_to(-.60,.72);c.curve_to(-.5,.45,-.25,.05,-.12,-.35);c.set_source_rgba(1,1,1,.85);c.set_line_width(.10);c.set_line_cap(1);c.stroke();c.arc(.52,.78,.07,0,7);c.set_source_rgba(1,1,1,.7);c.fill();c.restore()
over=lambda f,fn:(lambda B:(B.draw(fn),f*(1-B.B[...,3:])+B.B[...,:3]*255)[1])(Buf((1,0,0)))
cz=lambda f,z,cx,cy,dx=0.,dy=0.:(lambda hw,hh:cv2.warpAffine(f,np.float32([[z,0,960-min(max(cx+dx,hw),W-hw)*z],[0,z,540-min(max(cy+dy,hh),H-hh)*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))(960/z,540/z)
def soft(f,s): return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//3,H//3),interpolation=cv2.INTER_AREA),(0,0),s/3),(W,H))
shk=lambda t,t0,a,k=7:(lambda d:(a*math.exp(-d*k)*s_(d*90),a*math.exp(-d*k)*s_(d*113+1)) if d>0 else (0,0))(t-t0)
def comp1(f,B,al,off=10,dk=1.): return MO.comp(f,B,(np.array([120,150,165])*(1-al)+np.array([225,42,26])*al),1.,off,tuple(np.array([1.,1.,1.])*(1-al)+np.array([1.04,.80,.79])*al),dk)
def put_(f,al,t,L,dk=1.,gr=.20):
    for q in L:
        n,g,x,y,r=q[:5];kw=q[5] if len(q)>5 else {};h=kw.pop('h',0) if kw else 0;B=Buf((1,0,0));f=MO.shad(f,[(x,y,r*1.0,r*.18,.5)]);sci(B,n,g,t,x,y-h,r,**kw);f=MO.refl(f,B.B,y,gr);f=comp1(f,B.B,al,max(4,int(r*.045)),dk)
    return f
# ---------- планы
C=(2.35,3.30,9.25,11.55,16.25,21.65,25.35,29.75,39.4,46.2)
def p1(t):                                                          # колба падает, перчатка уходит
    u=t/2.35;f=np.clip(STOL*1.22+6,0,255);cam_=mx(0,330,ss(u,.10,1.));f=cz(f,1.42,mx(1130,1010,ss(u,0,1)),mx(560,760,u));f=soft(f,mx(3,9,ss(u,.2,.8)))
    x,yy=mx(860,930,u),mx(470,610,u)+30*s_(u*3.1);B=Buf((1,0,0));gx=ss(u,.03,.55);gB=Buf((1,0,0));B.draw(lambda c:kolba(c,x,yy,mx(235,262,u),mx(-.42,2.05,u**1.15),t))
    gB.draw(lambda c:(c.save(),c.translate(mx(1130,1560,gx),mx(150,-190,gx)),c.rotate(mx(.55,.2,gx)),c.move_to(-95,-60),c.line_to(-130,-600),c.line_to(130,-600),c.line_to(95,-60),c.close_path(),c.set_source_rgb(.09,.10,.13),c.fill(),c.rectangle(-104,-96,208,44),c.set_source_rgb(.94,.94,.95),c.fill(),c.restore()));gB.rigid(GLV,(110,60),(mx(1130,1560,gx),mx(150,-190,gx)),mx(.55,.2,gx),1.75);gb=cv2.GaussianBlur(gB.B,(0,0),1+7*gx);f=comp1(f,gb,0,12)
    G=np.exp(-((XX-x)**2+(YY-yy)**2)/(2*330.**2))[...,None];f=f*(1-.35*(1-G))+G*np.array([26,92,18])*.8;f=comp1(f,B.B,0,10)
    def dr(c):
        for j in range(9): q=max(0,u-.12*j/2);a=j*1.9;c.arc(x+(60+430*q)*math.cos(a)*(q>0),yy-150*q+(40+360*q)*s_(a),13*(1-.4*q)*(q>0)*(1+(j%3)*.4),0,7);c.set_source_rgb(.30,.93,.20);c.fill()
    return over(f,dr)
_sh=np.random.default_rng(4);SHR=[(_sh.uniform(0,6.28),_sh.uniform(.35,1.),_sh.uniform(18,70),_sh.uniform(-9,9),_sh.uniform(0,6)) for _ in range(44)]
def p2(t):                                                          # удар о пол, осколки в камеру
    u=t-2.35;h=.20;f=cz(POL.copy(),1.35,960,860);X,Y=960,800;d=u-h
    if d<0: B=Buf((1,0,0));f=MO.shad(f,[(X,Y,190,36,.55*u/h)]);B.draw(lambda c:kolba(c,X,mx(-260,Y-170,u/h),225,mx(2.1,2.75,u/h),t));f=comp1(f,B.B,0,10)
    else:
        f=over(f,lambda c:(luzha(c,X,Y,430*ss(d,0,.45)**.6,t),osk(c,X,Y,5,18,1.2)))
        def ex(c):
            for a,v,m,w,p in SHR:                                   # брызги
                vx,vy=math.cos(a)*980*v,-abs(s_(a))*1500*v-220;q=d*1.0;x,y=X+vx*q,Y+vy*q+2300*q*q
                if y<Y+40: c.save();c.translate(x,y);c.rotate(math.atan2(vy+4600*q,vx)-1.57);c.scale(1,1.7);c.arc(0,0,m*.42*(1-.5*q),0,7);c.restore();c.set_source_rgb(.32,.93,.20);c.fill_preserve();c.set_source_rgb(.08,.42,.08);c.set_line_width(3);c.stroke()
            for a,v,m,w,p in SHR[:26]:                              # стекло летит на зрителя
                z=1+d*5.2*v;x,y=X+math.cos(a)*230*z*v*1.5*(d*3+.15),Y-170+s_(a)*190*z*v*1.5*(d*3+.15)-120*d;k=m*z*.62;c.save();c.translate(x,y);c.rotate(p+w*d);c.move_to(0,-k);c.line_to(k*.8,k*.35);c.line_to(-k*.5,k*.7);c.close_path();c.set_source_rgba(.80,.98,.94,.62);c.fill_preserve();c.set_source_rgba(1,1,1,.95);c.set_line_width(3+z*.6);c.stroke();c.move_to(-k*.1,-k*.5);c.line_to(k*.25,k*.2);c.set_source_rgba(1,1,1,.9);c.set_line_width(4);c.stroke();c.restore()
        f=over(f,ex);f=f+np.array([70,190,50])*max(0,1-d/.13)*1.1
    return cz(f,1.02+.05*max(0,d),960,560,*shk(t,2.55,30))
def p3(t):                                                          # тишина, четверо смотрят на лужу
    u=t-3.30;f=POL.copy();a=ss(u,.3,5.5);f=over(f,lambda c:(luzha(c,960,985,235,t),osk(c,960,985,5,16,.95)));hd=ss(t,5.55,5.85);r=205;Lk=lambda x:dict(px=.55*np.sign(960-x),py=.95,pitch=.10,yaw=.22*np.sign(960-x)) if t<6.35 else {}
    sw=lambda i:.012*(1+s_(t*3+i));ar=ss(t,6.35,6.55);see=ss(t,7.7,7.95)
    is_=tk(A(WIDE,U=.27,D=.24,by=-.40,**Lk(620)),12,t,.42,.06) if t<6.05 else A(HOLD,px=mx(0,.9,see),yaw=mx(0,.25,see),mw=.08+.01*s_(t*20))
    G=dict(ch=A(WORRY,cl=.05,U=.24,**Lk(260)) if t<5.6 else A(HOLD,px=mx(.1,.95,see),yaw=mx(.1,.35,see)),isl=is_,ar=A(WORRY,U=.25,cl=.03,**Lk(1290)) if t<6.35 else tk(A(WORRY,U=.26,D=.22,px=mx(-.8,0,ss(t,7.5,7.8)),py=0,by=-.42,bt=-.18),13,t,.26),es=A(SCARE,U=.26,D=.23,cl=.12,**Lk(1640)) if t<5.6 else A(HOLD,px=mx(0,-.95,see),yaw=mx(-.1,-.35,see),U=.31))
    hh=lambda x:[(-.52,.62-.30*hd,-.35+.9*hd,.86,1),(.52,.62-.30*hd,.35-.9*hd,.86,-1)]
    L=[('isl',G['isl'],640,870,170,dict(sq=sw(1),rot=-.02,hands=[(-.95,.35,-.5,.8,1),(.95,.05,.8,.8,-1)] if t<6.0 else [])),('ar',G['ar'],1285,870,170,dict(sq=sw(2)+.05*ar)),('ch',G['ch'],270,1010,235,dict(sq=sw(3),kn=1)),('es',G['es'],1655+215*ss(t,6.35,6.7)*(1-ss(t,8.35,8.6)),1010,235,dict(sq=sw(4),rot=.015*s_(t*30)))]
    f=put_(f,0,t,L[:2]);m=np.exp(-((XX-960)/mx(200,1050,a))**2-((YY-mx(960,900,a))/mx(60,210,a))**2);f=fog(f,m*1.5,t,mx(.35,1.,a)*mx(1,.42,ss(t,6.35,6.6)*(1-ss(t,8.3,8.6))));f=put_(f,0,t,L[2:]);f=fog(f,np.exp(-((XX-960)/mx(200,1200,a))**2-((YY-1060)/mx(40,120,a))**2)*1.2,t+9,a*.9)
    z=mx(1.0,1.10,ss(u,0,2.4));cx,cy=960,560
    if t>6.35: q=ss(t,6.35,6.7);z=mx(z,1.85,q);cx,cy=mx(960,1270,q),mx(560,745,q)
    if t>8.35: q=ss(t,8.35,8.6);z,cx,cy=mx(z,1.0,q),mx(cx,960,q),mx(cy,560,q)
    return cz(f,z,cx,cy)
def p4(t):                                                          # сирена, ставни падают
    u=t-9.25;al=ss(u,0,.12);f=grade(POL.copy(),al,t);f=over(f,lambda c:(luzha(c,960,985,235,t),osk(c,960,985,5,16,.95)))
    j=lambda i:abs(s_(t*13+i))*22;L=[('isl',A(SCARE,yaw=.4,px=.9,cl=.25+.1*s_(t*9),U=.28),640,870,170,dict(h=j(1),rot=.05*s_(t*13))),('ar',A(WORRY,U=.27,yaw=-.3,px=-.9,cl=.08),1285,870,170,dict(h=j(2)*.3)),('es',A(SCARE,yaw=-.45,px=-.95,cl=.34,U=.29),1655,1010,235,dict(h=j(3),rot=-.05*s_(t*13)))];x=mx(270,860,ss(u,1.1,2.2));y=mx(1010,850,ss(u,1.1,2.2));rr=mx(235,165,ss(u,1.1,2.2));L.insert(2,('ch',A(SCARE,yaw=.5,px=.95,cl=.3,U=.27),x,y,rr,dict(h=abs(s_(t*15))*40*(u>1.1),rot=.10*(u>1.1))))
    f=put_(f,al,t,L);f=fog(f,np.exp(-((XX-960)/1150)**2-((YY-1000)/190)**2)*1.35,t,1.,al);f=f*(1+.6*max(0,1-abs(u-.05)/.06));return cz(f,mx(1.0,1.20,ss(u,.55,2.3)),960,mx(560,520,u/2.3),*shk(t,10.27,26))
def p5(t):                                                          # из коридора: Швейцария бьёт в стекло, мимо уходит тень
    u=t-11.55;f=grade(soft(POL[:,::-1].copy(),34),1.,t,.85);f=fog(f,np.exp(-((YY-980)/300)**2)*1.2,t,.9,1.);hit=[1.35,1.62,1.95,2.3,2.62,3.0,3.35,3.7,4.05];k=max([0]+[math.exp(-(u-h)*11) for h in hit if u>=h]);i=sum(u>=h for h in hit);sd=1 if i%2 else -1
    g=tk(A(SCARE,U=.28,D=.24,by=-.40,bt=-.14,cl=.10+.05*s_(t*7),px=mx(-.9,.85,ss(u,.25,1.6)) if u<1.9 else .85,yaw=.06*s_(t*3)),15,t,.46,.08);x,y,r=930,1040,300;B=Buf((1,0,0))
    sci(B,'ch',g,t,x,y-14*k,r*(1+.03*k),rot=.03*s_(t*5)+.03*sd*k,sq=.03*k,kn=1,hands=[(-.98,-.15-.10*(sd<0)*k,-.3,1.05*(1+.20*k*(sd<0)),1),(.98,-.15-.10*(sd>0)*k,.3,1.05*(1+.20*k*(sd>0)),-1)]);f=comp1(f,B.B,1.,13)
    def st(c):                                                      # стекло и рама
        for a,w in((-200,120),(80,44),(1050,170),(1330,50)): c.move_to(a+u*14,1080);c.line_to(a+w+u*14,1080);c.line_to(a+w+520+u*14,0);c.line_to(a+520+u*14,0);c.close_path();c.set_source_rgba(.75,.92,1,.085);c.fill()
        for i_ in range(i):                                         # трещинки там, где бил
            X,Y=(630 if i_%2 else 1230)+30*s_(i_*3),690+36*math.cos(i_*2)
            if i_>2:
                for q in range(7): a=q*.9+i_;c.move_to(X,Y);c.line_to(X+48*math.cos(a),Y+48*s_(a));c.line_to(X+92*math.cos(a+.2),Y+92*s_(a+.2));c.set_source_rgba(1,1,1,.42);c.set_line_width(2.5);c.stroke()
        for X,w in((0,120),(1800,120)): g_=cairo.LinearGradient(X,0,X+w,0);g_.add_color_stop_rgb(0,.10,.11,.14);g_.add_color_stop_rgb(.5,.42,.45,.50);g_.add_color_stop_rgb(1,.12,.13,.16);c.rectangle(X,0,w,1080);c.set_source(g_);c.fill()
        c.rectangle(0,0,1920,70);c.set_source_rgb(.16,.17,.20);c.fill()
    f=over(f,st);q=ss(u,.0,1.75);X=mx(150,2500,q)
    if X<2450:                                                      # предатель: только тень, перчатка и чашка
        T_=Buf((1,0,0));yb=1290+16*s_(u*13);T_.draw(lambda c:(c.arc(X,yb-420,430,0,7),c.set_source_rgb(.015,.015,.025),c.fill()));T_.rigid(GLV,(110,110),(X+330,yb-560),.35,1.9)
        T_.draw(lambda c:(c.save(),c.translate(X+400,yb-680),c.rotate(.06*s_(u*9)),c.scale(1.5,1.5),c.move_to(-70,-55),c.curve_to(-66,10,-40,38,0,40),c.curve_to(40,38,66,10,70,-55),c.close_path(),c.set_source_rgb(.97,.96,.93),c.fill(),c.arc(78,-18,24,-1.4,1.7),c.set_source_rgb(.97,.96,.93),c.set_line_width(12),c.stroke(),c.save(),c.translate(0,-55),c.scale(1,.22),c.arc(0,0,70,0,7),c.restore(),c.set_source_rgb(.42,.17,.05),c.fill_preserve(),c.set_source_rgb(.95,.74,.25),c.set_line_width(5),c.stroke(),c.restore()))
        b=cv2.resize(cv2.GaussianBlur(cv2.resize(T_.B,(W//3,H//3),interpolation=cv2.INTER_AREA),(0,0),3.0),(W,H));f=f*(1-b[...,3:])+b[...,:3]*255*np.array([1,.86,.84])
    f=cz(f,mx(1.03,1.14,ss(u,1.6,4.2)),950,570,10*k*sd,8*k);q=ss(u,4.02,4.26)**2
    if q>0:                                                         # ставня падает перед самым стеклом
        yb=1080*q
        def sv(c):
            h=155
            for i in range(8): y=yb-h*(i+1);g_=cairo.LinearGradient(0,y,0,y+h);g_.add_color_stop_rgb(0,.50,.40,.41);g_.add_color_stop_rgb(.8,.27,.19,.20);g_.add_color_stop_rgb(1,.07,.05,.06);c.rectangle(0,y,1920,h);c.set_source(g_);c.fill();[(c.arc(120+X*420,y+h*.45,11,0,7),c.set_source_rgb(.62,.48,.46),c.fill()) for X in range(5)]
            c.rectangle(0,yb-95,1920,95);c.set_source_rgb(.10,.08,.08);c.fill()
            for i in range(14): X=-40+i*150;c.move_to(X,yb-8);c.line_to(X+75,yb-8);c.line_to(X+150,yb-87);c.line_to(X+75,yb-87);c.close_path();c.set_source_rgb(.92,.60,.06);c.fill()
        f=over(f,sv)
    return cz(f,1.03,960,540,*shk(t,15.81,34))
def p6(t):                                                          # Аргентина: «я в порядке…» и бросок
    u=t-16.25;inf=ss(t,17.6,20.7)*1.0;tw=ss(t,18.3,20.4);jp=ss(t,20.95,21.6)**1.6;f=grade(cz(soft(POLS,8),1.5,1100,520),1.,t,.9);f=fog(f,np.exp(-((YY-1000)/330)**2)*1.3,t,.9,1.)
    j=tw*(s_(t*47)*.6+s_(t*71)*.4);g=tk(A(GRIN,U=mx(.24,.30,tw),D=mx(.17,.27,tw),ps=mx(.085,.04,tw),by=-.42,bt=mx(-.14,.16,tw),mw=.27,mc=.12,px=mx(-.5,0,ss(u,.3,.9))+.6*j,yaw=.12*s_(t*2)+.25*j,roll=.10*j),16,t,mx(.24,.44,tw),.05) if t<20.85 else A(SCARE,U=.24,D=.21,ps=.032,lid=0,cl=mx(.38,.56,jp),mw=mx(.30,.38,jp),my=.20,by=-.25,bt=.25,yaw=0,roll=0)
    x,y,r=mx(960,960,jp)+14*j,mx(1010,1330,jp),285*(1+2.0*jp);B=Buf((1,0,0));zz=[(.92,.10-.3*jp,-.8,0,1),(-.92,.10-.3*jp,-.8,1,-1)] if t>20.5 else [];hs=[] if t>20.5 else [(-.60,.60,-.3+.4*j,.95,1),(.98,.05+.06*j,.5+.5*j,.95,-1)]
    f=MO.shad(f,[(x,min(y,1050),r,r*.18,.5)]);sci(B,'ar',g,t,x,y,r,rot=.06*s_(t*2.2)*(1-tw)+.10*j,sq=.04+.05*abs(j)+.14*ss(t,20.7,20.95)*(1-jp),inf=inf,hands=hs,zh=zz);f=comp1(f,B.B,1.,13);
    if 0<inf<1: G=np.exp(-((XX-x)**2+(YY-y+r)**2)/(2*360.**2))[...,None];f+=G*np.array([14,70,10])*(.6+.4*s_(t*9))
    z=mx(1.02,1.22,ss(t,17.4,20.6));return cz(f,z,960,mx(600,650,tw),7*j,7*nz(t*2,5)*tw)*(1-ss(t,21.55,21.65))
def p7(t):                                                          # Исландия под столом, туман затекает
    u=t-21.65;f=grade(cz(POLS,1.9,960,900),1.,t,.62);f=soft(f,4);a=ss(u,.35,2.5);inf=ss(u,2.35,3.4);j=.6*s_(t*39)+.4*s_(t*53)
    g=A(SCARE,U=.29,D=.27,ps=.045,cl=0 if u<2.6 else .26,mw=.10 if u<2.6 else .26,px=mx(.9,-.95,ss(u,.35,.7)),yaw=mx(.25,-.28,ss(u,.35,.7)),by=-.46,bt=-.14);cv=1-ss(u,2.3,2.6)
    x,y,r=1000,985,265;B=Buf((1,0,0));f=MO.shad(f,[(x,y,r,r*.18,.6)]);sci(B,'isl',g,t,x+5*j,y,r,rot=.02*j,sq=.15,inf=inf,hands=[(-.22,.50,.5,1.0,1),(.24,.52,-.5,1.0,-1)] if cv>.5 else [],zh=[] if cv>.5 else [(.8,.35,-.5,1,1),(-.8,.35,-.5,0,-1)]);f=comp1(f,B.B,1.,12,.92)
    def st(c):                                                      # крышка стола сверху и ножки
        g_=cairo.LinearGradient(0,150,0,330);g_.add_color_stop_rgb(0,.05,.03,.04);g_.add_color_stop_rgb(1,.17,.07,.08);c.rectangle(0,0,1920,330);c.set_source(g_);c.fill();c.rectangle(0,300,1920,34);c.set_source_rgb(.36,.16,.16);c.fill();c.rectangle(0,300,1920,8);c.set_source_rgb(.62,.24,.22);c.fill()
        for X in(130,1640): g_=cairo.LinearGradient(X,0,X+150,0);g_.add_color_stop_rgb(0,.07,.04,.05);g_.add_color_stop_rgb(.4,.34,.15,.16);g_.add_color_stop_rgb(1,.06,.03,.04);c.rectangle(X,330,150,750);c.set_source(g_);c.fill()
    f=over(f,st);xm=mx(-420,1900,a);m=1/(1+np.exp((XX-xm-120*np.sin(YY/90+t*2))/110))*np.clip((YY-330)/330,0,1);f=fog(f,m*1.6,t*1.6,mx(1.05,.62,ss(u,2.75,3.5)),.35,.8,.30*a)
    if inf>.35:                                                     # из тумана светят жёлтые глаза
        O=[(x-.42*r,y-r*.93),(x+.30*r,y-r*.93)];G=sum(np.exp(-((XX-X)**2+(YY-Y)**2)/(2*46.**2)) for X,Y in O)[...,None];f+=G*np.array([120,86,10])*ss(inf,.35,.9)
    return cz(f,mx(1.03,1.18,ss(u,.2,3.6)),980,mx(620,690,a),4*nz(t*2,2),4*nz(t*2,7))
def p8(t):                                                          # Испания пятится, сзади двое, утащили
    u=t-25.35;f=grade(cz(POLS,1.22,960,600),1.,t,.85);f=fog(f,np.exp(-((YY-960)/260)**2)*1.35,t,1.,1.);ap=ss(u,.9,2.6);gr=ss(u,3.05,3.25);dr=ss(u,3.35,4.2)**1.5;j=s_(t*41)*.5
    zg=lambda i:dict(U=.20,D=.17,ps=.045,lid=.55,by=-.28,bt=.18,mw=.30,cl=.24+.14*s_(t*5+i*2),my=.20,mc=-.05,px=.1,yaw=.1*s_(t*2+i));L=[]
    for i,(n,x0,x1) in enumerate((('ar',420,690),('isl',1510,1235))): x=mx(x0,x1,ap)+20*s_(t*4+i*2);L.append((n,dict(CALM,**zg(i)),mx(x,x*.55+960*.45,dr),mx(905,960,ap)-70*dr,mx(165,215,ap)*(1-.25*dr),dict(inf=1.,rot=.14*s_(t*3.3+i*2),h=abs(s_(t*4+i))*14,zh=[(.8,.10-.5*ap,-.9-.2*s_(t*4),0,1),(-.8,.10-.5*ap,-.9+.2*s_(t*4),1,-1)] if gr<=0 else [])))
    f=put_(f,1.,t,L,mx(.55,.95,ap));r=mx(275,255,u/3)*(1-.35*dr);x=960+6*j*(u>.8);y=mx(1045,1010,ss(u,0,2.5))-110*dr
    g=tk(A(SCARE,U=.28,D=.25,by=-.44,bt=-.13,px=.75 if u<2.9 else 0,py=.55 if u<2.9 else 0,yaw=.18 if u<2.9 else 0),17,t,.24) if u<3.05 else A(SCARE,U=.33,D=.31,ps=.035,cl=.44,mw=.24,my=.27,by=-.5)
    f=put_(f,1.,t,[('es',g,x,y,r,dict(rot=.025*j-.25*dr*s_(t*20)*.4,h=6*abs(s_(t*17))*(u<3),hands=[(-.90,.28,-.3,.9,1),(.86,-.08+.03*j,1.2,.9,-1)] if u<3.05 else [(-1.02,-.55,-.6,.9,1),(1.02,-.55,.6,.9,-1)]))])
    if gr>0:                                                        # зелёные лапы хватают с двух сторон
        B=Buf((1,0,0));k=r/280.
        for sg in(-1,1):
            for v,h in((-.25,0),(.40,1)): p=(x+sg*mx(1.9,1.12,gr)*r,y-r+v*r);B.rigid(ZO.ZT[f'z_ruka{h}'],(60,120),p,math.pi if sg>0 else 0,k*1.05,1.,1,-1 if sg>0 else 1)
        f=comp1(f,B.B,1.,10)
    f=fog(f,np.exp(-((YY-1040)/mx(110,420,dr))**2)*1.35,t+4,mx(.8,1.25,dr),1.);return cz(f,mx(1.0,1.10,ap)+.08*gr,960,mx(560,600,ap),*shk(t,28.4,18))*(1-.9*ss(u,4.2,4.4))
def tentR(B,root,L,t,wd,an0):                                       # рука вытягивается в щупальце: растёт от основания
    u0=984-L/wd;u0=max(6.,u0);n=[(0,an0),(200,an0+.15+.2*s_(t*2.6)),(440,an0+.75+.3*s_(t*2.6-.9)),(700,an0+1.75+.45*s_(t*2.6-1.8)),(1100,an0+2.9+.6*s_(t*2.6-2.6))];c=curve(n,0,(0,0));B.strip(BT['b_shup'],95,u0,984,lambda u:(np.array(root)+c((u-u0))[0]*wd,c(u-u0)[1]),1.,60,1,wd)
def p9(t):                                                          # Швейцария один: рука становится щупальцем
    u=t-29.75;gw=ss(u,1.35,4.9);inf=.62*ss(u,2.4,8.2);j=(.6*s_(t*43)+.4*s_(t*61))*(ss(u,.7,1.4)*(1-ss(u,2.2,3.))+.25);f=grade(cz(soft(POLS,6),1.25,930,540),1.,t,.80);f=fog(f,np.exp(-((YY-1010)/250)**2)*1.35,t,1.,1.)
    look=ss(u,.25,.6)*(1-ss(u,3.2,3.5));sad=ss(u,3.2,3.6);g=tk(A(WORRY,U=mx(.27,.23,sad),D=.22,px=mx(.0,.95,look),py=mx(0,-.15,look),yaw=mx(0,.30,look),by=-.44,bt=-.18,cl=.10*look,mc=-.08,roll=.05*sad),18,t,.27)
    x,y,r=780,1035,292;B=Buf((1,0,0));f=MO.shad(f,[(x,y,r,r*.18,.55)]);kr=ss(u,1.2,1.6)
    P=sci(B,'ch',g,t,x,y,r,rot=-.03*sad+.012*j,inf=inf,sq=.012*(1+s_(t*3)),kn=1,hands=[(-.72,.52,-.4,.95,1)]);q=P(1.05,.10)
    if u<1.55: X=P(1.13,-.12);B.rigid(GLV,(110,110),X+np.array([8*j,6*j]),.35+.2*j,r/280*1.1*(1+.35*ss(u,.9,1.5)*(1+.2*j)),1.,-1,1)
    else:
        B.draw(lambda c:[(c.arc(q[0]-6,q[1]+4,rr_*(1+.06*s_(t*9)),0,7),c.set_source_rgb(*cl_),c.fill()) for rr_,cl_ in((78,(.11,.02,.06)),(66,(.52,.13,.22)))]);tentR(B,q,mx(120,900,gw),t,mx(.75,1.0,gw),-.85);B.draw(lambda c:[(c.arc(q[0]-4,q[1]+6,rr_*(1+.05*s_(t*9)),0,7),c.set_source_rgb(*cl_),c.fill()) for rr_,cl_ in((50,(.11,.02,.06)),(41,(.62,.18,.28)),(24,(.36,.07,.17)))])
        d=u-1.5
        if d<.8:                                                    # клочья перчатки
            for i in range(9): a=i*.75-1.8;B.draw(lambda c:(c.save(),c.translate(q[0]+60+math.cos(a)*620*d,q[1]-40+s_(a)*520*d+900*d*d),c.rotate(a+d*9),c.move_to(-16,-10),c.line_to(18,-6),c.line_to(8,14),c.close_path(),c.set_source_rgb(.95,.95,.97),c.fill_preserve(),c.set_source_rgb(.1,.09,.13),c.set_line_width(3),c.stroke(),c.restore()))
    f=comp1(f,B.B,1.,13);f=fog(f,np.exp(-((YY-1070)/90)**2)*1.2,t+5,.8,1.);fl_=1-.9*(ss(t,38.75,38.8)*(1-ss(t,38.9,38.95))+ss(t,39.1,39.14))
    z=mx(1.0,1.08,ss(u,0,1.2));cx,cy=mx(900,1010,ss(u,.3,1.2)),560;q2=ss(u,3.3,3.9);z,cx,cy=mx(z,1.20,q2),mx(cx,985,q2),mx(cy,680,q2);return cz(f,z,cx,cy,2*j,2*j)*max(.04,fl_)
def p10(t):                                                         # темнота, открывается огромный глаз
    u=t-39.4;f=grade(cz(POLS,1.1,960,560),1.,t,.045);e=u-2.35
    if e>0:
        tb=min(e*.62,.99) if e<1.6 else .99+(e-1.6)*.55
        b,(cx,cy),ro,op,Q=MO.boss(tb);x,y=Q(80,-150);m=np.clip(1.35-np.sqrt((XX-x)**2+(YY-y)**2)/150,0,1)[...,None]*b[...,3:]*ss(e,.42,.8);lum=np.clip(b[...,:1]+b[...,1:2]*.6-.55,0,1);f=np.maximum(f,b[...,:3]*255*m*np.clip(lum*2,0,1));f+=np.exp(-((XX-x)**2+(YY-y)**2)/(2*250.**2))[...,None]*np.array([92,62,8])*op*.6;f=cz(f,mx(1.0,2.3,ss(e,0,4.2)),x,y)
    return f*(1-ss(t,46.0,46.15))
T=46.2
def scene(t):
    for e,fn in zip(C,(p1,p2,p3,p4,p5,p6,p7,p8,p9,p10)):
        if t<e: return fn(t)
    return np.zeros((H,W,3),np.float32)
if __name__=='__main__':
    cv2.setNumThreads(1);go=lambda t:np.clip(scene(t)*(VG*.6+.4),0,255).astype(np.uint8)
    if ARGU[1]=='s':
        import time;L=[]
        for x in ARGU[3:]: t0=time.time();L.append(cv2.resize(go(float(x)),(800,450),interpolation=cv2.INTER_AREA));print(x,round(time.time()-t0,1),end=' ',flush=True)
        if len(L)%2: L.append(L[-1]*0)
        cv2.imwrite(ARGU[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)])[...,::-1],[1,90])
    else:
        a,b,o=int(ARGU[2]),int(ARGU[3]),ARGU[4];os.makedirs(o,exist_ok=True)
        for i in range(a,b):
            f=f'{o}/{i:04d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',go(i/30)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
