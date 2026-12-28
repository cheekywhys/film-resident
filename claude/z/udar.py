# udar.py — живой кусочек: босс протыкает Индию + срез лазером с обожжённой кровью. udar.py s лист.jpg t… | r от до папка(полный путь)
import sys;ARGU=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/home/claude/z')
from pr import *
import pr as P_
sys.path.append('/home/claude/nb')
for _q in('es','ar','ge','isl','kr'): core.SHEET.setdefault(_q,core.SHEET['us'].copy())                # зомби тут не нужны
import mon as MO
os.chdir('/home/claude/z');OQ.paste=paste4;OD['probka']=P_._n
for n,(m,g_) in dict({'in':((1.35,1.12,.72),(1,.62,.12))},jp=((1.0,1.0,1.12),(1,.25,.3))).items():
    OD['k_'+n]=tint(KA,m,g_);HAT[n]=('k_'+n,320,340,.93,-.56);GUN[n]=tint(AV,m);GK[n]=(1.,1.,-1 if n=='in' else 1)
for k in('pavlin','puchok','konec0','konec1','uzel'): OD[k]=np.zeros_like(OD[k])
ZAL=np.array(Image.open(Z+'re/zal.png').convert('RGB').resize((W,H))).astype(np.float32)
RED=np.array([150,14,8],np.float32);R=PR.R;curve=PR.curve
# ---------- кровь
BLD=((.20,.0,.01),(.56,.015,.025),(.86,.10,.08),(1,.72,.66))        # край, тело, блик, искра
def drop(c,x,y,r,an=0.,st=1.):
    c.save();c.translate(x,y);c.rotate(an);c.move_to(0,-r*1.9*st);c.curve_to(r*.35,-r*.8*st,r,-r*.35,r,r*.1);c.arc(0,r*.1,r,0,math.pi);c.curve_to(-r,-r*.35,-r*.35,-r*.8*st,0,-r*1.9*st);c.close_path();c.set_source_rgb(*BLD[1]);c.fill_preserve();c.set_source_rgb(*BLD[0]);c.set_line_width(max(1.5,r*.22));c.stroke()
    if r>4: c.arc(-r*.36,-r*.05,r*.22,0,7);c.set_source_rgb(*BLD[3]);c.fill()
    c.restore()
def run(c,x,y,L,w,sd=0,lean=0.):                                    # струйка: неровная, с каплей на конце
    if L<4: return
    n=14;A_=[];B_=[]
    for i in range(n+1):
        u=i/n;xx=x+lean*L*u*u+w*.5*s_(u*5+sd)*u;ww=w*(1.15-.55*u+.18*s_(u*9+sd*2)) if u<.86 else w*(.72+.35*s_((u-.86)/.14*math.pi));A_.append((xx-ww/2,y+L*u));B_.append((xx+ww/2,y+L*u))
    c.move_to(*A_[0]);[c.line_to(*p) for p in A_[1:]];e=((A_[-1][0]+B_[-1][0])/2,A_[-1][1]);c.arc_negative(e[0],e[1],w*.62,math.pi,0);[c.line_to(*p) for p in B_[::-1]];c.close_path();c.set_source_rgb(*BLD[1]);c.fill_preserve();c.set_source_rgb(*BLD[0]);c.set_line_width(max(2,w*.13));c.set_line_join(1);c.stroke()
    c.move_to(x-w*.18,y+w*.3);c.line_to(e[0]-w*.2,y+L*.8);c.set_source_rgba(*BLD[2],.85);c.set_line_width(w*.16);c.set_line_cap(1);c.stroke();c.arc(e[0]-w*.18,e[1]-w*.05,w*.13,0,7);c.set_source_rgb(*BLD[3]);c.fill()
_rb=np.random.default_rng(21);SPL=[(_rb.uniform(-1,1),_rb.uniform(-1,1),_rb.uniform(5,19),_rb.uniform(.5,1)) for _ in range(34)]
def splash(c,x,y,d,dx,dy,k=1.):                                      # брызги от удара, d — секунды после
    if not 0<d<.95: return
    for i,(u,v,r,q) in enumerate(SPL):
        vx=(dx*760+u*430)*q*k;vy=(dy*620+v*380-230)*q*k;X=x+vx*d;Y=y+vy*d+1500*k*d*d;an=math.atan2(vy+3000*k*d,vx)-math.pi/2;drop(c,X,Y,r*k*(1-.35*d),an,1.+.5*q)
