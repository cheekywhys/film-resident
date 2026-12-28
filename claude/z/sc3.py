# sc3.py — сцена 3 «Тихая лаборатория». sc3.py s лист.jpg t… | r от до папка(полный путь)
import sys;AR3=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/home/claude/z')
import pickle,pr as P_,film as FM,core
for n,(s_h,b_) in pickle.load(open('/home/claude/s3/uch.pkl','rb')).items():
    core.SHEET[n]=s_h.copy()
    if b_: FM.BR[n]=b_
import udar as UD
from sc2 import *
import sc2 as S2
ZO=UD.MO.ZO if hasattr(UD.MO,'ZO') else __import__('zombi');P_.paste4=paste5;OQ.paste=paste5;OD['probka']=P_._n
for n in('au','br','gb'): GK[n]=GK.get(n,(1,1,1))
aim,fire,hits=UD.aim,UD.fire,UD.hits
OFI,STO,RAZ=[pl(f's3_{q}.png',f'../s3/p_{q}.png')[...,:3] for q in('ofis','stol3','razvilka')];OFI=utka(OFI,1500,622,.22)
AT.clear();AT.update({30:2.35,31:6.9,32:11.8,33:15.35,34:19.25,35:22.3,36:24.35,37:30.0,38:34.35,39:39.9})
for l in json.load(open('/home/claude/s1/v/lines.json',encoding='utf8'))['lines']:
    if l['ch']!=3: continue
    w_=wave.open('/home/claude/s1/v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));V[l['n']]=np.clip(np.convolve(e_,[.25,.5,.25],'same')/(np.percentile(e_,92)+1e-6),0,1)
OF_=dict(rim=(120,190,150),rk=.8,tn=(.95,1.,.98))
def mig(t): return 1-.45*max(0,s_(t*31)*s_(t*7.3+1)-.55)*2
def ofis(t,li=1.): return (OFI*li*(.80+.20*mig(t))).astype(np.float32)
OP=lambda X,Z_,d:np.array([960+1173*X/d,551+1173*(1.45-Z_)/d])
def luch(f,x,y,a,w=.16,k=.9,L=1300):                                # луч фонарика
    d=np.hypot(XX-x,YY-y);an=np.arctan2(YY-y,XX-x)-a;an=(an+np.pi)%(2*np.pi)-np.pi;m=(np.exp(-(an/w)**2)*np.clip(1-d/L,0,1)*np.clip(d/70,0,1))[...,None];return f*(1+k*m)+m*np.array([26,28,22])
def ZB(f,i,g,t,x,y,r,rot=0.,sq=0.,hands=(),tn=(1.,.98,.94),dk=1.,al=0.):
    B=Buf((1,0,0));f=shad(f,[(x,y,r,r*.17,.5)]) if y<H+40 else f;ZO.zombi(B,i,g,t,x,y,r,rot,sq,hands);q=bb(B.B[...,3],12)
    if q is None: return f
    y0,y1,x0,x1=q;return PUT(f,(B.B[y0:y1,x0:x1],x0,y0),r=r,dk=dk,rim=(120,230,120),rk=.9,tn=tn)
def PL(t,x,y,r,g,ws=1.,wa=.12,h=0.,rot=0.,sq=0.,hands=(),fl=0.):     # Польша: крылья любого размаха
    m=int(r*(2.2+1.5*ws));x0,y0=int(x)-m,int(y-h-r)-m;Lx,Ly=x-x0,y-y0;b=np.zeros((2*m,2*m,4),np.float32)
    for sg in(-1,1): k=r/280*.98*ws;a=rot+sg*(wa+.05*s_(t*2.3+sg)+fl*s_(t*31+sg));c,s=math.cos(a)*k,s_(a)*k;M=np.array([[c*sg,-s],[s*sg,c]]);b=paste5(b,KRY,np.c_[M,np.array([Lx+sg*.50*r,Ly-h-r*.80])-M@np.array([60,420.])])
    b=hero('pl',g,t,Lx,Ly,r,h=h,sq=sq,rot=rot,gun=0,b=b,S=ST(t,1.))
    for u,v,an,k,f_ in hands: cR,sR=math.cos(rot),s_(rot);b=put(b,KU,Lx+(u*cR-v*sR)*r,Ly-h-r+(u*sR+v*cR)*r,r/300*k,an+rot,None,f_)
    return b,x0,y0
def STR(f,n,g,t,x,y,r,tg,on,k,kw=OF_,h=0.,low=.46):                 # стрелок: ствол в цель, вспышка, след
    f=shad(f,[(x,y,r,r*.17,.5)]);b,x0,y0=LY(n,g,t,x,y,r,h=h);b,m,d=aim(b,n,x-x0,y-y0,r,np.array(tg,float)-(x0,y0),1. if on else .2,h,low);f=PUT(f,(b,x0,y0),r=r,**kw)
    return fire(f,m+(x0,y0),d,tg,r,k) if on else f
def pero(c,x,y,k,a):                                                # перо
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.move_to(0,40);c.curve_to(-20,20,-19,-26,0,-52);c.curve_to(19,-26,20,20,0,40);c.set_source_rgb(.97,.95,1);c.fill_preserve();c.set_source_rgb(.14,.11,.20);c.set_line_width(4);c.stroke();c.move_to(0,56);c.line_to(0,-40);c.set_line_width(3);c.stroke();[(c.move_to(0,-20+j*16),c.line_to(-12,-30+j*16),c.move_to(0,-20+j*16),c.line_to(12,-30+j*16),c.set_line_width(1.6),c.stroke()) for j in range(4)];c.restore()
_p=np.random.default_rng(2);PR_=[(_p.uniform(-1,1),_p.uniform(-1,1),_p.uniform(0,6.28),_p.uniform(.6,1.3)) for _ in range(26)]
def peria(f,x,y,d,n=14,k=1.,g=160):
    if d<=0: return f
    return over(f,lambda c:[pero(c,x+u*420*k*(1-math.exp(-d*3))+34*s_(d*3+p),y+v*230*k*(1-math.exp(-d*4))+g*d*d*.25+g*d*.6,q*k,p+s_(d*3+p)) for u,v,p,q in PR_[:n]])
def kreslo(c,x,y,k,yaw):                                            # офисное кресло: yaw 0 спинкой, 1 лицом
    c.save();c.translate(x,y);c.scale(k,k);c.set_source_rgb(.10,.11,.13);c.rectangle(-12,-70,24,60);c.fill()
    for a in(-120,-62,0,62,120): c.move_to(0,-22);c.line_to(a,2);c.set_line_width(15);c.set_source_rgb(.13,.14,.17);c.stroke();c.arc(a,8,12,0,7);c.set_source_rgb(.04,.04,.05);c.fill()
    c.save();c.scale(1,.34);c.arc(0,-250,150,0,7);c.restore();c.set_source_rgb(.09,.10,.12);c.fill_preserve();c.set_source_rgb(.02,.02,.03);c.set_line_width(8);c.stroke();c.restore()
def spinka(c,x,y,k,w):                                              # спинка кресла, w ширина −1…1
    q=max(.10,abs(w));c.save();c.translate(x,y);c.scale(k*q,k);c.move_to(-120,-90);c.curve_to(-158,-190,-168,-330,-128,-430);c.curve_to(-80,-474,80,-474,128,-430);c.curve_to(168,-330,158,-190,120,-90);c.close_path();g=cairo.LinearGradient(-150,0,150,0);g.add_color_stop_rgb(0,.07,.08,.10);g.add_color_stop_rgb(.35,.20,.22,.26);g.add_color_stop_rgb(1,.05,.055,.07);c.set_source(g);c.fill_preserve();c.set_source_rgb(.015,.015,.02);c.set_line_width(10);c.stroke()
    for j in range(5): c.move_to(-112,-150-j*56);c.curve_to(-40,-132-j*56,40,-132-j*56,112,-150-j*56);c.set_source_rgba(0,0,0,.45);c.set_line_width(5);c.stroke()
    c.restore()
def chash(c,x,y,k,t):                                               # кружка в руке
    c.save();c.translate(x,y);c.scale(k,k);c.arc(62,2,30,-1.5,1.6);c.set_source_rgb(.08,.08,.10);c.set_line_width(24);c.stroke();c.arc(62,2,30,-1.5,1.6);c.set_source_rgb(.93,.93,.91);c.set_line_width(13);c.stroke();c.move_to(-60,-62);c.line_to(-54,58);c.curve_to(-50,72,50,72,54,58);c.line_to(60,-62);c.close_path();g=cairo.LinearGradient(-60,0,60,0);g.add_color_stop_rgb(0,.98,.98,.96);g.add_color_stop_rgb(1,.72,.73,.76);c.set_source(g);c.fill_preserve();c.set_source_rgb(.08,.08,.10);c.set_line_width(6);c.stroke();c.save();c.translate(0,-62);c.scale(1,.27);c.arc(0,0,60,0,7);c.restore();c.set_source_rgb(.28,.12,.05);c.fill_preserve();c.set_source_rgb(.08,.08,.10);c.stroke();c.arc(0,4,24,0,7);c.set_source_rgb(.10,.72,.32);c.set_line_width(7);c.stroke();c.move_to(-9,-9);c.line_to(9,17);c.move_to(9,-9);c.line_to(-9,17);c.stroke()
    par(c,0,-80,1.,t);c.restore()
def par(c,x,y,k,t):
    for j in range(3):
        c.new_path()
        for i in range(24): u=i/23;X=x+(j-1)*24*k+13*k*s_(u*6-t*3+j*2)*(.4+u);Y=y-150*k*u;c.line_to(X,Y)
        c.set_source_rgba(1,1,1,.20+.10*s_(t*2+j));c.set_line_width(12*k);c.set_line_cap(1);c.stroke()
def ruki(f,P,tg,t,k,i=0,gr=1.):                                     # длинная рука заражённого: от P к tg
    P,tg=np.array(P,float),np.array(tg,float);d=tg-P;l=np.hypot(*d);n_=np.array([-d[1],d[0]])/max(l,1)*(30+12*s_(t*4+i))*(1 if i%2 else -1);m1,m2=P+d*.35+n_,P+d*.7+n_*.6;an=math.atan2(*(tg-m2)[::-1])
    f=over(f,lambda c:[(c.move_to(*P),c.curve_to(*m1,*m2,*tg),c.set_source_rgb(*cl_),c.set_line_width(w*k),c.stroke()) for w,cl_ in((86,(.09,.10,.06)),(68,(.42,.52,.24)),(30,(.52,.62,.32)))])
    B=Buf((1,0,0));B.rigid(ZO.ZT[f'z_ruka{i%2}'],(60,120),tg,an,k*1.25,1.,1,1 if i%2 else -1);q=bb(B.B[...,3],8)
    if q: y0,y1,x0,x1=q;f=PUT(f,(B.B[y0:y1,x0:x1],x0,y0),r=150*k,rim=(120,230,120),rk=.8)
    return f
# ---------- планы
def p1(t):                                                          # кофе ещё тёплый
    u=t/2.0;f=cz(STO,mx(1.0,1.16,u),mx(960,1120,u),mx(540,600,u));z=mx(1.0,1.16,u);P=lambda x,y:((x-mx(960,1120,u))*z+960,(y-mx(540,600,u))*z+540);X,Y=P(1355,620);f=luch(f*.62,-100,300,.12+.5*s_(t*1.6),.20,1.5,2300);f=over(f,lambda c:par(c,X,Y-14,2.1,t));g=ss(t,1.35,1.85)
    if g>0: b=np.zeros((H,W,4),np.float32);x,y=P(mx(2250,1615,g),mx(1200,800,g));b=put(b,KU,x,y,2.5,-.5,None,-1);f=comp(f,b,0,14)
    return f*ss(t,0,.25)
def p2(t):                                                          # США с кружкой, сзади осматриваются
    u=t-2.0;f=soft(cz(ofis(t),1.5,960,560),6);f=luch(f,420,520,-.5+.7*s_(t*1.3),.17,1.1);f=luch(f,1500,540,-2.4+.6*s_(t*1.1+1),.17,1.1)
    for n,x,y,r,i in(('br',330,940,185,1),('jp',1610,935,180,2),('de',1330,880,140,3)): f=shad(f,[(x,y,r,r*.18,.5)]);f=PUT(f,LY(n,blink(A(CALM if n!='br' else WORRY,px=.95*s_(t*1.7+i*2),yaw=.45*s_(t*1.7+i*2),py=-.2),t,i*.3),t,x,y,r,rot=.02*s_(t*2+i),gun=n!='jp'),r=r,dk=.86,**OF_)
    lk=ss(t,4.0,4.25);x,y,r=930,1010,275;g=tk(A(BRAVE,px=mx(.75,.6*s_(t*2.6),lk),py=mx(.65,0,lk),yaw=mx(.22,.35*s_(t*2.6),lk),by=-.30),30,t);f=shad(f,[(x,y,r,r*.18,.5)]);f=PUT(f,LY('us',g,t,x,y,r,rot=.015*s_(t*2.4)),r=r,**OF_);cx_,cy_=1262,760+7*s_(t*2.4);f=over(f,lambda c:chash(c,cx_,cy_,1.55,t));b=np.zeros((H,W,4),np.float32);b=put(b,KU,cx_+88,cy_+18,1.0,.1,None,-1);f=comp(f,b,0,9)
    return cz(f,mx(1.02,1.12,ss(u,0,4.2)),mx(960,1000,ss(u,0,4)),600)
CHX,CHY,CHK=1290,1010,1.42
def stul(f,t,w,g=None,rot=0.,i=0,hands=(),r=215):                   # кресло; w>0 спинкой, w<0 лицом с учёным
    f=over(f,lambda c:kreslo(c,CHX,CHY,CHK,0))
    if w<0: f=over(f,lambda c:spinka(c,CHX,CHY,CHK*1.04,w))
    k=abs(w)
    if w<0 and k>.25:
        B=Buf((1,0,0));ZO.zombi(B,i,g,t,960,900,r,rot,.05,hands);b=B.B;M=np.float32([[k,0,CHX-960*k],[0,1,CHY-112-900]]);b=cv2.warpAffine(b,M,(W,H));f=comp(f,b,0,10)
    if w>=0:
        B=Buf((1,0,0));B.rigid(ZO.ZT['z_volosy'],(450,610),(CHX,CHY-330),.03*s_(t*2),.95*max(.2,k),1.);f=comp(f,B.B,0,8);f=over(f,lambda c:spinka(c,CHX,CHY,CHK,w))
    return f
ZG=dict(U=.17,D=.15,ps=.05,lid=.75,cl=.20,mw=.28)
def p3(t):                                                          # Канада нашёл учёного
    u=t-6.4;f=soft(cz(ofis(t),1.5,1250,560),6);f=luch(f,330,600,-.05+.10*s_(t*2),.20,1.2);an=ss(t,9.95,10.95);w=math.cos(math.pi*an);f=shad(f,[(CHX,CHY,250,42,.55)]);tap=max(0,s_((t-8.7)*9))*(8.7<t<9.7);jt=.03*tap
    seen=ss(t,10.75,10.95);g=dict(ZG,yaw=-.10,px=-.75,cl=.14+.05*s_(t*3),py=0.);f=stul(f,t,w,g,.05*s_(t*2.2),0,[(.78,.55,-.3,0,1),(-.80,.55,-.3,0,-1)] if an>.85 else [])
    x,y,r=530+30*ss(u,0,1.2)-60*ss(t,11.0,11.3),1010,255;gc=tk(A(GRIN,U=.21,yaw=.34,px=.85,by=-.36,mw=.24),31,t,.02) if t<10.7 else A(SCARE,U=mx(.22,.30,seen),D=mx(.17,.28,seen),ps=mx(.09,.045,seen),yaw=.30,px=.8,cl=mx(.05,.16,seen),mw=.18,by=-.48);f=shad(f,[(x,y,r,r*.18,.5)]);f=PUT(f,LY('ca',gc,t,x,y,r,rot=.03*s_(t*2.6),h=5*abs(s_(t*5))*(t<8)+20*seen*max(0,s_((t-10.75)*14))*(t<11.),hands=[(mx(1.05,1.62,ss(t,8.45,8.65)*(1-ss(t,9.75,9.95)))+.12*tap,mx(.35,-.10,ss(t,8.45,8.65)*(1-ss(t,9.75,9.95))),-.7,.95,-1),(-.85,.45,-.2,.95,1)]),r=r,**OF_)
    z=mx(1.03,1.10,ss(u,0,3))+.10*seen;return cz(f,z,mx(950,1090,ss(t,10.2,11.)),mx(590,620,seen),3*s_(t*60)*seen*(t<11.1),0)
def lan(f,x,y,k,t,op=1.): 
    f=over(f,lambda c:lanch(c,x,y,k,t,op));b=np.zeros((H,W,4),np.float32);b=put(b,KU,x-136*k,y+18*k,.74*k,-.2,None,1);b=put(b,KU,x+136*k,y+18*k,.74*k,.2,None,-1);return comp(f,b,0,9)
def p4(t):                                                          # Италия: «когда он ел в последний раз?»
    u=t-11.55;f=soft(cz(ofis(t),1.5,700,560),6);f=luch(f,300,650,-.2+.1*s_(t*2),.2,.9)
    for n,x,y,r in(('de',1480,960,205),): f=shad(f,[(x,y,r,r*.18,.5)]);f=PUT(f,LY(n,blink(A(CALM,yaw=.38,px=.9,by=-.36,bt=.05),t,.2),t,x,y,r,rot=.01*s_(t*2)),r=r,dk=.92,**OF_)
    x,y,r=760,1010,270;f=shad(f,[(x,y,r,r*.18,.5)]);g=tk(A(WORRY,U=.25,D=.21,yaw=.24,px=.8,by=-.44,mw=.24),32,t,.03,.36);f=PUT(f,LY('it',g,t,x,y,r,rot=.03*s_(t*2.2),h=4*abs(s_(t*4))),r=r,**OF_);f=lan(f,1110,930+5*s_(t*4),1.12,t);return cz(f,mx(1.04,1.12,u/3.6),mx(930,960,u/3.6),600)
def p5(t):                                                          # зомби следит за обедом
    u=t-15.15;f=soft(cz(ofis(t),1.6,960,560),6);global CHX,CHY,CHK;sv=(CHX,CHY,CHK);CHX,CHY,CHK=960,900,1.18;mv=s_((t-15.6)*3.0)*ss(t,15.6,15.9);X=560+250*mv;Y=930-26*abs(mv)
    ey=math.atan2(X-960,420);g=dict(ZG,yaw=.52*mv-.42,px=.95*mv-.55,py=.45,cl=.16+.10*abs(s_(t*2.2)),U=.22,D=.18,lid=.3);rv=ss(t,18.35,18.6);g=dict(g,yaw=mx(g['yaw'],0,rv),px=mx(g['px'],0,rv),cl=mx(g['cl'],.5,rv),mw=mx(.28,.34,rv));f=stul(f,t,-1.,g,.10*mv+.04*s_(t*3),0,[(.80,mx(.45,-.2,rv),mx(-.3,-1.,rv),0,1),(-.80,mx(.45,-.2,rv),mx(-.3,-1.,rv),0,-1)],r=190);CHX,CHY,CHK=sv
    def sl(c):
        for i in range(3): L_=(60+30*i)*(1+.3*s_(t*2+i));c.move_to(905+i*46,770);c.curve_to(903+i*46,790,908+i*46,770+L_*.7,903+i*46,770+L_);c.set_source_rgba(.55,1,.40,.85);c.set_line_width(9);c.set_line_cap(1);c.stroke();c.arc(903+i*46,772+L_,9,0,7);c.fill()
    f=over(f,sl) if t<18.4 else f
    x,y,r=255,1040,250;f=PUT(f,LY('it',A(WORRY,U=.26,yaw=.42,px=.9,cl=.06,by=-.46),t,x,y,r,rot=.05*mv),r=r,**OF_);f=lan(f,X,Y,1.05,t)
    x,y,r=1640,1030,265;f=shad(f,[(x,y,r,r*.18,.5)]);g=tk(A(CALM,yaw=-.34,px=-.85,by=-.36,U=.20),33,t,0,.30);f=PUT(f,LY('de',g,t,x,y,r,rot=.015*s_(t*2.4)),r=r,**OF_);return cz(f,mx(1.02,1.08,u/3.4)+.10*rv,960,mx(590,600,u/3.4),6*nz(t*3,1)*rv,6*nz(t*3,3)*rv)
ZP=((0,.35,8.8,5.6),(1,-1.9,10.2,6.4),(3,2.2,10.4,6.2),(2,-.9,9.4,6.0),(4,1.4,11.2,7.2))
def zs(f,t,q,al=1.,skip=()):                                        # пятеро идут на нас; q 0…1 — приближение
    L=[]
    for i,X,d0,d1 in ZP:
        if i in skip: continue
        d=mx(d0,d1,q)+.12*s_(t*5+i*2);x,y=OP(X*mx(1,.92,q),0,d);r=(600 if i!=2 else 560)/d;w=t*5.2+i*1.9;L.append((d,i,x,y,r,w))
    for d,i,x,y,r,w in sorted(L,reverse=True):
        ho=.16*r*abs(s_(w)) if i!=2 else 0;g=dict(ZG,px=.2*s_(t+i),yaw=.18*s_(w*.5),cl=.26+.14*s_(t*5+i),mw=.32,U=.21,D=.18);f=ZB(f,i,g,t,x,y-ho,r,.15*s_(w) if i!=2 else .06*s_(w),.05+(.25 if i==2 else 0),[(.82,.05-.25*al+.1*s_(w),-.9,0,1),(-.82,.05-.25*al-.1*s_(w),-.9,1,-1)] if i!=2 else [(.8,.55,-.15,0,1),(-.8,.62,-.15,0,-1)],dk=mx(.72,1.,min(1,(12-d)/5)))
    return f
def p6(t):                                                          # вскочили со всех столов
    u=t-18.6;f=ofis(t);k=ss(u,.0,.35)
    for i,X,d0,d1 in sorted(ZP,key=lambda q:-q[2]):
        q=min(1,max(0,(u-.02-.04*i)/.40));sx=0 if i==0 else (4.7 if X>0 else -4.7);x,y=OP(mx(sx,X,q),0,d0);r=600/d0;jp=s_(q*math.pi)*r*1.7;f=ZB(f,i,dict(ZG,cl=.46,mw=.34,U=.24,D=.2,lid=0,ps=.04),g if 0 else t,x,y-jp,r,.35*(1-q)*(1 if X>0 else -1)+.10*s_(t*17+i),.12*(q>=1)*math.exp(-(u-.45)*9),[(.82,-.35,-1.2,0,1),(-.82,-.35,-1.2,1,-1)],dk=.9)
    z=mx(1.05,1.55,ss(u,0,.6));f=cz(f,z,960,mx(560,600,k),*shk(t,18.65,16,4))
    if t>19.12: return None
    return f
SQ_=(('gb',-2.15,4.6,140),('de',-1.42,3.9,0),('us',-.62,3.25,0),('jp',-2.35,3.35,0))
def p7(t):                                                          # ОГОНЬ
    if t<20.15:                                                     # США крупно, кричит
        u=t-19.12;f=soft(cz(ofis(t),1.5,1100,560),6);f=zs(f,t,.15);f=soft(f,4);x,y,r=640,1010,280;e=(.95 if .12<u<.85 else .2);k=int(t*30)//2;on=u>.62 and k%2==0;f=STR(f,'us',tk(A(BRAVE,U=.24,D=.17,by=-.22,bt=.22,yaw=.36,px=.9,mw=.30),34,t,.04,.50),t,x,y,r,(1320,560),on,k,low=.60);return cz(f,mx(1.04,1.12,u),900,600,4*nz(t*3,1),4*nz(t*3,2))
    q=ss(t,20.15,22.3)*.62;f=ofis(t);f=zs(f,t,.12+q);T_={};k=int(t*30)//2
    for j,(n,i) in enumerate((('gb',1),('de',2),('us',0),('jp',3))): X,d0,d1=[(a,b,c) for ii,a,b,c in ZP if ii==i][0];d=mx(d0,d1,.12+q)+.12*s_(t*5+i*2);x,y=OP(X*mx(1,.92,.12+q),0,d);T_[n]=np.array([x+12*s_(k*2.1+j),y-600/d*(1.0 if i!=2 else .7)+10*s_(k*1.7+j)])
    f=hits(f,[T_[n] for n in T_],t,k,.8)
    for j,(n,X,d,_) in enumerate(sorted(SQ_,key=lambda q:-q[2])):
        if n=='jp': X=2.1
        x,y=OP(X-.0,0,d);r=590/d;on=(k+j)%2==0;tg=T_[n];sd=1 if tg[0]>x else -1;f=STR(f,n,A(BRAVE,yaw=.36*sd,px=.9*sd,py=-.2,U=.2,cl=.10+.14*(n=='us')),t,x+(-sd*4 if on else 0),y,r,tg,on,k,h=3*on)
    return cz(f,mx(1.0,1.07,q/.62),960,600,5*nz(t*3,1),5*nz(t*3,4))
def p8(t):                                                          # Индия: «они не останавливаются!»
    u=t-22.15;f=cz(zs(ofis(t),t,.60+.25*ss(u,0,1.8)),1.25,960,620);f=soft(f,3.5);x,y,r=960,1015,285;f=shad(f,[(x,y,r,r*.18,.5)]);sh_=ss(u,.0,.2);g=tk(A(SCARE,U=.29,D=.26,by=-.48,bt=-.15,yaw=.45*s_(t*5.5)*(t>23.4),px=.9*s_(t*5.5)),35,t,.06,.48)
    f=PUT(f,LY('in',g,t,x,y,r,h=12*abs(s_(t*12)),rot=.05*s_(t*12),hands=[(-1.10,-.35+.05*s_(t*23),-.6,1.,1),(1.10,-.35-.05*s_(t*23),.6,1.,-1)]),r=r,**OF_);return cz(f,1.05+.10*ss(u,0,.3),960,600,7*nz(t*3,1),7*nz(t*3,4))
def p9(t):                                                          # Польша раскрыл крылья
    u=t-24.0;op=ss(u,.35,.75);f=soft(cz(ofis(t),1.35,960,560),4.5);press=ss(t,26.7,27.4);j=press*.5*s_(t*43)
    for n,x,y,r,i in(('ru',560,985,142,4),('ca',1350,985,136,2),('fr',400,1010,128,0),('in',1500,1015,130,3),('it',1190,1000,120,1)): f=PUT(f,LY(n,A(SCARE if n!='ru' else CALM,px=.8*s_(t*3+i),U=.25 if n!='ru' else .18,cl=.12 if n!='ru' else 0,yaw=.3*s_(t*3+i)),t,x+5*s_(t*21+i),y,r,h=5*abs(s_(t*13+i))),r=r,dk=.82,**OF_)
    x,y,r=960,1005+8*press,270;up=ss(t,28.45,28.7);g=tk(A(BRAVE,U=.25,D=.19,by=-.27,bt=.17,mw=.28,ps=.08),36,t,.05,.46) if t<26.9 else A(BRAVE,U=mx(.17,.27,up),D=mx(.13,.22,up),by=mx(-.20,-.46,up),bt=mx(.22,-.1,up),py=-.95*up,mw=.26,cl=.12*(1-up)+.05,mc=-.12);f=shad(f,[(x,y,r,r*.18,.5)])
    f=PUT(f,PL(t,x+4*j,y,r,g,ws=mx(1.,2.35,op),wa=mx(.12,.52,op)-.10*press,rot=.02*j,sq=.05*press,hands=[(-1.02,.28,-.5,1.,1),(1.02,.28,.5,1.,-1)],fl=.035*press),r=r,**OF_)
    if t>26.2:                                                      # лезут с двух сторон, бьют по крыльям
        a=ss(t,26.2,27.0);b_=.5+.5*s_(t*9)
        for sg,i in((-1,1),(1,3)):
            X=960+sg*mx(1250,745,a);f=ZB(f,i,dict(ZG,cl=.34+.14*s_(t*7+i),mw=.33,U=.23,lid=.2,yaw=-sg*.42,px=-sg*.8),t,X,1100,265,-sg*.10*b_,.04,[(.82,-.30-.3*b_,-1.2,0,1),(-.82,-.30-.3*(1-b_),-1.2,1,-1)])
        f=peria(f,600,480,t-27.0,8,.9);f=peria(f,1320,470,t-27.5,8,.9)
    if t>28.4: d=t-28.4;f=over(f,lambda c:(c.save(),c.translate(1180+240*d,-60+1500*d*d),c.rotate(.4+5*d),c.rectangle(-150,-44,300,88),c.set_source_rgb(.42,.45,.48),c.fill_preserve(),c.set_source_rgb(.06,.07,.08),c.set_line_width(9),c.stroke(),[(c.rectangle(-126,-30+i*18,252,8),c.set_source_rgb(.10,.11,.13),c.fill()) for i in range(4)],c.restore()))
    return cz(f,mx(1.0,1.06,op),960,mx(585,560,up),5*nz(t*3,1)*press,5*nz(t*3,4)*press)
VX,VY=1036,254
def p10(t):                                                         # руки из вентиляции
    u=t-29.05;f=ofis(t);f=over(f,lambda c:(c.move_to(918,226),c.line_to(1158,226),c.line_to(1140,278),c.line_to(935,278),c.close_path(),c.set_source_rgb(.01,.015,.012),c.fill_preserve(),c.set_source_rgb(.30,.33,.35),c.set_line_width(7),c.stroke()));gr=ss(u,0,.28);ho=ss(t,32.2,32.45);sl=ss(t,33.75,33.9)
    li=ss(u,.35,2.6)*.50+.06*s_(t*9)*ss(u,.4,.8)-.10*ho*(1-sl)+ss(t,33.8,34.2)*.62;x=mx(1000,VX,min(1,li*1.3));y0=905;y=mx(y0,250,li);r=mx(138,92,min(1,li));PLg=A(SCARE,U=.29,D=.26,cl=.24+.1*s_(t*9),mw=.24,by=-.46,px=-.5,py=.4*ho,yaw=-.15) 
    for n,X,d,i in(('us',-1.95,5.2,0),('au',2.35,5.6,1),('ru',3.0,6.6,2)): a,b_=OP(X,0,d);rr=590/d;f=shad(f,[(a,b_,rr,rr*.17,.5)]);f=PUT(f,LY(n,A(PAN if n!='ru' else WORRY,yaw=.3*np.sign(-X),px=.8*np.sign(-X),py=-.95,cl=.2 if n!='ru' else 0),t,a,b_,rr,h=5*abs(s_(t*11+i)),gun=n!='ru'),r=rr,**OF_)
    hx,hy=x-1.15*r,y-r*.72;jb=ss(t,31.5,31.9);bx,by=mx(560,745,jb)-95*sl,mx(925,925,jb);rb=128;lf=ho*(1-sl)*(26+14*s_(t*7))
    bg=tk(A(SCARE,U=.28,D=.24,yaw=.30,px=.7,py=-.9,by=-.48,mw=.26),37,t,.05,.46) if t<33.75 else A(SCARE,U=.31,D=.28,yaw=.30,px=.6,py=-.95,cl=.36,by=-.5)
    f=shad(f,[(bx,by,rb,rb*.17,.5)]);f=PUT(f,LY('br',bg,t,bx,by,rb,h=lf+30*s_(min(1,max(0,(t-33.75)/.3))*math.pi)*0,rot=.10*ho*(1-sl)-.25*sl*(1-ss(t,34.0,34.4)),hands=[(-.85,.35,-.3,.95,1)]),r=rb,**OF_)
    fk=f.copy();b=PL(t,x,y+r*.0,r,PLg,ws=1.25,wa=.2,rot=.10*s_(t*8)*gr-.12*ho*(1-sl),fl=.05);f=PUT(f,b,r=r,**OF_)
    for i,(a,v) in enumerate(((-.98,-1.28),(.98,-1.22),(-1.22,-.52),(1.22,-.46))): q=ss(u,.0+.05*i,.24+.05*i);tx,ty=x+a*r,y-r+(v+1.0)*r*.9-r*.25;f=ruki(f,(VX+a*70,VY-30),(mx(VX,tx,q),mx(VY,ty,q)),t,.46,i)
    f[:228]=fk[:228]                                                 # всё, что выше потолка, не видно
    ax,ay=bx+1.02*rb,by-lf-rb*1.28;hh=(mx(ax,hx,ho*(1-sl)) if t>31.6 else bx+rb*1.05,mx(ay,hy,ho*(1-sl)) if t>31.6 else by-rb*1.0);b=np.zeros((H,W,4),np.float32);b=put(b,KU,hx+0*sl,hy,.44,.4,None,1) if li<.80 else b;b=put(b,KU,hh[0],hh[1]+10,.46,-.3,None,-1);f=comp(f,b,0,5)
    f=peria(f,VX,430,t-33.8,16,.55,120);z=mx(1.18,1.42,ss(u,0,1.5));return cz(f,z,mx(960,905,ho),mx(560,590,ho)-150*sl,*(shk(t,29.05,14)+np.array(shk(t,33.78,12))))
def p11(t):                                                         # лицо в темноте вентиляции
    u=t-34.2;f=soft(cz(ofis(t,.8),3.6,1036,250),7);HO=[(330,190),(1590,190),(1500,900),(420,900)];hol=lambda c:(c.move_to(*HO[0]),[c.line_to(*q) for q in HO[1:]],c.close_path());f=over(f,lambda c:(hol(c),c.set_source_rgb(.015,.02,.018),c.fill()));bk=ss(t,36.9,37.45);r=mx(215,95,bk);x,y=960+7*s_(t*31),mx(800,690,bk);L_=f.copy()
    g=tk(A(BRAVE,U=.24,D=.19,by=-.32,bt=.02,mw=.28,ps=.09),38,t,.05,.44);L_=PUT(L_,PL(t,x,y,r,g,ws=.9,wa=.0,rot=.05*s_(t*6),hands=[(-.95,-.62,-.5,.95,1)]),r=r,dk=mx(.92,.12,bk),**OF_)
    for i,(sg,v) in enumerate(((-1,.42),(1,-.30),(1,.66))): L_=ruki(L_,(960+sg*760,600+v*200),(x+sg*r*1.42,y-r+v*r),t,.62*(1-.35*bk),i)
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(HO)],255,cv2.LINE_AA);m=m[...,None]/255.;L_=L_*(1-.55*bk);f=f*(1-m)+L_*m;f=over(f,lambda c:(hol(c),c.set_source_rgb(.33,.36,.38),c.set_line_width(34),c.stroke_preserve(),c.set_source_rgb(.56,.60,.62),c.set_line_width(8),c.stroke()));f=peria(f,960,520,u-.1,10,1.5,150);return cz(f,mx(1.03,1.10,u/3.4),960,540,3*nz(t*2,1),3*nz(t*2,4))
def p12(t):                                                         # Бразилия и перо
    u=t-37.6;f=soft(cz(ofis(t,.85),1.6,900,560),7);x,y,r=960,1015,285;f=shad(f,[(x,y,r,r*.18,.5)]);q=ss(u,0,1.05);px_,py_=mx(1010,1215,q)+60*s_(u*4)*(1-q),mx(-60,640,q);g=A(WORRY,U=.27,D=.23,by=-.46,bt=-.18,px=mx(.1,.6,q),py=mx(-.95,.55,q),yaw=.15*q,mc=-.14,cl=.02);f=PUT(f,LY('br',g,t,x,y,r,rot=.012*s_(t*2),hands=[(.92,mx(.55,-.02,ss(u,.55,1.0)),.6,1.,-1)]),r=r,**OF_)
    def sl(c):
        for sg in(-1,1): d=(u*.8+.5*(sg>0))%1;c.save();c.translate(x+sg*mx(118,150,d),y-r*1.02+150*d*d);c.move_to(0,-20);c.curve_to(6,-8,11,-3,11,4);c.arc(0,4,11,0,math.pi);c.curve_to(-11,-3,-6,-8,0,-20);c.set_source_rgba(.6,.88,1,.95*(1-d**4));c.fill();c.restore()
    f=over(f,sl) if u>.4 else f;f=over(f,lambda c:pero(c,px_,py_,1.75,.5*s_(u*4)*(1-q)+.35));return cz(f,mx(1.05,1.13,u/1.6),980,610)
