# sc12.py — сцена 12 «Бомба»
from rez import *
rech(12,{116:4.2,117:18.3,118:21.4,119:28.9,120:31.6,121:35.2,122:40.0})
GOR_=S2.GOR;heli=S2.heli;nebo=S2.nebo;salon=S2.salon;S2.SAL=utka(S2.SAL,1500,722,.24);LS,LR=LI['salon'],LI['rass'];TB=10.0;L0=TB
DYG=300                                                              # город опущен, чтобы было видно небо
def gorod(t,z=1.,cx=960,cy=540,gl=0.,dim=1.,nb=None):
    f=nebo(t) if nb is None else nb;M=np.float32([[1,0,0],[0,1,DYG]]);g=cv2.warpAffine(GOR_,M,(W,H));a=g[...,3:]/255*np.clip((YY-188-DYG-10*np.sin(XX/210))/95,0,1)[...,None];c=g[...,:3]*dim
    if gl>0: d=np.exp(-((XX-960)/900)**2-((YY-880)/420)**2)[...,None];c=c+d*np.array([255,120,35])*gl*.8+np.array([70,26,10])*gl
    f=f*(1-a)+c*a;return cz(f,z,cx,cy) if z!=1 else f
def rak(c,x,y,k,a,t):                                                # ракета корпорации
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k)
    for q,cl in((1.,(1,.35,.06,.85)),(.6,(1,.85,.3,.95))): c.move_to(-34*q,96);c.curve_to(-30*q,170*q+60,-10,190*q+70+30*s_(t*50),0,(290+40*s_(t*60))*q);c.curve_to(10,190*q+70,30*q,170*q+60,34*q,96);c.close_path();c.set_source_rgba(*cl);c.fill()
    for sg in(-1,1): c.move_to(sg*40,20);c.line_to(sg*92,112);c.line_to(sg*40,92);c.close_path();c.set_source_rgb(.80,.12,.10);c.fill_preserve();c.set_source_rgb(.06,.06,.08);c.set_line_width(7);c.stroke()
    c.move_to(-42,96);c.line_to(-42,-60);c.curve_to(-40,-130,-14,-176,0,-190);c.curve_to(14,-176,40,-130,42,-60);c.line_to(42,96);c.close_path();g=cairo.LinearGradient(-42,0,42,0);g.add_color_stop_rgb(0,.95,.96,.98);g.add_color_stop_rgb(1,.52,.55,.62);c.set_source(g);c.fill_preserve();c.set_source_rgb(.06,.06,.08);c.set_line_width(8);c.stroke();c.arc(0,-20,27,0,7);c.set_source_rgb(.10,.62,.28);c.set_line_width(9);c.stroke();c.move_to(-11,-34);c.line_to(11,-6);c.move_to(11,-34);c.line_to(-11,-6);c.stroke();c.rectangle(-42,52,84,18);c.set_source_rgb(.95,.72,.08);c.fill();c.restore()
def z1(t):                                                          # уходят над городом
    u=t/3.0;f=gorod(t);x,y,k=mx(620,1420,u),mx(560,300,u)+8*s_(t*2.7),mx(.95,.42,u);f,_=heli(f,x,y,k,.07+.02*s_(t*2),t,1.2);sw=.12*s_(t*2.6)+.10;ax,ay=x-40*k,y+290*k
    f=over(f,lambda c:(c.move_to(ax,ay),c.line_to(ax-s_(sw)*330*k,ay+330*k*math.cos(sw)),c.set_source_rgb(.82,.70,.46),c.set_line_width(max(2,7*k)),c.stroke()))
    for n,s in(('ca',300),('us',200),('jp',100)): r=62*k;X,Y=ax-s_(sw)*s*k,ay+s*k;f=BA(f,n,A(AAA,cl=.1),t,X+(r*.7 if n!='us' else -r*.7),Y+r,max(9,r),LU_,sh=0)
    q=ss(t,1.6,3.0);return cz(f,mx(1.05,1.0,u),960,540)*ss(t,0,.12)