def pud(c,x,y,a,k=1.):                                              # пятно на полу
    if a<=0: return
    for q,cl_ in((1.,BLD[0]),(.92,BLD[1])):
        c.save();c.translate(x,y);c.scale(1,.24);c.new_path();[c.line_to(a*q*(1+.13*s_(5*w_+1)+.08*s_(9*w_))*math.cos(w_),a*q*(1+.13*s_(5*w_+1)+.08*s_(9*w_))*s_(w_)) for w_ in np.linspace(0,6.283,60)];c.close_path();c.restore();c.set_source_rgb(*cl_);c.fill()
    c.save();c.translate(x-a*.25,y-a*.06);c.scale(1,.2);c.arc(0,0,a*.36,3.4,5.6);c.restore();c.set_source_rgba(1,.55,.5,.6);c.set_line_width(4);c.stroke()
# ---------- щупальце-копьё: по точкам кривой
def path(pts,n=160):
    P0,P1,P2,P3_=[np.array(p,float) for p in pts];u=np.linspace(0,1,n)[:,None];C=(1-u)**3*P0+3*(1-u)**2*u*P1+3*(1-u)*u*u*P2+u**3*P3_;d=np.gradient(C,axis=0);return C,np.unwrap(np.arctan2(d[:,1],d[:,0])),np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))]
def spear(B,pts,wd,u0=6.,u1=984.,dark=1.,wob=0.,t=0.):
    C,an,S=path(pts);S=S/S[-1];nr=np.c_[-np.sin(an),np.cos(an)];C=C+nr*(wob*np.sin(S*9-t*8)*np.sin(S*math.pi))[:,None]
    def cen(u): q=(u-u0)/(u1-u0);return np.array([np.interp(q,S,C[:,0]),np.interp(q,S,C[:,1])]),float(np.interp(q,S,an))
    B.strip(MO.BT['b_shup'],95,u0,u1,cen,dark,64,1,wd)
def front(B,wx,wy,rh,pts,wd,**k):                                 # передняя часть щупальца: вылезает из круглой дыры
    Q=Buf((1,0,0));spear(Q,pts,wd,560,984,**k);m=np.maximum(np.clip(XX-wx,0,1),np.clip((1-np.sqrt(((XX-wx)/(rh*.9))**2+((YY-wy)/rh)**2))*rh/2+.5,0,1))[...,None]
    sh_=(.38+.62*np.clip((XX-wx+rh*.55)/(rh*1.7),0,1))[...,None];q=Q.B*m;q[...,:3]*=sh_;q=np.ascontiguousarray(q.astype(np.float32));PR.Lb.over(PR.p_(B.B),PR.p_(q),PR.ctypes.c_long(W*H))
def lip(c,x,y,r):                                                   # мокрый край раны поверх щупальца
    for a,l in((-2.2,.30),(-1.75,.42),(-1.3,.34),(1.35,.46),(1.8,.36),(2.25,.28)): X,Y=x+r*math.cos(a)*.95,y+r*s_(a);c.save();c.translate(X,Y);c.rotate(a+math.pi/2+math.pi);c.scale(r*.17,r*l);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*BLD[1]);c.fill_preserve();c.set_source_rgb(*BLD[0]);c.set_line_width(3);c.stroke()
def collar(c,x,y,r,t):                                              # мясное кольцо у корня
    for q,cl_ in((1.,(.11,.02,.06)),(.87,(.52,.13,.22)),(.62,(.36,.07,.17))): c.new_path();[c.line_to(x+r*q*(1+.07*s_(a*5+t*3))*math.cos(a),y+r*q*(1+.07*s_(a*5+t*3))*s_(a)) for a in np.linspace(0,6.283,50)];c.close_path();c.set_source_rgb(*cl_);c.fill()
    for a in range(9): c.arc(x+r*.75*math.cos(a*.7),y+r*.75*s_(a*.7),r*.09,0,7);c.set_source_rgb(*((.36,.92,.2) if a%3==0 else (.78,.36,.42)));c.fill()
def wound(c,x,y,r,k=1.,sx=1.,an=0.):                                # рваная рана вокруг щупальца
    c.save();c.translate(x,y);c.rotate(an);c.scale(sx,1)
    for q,cl_,j in((1.28,BLD[0],0),(1.18,BLD[1],1),(.93,(.14,0,.01),2)): c.new_path();[c.line_to(r*q*(1+.13*s_(7*a+j)+.09*s_(13*a+2*j))*math.cos(a),r*q*(1+.13*s_(7*a+j)+.09*s_(13*a+2*j))*s_(a)) for a in np.linspace(0,6.283,70)];c.close_path();c.set_source_rgb(*cl_);c.fill()
    c.arc(0,0,r*1.06,3.5,5.0);c.set_source_rgba(1,.5,.45,.8);c.set_line_width(r*.08);c.set_line_cap(1);c.stroke();c.restore()
# ---------- место
def zal(t,li=1.):
    p=.78+.22*s_(t*6);return (ZAL*np.array([1.02,.86,.86])*.92*li+RD*RED*.22*p).astype(np.float32)
