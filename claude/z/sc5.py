# sc5.py — сцена 5 «Морозильник»
from rez import *
rech(5,{40:.8,41:5.35,42:8.5,43:12.0,44:15.95,45:20.7,46:29.7,47:34.4,48:38.3,49:40.2,50:43.2,51:49.4})
MOR,DV5=M4('moroz'),M4('dver5');MOR=utka(MOR,1530,640,.26);LM=LI['moroz'];L0=11*60+20
_ic={}
def led(i,eye=0):                                                   # учёный во льду на палочке, как эскимо
    if (i,eye) in _ic: return _ic[i,eye]
    B=Buf((1,0,0));ZO.zombi(B,i,dict(ZG,lid=0. if eye else .95,U=.24 if eye else .17,cl=.10,px=.7 if eye else 0,ps=.05),0.3+i,960,760,165,.08*(1 if i%2 else -1),0,[(.80,.30,-.6,0,1),(-.80,.10,-.9,1,-1)]);z=B.B[260:960,740:1180]
    h,w=700,440;sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(sf)
    def bl(c,m): c.new_path();c.arc(w/2-20-0,m+170,170-m*.2,math.pi,1.5*math.pi);c.arc(w/2+20,m+170,170-m*.2,1.5*math.pi,2*math.pi);c.line_to(w-32,h-120);c.arc(w-62,h-118,30,0,math.pi/2);c.arc(62,h-118,30,math.pi/2,math.pi);c.close_path()
    c.rectangle(w/2-26,h-100,52,96);c.set_source_rgb(.80,.62,.38);c.fill_preserve();c.set_source_rgb(.25,.16,.08);c.set_line_width(5);c.stroke();bl(c,6);g=cairo.LinearGradient(0,0,w,h);g.add_color_stop_rgba(0,.86,.97,1,.95);g.add_color_stop_rgba(1,.42,.72,.90,.95);c.set_source(g);c.fill();a=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)[...,[2,1,0,3]].astype(np.float32).copy()
    z2=np.zeros((h,w,4),np.float32);z2[:,:]=z[:h,:w];z2=np.roll(z2,-60,0);m=(a[...,3:]>200)*1.;q=z2*m;al=q[...,3:]*.80;a[...,:3]=a[...,:3]*(1-al)+(q[...,:3]*255*.80*np.array([.72,.92,1.05])+q[...,3:]*np.array([20,40,55])*.8);a=np.clip(a,0,255).astype(np.uint8)
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(sf);bl(c,6);c.set_source_rgba(.75,.93,1,.16);c.fill_preserve();c.set_source_rgba(.16,.36,.50,.9);c.set_line_width(7);c.stroke();bl(c,16);c.set_source_rgba(1,1,1,.55);c.set_line_width(5);c.stroke()
    for x0,l,wd in((86,210,16),(118,120,9),(330,90,10)): c.move_to(x0,150+(x0%50));c.line_to(x0-16,150+l+(x0%50));c.set_line_cap(1);c.set_line_width(wd);c.set_source_rgba(1,1,1,.62);c.stroke()
    r_=np.random.default_rng(i)
    for _ in range(26): c.arc(r_.uniform(50,w-50),r_.uniform(90,h-140),r_.uniform(2,6),0,7);c.set_source_rgba(1,1,1,.5);c.fill()
    o=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)[...,[2,1,0,3]].astype(np.float32);a=a*(1-o[...,3:]/255)+o;_ic[i,eye]=a.astype(np.float32);return _ic[i,eye]
_r=np.random.default_rng(7);CRK=[(_r.uniform(-.5,.5),_r.uniform(-.6,.2),_r.uniform(0,6.28)) for _ in range(9)]
def crack(c,x,y,k,q,sd=0):                                          # трещины по льду
    c.save();c.rectangle(x-182*k,y-330*k,364*k,900*k);c.clip()
    for j,(u,v,a) in enumerate(CRK[:int(9*min(1,q*1.2))+0]):
        X,Y=x+u*300*k,y+v*400*k;c.move_to(X,Y)
        for n in range(4): a2=a+.7*s_(n*2.3+j+sd);X+=62*k*q*math.cos(a2);Y+=62*k*q*s_(a2);c.line_to(X,Y)
        c.set_line_width(7*k);c.set_source_rgba(.10,.30,.45,.8);c.stroke_preserve();c.set_line_width(3*k);c.set_source_rgba(1,1,1,.95);c.stroke()
    c.restore()