LU_=dict(rim=(150,170,220),rk=.8,tn=(.95,.97,1.05))
SPT=S2.SPT
def z2(t):                                                          # салон: «Не смотрите»
    u=t-3.0;f=soft(cz(salon(t),1.6,960,560),5);f=BA(f,'jp',A(SAD,lid=.8,yaw=.2),t,370,985,215,LS);f=BA(f,'ca',A(WORRY,lid=mx(0,1,ss(t,4.9,5.1)),yaw=-.2,px=-.5),t,1570,985,215,LS);f=BA(f,'us',tk(A(SAD,U=.21,D=.17,px=.4*(t<4.8),lid=mx(0,.95,ss(t,5.2,5.6))),116,t,.0,.22),t,960,1012,280,LS);return cz(f,mx(1.03,1.13,u/3),960,590,3*nz(t*1.3,1),3*nz(t*1.3,4))
def z3(t):                                                          # ракета падает на город
    u=(t-6.0)/4.0;q=u**1.7;f=gorod(t);x,y=mx(1500,968,q),mx(60,850,q);k=mx(1.15,.13,q);a=math.pi+math.atan2(1500-968,790)*.95*-1*-1;f=glow(f,x,y-60*k,260*k+20,(230,130,50),.7)
    def tl(c):
        for j in range(26): v=q*(1-j/26*.55)-j/26*.35;w=j/26;c.arc(mx(1500,968,v)+16*s_(j*2),mx(60,850,v),(8+70*w)*mx(1.1,.35,q),0,7);c.set_source_rgba(.80,.74,.78,.30*(1-w));c.fill()
    f=over(f,tl);f=over(f,lambda c:rak(c,x,y,k,a,t));return cz(f,mx(1.0,1.55,ss(u,.3,1.)),mx(960,968,u),mx(540,800,ss(u,.2,1.)))
def z4(t):                                                          # белая вспышка, три силуэта
    u=t-TB;f=np.zeros((H,W,3),np.float32)+np.array([255,253,246]);d=np.hypot(XX-960,(YY-560))/1150;e=ss(u,.5,2.2);f=f*(1-e*np.clip(d,0,1)[...,None]*np.array([.10,.28,.55]))
    q=ss(u,.35,.8)
    for n,x,r in(('jp',560,175),('us',960,200),('ca',1350,175)): b,x0,y0=LY(n,A(CALM,lid=1),t,x,980,r);f=PUT(f,(np.dstack([b[...,:3]*0,b[...,3]])*q,x0,y0),r=r,rk=0)
    return cz(f,1.0+.05*u,960,560)
# ---------- гриб: клубы с объёмом
def puf(sd,n=200):
    r=np.random.default_rng(sd);y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2)/(n/2);y=(y-n/2)/(n/2);h=np.zeros((n,n),np.float32)
    for i in range(16): a=r.uniform(0,6.28);d=r.uniform(0,.50);R=r.uniform(.26,.46);v=R*R-(x-d*math.cos(a))**2-(y-d*s_(a))**2;h=np.maximum(h,np.sqrt(np.maximum(v,0))+.30*(1-d))*(1)+0 if 0 else np.maximum(h,np.where(v>0,np.sqrt(np.maximum(v,0))+.35*(.55-d),0))
    al=np.clip(h*9,0,1);hb=cv2.GaussianBlur(h,(0,0),2.2);gx=cv2.Sobel(hb,cv2.CV_32F,1,0)*n/16;gy=cv2.Sobel(hb,cv2.CV_32F,0,1)*n/16;nl=np.sqrt(gx*gx+gy*gy+1);up=(gy*.75+gx*.35+.55)/nl;dn=(-gy)/nl;cr=np.clip(1-cv2.GaussianBlur(h,(0,0),9)+h-.72,0,1);return al*np.clip((1-np.hypot(x,y))*9,0,1),np.clip(up,0,1),np.clip(dn,0,1),cr