BW,BH=2760,1800;MO.W,MO.H=BW,BH;MO.YY,MO.XX=np.mgrid[0:BH,0:BW].astype(np.float32);MO.BX,MO.BY=965+420,560+420
def bossL(tb,k,cx,gy,squint=0.):                                     # босс слоем на большом холсте, чтобы щупальца не резало: → слой, перевод точки
    PR.W,PR.H=BW,BH
    try: b,(x,y),ro,op,Q=MO.boss(tb)
    finally: PR.W,PR.H=W,H
    M=np.float32([[k,0,cx-1385*k],[0,k,gy-1420*k]]);return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA),(lambda u,v:np.array([Q(u,v)[0]*k+M[0,2],Q(u,v)[1]*k+M[1,2]])),ro
def putboss(f,t,tb,k,cx,gy,dk=.95):
    b,Q,ro=bossL(tb,k,cx,gy);f=shad(f,[(cx,gy,520*k,70*k,.7)]);f=refl(f,b,gy,.22);f=comp(f,b,.9,int(15*k)+2,1.1,dk);x,y=Q(80,-150);h=np.exp(-((XX-x)**2+(YY-y)**2)/(2*(230*k)**2))[...,None];f+=h*np.array([92,62,8],np.float32)*(.55+.5*ro);return f,Q
def flash(c,x,y,r,an):
    c.save();c.translate(x,y);c.rotate(an)
    for q,cl_ in((1.,(1,.55,.08,.75)),(.62,(1,.9,.35,.95)),(.3,(1,1,.92,1))):
        c.new_path();[c.line_to(r*q*(1.5 if j==0 else 1. if j%2==0 else .42)*math.cos(j*math.pi/7),r*q*(1.5 if j==0 else 1. if j%2==0 else .42)*s_(j*math.pi/7)) for j in range(14)];c.close_path();c.set_source_rgba(*cl_);c.fill()
    c.restore()
def aim(b,n,x,y,r,tg,rec=0.,h=0.,low=.44):                          # автомат СТВОЛОМ В ЦЕЛЬ: ось ствола проходит через tg. → слой, дуло, направление
    sd=-1 if tg[0]<x else 1;fl=-sd;k=r*.0019;P=np.array([x+sd*r*.52,y-h-r+r*low]);d=np.array(tg,float)-P;d/=np.hypot(*d);P=P-d*rec*r*.10;an=math.atan2(-d[1],-d[0]) if fl>0 else math.atan2(d[1],d[0]);b=put(b,GUN[n],*P,k,an,(600,150),fl)
    T_=lambda u,v:P+k*np.array([(u-600)*fl*math.cos(an)-(v-150)*math.sin(an),(u-600)*fl*math.sin(an)+(v-150)*math.cos(an)])
    for u,v,q in((612,262,.15),(325,196,.0)): b=put(b,KU,*T_(u,v),r/300*.66,an+q*fl,None,fl)
    return b,T_(17,150),d
def fire(f,m,d,tg,r,k):                                             # вспышка у дула и след пули строго по стволу
    an=math.atan2(d[1],d[0]);p=m+d*r*.10;f=spin(f,lambda c:(c.move_to(*(m+d*r*.3)),c.line_to(*tg),c.set_source_rgba(1,.92,.5,.8),c.set_line_width(max(3,r*.02)),c.set_line_cap(1),c.stroke(),flash(c,*p,r*(.34+.08*s_(k*3.)),an)));return f+np.exp(-((XX-m[0])**2+(YY-m[1])**2)/(2*(r*.95)**2))[...,None]*np.array([90,60,18],np.float32)
def hits(f,P,t,k,q0=1.):                                            # зелёные брызги там, куда попало
    def fn(c):
        for ex,ey in P:
            for j in range(3):
                q=((t*9+j/3)%1);a=j*2.1+k
                for m in range(7): e=a+m*.9;c.arc(ex+math.cos(e)*(20+140*q),ey+s_(e)*(20+110*q)+120*q*q,(9*(1-q)+1)*q0,0,7);c.set_source_rgba(.45,1,.25,1-q*.7);c.fill()
            c.arc(ex,ey,26,0,7);c.set_source_rgba(1,.95,.6,.7);c.fill()
    return spin(f,fn)