def drips(c,x,y,k,t,n=5):
    for j in range(n): q=(t*1.1+j*.37)%1;c.arc(x+(j-(n-1)/2)*60*k,y+260*k*q*q,(9-3*q)*k,0,7);c.set_source_rgba(.75,.93,1,.9);c.fill()
RK=[(sg,d,i) for sg,l in((-1,((7.4,1),(5.6,3),(4.2,0))),(1,((7.4,4),(5.6,2),(4.2,1)))) for d,i in l]
def moroz(t,heat=0.,cr=0.,emp=False,li=1.,eye=0):
    f=(MOR*(li*(1-heat*.12)*np.array([1+.10*heat,1-.03*heat,1-.12*heat]))).astype(np.float32)
    for sg,d,i in RK:
        x,y=OP(sg*4.55,.25,d);k=1173*2.7/d/700
        if emp: continue
        f=lay(f,led(i,eye),x,y-300*k,k*(1+.004*s_(t*50+i)*cr),.010*s_(t*47+i*2)*cr,1.,1.-.05*(d>6))
        if cr>0: f=over(f,lambda c:(crack(c,x,y-330*k,k,cr,i),drips(c,x,y-60*k,k,t+i*.3)))
    return f
_p5=np.random.default_rng(3);SN=[(_p5.uniform(0,1),_p5.uniform(0,1),_p5.uniform(.3,1),_p5.uniform(1.5,4.5)) for _ in range(70)]
def sneg(f,t,k=1.):                                                  # морозная пыль
    return over(f,lambda c:[(c.arc((u*W+60*s_(t*.6+v*9)+t*18*s)%W,(v*H+t*46*s)%H,r,0,7),c.set_source_rgba(.92,.98,1,.55*s*k),c.fill()) for u,v,s,r in SN])
def par5(c,x,y,t,k=1.,sd=0,dr=1):                                    # пар изо рта
    for j in range(6): q=(t*.75+j/6+sd)%1;c.arc(x+dr*170*k*q,y-60*k*q+10*s_(j+t*2),(14+52*q)*k,0,7);c.set_source_rgba(.92,.98,1,.22*(1-q)*min(1,q*6));c.fill()
SQ5=(('in',-1.05,5.6,.3),('it',1.10,5.5,1.1),('ru',-1.95,4.35,2.),('jp',1.95,4.4,.7),('fr',.05,3.55,1.6))
def q1(t):                                                          # вошли: ряды замороженных
    f=moroz(t);wk=1-ss(t,0,1.1);dr=lambda i:s_(t*44+i*2)
    for i,(n,X,d,p) in enumerate(SQ5):
        d+=2.6*wk;x,y=OP(X*(1-.4*wk),0,d);r=600/d;w=t*9+p;cold=0 if n=='ru' else 1;g=blink(A(WORRY if n!='ru' else SMI,yaw=.42*s_(t*1.5+p*2),px=.9*s_(t*1.5+p*2),py=-.3,lid=0),t,p)
        if n=='fr': g=tk(A(ANG,U=.24,D=.17,bt=.02,by=-.40,yaw=.10*s_(t*3),px=.35*s_(t*2.3),mw=.24),40,t,.04,.40)
        f=BA(f,n,g,t,x+3.2*dr(i)*cold,y,r,LM,rf=.22,h=.12*r*abs(s_(w))*wk,rot=.05*s_(w)*wk+.018*dr(i+1)*cold,hands=[(-.62,.30,.75,.85,1),(.62,.30,-.75,.85,-1)] if n!='ru' else [(-.98,.35,0,.9,1),(.98,.35,0,.9,-1)])
        if n!='ru': f=over(f,lambda c:par5(c,x+.1*r,y-.72*r,t,r/170,p))
    return cz(sneg(f,t),mx(1.02,1.16,ss(t,0,4.8)),960,mx(560,620,ss(t,0,4.8)))*ss(t,0,.25)
def veer(c,x,y,k,a):                                                 # веер из бумаги
    c.save();c.translate(x,y);c.rotate(a)
    for j in range(9): a0=-2.6+j*.23;c.move_to(0,0);c.line_to(150*k*math.cos(a0),150*k*s_(a0));c.line_to(150*k*math.cos(a0+.23),150*k*s_(a0+.23));c.close_path();c.set_source_rgb(*((.95,.93,.86) if j%2 else (.80,.82,.86)));c.fill_preserve();c.set_source_rgb(.15,.15,.2);c.set_line_width(3);c.stroke()
    c.restore()