PU=[puf(i) for i in range(6)]
def club(f,i,x,y,R,heat,dk,al=1.,an=0.):                             # один клуб дыма
    k=2*R/200.;x0,y0=int(x-R),int(y-R);n=int(2*R)
    if n<4 or x0>=W or y0>=H or x0+n<=0 or y0+n<=0: return f
    a,up,dn,cr=PU[i%6];S=np.dstack([a,up,dn,cr]);S=cv2.warpAffine(S,cv2.getRotationMatrix2D((100,100),math.degrees(an),1.),(200,200)) if 0 else S;S=cv2.resize(S,(n,n),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR);a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(n,W-x0),min(n,H-y0);S=S[b0:b1,a0:a1]
    a=S[...,:1]*al;u=S[...,1:2];d=S[...,2:3];c=S[...,3:4];C=np.array([34,22,26],np.float32)*(1-u)+np.array([128,84,74],np.float32)*u;C=C*dk;h=np.clip(heat*(.35+1.1*d+1.0*c),0,1);C=C*(1-h)+h*(np.array([255,96,18],np.float32)*(1-h)+np.array([255,214,96],np.float32)*h);q=f[y0+b0:y0+b1,x0+a0:x0+a1];q*=1-a;q+=C*a;return f
_g=np.random.default_rng(31);TOR=[(_g.uniform(0,6.283),_g.uniform(0,6.283),_g.uniform(.8,1.25),int(_g.integers(0,6))) for _ in range(150)];STM=[(_g.uniform(0,1),_g.uniform(-1,1),_g.uniform(.7,1.2),int(_g.integers(0,6))) for _ in range(70)];SKI=[(_g.uniform(0,6.283),_g.uniform(.6,1),_g.uniform(.7,1.2),int(_g.integers(0,6))) for _ in range(70)]
def grib(f,x,gy,u,S=1.,cool=0.):                                      # u — секунды после взрыва
    gr=1-math.exp(-u*.42);hh=S*(120+620*gr);R=S*(70+300*gr);a=S*(60+125*gr);cy=gy-hh;f=glow(f,x,cy,R*1.5,(255,130,40),.85*(1-cool)*(1-.4*gr));f=glow(f,x,gy,300*S,(255,150,60),.9*(1-cool)*(1-.5*gr));L=[]
    for q,o,s,i in SKI: w=S*(120+620*(1-math.exp(-u*.5)))*o;L.append((-2+s_(q),x+math.cos(q)*w,gy+s_(q)*w*.16-20*S,S*(34+44*gr)*s,.55*(1-cool)*math.exp(-u*.18),.9,i))
    for q,o,s,i in STM: v=(q+u*.10)%1;w=S*(34+46*gr)*(1+.9*(1-v)**3+.5*v**4);L.append((-.2+o*.1,x+o*w,gy-hh*v*.96,S*(40+34*gr)*s,(.95-.4*v*0)*(1-cool)*(1-.35*gr),1.,i))
    for q,th,s,i in TOR: th2=th-u*.85;rr=R+a*math.cos(th2);z=s_(q);X=x+rr*math.cos(q);Y=cy-a*.95*s_(th2)+rr*z*.20-(a*.25*(1-abs(math.cos(q))));bt=max(0,-s_(th2));inn=max(0,-math.cos(th2));L.append((z+.35*s_(th2)*.5+.1,X,Y,S*(48+66*gr)*s,(.12+.80*bt+.25*inn)*(1-cool)*(1-.25*gr),.75+.40*max(0,s_(th2)),i))
    for q,o,s,i in STM[:34]: aa=q*6.283+i;rr=R*.80*abs(o);L.append((.35+.2*s_(aa),x+rr*math.cos(aa),cy-a*.92-(1-(rr/R)**2)*R*.34+rr*s_(aa)*.14,S*(56+64*gr)*s,.10*(1-cool),1.12,i))
    for z,X,Y,r,h,d,i in sorted(L,key=lambda v:v[0]): f=club(f,i,X,Y,r,h,d)
    return f