T1,T2,T3,T4,T5=1.55,3.10,5.35,7.35,9.05                               # сцены: стреляет | хвастается | удар | поднял | огонь
GRIN=dict(CALM,U=.22,D=.12,by=-.42,bt=-.05,mw=.30,mc=.16,ps=.10,te=.10)
SHK=dict(SCARE,U=.33,D=.31,ps=.038,by=-.50,bt=-.16,mw=.13,my=.29,mx=-.16)
def ball(n,g,t,x,y,r,**k): return hero(n,g,t,x,y,r,**k)
def scene1(t):                                                      # Индия стреляет, босс моргает
    f=zal(t);sh_=t>.25 and t<1.2;f,Q=putboss(f,t,1.2+t*.5 if t<.9 else 3.05+(t-.9)*.5,.80,700,905);ex,ey=Q(80,-150);U=Buf((1,0,0));k=int(t*30)//3
    x,y,r=1470,985,268;rc=(1-((t*10)%1)) if sh_ else 0;g=A(BRAVE,yaw=-.50,px=-.9,py=-.35,cl=.30+.08*s_(t*30),mw=.26,by=-.24,bt=.14) if t<1.2 else A(GRIN,yaw=mx(-.5,0,ss(t,1.2,1.45)),cl=.2);dn=ss(t,1.2,1.45)
    b=ball('in',g,t,x+8*rc,y,r,h=3*rc,rot=.02*rc,gun=0,S=ST(t,1.5));tg=np.array([ex,ey])*(1-dn)+np.array([ex,y+60])*dn;b,m,d=aim(b,'in',x+8*rc,y,r,tg,rc)
    if sh_: f=hits(f,[(ex,ey)],t,k)
    f=shad(f,[(x,y,r*1.05,r*.2,.6)]);f=refl(f,b,y);f=comp(f,b,.75,12)
    if sh_ and (t*10)%1<.55: f=fire(f,m,d,tg,r,k)
    return cam(f,mx(1.06,1.16,ss(t,0,1.5)),mx(900,1120,ss(t,.9,1.5)),600,3*nz(t*3,1)*sh_,3*nz(t*3,4)*sh_)
SX,SY,SR=1010,985,300                                               # Индия крупно
def blur_bg(t,tb,z=1.35,bl=5,cx=880,cy=560,dk=.9):
    f=zal(t);f,Q=putboss(f,t,tb,.86,720,930,dk);f=cam(f,z,cx,cy);return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),bl/2),(W,H))