def q2(t):                                                          # Россия: «Наконец-то. Лето.»
    u=t-4.95;f=soft(cz(moroz(t),1.7,560,560),5);f=lay(f,led(3),1560,640,1.28,.03,1.,.95);x,y,r=800,1012,288
    g=tk(A(SMI,U=.15,D=.13,lid=.35 if t<6.4 else .1,px=.35*s_(t*1.2),mw=.26,by=-.34),41,t,.02,.30);f=BA(f,'ru',g,t,x,y,r,LM,rot=.05*s_(t*1.7),hands=[(-.98,.45,-.2,1.,1)]);wv=.45*s_(t*7);X,Y=x+1.18*r,y-r*.95;f=over(f,lambda c:veer(c,X-10,Y+30,1.25,wv+.55));f=KL(f,X,Y+36,.96,.2+wv*.5,-1,None,LM)
    return cz(sneg(f,t),mx(1.03,1.10,u/3.2),mx(960,900,u/3.2),600)
def pult(f,t,on):                                                    # пульт отопления крупно
    def fn(c):
        c.rectangle(1190,300,470,560);c.set_source_rgb(.16,.19,.23);c.fill_preserve();c.set_source_rgb(.03,.04,.06);c.set_line_width(12);c.stroke();c.rectangle(1230,340,390,250);c.set_source_rgb(*((.32,.10,.02) if on else (.02,.12,.24)));c.fill_preserve();c.set_line_width(6);c.set_source_rgb(.03,.04,.06);c.stroke()
        c.select_font_face('Anton');T_=-30+ (52*ss(t,9.9,11.4) if on else 0);tx='%+d°C'%round(T_);c.set_font_size(120);e=c.text_extents(tx);c.move_to(1425-e.width/2-e.x_bearing,520);c.set_source_rgb(*((1,.55,.12) if on else (.45,.85,1)));c.show_text(tx);c.new_path()
        for j,cl in enumerate(((1,.15,.08),(.2,.6,1))): X=1330+190*j;p=(j==0)==bool(on);c.arc(X,720+(6 if p else 0),64,0,7);c.set_source_rgb(*[v*(1. if p else .35) for v in cl]);c.fill_preserve();c.set_source_rgb(.03,.04,.06);c.set_line_width(9);c.stroke()
        if on: c.arc(1330,726,96+10*s_(t*9),0,7);c.set_source_rgba(1,.2,.08,.16);c.fill()
    return over(f,fn)
def q3(t):                                                          # Индия чинит отопление
    u=t-8.2;on=t>9.9;h=ss(t,9.9,11.2);f=soft(cz(moroz(t,h),1.6,760,520),5);f=pult(f,t,on);x,y,r=700,1010,280;pr=ss(t,9.55,9.85)*(1-ss(t,10.1,10.4));f=BA(f,'in',tk(A(SMI,U=.23,yaw=.20,px=mx(.1,.9,pr),mw=.28),42,t,.03,.34),t,x,y,r,LM,h=14*abs(s_(t*6))*(t<9.4),rot=.04*s_(t*4),hands=[(-1.02,-.1+.1*s_(t*6),-.4,1.,1)]);hx,hy=mx(1010,1330,pr),mx(850,728,pr);f=KL(f,hx,hy,1.,-.3,-1,None,LM)
    if on: f=glow(f,1425,480,300,(120,50,10),.5*h)
    return cz(sneg(f,t,1-h),mx(1.02,1.09,u/3.4),mx(1000,1040,u/3.4),580)
def q4(t):                                                          # Япония: «Посмотри на лёд»
    u=t-11.6;f=soft(cz(moroz(t,1.),1.6,1300,560),5);q=ss(t,12.6,14.3);f=lay(f,led(4),1440,560,1.42+.004*s_(t*60)*q,.012*s_(t*53)*q,1.,1.);f=over(f,lambda c:(crack(c,1440,520,1.4,q),drips(c,1440,930,1.4,t)));lk=ss(t,12.0,12.3);f=BA(f,'jp',tk(A(CALM,U=.19,D=.16,yaw=mx(0,.36,lk),px=mx(0,.92,lk),by=-.28,bt=.08),43,t,.0,.26),t,700,1012,280,LM,hands=[(-.95,.4,-.2,.95,1)]);return cz(f,mx(1.02,1.10,u/2.8),mx(960,1080,q),580)