def zar(t,k=1.):                                                     # небо в огне взрыва
    v=np.clip(YY/560,0,1)[...,None];f=(np.array([38,16,34])*(1-v)+np.array([190,74,30])*v).astype(np.float32);d=np.hypot((XX-960)/1.25,YY-560);return f+np.exp(-(d/430)**2)[...,None]*np.array([150,84,30])*k
def z5(t):                                                          # гриб растёт в тишине
    u=t-12.0;f=gorod(t,gl=mx(1.5,.75,u/5.5),dim=.55,nb=zar(t,mx(1.4,.7,u/5.5)));f=grib(f,960,900,.35+u,.95);rq=ss(u,2.2,5.6)
    if rq>0:                                                        # ударная волна по улицам
        R=mx(150,2600,rq**1.5);f=over(f,lambda c:[(c.new_path(),c.rectangle(0,515,W,H),c.clip())]+[(c.save(),c.translate(960,900),c.scale(1,.24),c.arc(0,0,R*q,0,7),c.restore(),c.set_source_rgba(1,.86,.66,.55*a),c.set_line_width(w),c.stroke()) for q,a,w in((1,1,26),(.94,.5,44),(.86,.25,60))]);f=over(f,lambda c:[(c.arc(960+R*math.cos(a),900+R*.24*s_(a)-18,30+40*rq,0,7),c.set_source_rgba(.42,.28,.24,.45),c.fill()) for a in np.linspace(0,3.14,int(20+30*rq))])
    w=max(0,1-ss(u,0,1.1));f=f*(1-w)+np.array([255,250,238])*w;return cz(f,mx(1.16,1.0,ss(u,0,4.5)),960,mx(700,540,ss(u,0,4.5)),*(3*rq*np.array([s_(t*41),s_(t*53)])))
def z6(t):                                                          # волна догоняет вертолёт
    if t<18.0:
        u=t-17.5;f=zar(t,.8);f=grib(f,520,1160,6.,.62);f,_=heli(f,1180,470,.9,-.04,t,1.1);q=u/.5;return over(f,lambda c:[(c.arc(-300+1500*q-j*60,560,900,-.9,.9),c.set_source_rgba(1,.88,.7,.45-.12*j),c.set_line_width(40),c.stroke()) for j in range(3)])
    if t<19.4:
        u=t-18.0;a=.35*s_(u*5)*ss(u,0,.2);f=soft(cz(salon(t,1.1),1.6,960,560),4);M=cv2.getRotationMatrix2D((960,540),math.degrees(a),1.2)
        for n,x,r,p in(('us',480,200,0),('ca',1450,195,2)): f=BA(f,n,A(AAA,U=.30,cl=.36),t,x+70*s_(u*6+p),940-90*abs(s_(u*7+p)),r,LS,sh=0,rot=.5*s_(u*6+p),hands=[(-1.1,-.4,-.7,1.,1),(1.1,-.4,.7,1.,-1)])
        f=BA(f,'jp',tk(A(AAA,U=.27,by=-.40,bt=.08,cl=.1),117,t,.06,.46),t,960,1000,250,LS,rot=.12*s_(u*7),hands=[(-1.15,-.85,-.5,1.,1),(1.15,-.85,.5,1.,-1)]);f=cv2.warpAffine(f.astype(np.float32),M,(W,H),borderMode=cv2.BORDER_REFLECT);return cz(f,1.04,960,540,16*nz(t*4,1),16*nz(t*4,4))
    u=t-19.4;f=zar(t,.75);f=grib(f,460,1180,7.2+u,.62);q=ss(u,0,1.5);an=6.283*q*1.0;f,_=heli(f,mx(900,1150,q),mx(420,520,q)-130*s_(q*math.pi),.78,an,t,1.15);f=over(f,lambda c:[(c.arc((j*173+t*900)%2300-200,(j*97)%1000,14+(j%4)*9,0,7),c.set_source_rgba(.35,.24,.22,.5),c.fill()) for j in range(26)]);return cz(f,1.05,960,540,9*(1-q)*nz(t*4,1),9*(1-q)*nz(t*4,4))