def scene2(t):                                                      # хвастается, сзади поднимается щупальце; удар
    hit=t-T2;bg=blur_bg(t,1.3+(t-T1)*.35 if hit<0 else 1.85+hit*.10 if hit<.0 else 1.2+hit*.3);f=bg;x,y,r=SX,SY,SR
    if hit<0:
        u=ss(t,2.2,3.0);q=max(0,1-(-hit)/.10)                       # замах
        S_=Buf((1,0,0));tip=np.array([mx(60,430,u),mx(900,150,u)]);tip=tip+np.array([-90,-60])*ss(t,2.95,3.06);spear(S_,((-160,980),(-120,520),(mx(-80,120,u),mx(500,-40,u)),tip),1.45,wob=22,t=t);f=comp(f,S_.B,.9,12)
        tl=1. if t<2.55 else 0;g=dict(A(GRIN,yaw=.08*s_(t*5),px=.2*s_(t*3)),cl=.10+.22*abs(s_((t-T1)*8.2)) if t<2.75 else .12) if t<2.8 else A(GRIN,U=.27,D=.2,px=-.9*ss(t,2.8,2.92),yaw=-.12,mc=-.02,cl=.05)
        jp=abs(s_((t-T1)*7.5))*46*(t<2.75);b=ball('in',g,t,x,y,r,h=jp,rot=.06*s_(t*7.5)*(t<2.75),gun=0,S=ST(t,2.));b=put(b,KU,x-r*1.12,y-r*1.25-jp-24*abs(s_(t*7.5)),1.,-.5,None,1);b=put(b,KU,x+r*1.12,y-r*1.25-jp-24*abs(s_(t*7.5+.6)),1.,.5,None,-1)
        dk=1-.30*u;f=shad(f,[(x,y,r,r*.2,.6)]);f=refl(f,b,y);f=comp(f,b,.7,13,dk=dk);return cam(f,1.04+.06*ss(t,T1,3.),mx(960,930,u),560)
    st=ss(hit,0,.07);sett=math.exp(-hit*7);lift=ss(hit,1.75,2.25);push=46*sett*math.cos(hit*30)*st;x=x+30*st+push;yy=y-60*lift**2-14*st
    wx_,wy_=x+.50*r,yy-r*.56;trm=s_(hit*47)*2.2*(hit>.3)
    x+=trm;eyes=hit>.55;g=dict(SHK,cl=mx(.34,.13,ss(hit,.1,.5)),px=mx(0,.35,ss(hit,.5,.75)),py=mx(-.1,.95,ss(hit,.5,.75)),pitch=mx(0,.10,ss(hit,.5,.75)))
    if hit>1.35: g.update(py=.0,px=0,U=.27,D=.24,lid=.35,cl=.10+.05*s_(hit*20),mc=-.08)
    b=ball('in',g,t,x,yy,r,h=0,sq=.10*sett,rot=.10*st*math.exp(-hit*3)+.05*lift+.012*s_(hit*40),gun=0,S=ST(t,.8,up=0) if hit>.4 else dict(ST(t,1.),up=.35*math.exp(-hit*6)))
    b=put(b,KU,mx(x-r*1.12,x-r*.80,ss(hit,.6,1.)),mx(yy-r*1.3,yy-r*.25,ss(hit,.2,1.))+3*s_(hit*31),1.,mx(-.5,.9,ss(hit,.4,1.)),None,1);b=put(b,KU,mx(x+r*1.15,x+r*1.05,ss(hit,.2,.9)),mx(yy-r*1.3,yy-r*.95,ss(hit,.2,.9))+3*s_(hit*29),1.,.4,None,-1)
    BK_=Buf((1,0,0));spear(BK_,((-200,900),(80,60),(x-r*.9,yy-r*2.2),(x-.05*r,yy-r*.95)),1.55,6,mx(500,640,st),wob=8*(1+4*sett),t=t)
    F=Buf((1,0,0));F.B=BK_.B.copy();_b=np.ascontiguousarray(b.astype(np.float32));PR.Lb.over(PR.p_(F.B),PR.p_(_b),PR.ctypes.c_long(W*H))
    msk=b[...,3:]
    def bl1(c):                                                     # кровь по шару: из раны и изо рта
        q=ss(hit,.12,1.5);wound(c,wx_,wy_,74*st,1,1.05,.2)
        for j,(dx,l,w_,dl) in enumerate(((-58,.44,26,.0),(-20,.60,34,.12),(26,.50,24,.05),(62,.36,28,.2))): run(c,wx_+dx,wy_+40,r*l*ss(hit,.10+dl,1.3+dl),w_,j*1.7,-.05)
        m=ss(hit,.62,1.7);mxx,my=x-.20*r,yy-r*1.0+.29*1.24*r+.05*r
        run(c,mxx-.17*r,my+.05*r,r*.50*m,24,2.,-.10);run(c,mxx+.13*r,my+.09*r,r*.30*ss(hit,.9,1.8),17,.6,.06)
    Bq=Buf((1,0,0));Bq.draw(bl1);q_=np.ascontiguousarray((Bq.B*np.clip(msk*1.0,0,1)).astype(np.float32));PR.Lb.over(PR.p_(F.B),PR.p_(q_),PR.ctypes.c_long(W*H))
    tx,ty=wx_+r*mx(.1,1.42,st)+22*sett*math.cos(hit*34),wy_+r*mx(0,.42,st)+10*s_(hit*5)*(hit>.4);front(F,wx_,wy_,66,((wx_-62,wy_-4),(wx_+r*.42,wy_-14),(wx_+r*.95,wy_-r*.02),(tx,ty)),1.36,wob=5+20*sett,t=t)
    def bl2(c):                                                     # кровь на острие и капли
        lip(c,wx_,wy_,68*st+1)
        for j,(u,l,w_) in enumerate(((.18,.30,26),(.42,.20,20),(.66,.15,15))): X=mx(wx_,tx,u)+10;run(c,X,wy_+r*(.17-.10*u)+(ty-wy_)*u*u,r*l*ss(hit,.15+.1*j,1.1+.1*j)*(1+.1*s_(hit*3+j)),w_,j,.02)
        for j in range(5):
            ph=(hit*1.35+j*.27)%1;X=(mx(wx_,tx,.18+.2*(j%3))+10,wx_-30,x-.36*r)[j%3 if j<3 else j-3];Y0=wy_+r*.42
            if hit>.5+.1*j: drop(c,X,Y0+(H-Y0)*ph*ph*1.05,11-2*(j%3),0,1.1)
        splash(c,wx_+40,wy_,hit,1.,.15)
    F.draw(bl2);f=shad(f,[(x,y,r*(1-.15*lift),r*.2,.6)]);f=spin(f,lambda c:(pud(c,wx_+10,y+34,150*ss(hit,.6,2.2)),pud(c,x-.3*r,y+26,60*ss(hit,1.,2.2))));f=comp(f,F.B,.55,13)
    f=f*(1+.9*max(0,1-abs(hit-.02)/.05));z=mx(1.10,1.0,st)+.10*ss(hit,.35,1.7);sk=sh(t,T2,34,6);return cam(f,z,mx(930,1040,ss(hit,.2,1.2)),mx(560,610,ss(hit,.3,1.4)),*sk)