def q5(t):                                                          # глаз открывается подо льдом
    u=t-14.4;o=ss(t,15.05,15.15);f=soft(cz(moroz(t,1.),2.2,1500,520),7);z=3.0+.25*u;f=lay(f,led(0,1 if o else 0),960,900,z,.006*s_(t*70),1.,1.02);f=over(f,lambda c:(crack(c,960,760,3.0,.55+.45*ss(u,0,1.3)),drips(c,900,560,2.6,t,4)));return f*(1+.25*max(0,1-abs(t-15.08)/.07))+0
def q6(t):                                                          # Индия понял
    u=t-15.8;f=soft(cz(moroz(t,1.,.8),1.6,1060,520),5);f=pult(f,t,1);x,y,r=700,1010,280;g=tk(A(WORRY,U=.27,D=.24,yaw=.05,px=mx(.2,.75*s_(t*3),ss(t,17.4,17.7)),by=-.47,mw=.22),44,t,.02,.30);f=BA(f,'in',g,t,x+3*s_(t*51)*(u>1),y,r,LM,hands=[(-.95,.2,-.6,1.,1),(.95,.2,.6,1.,-1)]);f=glow(f,1425,480,300,(120,50,10),.5);return cz(f,mx(1.04,1.20,u/3.4),mx(960,800,u/3.4),590)
OSK=[(_p5.uniform(-1,1),_p5.uniform(-1,.2),_p5.uniform(.4,1.2),_p5.uniform(0,6)) for _ in range(40)]
def oskol(c,x,y,d,k=1.,n=26):                                        # осколки льда
    if not 0<d<1.1: return
    for u,v,s,p in OSK[:n]:
        X=x+u*620*k*d*s;Y=y+(v*560*d+900*d*d)*k;a=p+d*8*u;q=26*s*k
        c.save();c.translate(X,Y);c.rotate(a);c.move_to(-q,-q*.6);c.line_to(q*.9,-q*.4);c.line_to(q*.3,q);c.close_path();c.restore();c.set_source_rgba(.80,.95,1,.92*(1-d*.7));c.fill_preserve();c.set_source_rgba(.2,.45,.6,.8);c.set_line_width(2.5);c.stroke()
def zvs(f,t,q,L):                                                    # зомби на полу: (i,X,d)
    for i,X,d in sorted(L,key=lambda v:-v[2]): x,y=OP(X,0,d);r=600/d;w=t*8+i*1.9;f=ZB(f,i%5,dict(ZG,cl=.30+.15*s_(t*7+i),mw=.33,U=.23,lid=.15,px=.4*s_(t*3+i)),t,x,y-14*abs(s_(w))*r/150,r,.09*s_(w),0,[(.82,-.25-.2*s_(w),-1.1,0,1),(-.82,-.25+.2*s_(w),-1.1,1,-1)],tn=(.90,1.,1.05))
    return f
def q7(t):                                                          # лёд лопается, вылезают; «Проснулись голодными»
    u=t-19.2;f=moroz(t,1.,1.,emp=u>.55);j=ss(u,.55,1.0)
    if u>.55:
        for sg,d,i in RK: w=min(1,(u-.55)/.4);ex=ss(u,.95,3.3);X=mx(4.4*sg,2.5*sg,w)-sg*.5*ex;x,y=OP(X,0,d);r=600/d;f=ZB(f,i,dict(ZG,cl=.42,mw=.34,U=.24,lid=0),t,x,y-s_(w*math.pi)*r*1.3-10*abs(s_(t*9+i)),r,.1*s_(t*9+i),0,[(.82,-.3,-1.2,0,1),(-.82,-.3,-1.2,1,-1)],tn=(.90,1.,1.05))
        f=over(f,lambda c:[oskol(c,OP(sg*4.3,1.4,d)[0],OP(0,1.4,d)[1],u-.55,4/d+.3,20) for sg,d,i in RK])
    for n,X,d,g in(('in',-.75,3.75,A(AAA,yaw=-.4,px=-.9,cl=.2)),('it',.85,3.8,A(AAA,yaw=.4,px=.9,cl=.2)),('ru',.05,3.05,tk(A(CALM,U=.17,D=.15,px=.75*s_(t*1.6),yaw=.2*s_(t*1.6),lid=.12),45,t,.0,.26))): x,y=OP(X,0,d);f=BA(f,n,g,t,x+(4*s_(t*46) if n!='ru' else 0),y,600/d,LM,rf=.2,h=6*abs(s_(t*13+X))*(n!='ru'),hands=[(-.95,.35,-.2,.95,1),(.95,.35,.2,.95,-1)])
    return cz(f,mx(1.03,1.20,ss(u,.9,2.6)),960,mx(560,680,ss(u,.9,2.6)),*shk(t,19.75,20))