def z7(t):                                                          # «Мы всё ещё летим!»
    u=t-21.1;f=soft(zar(t,.6),3);f=soft(grib(f,1500,1250,9.+u,.60),4)
    def cab(c):
        c.set_fill_rule(1);c.rectangle(-10,-10,1940,1100);c.move_to(150,880);c.line_to(260,150);c.curve_to(600,70,1320,70,1660,150);c.line_to(1770,880);c.close_path();c.set_source_rgb(.12,.12,.09);c.fill_preserve();c.set_source_rgb(.04,.03,.03);c.set_line_width(14);c.stroke();c.set_fill_rule(0);c.rectangle(930,80,46,800);c.set_source_rgb(.12,.12,.09);c.fill();c.rectangle(0,870,1920,220);c.set_source_rgb(.14,.13,.13);c.fill()
        for j,(x,y) in enumerate(((560,240),(1290,330))): 
            for m in range(6): a=m*1.05+j;c.move_to(x,y);c.line_to(x+110*math.cos(a),y+90*s_(a));c.line_to(x+170*math.cos(a+.2),y+150*s_(a+.2));c.set_source_rgba(1,1,1,.55);c.set_line_width(4);c.stroke()
        for j in range(8): X=140+j*235;c.arc(X,975,70,0,7);c.set_source_rgb(.03,.04,.05);c.fill_preserve();c.set_source_rgb(.45,.42,.38);c.set_line_width(8);c.stroke();a=t*(9 if j%2 else 5)+j;c.move_to(X,975);c.line_to(X+54*math.cos(a),975+54*s_(a));c.set_source_rgb(1,.35,.12);c.set_line_width(7);c.stroke()
    f=over(f,cab);f=BA(f,'nz',tk(A(GRIN,U=.28,D=.2,by=-.46,mw=.32,yaw=.10*s_(t*4)),118,t,.05,.44),t,900,1030+7*s_(t*13),285,LR,rot=.05*s_(t*6),hands=[(1.12,-.65+.14*s_(t*12),.5,1.,-1),(-1.12,-.65-.14*s_(t*12),-.5,1.,1)]);return cz(f,mx(1.02,1.10,u/3.8),940,590,4*nz(t*1.6,1),4*nz(t*1.6,4))
def rasv(t,dy=0):                                                    # рассвет над облаками
    v=np.clip((YY+dy)/760,0,1)[...,None];f=(np.array([70,92,160])*(1-v)**1.2+np.array([255,176,120])*v).astype(np.float32);d=np.hypot(XX-1380,YY-640+dy);f+=np.exp(-(d/330)**2)[...,None]*np.array([120,90,40]);f=over(f,lambda c:(c.arc(1380,640-dy,82,0,7),c.set_source_rgb(1,.95,.78),c.fill()))
    def ob(c):
        for l in range(4):
            for j in range(16): X=(j*170+l*83-t*(8+14*l))%2720-400;Y=760+l*95-dy+22*s_(j*1.7+l);c.save();c.translate(X,Y);c.scale(1.9,.62);c.arc(0,0,105+24*s_(j*2.3+l),0,7);c.restore();q=l/3;c.set_source_rgba(mx(1,.52,q),mx(.82,.42,q),mx(.72,.55,q),.80);c.fill()
    return over(f,ob)