def scene3(t):                                                      # поднял над всеми, каска падает; стряхнул
    u=t-T3;f=zal(t);f,Q=putboss(f,t,3.85+u*.72,.80,640,905);root=Q(300,40);thr=ss(u,1.38,1.58);up=ss(u,0,.55);r=132
    x=mx(1130,1300,up)+10*s_(u*4)-150*ss(u,1.12,1.36)*(1-thr);y=mx(700,395,up)+8*s_(u*5)-40*ss(u,1.12,1.36);F=Buf((1,0,0));fly=u-1.50
    OD['k_in'],kp=(NOK if u>.42 else KIN),0;wx_,wy_=x+.46*r,y-r*.54
    g=dict(SHK,U=.14,D=.12,lid=.75,cl=.16,mc=-.08,roll=0,py=.2)
    def drw(X,Y,ro):
        b=ball('in',g,t,X,Y,r,rot=ro,gun=0,S=ST(t,.4));B_=Buf((1,0,0));ca,sa=math.cos(ro),s_(ro);O=(X,Y-r);T_=lambda a,b_:(O[0]+(a*ca-b_*sa)*r,O[1]+(a*sa+b_*ca)*r)
        def bl(c):
            wound(c,*T_(.46,.46),34,1,1,.2);p=T_(.44,.58);[run(c,p[0]+dx,p[1],r*l,w_,j) for j,(dx,l,w_) in enumerate(((-22,.36,13),(4,.42,16),(24,.28,12)))];q=T_(-.32,.46);run(c,*q,r*.46,11,1)
        B_.draw(bl);q_=B_.B*b[...,3:];return (b*(1-q_[...,3:])+q_).astype(np.float32)
    if fly<0:
        spear(F,(root,root+(210,-60),(x-r*3.4,y-r*2.6),(x-.05*r,y-r*.95)),.92,6,640,wob=10,t=t);F.draw(lambda c:collar(c,*root,74,t));b=np.ascontiguousarray(drw(x,y,.10+.05*s_(u*6)));PR.Lb.over(PR.p_(F.B),PR.p_(b),PR.ctypes.c_long(W*H));front(F,wx_,wy_,30,((wx_-28,wy_-2),(wx_+r*.45,wy_-6),(wx_+r,wy_),(wx_+r*1.42,wy_+r*.38+6*s_(u*9))),.62,wob=4,t=t)
        F.draw(lambda c:[run(c,wx_+r*(.3+.35*j),wy_+r*(.08+.04*j),r*(.30-.07*j),11-2*j,j) for j in range(3)])
    else:
        a=min(1,fly/.42);X=x+980*a;Y=y-150*a+420*a*a;spear(F,(root,root+(210,-80),(x-190+200*a,y-r*2.4),(x+r*2.4,y-40+90*s_(a*3))),.92,6,984,wob=16,t=t);F.draw(lambda c:collar(c,*root,74,t));b=np.ascontiguousarray(drw(X,Y,5.5*a)*(1-.55*a*np.array([1,1,1,0],np.float32)));PR.Lb.over(PR.p_(F.B),PR.p_(b),PR.ctypes.c_long(W*H));F.draw(lambda c:splash(c,x+r,y-r*.4,fly,1.4,-.2,.7))
    f=comp(f,F.B,.7,8,dk=.96)
    kt=u-.42;GYk=1000                                               # каска: падает, подпрыгивает, катится к Канаде
    EYE=Q(80,-150);CR=[('us',1020,1030,190,A(PAN,yaw=-.12,px=.6,py=-.95,cl=.22)),('jp',215,1040,178,A(PAN,yaw=.32,px=.8,py=-.9,U=.24,cl=.10)),('ca',1590,1035,205,A(PAN,yaw=-.28 if u<1.05 else -.15,px=-.6,py=-.9 if u<1.05 else .9,cl=.16,mw=.2))]
    def dd(c):
        for j in range(9):
            t0=.25+j*.13;q=u-t0
            if 0<q<.55 and t0<1.45: drop(c,wx_+r*(.25+.35*(j%3)),wy_+r*.4+1900*q*q,9-(j%3)*2,0,1.3)
            if q>.5: pud(c,wx_+r*(.25+.35*(j%3))+(j*37%50)-20,1012+(j%3)*12,34+8*(j%4))
    f=spin(f,dd)
    for n,X,Y,rr,g_ in CR: f=shad(f,[(X,Y,rr*1.05,rr*.2,.6)]);b=ball(n,g_,t,X,Y,rr,h=3*abs(s_(t*19+X)),rot=.02*s_(t*23+X),gun=0);b=aim(b,n,X,Y,rr,EYE)[0] if n!='ca' else b;f=refl(f,b,Y);f=comp(f,b,.75,9,dk=.96)
    if kt>0:
        tf=math.sqrt(2*(GYk-330)/3000.);X=mx(x,1290,min(1,kt/(tf+.35)))+0;h_=0
        if kt<tf: Y=330+1500*kt*kt;an=1.6*kt/tf
        else: q=kt-tf;h_=max(0,95*s_(q/.24*math.pi)) if q<.24 else max(0,30*s_((q-.24)/.14*math.pi)) if q<.38 else 0;Y=GYk-h_;an=1.6+5.6*ss(q,0,.75)+.10*s_(q*14)*math.exp(-q*3);X=mx(X,1372,ss(q,0,.7))
        b=np.zeros((H,W,4),np.float32);b=put(b,KIN,X,Y-62,r/300*.98,an if kt<tf+.75 else an);f=shad(f,[(X,GYk+6,70,14,.5*(1-h_/140))]);f=comp(f,b,.6,5)
    OD['k_in']=KIN;z=mx(1.10,1.02,up)+.05*ss(u,1.0,1.4);return cam(f,z,mx(1020,960,up)+40*ss(u,1.,1.4),mx(560,560,up),*(sh(t,T3+1.5,16)))