RP=lambda X,Z_,d:np.array([960+1173*X/d,573+1173*(1.35-Z_)/d]);RZ=dict(rim=(170,170,200),rk=.8,tn=(.98,.98,1.02))
LV=(('gb',-2.35,5.9),('au',-1.75,6.6),('de',-1.45,5.3),('br',-2.75,5.0),('ca',-1.05,6.3));PRV=(('ru',2.1,6.3),('fr',1.25,6.4),('it',1.65,5.3),('in',2.75,5.4),('jp',2.6,6.7))
def p13(t):                                                         # развилка, отряд делится
    u=t-39.2;f=(RAZ*1.05).astype(np.float32);go=max(0,t-44.35);L=[]
    for n,X,d in LV+PRV: sg=-1 if X<0 else 1;q=max(0,go-.10*((X*7+d*3)%4));X2=mx(X,sg*3.9,min(1,q/1.3));d2=d+q*2.6;L.append((d2,n,X2,sg,q))
    q=max(0,go-.35);L.append((3.9+q*3.0,'us',mx(0,-3.6,min(1,q/1.4)),-1,q));pt=ss(t,41.1,41.3)*(1-ss(t,42.6,42.8))
    for d,n,X,sg,q in sorted(L,reverse=True):
        x,y=RP(X,0,d);r=(590 if n!='us' else 600)/d;w=t*8+X*3;hop=abs(s_(w))*.10*r*(q>0);f=shad(f,[(x,y,r,r*.17,.5)]);tl=.6*s_(t*1.3+X)
        if n=='us': g=tk(A(BRAVE,yaw=.30*s_(t*1.6)*(q==0)-.4*(q>0),px=.7*s_(t*1.6)-.4*(q>0),by=-.33,bt=.04),39,t,.03);l=LY(n,g,t,x,y,r,h=hop,rot=.06*s_(w)*(q>0),gun=0,hands=[(mx(-.8,-1.28,pt),mx(.45,-.15,pt),.2,.95,1),(mx(.8,1.28,pt),mx(.45,-.15,pt),-.2,.95,-1)] if q==0 else [])
        else: g=A(WORRY if n in('ca','br','it','fr') else CALM,yaw=(-sg*.32 if q==0 else sg*.4),px=(-sg*.8 if q==0 else sg*.9),mc=-.08);l=LY(n,blink(g,t,abs(X)*.3),t,x,y,r,h=hop,rot=.06*s_(w)*(q>0),post=(lambda c,X_,Y_,R_:pero(c,X_+.62*R_,Y_-2.1*R_,R_/150,.5)) if n=='br' else None)
        f=REF(f,l,y,.18);f=PUT(f,l,r=r,**RZ)
    return cz(f,mx(1.10,1.0,ss(u,.0,1.2))+.05*ss(u,2,5),960,mx(640,590,ss(u,0,1.2)),*shk(t,39.22,14))*(1-ss(t,T3-.25,T3))