def sos(c,x,y,k):                                                    # сосулька
    c.save();c.translate(x,y);c.move_to(-34*k,-150*k);c.line_to(34*k,-150*k);c.line_to(6*k,130*k);c.line_to(-4*k,134*k);c.close_path();g=cairo.LinearGradient(-30*k,0,30*k,0);g.add_color_stop_rgb(0,.93,.99,1);g.add_color_stop_rgb(1,.45,.74,.90);c.set_source(g);c.fill_preserve();c.set_source_rgb(.14,.34,.48);c.set_line_width(5*k);c.stroke();c.move_to(-14*k,-120*k);c.line_to(-6*k,60*k);c.set_source_rgba(1,1,1,.8);c.set_line_width(6*k);c.stroke();c.restore()
def mech(c,x,y,k,a):                                                 # катана
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.move_to(-9,-20);c.line_to(-11,-420);c.curve_to(-8,-450,4,-466,14,-474);c.curve_to(12,-440,12,-420,11,-20);c.close_path();g=cairo.LinearGradient(-11,0,11,0);g.add_color_stop_rgb(0,.60,.68,.78);g.add_color_stop_rgb(.5,.98,1,1);g.add_color_stop_rgb(1,.72,.80,.90);c.set_source(g);c.fill_preserve();c.set_source_rgb(.10,.11,.16);c.set_line_width(5);c.stroke();c.rectangle(-30,-22,60,14);c.set_source_rgb(.90,.68,.22);c.fill_preserve();c.set_source_rgb(.2,.1,.02);c.set_line_width(4);c.stroke();c.rectangle(-13,-8,26,120);c.set_source_rgb(.16,.13,.22);c.fill_preserve();c.set_source_rgb(.04,.03,.06);c.stroke();c.restore()
def sled(c,x,y,r,a0,a1,q,cl=(1,1,1)):                                # дуга от взмаха
    c.new_path();c.arc(x,y,r,a0,a1);c.arc_negative(x+r*.10,y+r*.06,r*.80,a1,a0);c.close_path();c.set_source_rgba(*cl,.75*q);c.fill()