KIN=OD['k_in'];NOK=np.zeros_like(KIN)
def scene4(t):                                                      # США: ОГОНЬ! и оба бьют боссу в глаз
    u=t-T4;fi=u>.60;k=int(t*30)//2;on=fi and k%2==0;f=zal(t);f,Q=putboss(f,t,4.30+u*.62,.84,690,930);E1=Q(80,-150)+np.array([14*s_(k*2.1),12*s_(k*1.3)]);E2=Q(30,-120)
    if fi: f=hits(f,[E1,Q(-40,-190)+np.array([10*s_(k),0])],t,k,1.2)
    e=(.9 if .12<u<.62 else .15 if u<.12 else .55+.2*s_(t*40));rc=1. if on else .25
    x,y,r=170,1000,190;on2=fi and k%2==1;b=ball('jp',A(BRAVE,yaw=.45,px=.9,py=-.4,cl=.05),t,x-6*on2,y,r,gun=0,S=ST(t,1.4));tj=Q(-40,-190);b,m,d=aim(b,'jp',x-6*on2,y,r,tj,1. if on2 else .2);f=shad(f,[(x,y,r,r*.2,.6)]);f=refl(f,b,y);f=comp(f,b,.8,9)
    if on2: f=fire(f,m,d,tj,r,k)
    x,y,r=1490,1000,285;b=ball('us',A(BRAVE,U=.24,D=.17,by=-.22,bt=.22,ps=.07,mw=.30,cl=.40*e,my=.25,yaw=-.42,px=-.85,py=-.3),t,x+9*on,y,r,h=4*on,rot=.02*on,gun=0,S=ST(t,2.2));b,m,d=aim(b,'us',x+9*on,y,r,E1,rc if fi else 0,low=.56);f=shad(f,[(x,y,r,r*.2,.6)]);f=refl(f,b,y);f=comp(f,b,.8,13)
    if on: f=fire(f,m,d,E1,r,k)
    q=ss(u,.55,.75);return cam(f,mx(1.32,1.03,q)+.03*u,mx(1330,960,q),mx(640,560,q),(7 if fi else 2)*nz(t*3,1),(7 if fi else 2)*nz(t*3,5))
