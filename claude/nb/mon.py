# mon.py Z|B s лист t… | Z|B r от до папка — сцены: зомби в туннеле, босс
from zombi import *
from pes_rig import mix as mx,leg
W,H=1920,1080;PR.W,PR.H=W,H;FPS=30
BGT=np.array(Image.open('/home/claude/z/re/tun.png').convert('RGB').resize((W,H))).astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.55*np.clip((((XX-960)/1120)**2+((YY-540)/720)**2),0,1.3)[...,None]
RD=np.exp(-(((XX-1000)/520)**2+((YY-520)/330)**2))[...,None]
BT={n:ztex(n) for n in('b_telo','b_shup','b_kolba','b_zub','z_volosy','z_ochki','e_yazyk')}
def nz(t,s=0): return .5*math.sin(t*12.9+s)+.3*math.sin(t*31.7+s*2)+.2*math.sin(t*57+s*3)
def fl(t): v=1.-.55*max(0,nz(t*.8,3)-.35)*2;return max(.35,v)                          # мигание света
def cam(img,z,cx,cy,dx=0,dy=0): return cv2.warpAffine(img,np.float32([[z,0,960-cx*z+dx],[0,z,540-cy*z+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def bgl(t,li,red=.5): return BGT*li*np.array([1.05,.86,.88])*(1-.45*RD*red)+RD*np.array([150,16,10])*red*(.75+.25*math.sin(t*5.2))
def comp(f,B,rimc=(190,36,22),rk=1.,off=8,g=(1.,.93,.92),dk=1.):
    a=B[...,3];up=cv2.GaussianBlur(np.roll(a,off,0),(0,0),off*.6);rim=np.clip(a-up,0,1)*a;C=B[...,:3]*255*np.array(g)*dk+rim[...,None]*np.array(rimc)*rk;return f*(1-B[...,3:])+C
def shad(f,L):
    s=np.zeros((H//4,W//4),np.float32)
    for x,y,a,b,k in L: cv2.ellipse(s,(int(x/4),int(y/4)),(max(1,int(a/4)),max(1,int(b/4))),0,0,360,k,-1)
    return f*(1-cv2.resize(cv2.GaussianBlur(s,(0,0),4),(W,H))[...,None])
def refl(f,B,gy,k=.25):
    ys=(2*gy+6-np.arange(H)).astype(int);ok=(ys>=0)&(ys<H)&(np.arange(H)>gy);r=np.zeros_like(B);r[ok]=B[ys[ok]];r=cv2.GaussianBlur(r,(0,0),6,sigmaY=11);fd=(k*np.clip(1-(np.arange(H)-gy)/300.,0,1))[:,None,None];return f*(1-r[...,3:]*fd)+r[...,:3]*255*fd
# ------------------------------------------------ зомби
gr=lambda d:565+1429/d;sx=lambda X,d:1020-130/d+X*1123/d
def walk(i,t):
    """→ d, X, h, rot, sq, лицо, руки"""
    s=math.sin
    if i==0:                                                       # хромает: длинный шаг, короткий припад
        p=(t*.85)%1;d=7.0-.78*t-.25*s(p*6.28)/6.28*2;st=abs(s(p*math.pi));h=.20*(s(p/.62*math.pi) if p<.62 else .35*s((p-.62)/.38*math.pi));lg=-.16 if p<.62 else .30*s((p-.62)/.38*math.pi)
        return d,-1.75+.10*s(t*2.6),h,lg+.04*s(t*3),.10*(1-min(1,h*9))+.02,dict(yaw=.12*s(t*1.3),roll=.1*s(t*2),cl=.30+.10*s(t*2.1),px=.2),[(.80,.36+.07*s(t*4),-.62+.2*s(t*3.1),0,1),(-.80,.44+.07*s(t*4+2),-.4+.2*s(t*2.7+1),1,-1)]
    if i==1:                                                       # шатается как пьяный
        a=t*1.55;d=8.6-.78*t;return d,.55+.55*s(a),.05*abs(s(a*2)),.36*math.cos(a),.05+.05*s(a*2),dict(yaw=.45*math.cos(a),roll=.15*s(a),cl=.26+.12*s(t*3),px=.4*math.cos(a)),[(.84,.30+.12*s(a*2),-.2-.5*s(a),0,1),(-.84,.40-.12*s(a*2),-.2+.5*s(a),0,-1)]
    if i==2:                                                       # ползёт, подтягиваясь руками
        p=(t*1.05)%1;pull=ss(p,.35,.95);d=5.9-.44*(t*1.05//1+pull);l=(int(t*1.05)%2)*2-1;r_=1-ss(p,0,.35) if p<.35 else pull
        re=ss(p,0,.35)-pull;return d,-.55+.12*l*re,0.,.10*l*re+.06*s(t*9)*pull,.33-.08*pull,dict(yaw=.15*l,pitch=-.12,cl=.24+.16*pull,mw=.36,py=-.4),[(.80,.62-.20*re*(l>0),-.15,0,1),(-.80,.62-.20*re*(l<0),-.15,0,-1)]
    if i==4:                                                       # дёргается судорогой
        k=1. if (t*1.3)%1<.42 else .12;j=k*(s(t*47)*.6+s(t*71)*.4);d=6.6-.52*t+.10*k*s(t*40);return d,1.70+.05*j,.05*abs(j),.18*j+.10,.06+.08*abs(j),dict(yaw=.3*j,roll=.2*j,cl=.22+.22*abs(j),px=.7*j),[(.84,.38,-.5+.8*j,1,1),(-.84,.30,-.7-.7*j,0,-1)]
    if i==3:                                                       # бегун, в конце прыгает в камеру
        u=t-2.7
        if u<0: return 99,0,0,0,0,{},[]
        a=u*15;d=15-4.9*u if u<2.45 else 3.0-1.62*ss(u,2.45,3.05);X=mx(.9,.10,ss(u,.2,2.3));j=ss(u,2.45,3.05);h=.26*abs(s(a*.5)) if j<=0 else .14+.55*j
        return d,X,h,(.17*s(a*.5))*(1-j)-.12*j,.13*(1-min(1,h*8))*(1-j),dict(U=.24,D=.21,ps=.035,lid=0,cl=mx(.38,.54,j),mw=mx(.30,.36,j),pitch=0),[(.88,.05-.25*j+.08*s(a),-.9+.35*s(a),0,1),(-.88,.05-.25*j-.08*s(a),-.9-.35*s(a),0,-1)]
TZ=6.0
def sceneZ(t):
    li=(.62*fl(t))*ss(t,0,.5);f=bgl(t,li,.55);L=[];W_=[(i,)+walk(i,t) for i in range(5)];W_.sort(key=lambda q:-q[1])
    for q in W_:
        i,d,X,h,ro,sq,g,hs=q
        if d>16: continue
        x,y=sx(X,d),gr(d);r=600/d*(1.0 if i!=1 else 1.06);f=shad(f,[(x,y,r*1.05,r*.20,.65*(1-min(.8,h)))]);B=Buf((1,0,0));zombi(B,i,g,t,x,y-h*r*2,r,ro,sq,hs)
        f=refl(f,B.B,y,.22*(1-min(1,h)));fog=min(1,max(0,(d-3.)/9));f=comp(f,B.B,(210,40,24),1.1,max(3,int(r*.045)),(1-.10*fog,.92-.32*fog,.90-.32*fog),(.78+.30*fl(t))*(1-.46*fog))
    z=1.24-.18*ss(t,0,5.);am=(3+16*ss(t,5.0,5.6));hh=540/z;f=cam(f,z,985,min(640,H-hh-am*.5/z-1),am*math.sin(t*53)*.5,am*math.sin(t*67)*.5)
    return f*VG*(1-ss(t,5.80,5.92))
# ------------------------------------------------ босс
BX,BY=965,560
def tent(B,root,k,nodes,dark=1.,flip=1):
    c=curve(nodes,20,(0,0));root=np.array(root,float);B.strip(BT['b_shup'],95,6,984,lambda u:(root+c(u)[0]*k,c(u)[1]),dark,64,flip,k)
TS=((-210,-250,-2.25,.86,0.),(190,-270,-.95,.90,1.4),(-330,40,3.05,.92,2.6),(330,20,.10,.92,3.9),(-250,250,2.55,.80,5.1),(260,250,.62,.80,.7))
def boss(t,dark_only=0.):
    s=math.sin;ro=ss(t,4.0,4.35)*(1-.75*ss(t,5.45,5.65))+.75*ss(t,5.85,6.05)*ss(t,4.,4.1);br=s(t*2.4);jl=.5*s(t*61)+.5*s(t*47);sw=1+.022*br+.075*ro;up=-14*br-34*ro;cx=BX+4*jl*ro;cy=BY+up
    B=Buf((1,0,0));K=.92
    for x,y,a,k,sd in((-235,-330,-.42,.92,0),(215,-345,.36,1.0,1),(20,-420,.02,.80,2)): B.rigid(BT['b_kolba'],(112,440),(cx+x*sw,cy+y*sw+70),a+.03*s(t*2+sd),k,1.)
    B.rigid(BT['z_volosy'],(450,610),(cx,cy),.02*s(t*3),1.42*sw,.95)
    def T(i,x,y,a,k,p):
        side=-1 if math.cos(a)<0 else 1;hit=max(0,1-abs(t-(1.95 if i==4 else 2.55))/.28) if i in(4,5) else 0;w=.50+.35*ro;v=1.7+.8*ro
        n=[(j*110,a+side*(-.55*ro*(j/9))+w*(j/9)**.8*2.0*s(t*v+p-j*.62)*(.6 if i>3 else 1)+side*(j/9)**2*(1.1 if i<4 else .25)+side*hit*.8*(j/9)) for j in range(10)];tent(B,(cx+x*sw,cy+y*sw),k*(.95 if i<4 else .9),n,.80 if i<4 else 1.,side)
    for i in range(4): T(i,*TS[i])
    # тело-желе
    tex=BT['b_telo'];n=18;P=[];U=[];I=[]
    for a in range(n+1):
        for b in range(n+1):
            u,v=1160*a/n,1080*b/n;x,y=u-580,v-560;r=math.hypot(x,y)/440;th=math.atan2(y,x);q=K*sw*(1+.020*r*s(3*th+t*3.1)+.014*r*s(5*th-t*4.3)+.012*ro*s(9*th+t*40)*r);P.append((cx+x*q*(1+.02*br),cy+y*q*(1-.03*br)));U.append((u,v))
    for a in range(n):
        for b in range(n): j=a*(n+1)+b;I+=[(j,j+1,j+n+1),(j+1,j+n+2,j+n+1)]
    B_=B;B=Buf((1,0,0));B.mesh(tex,P,U,I)
    d=np.sqrt(((XX-cx+120)/480)**2+((YY-cy+150)/480)**2);inb=(((XX-cx)/470)**2+((YY-cy)/470)**2<1)[...,None];sh=np.clip(1.22-.62*d**1.6,.34,1.2)[...,None];B.B[...,:3]=np.where(inb,np.minimum(B.B[...,:3]*sh,B.B[...,3:]),B.B[...,:3]*.62);_q=np.ascontiguousarray(B.B);PR.Lb.over(PR.p_(B_.B),PR.p_(_q),PR.ctypes.c_long(W*H));B=B_
    Q=lambda x,y:np.array([cx+x*K*sw*(1+.02*br),cy+y*K*sw*(1-.03*br)])
    op=mx(ss(t,.25,.75),1,ss(t,.8,1.)); blink=max(0,1-abs((t-3.25))/.10);op*=1-blink;lk=(mx(.55*s(t*1.9),0,ss(t,3.6,4.)),mx(.25*s(t*1.3),.1,ss(t,3.6,4.)))
    mo=mx(.16+.06*br,1.,ro)+.05*jl*ro
    def face(c):
        # прыщи: надуваются и лопаются
        for j,(x,y,r,ph) in enumerate(((-300,-150,30,0),(300,-200,36,.35),(-150,-330,24,.6),(330,60,26,.8),(-350,90,28,.2))):
            u=(t*.55+ph)%1;rr=r*(ss(u,0,.8) if u<.86 else 0);p=Q(x,y)
            if rr>2:
                for q_,cl_ in((1.7,(.3,1,.15,.18)),(1.,(.09,.28,.05,1)),(.86,(.36,.92,.2,1))): c.arc(*p,rr*q_,0,7);c.set_source_rgba(*cl_);c.fill()
                c.arc(p[0]-rr*.3,p[1]-rr*.35,rr*.26,0,7);c.set_source_rgb(.95,1,.8);c.fill()
            elif u>=.86:
                for m in range(7): a=m*.9;e=(u-.86)/.14;c.arc(p[0]+math.cos(a)*r*2.4*e,p[1]+math.sin(a)*r*2.4*e+40*e*e,5*(1-e)+1,0,7);c.set_source_rgba(.36,.95,.2,1-e*.6);c.fill()
        # огромный глаз
        x,y=Q(80,-150);R0=150*(1+.05*ro)
        for q_,al in((2.1,.05),(1.6,.08),(1.3,.13)): c.arc(x,y,R0*q_,0,7);c.set_source_rgba(1,.78,.12,al*op);c.fill()
        c.arc(x,y,R0*1.13,0,7);c.set_source_rgb(.20,.03,.07);c.fill();c.save();c.arc(x,y,R0,0,7);c.clip()
        g=cairo.RadialGradient(x-30,y-40,20,x,y,R0);g.add_color_stop_rgb(0,1,.95,.55);g.add_color_stop_rgb(.65,1,.80,.18);g.add_color_stop_rgb(1,.78,.36,.05);c.set_source(g);c.paint()
        rn=np.random.default_rng(3)
        for m in range(22):
            a=m*.2856;p=[x+R0*math.cos(a),y+R0*math.sin(a)];c.move_to(*p);rr=R0
            for h_ in range(4): rr-=R0*.11;a+=rn.uniform(-.13,.13);c.line_to(x+rr*math.cos(a),y+rr*math.sin(a))
            c.set_source_rgba(.75,.05,.03,.8);c.set_line_width(rn.uniform(2,5));c.stroke()
        ix,iy=x+lk[0]*R0*.45,y+lk[1]*R0*.45;ir=R0*.50;g=cairo.RadialGradient(ix,iy,6,ix,iy,ir);g.add_color_stop_rgb(0,1,.55,.05);g.add_color_stop_rgb(.7,.93,.24,.02);g.add_color_stop_rgb(1,.35,.04,.02);c.arc(ix,iy,ir,0,7);c.set_source(g);c.fill()
        for m in range(30): a=m*.2094;c.move_to(ix+ir*.35*math.cos(a),iy+ir*.35*math.sin(a));c.line_to(ix+ir*.93*math.cos(a),iy+ir*.93*math.sin(a));c.set_source_rgba(1,.85,.2,.5);c.set_line_width(2.6);c.stroke()
        c.save();c.translate(ix,iy);c.scale(ir*mx(.24,.10,ro),ir*.86);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.03,0,.01);c.fill();c.arc(ix-ir*.38,iy-ir*.42,ir*.19,0,7);c.set_source_rgb(1,1,.95);c.fill();c.arc(ix+ir*.3,iy+ir*.38,ir*.08,0,7);c.set_source_rgba(1,1,.95,.8);c.fill()
        lt=y-R0*1.05+R0*mx(1.12,.42-.25*ro,op);lb=y+R0*1.05-R0*mx(.95,.16,op)                    # веки: злой наклон
        for sg,yy,sl in((-1,lt,.30),(1,lb,-.06)): c.move_to(x-R0*1.2,yy+R0*sl*-1.1*0+sl*R0*.75);c.curve_to(x-R0*.4,yy+sg*R0*-.12,x+R0*.4,yy+sg*R0*-.12,x+R0*1.2,yy-sl*R0*.55);c.line_to(x+R0*1.2,y+sg*R0*1.3);c.line_to(x-R0*1.2,y+sg*R0*1.3);c.close_path();c.set_source_rgb(.44,.09,.14);c.fill_preserve();c.set_source_rgb(.12,.02,.05);c.set_line_width(9);c.stroke()
        c.restore();c.arc(x,y,R0*1.03,0,7);c.set_source_rgb(.12,.02,.05);c.set_line_width(11);c.stroke()
        # маленький глаз
        x,y=Q(-205,-95);r=62;c.arc(x,y,r*1.12,0,7);c.set_source_rgb(.18,.03,.07);c.fill();c.arc(x,y,r*(.3+.7*op),0,7);c.set_source_rgb(.95,.90,.62);c.fill()
        if op>.4: c.arc(x+lk[0]*26+4*nz(t*1.3,5),y+lk[1]*22,17,0,7);c.set_source_rgb(.72,.80,.18);c.fill();c.arc(x+lk[0]*26+4*nz(t*1.3,5),y+lk[1]*22,7,0,7);c.set_source_rgb(.03,.02,.02);c.fill()
    B.draw(face);B.rigid(BT['z_ochki'],(250,90),Q(-262,-84),-.20+.02*jl*ro,.60)
    mxx,my_=Q(-20,185);mw=250;mh=mx(36,190,mo)
    def lips(c,e=0):
        c.new_path();N_=40
        for j in range(N_+1): a=math.pi+math.pi*j/N_;c.line_to(mxx+(mw+e)*math.cos(a),my_+(mh*.55+e)*math.sin(a)*(1+.05*math.sin(j*2.1))-10+18*math.cos(a)**2)
        for j in range(N_+1): a=math.pi*j/N_;c.line_to(mxx+(mw+e)*math.cos(a),my_+(mh+e)*math.sin(a)*(1+.05*math.sin(j*1.7))+10)
        c.close_path()
    def maw(c):
        lips(c,16);c.set_source_rgb(.33,.05,.11);c.fill_preserve();c.set_source_rgb(.10,.02,.04);c.set_line_width(8);c.stroke();lips(c);c.save();c.clip();g=cairo.RadialGradient(mxx,my_+mh*.3,10,mxx,my_+mh*.2,mw);g.add_color_stop_rgb(0,.30,.95*(.16+.84*ro),.18);g.add_color_stop_rgb(.28,.12,.10+.24*ro,.06);g.add_color_stop_rgb(.6,.17,.02,.06);g.add_color_stop_rgb(1,.05,0,.02);c.set_source(g);c.paint();c.restore()
    B.draw(maw)
    if mo>.4:
        a0=1.45+.35*s(t*7);cc=curve([(0,a0),(160,a0+.3*s(t*8)),(320,a0+.9*s(t*8-1)),(480,a0+1.5*s(t*8-1.8))],10,(0,0));kk=1.35*mo;B.strip(BT['e_yazyk'],64,0,465,lambda u:(np.array([mxx-20,my_+mh*.10])+cc(u)[0]*kk*.72,cc(u)[1]),1.,30,1,kk*1.25)
    Zl=(.8,1.25,.7,1.05,.75,.95,.7,1.3,.85)
    for j in range(9): a=math.pi+math.pi*(j+.5)/9;x=mxx+mw*.95*math.cos(a);y=my_+mh*.55*.93*math.sin(a)-10+18*math.cos(a)**2;B.rigid(BT['b_zub'],(44,14),(x,y),-.35*math.cos(a)*-1+.02*jl*ro,Zl[j]*mx(.42,.86,mo))
    for j in range(8): a=math.pi*(j+.5)/8;x=mxx+mw*.93*math.cos(a);y=my_+mh*.95*math.sin(a)+12;B.rigid(BT['b_zub'],(44,14),(x,y),math.pi-.45*math.cos(a),Zl[j+1]*mx(.36,.74,mo))
    # пасть на боку
    X2,Y2=Q(318,190);w2=26+34*mo+8*s(t*5)
    def side(c): c.save();c.translate(X2,Y2);c.rotate(.28);c.save();c.scale(w2,118);c.arc(0,0,1,0,7);c.restore();c.restore();c.set_source_rgb(.08,0,.03);c.fill_preserve();c.set_source_rgb(.33,.05,.11);c.set_line_width(14);c.stroke()
    B.draw(side)
    for j in range(5):
        for sg in(-1,1): v=(j-2)*42;p=np.array([X2,Y2])+Rt((sg*w2*math.sqrt(max(.05,1-(v/118)**2)),v),.28);B.rigid(BT['b_zub'],(44,12),p,.28+sg*math.pi/2,.34)
    def slob(c):
        for j,(u,l) in enumerate(((-.62,150),(-.2,95),(.35,170),(.7,110))):
            x=mxx+mw*u;y=my_-mh*.55*math.sqrt(1-u*u)+20;e=(x+16*s(t*3+j),y+(l+mh*.5)*(.8+.2*s(t*2.2+j*2)));w=9;c.move_to(x-w,y);c.curve_to(x-3,mx(y,e[1],.5),e[0]-4,e[1]-20,e[0]-w*1.4,e[1]);c.arc_negative(*e,w*1.4,math.pi,0);c.curve_to(e[0]+4,e[1]-20,x+3,mx(y,e[1],.5),x+w,y);c.close_path();c.set_source_rgb(.42,.94,.22);c.fill_preserve();c.set_source_rgb(.07,.2,.05);c.set_line_width(3);c.stroke()
    B.draw(slob)
    for i in(4,5): T(i,*TS[i])
    def ring(c):
        for i in(4,5):
            x,y=cx+TS[i][0]*sw,cy+TS[i][1]*sw
            for r,cl_ in((78,(.11,.02,.06)),(68,(.52,.13,.22)),(50,(.36,.07,.17))): c.new_path();[c.line_to(x+r*(1+.07*math.sin(a*5+i+t*3))*math.cos(a),y+r*(1+.07*math.sin(a*5+i+t*3))*math.sin(a)) for a in np.linspace(0,6.283,50)];c.close_path();c.set_source_rgb(*cl_);c.fill()
            for a in range(9): c.arc(x+58*math.cos(a*.7+i),y+58*math.sin(a*.7+i),7+2*math.sin(t*4+a),0,7);c.set_source_rgb(.36,.92,.2) if a%3==0 else c.set_source_rgb(.78,.36,.42);c.fill()
    B.draw(ring)
    return B.B,(cx,cy),ro,op,Q
TB=6.6
rs=np.random.default_rng(9);DB=[(rs.uniform(-1,1),rs.uniform(300,900),rs.uniform(5,16),rs.uniform(0,6.28)) for _ in range(60)]
def sceneB(t):
    b,(cx,cy),ro,op,Q=boss(t);on=ss(t,1.05,1.10)*(1-.8*max(0,1-abs(t-1.22)/.05))*(1-.7*max(0,1-abs(t-1.38)/.04));li=.50*fl(t)*on+.035;f=bgl(t,li,.8*on+.05)
    gy=1000;f=shad(f,[(cx,gy,520,70,.7)]);f=refl(f,b,gy,.25*on)
    dk=on*(.72+.28*fl(t))+.0;f0=f.copy();f=comp(f,b,(215,40,24),1.2*on,15,(1.,.95,.93),dk)
    if on<1:                                                          # в темноте светятся только глаз и слюна
        x,y=Q(80,-150);m=np.clip(1.35-np.sqrt((XX-x)**2+(YY-y)**2)/150,0,1)[...,None]*b[...,3:];lum=np.clip(b[...,:1]*1.0+b[...,1:2]*.6-.55,0,1);f=np.maximum(f,b[...,:3]*255*m*np.clip(lum*2,0,1)*(1-on))
    x,y=Q(80,-150);h=np.exp(-((XX-x)**2+(YY-y)**2)/(2*230.**2))[...,None];f+=h*np.array([92,62,8])*op*(.55+.5*ro)
    if on>0: gl=np.clip(b[...,1:2]-np.maximum(b[...,:1],b[...,2:3])-.25,0,1);gl=cv2.GaussianBlur(cv2.resize(gl,(W//4,H//4)),(0,0),9);f+=cv2.resize(gl,(W,H))[...,None]*np.array([60,255,30])*.9*on
    am=0
    for t0,x0 in((1.95,-330),(2.55,340)):
        d=t-t0
        if d>0:
            am+=26*math.exp(-d*7)
            if d<.8:
                def fn(c):
                    for u,v,r,a in DB: px=cx+x0+u*420*d*1.6;py=gy-v*d*(1-abs(u)*.5)+1300*d*d;c.save();c.translate(px,py);c.rotate(a+d*8);c.rectangle(-r,-r*.6,2*r,1.2*r);c.restore();c.set_source_rgba(.17,.20,.25,1);c.fill_preserve();c.set_source_rgba(.6,.12,.08,1);c.set_line_width(2);c.stroke()
                U=Buf((1,0,0));U.draw(fn);f=f*(1-U.B[...,3:])+U.B[...,:3]*255
    am+=15*ro;z=mx(1.30,1.0,ss(t,1.0,1.5))+.20*ss(t,3.0,3.6)*(1-ss(t,3.95,4.15))+.13*ro;fx=mx(x,960,ss(t,1.0,1.5));fy=mx(y,540,ss(t,1.0,1.5));k=ss(t,3.0,3.6)*(1-ss(t,3.95,4.15));fx,fy=mx(fx,x,k*.8),mx(fy,y+40,k*.8)
    if t>5.95: q=ss(t,5.95,6.35);z*=1+2.6*q*q;fx,fy=mx(fx,Q(-20,185)[0],min(1,q*2)),mx(fy,Q(-20,185)[1]+30,min(1,q*2))
    hw,hh=960/z,540/z;fx=min(max(fx,hw),W-hw);fy=min(max(fy,hh),H-hh);f=cam(f,z,fx,fy,am*math.sin(t*97),am*math.sin(t*121+1))
    return f*VG*(1-ss(t,6.30,6.42))
if __name__=='__main__':
    fn=dict(Z=sceneZ,B=sceneB)[sys.argv[1]];cv2.setNumThreads(1);go=lambda t:np.clip(fn(t),0,255).astype(np.uint8)
    if sys.argv[2]=='s': L=[cv2.resize(go(float(t)),(800,450),interpolation=cv2.INTER_AREA) for t in sys.argv[4:]];cv2.imwrite(sys.argv[3],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L)-1,2)])[...,::-1],[1,88])
    else:
        a,b_,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];os.makedirs(o,exist_ok=True)
        for i in range(a,b_):
            if not os.path.exists(f'{o}/{i:04d}.jpg'): cv2.imwrite(f'{o}/{i:04d}.jpg',go(i/FPS)[...,::-1],[1,95])