T3=46.3;C3=(2.0,6.4,11.55,15.15,18.6,19.12,22.15,24.0,29.05,34.2,37.6,39.2,T3+1)
def scene3(t):
    for e,fn in zip(C3,(p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13)):
        if t<e: return hud(np.asarray(fn(t),np.float32),t+54.,12 if t<37.45 else 11)
if __name__=='__main__':
    cv2.setNumThreads(1);VQ=(VG_*.6+.4).astype(np.float32);go=lambda t:np.clip(scene3(t)*VQ,0,255).astype(np.uint8)
    if AR3[1]=='s':
        import time;L=[]
        for x in AR3[3:]: t0=time.time();L.append(cv2.resize(go(float(x)),(800,450),interpolation=cv2.INTER_AREA));print(x,round(time.time()-t0,1),end=' ',flush=True)
        if len(L)%2: L.append(L[-1]*0)
        cv2.imwrite(AR3[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)])[...,::-1],[1,90])
    else:
        a,b,o=int(AR3[2]),int(AR3[3]),AR3[4];os.makedirs(o,exist_ok=True)
        for i in range(a,b):
            f=f'{o}/{i:04d}.jpg'
            if os.path.exists(f): continue
            for q in(0,.004,-.004,.03,-.03):                            # редкий сбой одного кадра: взять соседний миг и записать в журнал
                try: im=go(max(0,i/30+q));break
                except Exception as e: print('СБОЙ КАДРА',i,q,repr(e)[:200],flush=True)
            cv2.imwrite(f+'.t.jpg',im[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