def q8(t):
    if t<25.0:                                                      # Япония рубит сосульки
        u=t-22.5;f=moroz(t,1.,0,True);cut=.62;d=max(0,u-cut);L=((0,-1.75,5.2),(2,0.05,5.6),(1,1.8,5.1))
        for j,(i,X,dd) in enumerate(L):
            x,y=OP(X-.0,0,dd);r=600/dd;ht=.33+.05*j;hit=ss(d,ht,ht+.09);f=ZB(f,i,dict(ZG,cl=mx(.42,.15,hit),mw=.32,U=mx(.23,.10,hit),lid=mx(.1,1,hit)),t,x,y-10*abs(s_(t*9+j))*(1-hit),r,.08*s_(t*8+j)*(1-hit),.42*hit,[(.82,mx(-.3,.6,hit),-1.1,0,1),(-.82,mx(-.3,.6,hit),-1.1,1,-1)],tn=(.90,1.,1.05));Y=mx(150,y-r*1.75,min(1,(d/ht)**2)) if d<ht else y-r*mx(1.75,1.25,hit);f=over(f,lambda c:(sos(c,x,Y,r/112),oskol(c,x,y-r,d-ht,.6,16)))
        f=over(f,lambda c:[sos(c,150+k*190+20*s_(k*5),60,.75) for k in range(10)] if d<=0 else None);jp=ss(u,.15,.55);dn=ss(u,.9,1.35);h=430*jp*(1-dn);sw=ss(u,.50,.72);x,y,r=960,1035,205;f=BA(f,'jp',A(ANG,U=.22,D=.16,yaw=mx(-.3,.3,sw),px=mx(-.6,.6,sw),py=-.4,cl=.10+.2*(0<d<.3)),t,x,y,r,LM,h=h,rot=mx(-.25,.25,sw)*(1-dn));X0,Y0=x+mx(-120,170,sw),y-h-r*1.55;an=mx(-1.7,1.5,sw)
        f=over(f,lambda c:(sled(c,x,y-h-r*1.1,520,-2.9,mx(-2.9,-.3,sw),1-ss(u,.72,1.0)) if u>.5 else None,mech(c,X0,Y0,.9,an)));f=KL(f,X0,Y0+20,.72,an*.5,1,None,LM);return cz(f,1.03,960,560,*shk(t,22.5+cut+.36,16))
    if t<27.4:                                                      # отбиваются: стволы в цели
        u=t-25.0;k=int(t*30)//2;f=moroz(t,1.,0,True);Z_=((3,-2.4,6.4),(0,-1.2,5.6),(4,.0,6.6),(2,1.15,5.5),(1,2.4,6.2));Z_=[(i,X,d-.35*u) for i,X,d in Z_];f=zvs(f,t,0,Z_);P=[OP(X,0,d)+np.array([0,-600/d]) for i,X,d in Z_];f=hits(f,[P[0],P[2],P[4]],t,k,.8)
        for j,(n,X,d,tj) in enumerate((('fr',-1.85,3.6,0),('in',1.95,3.6,4),('ru',-.45,3.15,3))): x,y=OP(X,0,d);r=600/d;tg=P[tj]+np.array([10*s_(k*2.1+j),12*s_(k*1.7+j)]);sd=1 if tg[0]>x else -1;on=(k+j)%2==0;f=GN(f,n,A(ANG if n=='ru' else SCARE,yaw=.34*sd,px=.8*sd,py=-.3,cl=.12),t,x-4*sd*on,y,r,tg,on,k,LM,h=3*on)
        return cz(f,mx(1.03,1.09,u/2.4),960,600,5*nz(t*3,1),5*nz(t*3,4))
    if t<28.5:                                                      # когти задели Японию
        u=t-27.4;f=soft(cz(moroz(t,1.,0,True),1.7,1100,560),5);x,y,r=820,1010,282;s=ss(u,.35,.5);f=BA(f,'jp',A(AAA if u>.4 else ANG,yaw=mx(.35,-.20,s),px=mx(.8,-.2,s),cl=.10+.2*s,U=.25),t,x-34*s*math.exp(-(u-.42)*3 if u>.42 else 0),y,r,LM,rot=-.12*s,post=lambda c,X,Y,R_:scar(c,X+.52*R_,Y-1.0*R_,1.1,t,s,.75) if u>.42 else None);b=1-ss(u,.62,.85);f=ruki(f,(2050,300),(mx(1500,x+80,ss(u,.12,.48)) if b>.5 else mx(1700,x+80,b*2),mx(360,840,ss(u,.12,.5)) if b>.5 else 500),t,1.5,1)
        f=over(f,lambda c:[(c.move_to(1330,430+j*50),c.curve_to(1200,560+j*50,1080,650+j*50,900,720+j*50),c.set_source_rgba(.75,1,.55,.8*(1-ss(u,.5,.75))),c.set_line_width(10),c.stroke()) for j in range(3)] if .36<u<.75 else None);return cz(f,1.06,960,590,*shk(t,27.84,20))
    u=t-28.5;f=soft(cz(moroz(t,1.,0,True),1.7,700,560),5);x,y,r=1130,1010,275;b_=ss(u,.22,.32);f=BA(f,'it',A(AAA,U=.28,yaw=-.30,px=-.85,cl=.12+.3*b_),t,x+8*s_(t*50)*b_,y,r,LM,h=30*b_*abs(s_(u*9)),hands=[(1.0,.2,.4,1.,-1)]);f=ZB(f,2,dict(ZG,cl=mx(.46,.10,b_),mw=.36,U=.24,lid=0,yaw=.4,px=.8),t,mx(330,590,ss(u,0,.22)),1010,235,.10,0,[(-.8,.4,-.3,1,-1)],tn=(.90,1.,1.05));f=KL(f,x-1.30*r,y-.62*r,1.02,.3,1,None,LM)  # укусил за руку
    f=over(f,lambda c:(splk(c,x-1.45*r,y-.65*r,u-.25),None));return cz(f,1.08,900,600,*shk(t,28.75,18))
def splk(c,x,y,d):                                                   # зелёные искры укуса
    if 0<d<.6: [(c.arc(x+math.cos(a)*300*d,y+s_(a)*240*d+500*d*d,11*(1-d),0,7),c.set_source_rgba(.5,1,.25,1-d),c.fill()) for a in np.linspace(0,6.1,14)]