def z8(t): u=t-24.9;f=rasv(t);f,_=heli(f,mx(420,1040,u/2.6),mx(470,400,u/2.6)+9*s_(t*2.3),.62,.04+.02*s_(t*1.7),t,1.35);return cz(f,mx(1.0,1.06,u/2.6),960,540)*1.
SALR=None
def salr(t,li=1.):                                                   # салон на рассвете: тёплый свет из окон
    f=salon(t,1.25)*np.array([1.06,1.10,1.12]);b=np.clip((f[...,2:3]-f[...,:1]-6)/50,0,1);f=f*(1-b)+np.array([255,196,140])*b
    return over(f,lambda c:[(c.move_to(960+sg*(760-j*150),330+j*16),c.line_to(960+sg*(560-j*110),340+j*16),c.line_to(960-sg*(60+j*20),1000-j*70),c.line_to(960+sg*(200-j*20),1010-j*70),c.close_path(),c.set_source_rgba(1,.78,.48,.085),c.fill()) for sg in(-1,1) for j in range(4)])*li
def z9(t):
    if t<28.6:                                                      # пустые места
        u=t-27.5;f=salr(t)
        for n,sg,d,g in(('us',-1,4.1,A(SAD,yaw=.3,px=.5,py=.5)),('jp',1,4.1,A(SAD,yaw=-.3,px=-.5,py=.4)),('ca',1,6.0,A(SAD,yaw=-.3,px=-.4,py=.7))): x,y=SPT(sg*1.80,.58,d);r=.46*1173/d;f=BA(f,n,g,t,x,y+2*s_(t*3),r,LR,sh=0)
        return cz(f,1.0+.05*u,960,600,2*nz(t*1.3,1),2*nz(t*1.3,4))
    if t<30.9: u=t-28.6;f=soft(cz(salr(t),1.7,1250,560),5);f=BA(f,'jp',tk(A(SAD,U=.18,D=.15,px=-.5,py=.15,yaw=-.12),119,t,.0,.22),t,960,1012,285,LR,rot=.01*s_(t*2));return cz(f,mx(1.03,1.10,u/2.3),950,590)
    if t<31.5: u=t-30.9;return cz(salr(t),1.55+.05*u,620,640,2*nz(t*1.3,1),2*nz(t*1.3,4))
    u=t-31.5;f=soft(cz(salr(t),1.7,680,560),5);f=BA(f,'us',tk(A(CALM,U=.19,D=.16,by=-.38,bt=-.14,px=.3,mc=.03),120,t,.0,.22),t,960,1012,285,LR,rot=.01*s_(t*2));return cz(f,mx(1.03,1.11,u/2.9),960,590)
