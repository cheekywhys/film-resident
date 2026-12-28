# sc8.py — сцена 8 «Запись»
from rez import *
rech(8,{76:.8,77:3.5,78:5.0,79:10.4,80:12.95,81:18.6,82:21.9,83:25.4,84:32.4,85:35.7,86:37.4})
EKR=M4('ekran');EKR=utka(EKR,1330,596,.17);LE=LI['ekr'];L0=5*60+20
imr=lambda p:cv2.resize(np.array(Image.open('/home/claude/z/re/'+p).convert('RGB')),(W,H)).astype(np.float32)
REC,LAB,LC2=imr('s8_rec.jpg'),imr('lab.png'),imr('lab_c2.png')
def cctv(f,t,noise=0.,tx=True,k=1.):                                 # вид с камеры: синева, строки, время
    g=f.mean(2,keepdims=True);f=(f*.35+g*.65)*np.array([.70,1.02,1.12])*k;f*=(1-.16*((np.arange(H)//3)%2))[:,None,None];n=np.random.default_rng(int(t*15)).random((H//6,W//6)).astype(np.float32).repeat(6,0).repeat(6,1)[...,None]*230
    if noise>0:
        m=np.zeros((H,1,1),np.float32);r=np.random.default_rng(int(t*9))
        for _ in range(int(2+8*noise)): y=int(r.uniform(0,H));m[y:y+int(r.uniform(20,60+300*noise))]=1
        if noise>=1: m[:]=1
        f=f*(1-m)+n*np.array([.8,.95,1.05])*m
    if tx: 
        def fn(c): c.select_font_face('Anton');c.set_font_size(54);c.set_source_rgb(.9,1,1);c.move_to(80,1000);c.show_text('CAM 04');c.move_to(1570,1000);c.show_text('00:00:%02d'%int(t%60));c.new_path();c.arc(1530,978,16,0,7);c.set_source_rgba(1,.15,.1,1 if (t*2)%1<.6 else .1);c.fill()
        f=over(f,fn)
    return f
def rec(t,q):                                                        # кадры записи: 0 рука, 1 чашка, 2 бабочка, 3 всё
    if q==0: return cz(REC,2.6,1100,190)
    if q==1: return np.clip((cz(REC,1.45,1500,740)-90)*1.5+90,0,255)
    if q==2:
        f=cz(LC2,1.25,960,600)*.75;l=LY('gb',A(CALM),t,1010,1000,330,hands=[(-1.02,.1,-.4,1.,1)]);f=PUT(f,l,r=330,dk=.85);n=np.random.default_rng(int(t*15)).random((60,320)).astype(np.float32).repeat(12,0).repeat(6,1)[:700,:,None]*200;m=np.clip((760-YY[:700])/80,0,1)[...,None];f[:700]=f[:700]*(1-m)+n*np.array([.8,.95,1.05])*m;return f
    return REC
def stena(f,t,fn,cx=960,cy=456.5):                                   # картинка на всю стену экранов 5×3
    S=fn;x0,x1,y0,y1=542,1378,305,612;q=cv2.resize(np.clip(S,0,255).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA);m=np.zeros((y1-y0,x1-x0,1),np.float32)
    for i in range(5):
        for j in range(3): cx_=int(960+170.4*(i-2))-x0;cy_=int(561.5-105.2*j)-y0;m[max(0,cy_-43):cy_+43,max(0,cx_-76):cx_+76]=1
    f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+q*m;return f
def dele(t,pr=0.):                                                   # «удалено» / восстановление
    f=cctv(LAB*.2,t,1. if pr<=0 else 1.-.75*pr,False,.55 if pr<=0 else .8)
    if pr>0: f=cctv(REC,t,max(0,.9-pr),False)
    def fn(c):
        c.select_font_face('Anton');c.set_font_size(230 if pr<=0 else 130);s='DELETED' if pr<=0 else 'RESTORE %d%%'%int(100*pr);e=c.text_extents(s);c.rectangle(960-e.width/2-60,20,e.width+120,320 if pr<=0 else 270);c.set_source_rgba(.02,.03,.05,.82);c.fill();c.move_to(960-e.width/2-e.x_bearing,270 if pr<=0 else 190);c.set_source_rgb(*((1,.2,.12) if pr<=0 else (.45,1,.6)));c.show_text(s);c.new_path()
        if pr>0: c.rectangle(960-e.width/2,225,e.width*pr,40);c.fill()
    return over(f,fn)
def zal8(t,S=None,li=1.): return stena(EKR*li,t,S if S is not None else dele(t))
def pultt(f,t,v=1.):                                                 # край пульта с кнопками на переднем плане
    def fn(c):
        c.move_to(0,960);c.line_to(1920,960);c.line_to(1920,1080);c.line_to(0,1080);c.close_path();c.set_source_rgb(.09,.11,.15);c.fill();c.rectangle(0,952,1920,12);c.set_source_rgb(.30,.42,.55);c.fill()
        for a in range(34):
            for d in range(3): h=(int(t*11*v)*7+a*3+d*5)%13;c.rectangle(20+a*56+d*6,984+d*32,42,22);c.set_source_rgb(*((.35,1,.5) if h==0 else (1,.5,.15) if h==4 else (.25,.6,1) if h==7 else (.24,.28,.35)));c.fill()
    return over(f,fn)
def kei(c,x,y,k,a=0.):                                               # кейс с вирусом
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.set_line_join(1);c.rectangle(-46,-132,92,46);c.set_source_rgb(.08,.09,.12);c.set_line_width(20);c.stroke();c.rectangle(-150,-96,300,200);g=cairo.LinearGradient(-150,-96,150,104);g.add_color_stop_rgb(0,.82,.86,.92);g.add_color_stop_rgb(1,.44,.48,.56);c.set_source(g);c.fill_preserve();c.set_source_rgb(.06,.07,.10);c.set_line_width(10);c.stroke()
    for sg in(-1,1): c.rectangle(sg*104-18,-104,36,34);c.set_source_rgb(.95,.75,.2);c.fill_preserve();c.set_line_width(5);c.set_source_rgb(.06,.07,.10);c.stroke()
    c.rectangle(-80,-44,160,108);c.set_source_rgb(.05,.20,.07);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(.06,.07,.10);c.stroke()
    for j in(-1,0,1): c.rectangle(j*46-13,-30,26,80);c.set_source_rgb(.35,1,.25);c.fill();c.rectangle(j*46-9,-26,7,70);c.set_source_rgba(1,1,1,.7);c.fill()
    c.restore()
def chai(c,x,y,k,t,a=0.,fu=1):                                       # та самая чашка чая
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.arc(70,-8,32,-1.6,1.7);c.set_source_rgb(.10,.10,.13);c.set_line_width(24);c.stroke();c.arc(70,-8,32,-1.6,1.7);c.set_source_rgb(.95,.94,.90);c.set_line_width(12);c.stroke();c.move_to(-78,-56);c.curve_to(-74,20,-46,62,-22,68);c.line_to(22,68);c.curve_to(46,62,74,20,78,-56);c.close_path();g=cairo.LinearGradient(-78,0,78,0);g.add_color_stop_rgb(0,1,.99,.96);g.add_color_stop_rgb(1,.74,.74,.76);c.set_source(g);c.fill_preserve();c.set_source_rgb(.10,.10,.13);c.set_line_width(6);c.stroke();c.save();c.translate(0,-56);c.scale(1,.26);c.arc(0,0,78,0,7);c.restore();c.set_source_rgb(.62,.30,.08);c.fill_preserve();c.set_source_rgb(.88,.66,.22);c.set_line_width(7);c.stroke();[(c.arc(j*26,14-abs(j)*5,7,0,7),c.set_source_rgb(.85,.25,.30),c.fill()) for j in(-1,0,1)];c.restore()
    if fu: par(c,x,y-76*k,.9*k,t)
def e1(t):                                                          # «кто-то стёр первую минуту»
    pr=ss(t,5.6,7.9);S=dele(t,pr);f=soft(cz(zal8(t,S),1.75,960,470),2.0);two=ss(t,3.2,3.6)*(1-ss(t,4.6,5.0));x,y,r=700,1000,250
    ty=1. if t<3.2 or t>5 else .3;g=A(CALM,U=.22,D=.18,by=-.34,px=.3*s_(t*1.7),py=.4*(s_(t*2.3)>0)) if t<4.6 else A(GRIN,U=.21,D=.14,by=-.40,mw=.28,px=.2*s_(t*2));f=BA(f,'us',tk(A(WORRY,U=.21,yaw=-.32,px=-.85,by=-.32,bt=.04),77,t,.0,.28),t,1450,985,215,LE,dk=.96)
    f=BA(f,'in',tk(g,78 if t>4.6 else 76,t,.02,.30),t,x,y,r,LE,rot=.02*s_(t*3.1));f=pultt(f,t,ty);f=glow(f,x,y-r,330,(10,40,55),.5)
    for sg in(-1,1): f=KL(f,x+sg*170+14*s_(t*14+sg)*ty,935-26*abs(s_(t*15+sg))*ty,.95,.15*sg,sg*-1,None,LE)
    return cz(f,mx(1.02,1.12,ss(t,5,8)),mx(960,900,ss(t,5,8)),580)*ss(t,0,.25)
def e2(t):
    if t<9.6:                                                       # запись пошла: каски на фоне стены
        u=t-8.2;f=cz(zal8(t,cctv(rec(t,3),t,.5*(1-ss(u,0,.5)))),1.9,960,470)
        for n,x,r in(('ru',250,200),('jp',560,190),('us',960,215),('de',1370,195),('ca',1690,195)): f=PUT(f,LY(n,A(CALM),t,x,1290,r),r=r,dk=.05,rim=(120,200,255),rk=1.1)
        return cz(f,1.0+.05*u,960,540)
    if t<10.3: return cz(cctv(rec(t,0),t,.12),1.02+.12*(t-9.6),960,540,3*nz(t*5,1),0)
    if t<12.1: f=soft(cz(EKR*.9,1.6,500,520),5);f=BA(f,'jp',tk(A(CALM,U=.17,D=.15,lid=.2,by=-.24,bt=.12,px=.35,py=-.1),79,t,.0,.22),t,960,1012,290,LE);return cz(f,1.05+.05*(t-10.3),960,590)
    if t<12.8: return cz(cctv(rec(t,1),t,.12),1.02+.12*(t-12.1),960,540,3*nz(t*5,1),0)
    if t<14.6: f=soft(cz(EKR*.9,1.6,1400,520),5);f=BA(f,'de',tk(A(CALM,U=.17,D=.15,lid=.2,by=-.24,bt=.12,px=-.35,py=-.1),80,t,.0,.22),t,960,1012,290,LE);return cz(f,1.05+.05*(t-12.8),960,590)
    return cz(cctv(rec(t,2),t,.12+.5*(1-ss(t,14.6,14.9))),mx(1.0,1.9,ss(t,15.0,15.8)),1010,mx(600,960,ss(t,15.0,15.8)))
def e3(t):                                                          # все медленно поворачиваются
    u=t-16.1;f=soft(cz(zal8(t,cctv(rec(t,2),t,.1)),1.5,960,500),3)
    for i,(n,x,y,r) in enumerate((('ca',230,930,165),('in',1010,915,160),('ru',480,985,195),('jp',1290,985,190),('us',790,1015,215))): q=ss(u,.25+.12*i,1.0+.12*i);f=BA(f,n,A(CALM,U=.19,D=.16,by=-.26,bt=.10,yaw=mx(-.30,.42,q),px=mx(-.8,.95,q),lid=.12) if n!='ca' else A(WORRY,yaw=mx(-.3,.42,q),px=mx(-.8,.95,q)),t,x,y,r,LE)
    return cz(f,mx(1.02,1.10,u/2.1),mx(930,1000,u/2.1),600)
def bg8(t): return soft(cz(EKR*.85,1.7,1560,560),5)
def e4(t):
    if t<21.6:                                                      # Британия с той же чашкой
        u=t-18.2;f=bg8(t);x,y,r=960,1012,288;up=ss(t,18.25,18.45)*(1-ss(t,18.45,18.62));f=BA(f,'gb',tk(A(SMI,U=.18,D=.13,lid=.18,by=-.36,bt=-.05,px=-.55*(1-ss(t,20.6,21.)),mc=.09),81,t,.0,.28),t,x,y,r,LE,rot=.015*s_(t*2),hands=[(-.98,.4,-.2,1.,1)]);X,Y=1330,810-20*up;f=over(f,lambda c:chai(c,X,Y,1.25,t));f=KL(f,X+94,Y+6,.95,.1,-1,None,LE);return cz(f,mx(1.0,1.12,ss(u,0,3)),mx(960,1010,ss(u,0,3)),590)
    if t<25.15: 
        u=t-21.6;f=soft(cz(zal8(t,cctv(rec(t,3),t,.1)),1.6,760,500),4);sh_=(.5+.5*s_(t*11));f=BA(f,'jp',A(ANG,yaw=.3,px=.9),t,330,965,200,LE,dk=.93);f=BA(f,'ru',A(ANG,yaw=-.2,px=.5,lid=.1),t,1610,965,205,LE,dk=.93);f=BA(f,'us',tk(A(ANG,U=.24,D=.17,by=-.20,bt=.26,yaw=.22,px=.75,mw=.26),82,t,.05,.44),t,940+3*s_(t*41),1012,288,LE,h=8*sh_*(t>22),rot=.02*s_(t*9),hands=[(1.18,mx(.2,-.15,ss(t,22,22.3))+.08*s_(t*12),.4,1.05,-1),(-1.0,.35,-.2,1.,1)]);return cz(f,mx(1.03,1.13,u/3.5),950,590,2*nz(t*3,1),2*nz(t*3,4))
    u=t-25.15;f=bg8(t);gr=ss(t,25.2,25.5);hit=27.95;bk=ss(t,28.1,28.7);x,y,r=930+1200*bk*bk,1012,280;
    def kn(c): c.rectangle(1330,560,190,300);c.set_source_rgb(.15,.17,.22);c.fill_preserve();c.set_source_rgb(.04,.04,.07);c.set_line_width(10);c.stroke();dn=t>hit;c.arc(1425,680+(5 if dn else 0),62,0,7);c.set_source_rgb(*((1,.15,.08) if dn else (.55,.10,.07)));c.fill_preserve();c.stroke();c.select_font_face('Anton');c.set_font_size(50);c.set_source_rgb(1,.8,.7);c.move_to(1364,820);c.show_text('LOCK');c.new_path()
    if bk>0: f=over(f,kn)
    f=BA(f,'gb',tk(A(CALM,U=.18,D=.14,lid=.12,by=-.32,px=-.5,mc=.04),83,t,.0,.26),t,x,y,r,LE,h=20*abs(s_(t*9))*bk,hands=[(1.05,mx(.5,-.3,ss(t,27.6,27.95))*(1-bk),.3,1.,-1)]);X,Y=x-345,y-135+6*s_(t*2.5);f=over(f,lambda c:kei(c,X,Y,1.08,.03*s_(t*2.5)));f=glow(f,X,Y,110,(40,140,30),.45);f=KL(f,X,Y-140,.98,0,1,None,LE)
    if bk<=0:
        f=over(f,kn);p=ss(t,27.65,27.95);f=KL(f,mx(x+300,1425,p),mx(850,690,p),1.0,-.2,-1,None,LE) if p>0 else f
    al=(t>hit)*(.5+.5*s_(t*9));return cz(f*(1-.12*al)+np.array([60,4,2])*al,mx(1.02,1.08,u/3),960,590,*shk(t,hit,14))
def vrata(f,u,hole,col=(1,.15,.08),sh=0.,al=0.):                      # две стальные створки, u — насколько открыты
    a,b,y0,y1=470,1450,120,930;q=hole[y0:y1,a:b].copy();f[y0:y1,a:b]=q
    def fn(c):
        c.rectangle(a,y0,b-a,y1-y0);c.clip()
        for sg in(-1,1):
            e=960+sg*(490*u)+sh*sg;w=500;x0=e if sg>0 else e-w;g=cairo.LinearGradient(x0,0,x0+w,0);g.add_color_stop_rgb(0,.26,.29,.35);g.add_color_stop_rgb(.5,.42,.46,.53);g.add_color_stop_rgb(1,.22,.25,.30);c.rectangle(x0,y0-10,w,y1-y0+20);c.set_source(g);c.fill_preserve();c.set_source_rgb(.04,.05,.07);c.set_line_width(12);c.stroke()
            for j in range(3): c.rectangle(x0+(90 if sg>0 else 60),y0+80+j*245,w-150,170);c.set_source_rgba(.05,.06,.09,.55);c.fill_preserve();c.set_source_rgba(.75,.82,.92,.25);c.set_line_width(5);c.stroke()
            for j in range(12): yy=y0+j*76;xx=e+sg*4;c.move_to(xx,yy);c.line_to(xx+sg*46,yy+34);c.line_to(xx+sg*46,yy+72);c.line_to(xx,yy+38);c.close_path();c.set_source_rgb(.95,.70,.06);c.fill()
    f=over(f,fn)
    def fr(c): c.rectangle(a-26,y0-26,b-a+52,y1-y0+30);c.set_source_rgb(.10,.12,.15);c.set_line_width(52);c.stroke();c.rectangle(a-2,y0-2,b-a+4,y1-y0+4);c.set_source_rgb(.02,.03,.04);c.set_line_width(6);c.stroke();c.rectangle(860,52,200,44);c.set_source_rgb(*col);c.fill()
    f=over(f,fr);return glow(f,960,74,120,tuple(v*200 for v in col),.5+al)
def tolp(q,t,n=5,s0=0):                                              # толпа за дверью
    for i in range(n): x=960+(i-(n-1)/2)*190+20*s_(t*4+i);r=150-12*(i%2);q=ZB(q,(i+s0)%5,dict(ZG,cl=.36+.12*s_(t*8+i),mw=.33,U=.23,lid=.1,px=.4*s_(t*3+i)),t,x,960-60*(i%2)-10*abs(s_(t*9+i)),r,.1*s_(t*7+i),0,[(.82,-.4,-1.1,0,1),(-.82,-.4,-1.1,1,-1)],tn=(1.05,.92,.90),dk=.9)
    return q
def stenka(t,k=.75): return cz(LC2*np.array([.42,.46,.52])*k,1.0,960,540)
def e5(t):                                                          # ломятся
    u=t-28.95;kn=sum(math.exp(-(u-a)*9)*(u>a) for a in(.15,.62,1.0,1.42,1.8));gp=.03+.05*u/2.3+.03*kn;q=tolp(np.zeros((H,W,3),np.float32)+np.array([60,8,5]),t,5);f=vrata(stenka(t),gp,q,(1,.12,.06),0,.3*s_(t*9))
    for j,(y,sg) in enumerate(((330,1),(520,-1),(700,1),(820,-1))): 
        g=ss(u,.2+.25*j,.6+.25*j);X=960;f=ruki(f,(X-sg*20,y),(X+sg*(mx(20,210,g)+20*s_(t*9+j)),y+40+20*s_(t*7+j)),t,.62,j) if g>0 else f
    for n,x,sg in(('ru',300,1),('ca',1640,-1)): f=BA(f,n,A(AAA if n=='ca' else ANG,yaw=.3*sg,px=.9*sg,cl=.14 if n=='ca' else .04),t,x+14*kn*-sg,1025,215,LE,rot=.08*sg,h=4*abs(s_(t*17)))
    return cz(f,1.03+.02*u,960,560,9*kn*s_(t*70),7*kn*s_(t*83))
def e6(t):                                                          # Индия взламывает
    u=t-31.3;op=t>32.3;pr=min(1,.35+.65*ss(t,31.3,32.2));S=over(np.zeros((H,W,3),np.float32)+np.array([6,30,18]),lambda c:(c.select_font_face('Anton'),c.set_font_size(300),c.set_source_rgb(*((.4,1,.5) if op else (1,.3,.15))),c.move_to(560 if op else 470,320),c.show_text('OPEN' if op else 'LOCKED'),c.new_path(),c.rectangle(300,380,1320*pr,50),c.fill()));f=soft(cz(zal8(t,S),1.75,960,470),2.0);x,y,r=960,1000,250;f=BA(f,'in',tk(A(GRIN if op else ANG,U=.25,D=.19,by=-.42,px=.3*s_(t*4),mw=.28,cl=.05 if not op else .2),84,t,.04,.40),t,x,y,r,LE,h=26*abs(s_(t*9))*op,hands=[(-1.1,-.55,-.8,1.,1)] if op else [],rot=.03*s_(t*9));f=pultt(f,t,2.)
    for sg in((-1,1) if not op else (1,)): f=KL(f,x+sg*175+20*s_(t*21+sg)*(not op),935-34*abs(s_(t*22+sg))*(not op),.95,.15*sg,-sg,None,LE)
    return cz(f,mx(1.03,1.12,ss(t,32.25,32.5)),960,590,3*nz(t*3,1),3*nz(t*3,4))
def vyh(t,u): return vrata(stenka(t,.9),u,cz(np.concatenate([P_.BG0[:,:]],0)*np.array([.75,1.,.85]),1.0,960,560),(.2,1,.35))
def e7(t):                                                          # выскакивают; «Индия! Шевелись!»
    u=t-34.6;op=ss(u,.0,.35);f=vyh(t,op);L=(('ca',.15,420),('gb',9,0),('ru',.35,560),('jp',.5,1350),('de',.75,1500))
    for n,dl,x0 in L:
        q=min(1,max(0,(u-dl)/.75));
        if q>=1 or n=='gb': continue
        r=mx(215,95,q);x=mx(x0,960+(x0-960)*.18,q);y=mx(1025,865,q);f=BA(f,n,A(AAA,yaw=.3*(1 if x0<960 else -1),px=.8*(1 if x0<960 else -1),cl=.2),t,x,y,r,LE,h=.35*r*abs(s_(u*13+dl*9)),rot=.1*s_(u*13))
    a=ss(u,.85,1.1);x,r=mx(1250,1170,a),mx(200,232,a);f=BA(f,'us',tk(A(AAA,U=.26,by=-.40,bt=.08,cl=.12,yaw=mx(.2,-.3,a),px=mx(.8,-.7,a)),85,t,.05,.44),t,x,1012,r,LE,hands=[(1.15,-.4+.25*s_(t*13),.6,1.,-1),(-1.1,-.3+.25*s_(t*13),-.6,1.,1)]);return cz(f,mx(1.0,1.18,ss(u,1.0,2.3)),mx(960,1130,ss(u,1.0,2.3)),mx(560,620,ss(u,1,2)),2*nz(t*3,1),2*nz(t*3,4))
def e8(t):
    if t<40.4:                                                      # «мне надо почистить историю браузера!»
        u=t-37.1;br=ss(t,38.7,39.2);q=np.zeros((H,W,3),np.float32)+np.array([60,8,5]);f=cz(EKR*.9,1.5,960,520)
        for i in range(5):
            a=ss(t,38.6+.12*i,40.3);x=960+(i-2)*330+(1-a)*900*(1 if i>2 else -1 if i<2 else 0);f=ZB(f,i,dict(ZG,cl=.38+.1*s_(t*8+i),mw=.33,U=.23,lid=.1),t,x,mx(800,900,a)-12*abs(s_(t*9+i)),mx(95,150,a),.1*s_(t*8+i),0,[(.82,-.4,-1.1,0,1),(-.82,-.4,-1.1,1,-1)],tn=(.9,1.,1.05),dk=mx(.4,.9,a)) if a>0 else f
        f=soft(f,3);x,y,r=960,1000,285;f=BA(f,'in',tk(A(PAN,U=.26,D=.23,cl=.08,px=.5*s_(t*5),py=.5 if s_(t*3.1)>0 else -.1,by=-.46,yaw=.1*s_(t*3)),86,t,.03,.36),t,x,y,r,LE,rot=.03*s_(t*11));f=pultt(f,t,3.)
        for sg in(-1,1): f=KL(f,x+sg*175+26*s_(t*27+sg),935-38*abs(s_(t*29+sg)),.95,.15*sg,-sg,None,LE)
        return cz(f,mx(1.03,1.14,u/3.3),960,590,3*nz(t*3,1),3*nz(t*3,4))
    u=t-40.4;cl=1-ss(u,.95,1.2);f=vyh(t,.92*cl+.0);q=min(1,u/1.0);r=mx(260,95,q);y=mx(1040,865,q)        # прыжок в закрывающуюся дверь
    for i in range(4): a=min(1,max(0,(u-.05*i)/1.3));f=ZB(f,i,dict(ZG,cl=.42,mw=.34,U=.24,lid=0),t,mx((180,1740,420,1500)[i],(700,1220,830,1100)[i],a),mx(1100,960,a)-16*abs(s_(t*13+i)),mx(230,170,a),.12*s_(t*11+i),0,[(.82,-.5,-1.1,0,1),(-.82,-.5,-1.1,1,-1)],tn=(.9,1.,1.05)) if u>1.2 or 1 else f
    if u<1.05: f=BA(f,'in',A(AAA,U=.30,cl=.38,yaw=.1),t,960,y,r,LE,h=90*s_(q*math.pi),rot=.35*s_(q*3),hands=[(-1.1,-.5,-.8,1.,1),(1.1,-.5,.8,1.,-1)])
    return cz(f,1.04,960,560,*shk(t,41.58,24))*(1-ss(t,42.35,42.6))
T8_=42.6;C8=(8.2,16.1,18.2,28.95,31.3,34.6,37.1,60)
def scene(t):
    for e,fn in zip(C8,(e1,e2,e3,e4,e5,e6,e7,e8)):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,7)
if __name__=='__main__': glav(scene,T8_,.45)