def q10(t):                                                         # Италия прячет руку за спину
    u=t-29.3;f=soft(cz(moroz(t,1.,0,True),1.6,900,560),5)
    for n,x,y,r in(('jp',330,950,205),('in',1610,955,205)): f=BA(f,n,A(WORRY,yaw=.36*(1 if x<900 else -1),px=.9*(1 if x<900 else -1)),t,x,y,r,LM,dk=.93)
    x,y,r=930,1012,276;hd=ss(u,.05,.5);hx,hy=x+mx(.9,1.02,hd)*r,y-mx(1.2,.52,hd)*r;tr=3*s_(t*39)
    f=glow(f,hx+40,hy,95,(60,230,40),.35+.2*s_(t*7));f=KL(f,hx+tr,hy,1.05,1.0,-1,None,LM);f=over(f,lambda c:scar(c,hx+34+tr,hy-6,1.0,t,1.,.3));g=tk(A(SMI,U=.27,D=.22,px=.85*s_(t*4.2),yaw=.16*s_(t*2.1),by=-.46,bt=-.14,mc=.05),46,t,.04,.34);f=BA(f,'it',g,t,x+.4*tr,y,r,LM,rot=.02*s_(t*3),hands=[(-1.02,-.15+.12*s_(t*7),-.5,1.,1)])
    f=over(f,lambda c:[(c.arc(x+sd*(170+30*q),y-1.55*r+230*q*q,9*(1-q*.4),0,7),c.set_source_rgba(.7,.92,1,1-q),c.fill()) for sd,q in((1,(t*.9)%1),(-1,(t*.9+.5)%1))]);z=ss(t,33.0,33.5);return cz(f,mx(mx(1.03,1.08,u/4),1.75,z),mx(960,hx,z),mx(590,hy,z))
def q11(t):                                                         # у двери: закрывается только изнутри
    u=t-34.0;f=moroz(t,1.,0,True);f=zvs(f,t,0,[(i,sg*(2.7+.25*j),7.6-.25*u-j*.5) for sg in(-1,1) for j,i in enumerate((1,3) if sg<0 else (0,4))]);f=cz(f,1.5,960,520)
    for n,x,y,r,g in(('in',330,985,200,A(AAA,yaw=.3,px=.8*s_(t*4),cl=.14)),('it',1610,985,200,A(WORRY,yaw=-.3,px=-.8)),('ru',560,1010,235,A(CALM,yaw=.3,px=.8,by=-.26)),('fr',1330,1010,235,A(WORRY,yaw=-.3,px=-.7,U=.24))): f=BA(f,n,g,t,x,y,r,LM,h=5*abs(s_(t*10+x))*(n in('in','it')),dk=.95)
    f=BA(f,'jp',tk(A(CALM,U=.20,D=.17,by=-.25,bt=.10,px=-.1),47,t,.0,.20),t,945,1020,262,LM,hands=[(-.98,.4,-.2,.95,1),(.98,.4,.2,.95,-1)]);return cz(f,mx(1.02,1.12,u/4),960,600,2*nz(t*3,1),2*nz(t*3,4))
def q12(t):                                                         # Франция: «Ну разумеется»
    u=t-37.9;f=soft(cz(moroz(t,1.,0,True),1.7,960,500),5);x,y,r=1080,1012,280
    if t<40.0: g=tk(A(SMI,U=.18,D=.15,lid=.12,yaw=-.06,px=-.2,by=-.36,bt=-.12,mc=.07),48,t,.0,.26)
    else: g=A(SMI,U=.18,D=.15,yaw=-.28,px=-.8,by=-.36,bt=-.12,mc=.08)
    f=BA(f,'ru',tk(A(WORRY if t>40 else CALM,U=.20,yaw=.32,px=.85,by=-.32),49,t,.0,.28),t,470,1000,240,LM,hands=[(mx(.95,1.35,ss(t,40.1,40.4)),.05,.2,.95,-1)]);f=BA(f,'fr',g,t,x,y,r,LM,rot=.02*s_(t*2),hands=[(.62,-.95-.05*s_(t*5),.5,.95,-1)] if t<39.9 else [(.98,.3,.2,.95,-1)]);return cz(f,mx(1.03,1.12,u/3.8),mx(960,1010,u/3.8),590)
def okno(f,t,fn,x=960,y=458,r=198):                                   # что видно в круглом стекле
    q=np.zeros_like(f)+np.array([24,60,78],np.float32);q=fn(q);m=np.clip(r-np.hypot(XX-x,YY-y),0,1)[...,None];sh_=(.72+.28*np.clip((r-np.hypot(XX-x,YY-y))/60,0,1))[...,None];f=f*(1-m)+q*m*sh_
    return over(f,lambda c:[(c.arc(x,y,r*.86,3.5+j*.32,3.72+j*.32),c.set_source_rgba(1,1,1,.30),c.set_line_width(14-4*j),c.stroke()) for j in range(2)])