def z10(t):                                                         # царапина под перчаткой
    u=t-34.4
    if t<37.2: f=soft(cz(salr(t),1.7,1250,560),5);x,y,r=960,1012,285;f=KL(f,x-.98*r,y-.35*r,1.,-.3,1,None,LR);f=BA(f,'ca',tk(A(WORRY,U=.25,D=.22,px=-.5*(t>36),py=.4*(t>36),by=-.46,bt=-.17,mw=.17),121,t,.0,.24),t,x,y,r,LR,rot=.012*s_(t*2));f=KL(f,x+.95*r,y-.3*r,1.,.3,-1,None,LR);return cz(f,mx(1.02,1.12,u/2.8),930,600)
    if t<39.6:                                                      # перчатка сползает, под ней светится
        v=t-37.2;q=ss(v,.25,1.1);f=soft(cz(salr(t,.8),2.4,1250,620),8);pu=.75+.25*s_(t*7);f=glow(f,960,560,330,(60,240,40),.75*q*pu)
        def ruk(c):
            c.arc(960,560,215,0,7);c.set_source_rgb(.93,.93,.95);c.fill_preserve();c.set_source_rgb(.10,.09,.14);c.set_line_width(14);c.stroke();c.arc(960,560,205,.6,2.2);c.set_source_rgba(.35,.35,.50,.35);c.set_line_width(26);c.stroke();[(c.save(),c.translate(960+j*78,560+abs(j)*14),c.rotate(.5),c.move_to(0,-125),c.curve_to(24,-38,-24,38,5,125),c.restore(),c.set_line_cap(1),c.set_line_width(w),c.set_source_rgba(*cl,q),c.stroke()) for w,cl in((46,(.03,.26,.05)),(30,(.20,.85,.12)),(12,(.85,1,.60))) for j in(-1,0,1)]
            for m in range(7): a=m*.9+.3;L_=(120+90*q)*q;X,Y=960,560;c.move_to(X+60*math.cos(a),Y+60*s_(a));c.curve_to(X+L_*math.cos(a+.3),Y+L_*s_(a+.3),X+L_*1.1*math.cos(a-.2),Y+L_*1.1*s_(a-.2),X+min(196,L_*1.25)*math.cos(a),Y+min(196,L_*1.25)*s_(a));c.set_source_rgba(.10,.62,.10,.9*q);c.set_line_width(11);c.stroke()
        f=over(f,ruk);f=KL(f,960-mx(0,560,q),560+mx(0,90,q),3.4,mx(0,-.5,q),1,None,LR);return cz(f,mx(1.0,1.10,v/2.4),960,560)
    v=t-39.6;f=soft(cz(salr(t,mx(1,.45,ss(t,40.4,41.2))),1.7,1250,560),5);x,y,r=960,1012,288;gl=ss(t,40.95,41.1)
    f=BA(f,'ca',tk(A(WORRY,U=.27,D=.24,by=-.48,bt=-.18,mw=.15,px=0) if gl<=0 else dict(ZE,cl=.05+.04*s_(t*40)),122,t,.0,.20),t,x,y,r,LR,rot=.012*s_(t*2)+.03*gl*s_(t*47),hands=[(.62,.1,.3,.95,-1)])
    if gl>0: f=over(f,lambda c:[(c.arc(x+sg*.29*r,y-1.10*r,.215*r,0,7),c.set_source_rgba(1,.92,.10,.62*gl),c.fill()) for sg in(-1,1)]+[(c.move_to(x+sg*.55*r,y-.25*r),c.curve_to(x+sg*.62*r,y-.5*r,x+sg*.48*r,y-.62*r,x+sg*.60*r,y-.86*r),c.set_source_rgba(.40,.95,.22,.85*gl),c.set_line_width(9),c.stroke()) for sg in(-1,1)])
    return cz(f,mx(1.03,1.30,ss(v,0,1.8)),960,mx(600,650,ss(v,0,1.8)))*(1. if t<41.42 else 0.)
ZE=dict(WORRY,U=.27,D=.22,ps=.035,by=-.24,bt=.20,mw=.24,mc=-.08)
T12_=43.0;C12=(3.0,6.0,10.0,12.0,17.5,21.1,24.9,27.5,34.4,99);F12=(z1,z2,z3,z4,z5,z6,z7,z8,z9,z10)
def titr(t):                                                         # чёрный экран: ALIVE: 3?
    f=np.zeros((H,W,3),np.float32);q=ss(t,41.7,41.8);al=1 if s_(t*37)>-.8 else .4
    def fn(c): c.select_font_face('Anton');c.set_font_size(190);s='ALIVE';e=c.text_extents(s);c.move_to(640,610);c.set_source_rgba(.96,.96,.98,q);c.show_text(s);c.move_to(1110,610);c.set_source_rgba(.45,1,.35,q*al);c.show_text('3' if t<42.3 else '3?');c.new_path()
    return over(f,fn)
def scene(t):
    if t>=41.42: return titr(t)
    for e,fn in zip(C12,F12):
        if t<e:
            f=np.asarray(fn(t),np.float32)
            return hudL(f,L0-t,3) if t<TB else f
if __name__=='__main__': glav(scene,T12_,.35)