# ---------- срез: обожжённая кровь
def mkcut(n=720):
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32);u=(xx-n/2)/(n/2);v=(yy-n/2)/(n/2);rr=np.sqrt(u*u+v*v);g=np.random.default_rng(12)
    def ns(s,k=1.): a=cv2.GaussianBlur(cv2.resize(g.random((n//s+3,n//s+3)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC),(0,0),s*.3);return np.clip((a-a.mean())/(a.std()*2.6)*.5+.5,0,1)
    a1,a2,a3,a4=ns(90),ns(34),ns(12),ns(5);m=(a1*.45+a2*.35+a3*.2)[...,None]
    c=np.array([.30,.012,.018])*(1-m)+np.array([.56,.022,.022])*m                                     # мокрое красное
    ch=np.clip((a2*.55+a1*.30+rr*.72-.79)/.16,0,1)[...,None];c=c*(1-ch)+(np.array([.060,.022,.018])+.07*a4[...,None]*np.array([1,.55,.4]))*ch   # корка: чёрная, к краю сплошная
    ed=np.exp(-((ch[...,0]-.5)/.20)**2)*np.clip(a3*1.8-.45,0,1);c=c+ed[...,None]*np.array([.85,.24,.03])*.75      # тлеет граница корки
    cr=np.exp(-((a2-.5)/.018)**2)*(ch[...,0]>.6);c=c+cr[...,None]*np.array([1.,.32,.04])*.8                        # жар в трещинах
    gx=cv2.Sobel(cv2.GaussianBlur(a2*.6+a3*.4,(0,0),3),cv2.CV_32F,0,1);hl=np.clip(-gx*9-.42,0,1)*(1-ch[...,0]);hl=hl**1.3;c=c+hl[...,None]*np.array([1.,.62,.56])*.8          # мокрый блеск
    ri=np.exp(-((rr-.955)/.018)**2)*(.55+.45*a3);c=c+ri[...,None]*np.array([1.,.42,.05])*.95;al=np.clip((1-rr)*n/2/1.5,0,1)[...,None];c=np.clip(c,0,1);return np.concatenate([c*al,al],2).astype(np.float32)
CUT=mkcut()
def dolki2(f,b,x,y,r,u,al,t):                                       # дольки едут врозь, на срезах обожжённая кровь
    C=(-1.6,-.58,-.2,.2,.58,1.6);cy=y-r;sm=[]
    f=spin(f,lambda c:[pud(c,x+dx*r*(1+.3*ss(u,.2,1.2)),y+18+j*7,a_*ss(u,.35+.08*j,1.6)) for j,(dx,a_) in enumerate(((-.75,95),(-.2,120),(.5,140),(1.15,90)))])
    for i in range(4,-1,-1):
        a=ss(u,.05+.05*(4-i),.85+.05*(4-i));ph=a*(.10+.085*i);dx=(i-2)*r*.34*a;c0,c1=C[i],C[i+1];m=(np.clip((XX-(x+c0*r))/1.5+.5,0,1)*np.clip(((x+c1*r)-XX)/1.5+.5,0,1))[...,None];px,py=x+(c0+c1)/2*r if abs(c0)<1.1 and abs(c1)<1.1 else x+(c1 if c0<-1 else c0)*r,y
        co,si=math.cos(ph),math.sin(ph);M=np.float32([[co,-si,px+dx-co*px+si*py],[si,co,py-si*px-co*py]]);q=cv2.warpAffine((b*m).astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR);f=comp(f,q,al,10)
        if abs(c1)<1 and a>.03:
            hh=r*math.sqrt(1-c1*c1)*.985;w=max(hh*.42*a,1.);cx_=x+c1*r;n=CUT.shape[0];L=np.array([[w/(n/2),0,cx_-w],[0,hh/(n/2),cy-hh]]);G=np.vstack([M,[0,0,1]])@np.vstack([L,[0,0,1]]);q=cv2.warpAffine(CUT,G[:2].astype(np.float32),(W,H),flags=cv2.INTER_AREA);f=f*(1-q[...,3:])+q[...,:3]*255*(.97+.05*s_(t*17+i))
            gl=np.clip(q[...,0]-.62,0,1)*(q[...,1]<.62);f+=cv2.resize(cv2.GaussianBlur(cv2.resize(gl,(W//4,H//4)),(0,0),7),(W,H))[...,None]*np.array([255,70,10],np.float32)*1.1
            T_=lambda X,Y:(M[0,0]*X+M[0,1]*Y+M[0,2],M[1,0]*X+M[1,1]*Y+M[1,2])
            def dr(c,hh=hh,w=w,i=i):
                for j,(k_,l,wd) in enumerate(((-.55,.30,14),(-.05,.42,19),(.45,.26,13))):
                    X,Y=T_(cx_+w*k_,cy+hh*math.sqrt(max(0,1-k_*k_))*.93);run(c,X,Y,max(0,min(r*l*ss(u,.3+.1*j,1.5+.1*j),y+20-Y)),wd,i+j)
            f=spin(f,dr);sm.append(T_(cx_,cy-hh*.75))
    def smk(c):
        for i,(X,Y) in enumerate(sm):
            for j in range(9): q=(t*.55+j/9+i*.13)%1;c.arc(X+30*s_(j*2.1+t*2+i)*(.3+q),Y-230*q,10+34*q,0,7);c.set_source_rgba(.62,.56,.54,.17*(1-q)*ss(u,.1,.6)*min(1,q*8));c.fill()
    return spin(f,smk)
P_.dolki=lambda f,b,x,y,r,u,al:dolki2(f,b,x,y,r,u,al,P_._t)
_sc=P_.scene
TL=2.6                                                              # длина куска с лазером: 18,6…20,85 пробы, потом держим
def frameU(t):
    if t<TL+.0: P_._t=18.55+t*(20.84-18.55)/TL;return FL(_sc(P_._t))
    t-=TL;f=scene1(t) if t<T1 else scene2(t) if t<T3 else scene3(t) if t<T4 else scene4(t);return FL(f)
TT=TL+T5
if __name__=='__main__':
    cv2.setNumThreads(1);go=lambda t:frameU(t).astype(np.uint8)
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