def q13(t):                                                         # снаружи: он закрылся
    u=t-41.75;sl=ss(u,.0,.28);close_=u>.28;f=DV5*(1.);tl=ss(t,46.3,47.0)
    def ins(q):
        for j,(i,X,s0) in enumerate(((1,-150,0),(4,165,.6),(2,20,1.2))): a=ss(t,43.4+s0*.6,46.6);q=ZB(q,i,dict(ZG,cl=.35+.1*s_(t*8+j),mw=.33,U=.22,lid=.1),t,960+X*mx(1.0,.92,a),mx(560,600 if i!=2 else 480,a),mx(72,112,a),.1*s_(t*7+j),0,[(.8,-.4,-1.2,0,1),(-.8,-.4,-1.2,1,-1)],tn=(.75,.95,1.05),dk=mx(.55,.8,a))
        g=tk(A(SMI,U=.18,D=.14,lid=.08,by=-.38,bt=-.12,mc=.09,mw=.24),50,t,.0,.28) if tl<=0 else A(SMI,U=.15,lid=mx(.1,1,tl),mc=.10);q=PUT(q,LY('fr',g,t,960,668,132,rot=.02*s_(t*2),hands=[(.60,-.78,.5,.9,-1)] if 45.2<t else []),r=132,**LM);q=q*(1-.0*tl)
        if t>46.4: a=ss(t,46.4,47.5);q=q*(1-.93*a)
        fr_=ss(t,45.8,47.4);return q*(1-.35*fr_)+np.array([215,236,245])*.35*fr_
    if close_: f=okno(f,t,ins)
    if t>47.2: f=over(f,lambda c:ladon(c,905,470,1.0,ss(t,47.25,47.35)))
    if not close_:
        f=DV5*1.;a,b,y0,y1=548,1372,84,868;n=int((b-a)*(1-sl));q=cv2.resize(MOR,(W,H))[y0:y1,a:b]*.8;dr_=f[y0:y1,a:b].copy();f[y0:y1,a:b]=q
        f[y0:y1,a+n:b]=dr_[:,:b-a-n];f[y0:y1,a+max(0,n-26):a+n]=f[y0:y1,a+max(0,n-26):a+n]*.25
    f=f*np.array([1,1,1]);return cz(f,mx(1.02,1.26,ss(u,.6,4.2)),962,mx(540,500,ss(u,.6,4)),*shk(t,42.03,18))
def ladon(c,x,y,k,a):                                                # зелёный след ладони на стекле
    if a<=0: return
    c.save();c.translate(x,y);c.scale(k,k);c.set_source_rgba(.38,.85,.22,.85*a);c.arc(0,0,34,0,7);c.fill()
    for j in range(4): an=-2.2+j*.42;c.move_to(26*math.cos(an),26*s_(an));c.line_to(80*math.cos(an),80*s_(an));c.set_line_cap(1);c.set_line_width(17);c.stroke()
    c.move_to(24,8);c.line_to(60,-10);c.stroke();[(c.rectangle(-18+j*18,20,9,60+30*(j%2)),c.fill()) for j in range(3)];c.restore()
def q14(t):                                                         # «Он был»
    u=t-48.4;f=DV5*.95;f=okno(f,t,lambda q:q*0+np.array([84,92,96]));f=over(f,lambda c:ladon(c,905,470,1.,1));f=soft(cz(f,1.12,962,560),2.5)
    for n,x,y,r,g in(('in',300,985,205,A(SAD,yaw=.2,px=.6,py=.5)),('it',1630,985,205,A(SAD,yaw=-.2,px=-.6,py=.5)),('jp',1340,1005,225,A(SAD,lid=.8 if t>50 else .1,yaw=-.15,px=-.3,py=.4))): f=BA(f,n,g,t,x,y,r,LI['lift'],hands=[(-.5 if n=='jp' and t>50 else -.9,.45,0,.9,1)])
    of=ss(t,48.7,49.1);f=BA(f,'ru',tk(A(SAD,U=.18,D=.15,py=.15),51,t,.0,.22),t,800,1012,268,LI['lift'],hands=[(-.92,.4,-.2,.95,1)]);return cz(f,mx(1.02,1.10,u/3.2),mx(960,900,u/3.2),600)*(1-ss(t,51.35,51.6))
T5_=51.6;C5=(4.95,8.2,11.6,14.4,15.8,19.2,22.5,29.3,34.0,37.9,41.75,48.4,60)
def scene(t):
    for e,fn in zip(C5,(q1,q2,q3,q4,q5,q6,q7,q8,q10,q11,q12,q13,q14)):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,10 if t<47.5 else 9)
if __name__=='__main__': glav(scene,T5_,.5)
