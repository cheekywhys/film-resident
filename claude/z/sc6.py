# sc6.py — сцена 6 «Псы»
from rez import *
rech(6,{52:.35,53:2.1,54:6.0,55:13.9,56:17.0,57:23.7,58:26.5,59:32.6,60:35.0,61:36.2,62:39.9})
VOD,OBR,YAS=M4('voda'),M4('obryv'),premul(M4('yashik'));VOD=utka(VOD,1420,760,.30);LK,LV_,LO=LI['kor'],LI['voda'],LI['kor'];L0=9*60;GY6=905
BKF=(P_.bok()*np.array([.86,.62,.64])).astype(np.float32);BKF[1030:]=BKF[1029:979:-1];PERI=1578
def beg(t,sp,bl=70,x0=0.):                                           # бегущий коридор, бесконечный
    s=int(x0+sp*t)%PERI;f=BKF[:, s+200:s+200+W].copy();f=np.concatenate([f[36:],f[-1:].repeat(36,0)]) if 0 else f
    return cv2.blur(f,(max(1,bl),1)) if bl>1 else f
def gal(t,x):                                                        # галоп на месте
    q=PA.gallop(t+.0);X=q['sh'][0];q['feet']=[(a-X,b,c) for a,b,c in q['feet']];q['sh']=(0,q['sh'][1]);return q
def runb(f,n,g,t,x,y,r,p,li,**k): w=t*14+p;return BA(f,n,g,t,x+10*s_(t*3+p),y,r,li,rf=.16,h=.30*r*abs(s_(w)),rot=.10+.09*s_(w),sq=.09*(1-abs(s_(w))),**k)
def r1(t):                                                          # «БЕЖИМ!»
    u=t;f=soft(cz(P_.place(t,.55).astype(np.float32),1.5,980,560),4);x,y,r=960,1012,290;go=ss(u,1.25,1.7);f=BA(f,'us',tk(A(AAA,U=.29,cl=.12,by=-.42,bt=.05,yaw=mx(-.2,.5,go),px=mx(-.5,.9,go)),52,t,.06,.46),t,x+1500*go*go,y,r,LK,h=26*abs(s_(t*13))*(u<1.25)+0,rot=.14*go+.03*s_(t*19),hands=[(-1.05,-.35+.08*s_(t*21),-.7,1.,1),(1.05,-.35-.08*s_(t*21),.7,1.,-1)]);return cz(f,1.04+.1*ss(u,.3,.5),960,590,7*nz(t*3,1),7*nz(t*3,4))
def plan(c,x,y,k,a,t,v):                                              # планшет Германии
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.rectangle(-66,-46,132,92);c.set_source_rgb(.12,.13,.16);c.fill_preserve();c.set_source_rgb(.02,.02,.03);c.set_line_width(7);c.stroke();c.rectangle(-55,-36,110,72);c.set_source_rgb(.04,.22,.14);c.fill();c.select_font_face('Anton');c.set_font_size(29);c.move_to(-49,12);c.set_source_rgb(.5,1,.55);c.show_text(v);c.new_path();c.restore()
def r2(t):                                                          # погоня сбоку
    u=t-1.5;f=beg(t,1950);cl=lambda i:.16+.10*abs(s_(t*9+i))
    for i,(x,S,p,dy) in enumerate(((90,.40,.16,-34),(-60,.50,.33,26),(390,.46,.0,0))): xx=x+mx(-520,0,ss(u,0,.7))+40*s_(t*2.1+i*2)+60*ss(u,1.5,4);f=dog(f,t+p,gal(t+p,0),xx,GY6+dy,S,LK,.94,1,.14)
    for n,x,r,p,g in (('us',1610,112,0,A(AAA,cl=cl(0),yaw=.42,px=.9)),('br',1385,112,1.3,A(AAA,cl=cl(1),yaw=.40,px=.9)),('gb',1190,110,2.1,A(PAN,cl=cl(2),yaw=.42,px=.9)),('ca',1010,108,.7,A(AAA,cl=cl(3),yaw=-.30 if s_(t*3)>.3 else .4,px=-.9 if s_(t*3)>.3 else .9))): f=runb(f,n,g,t,x,GY6-14*(n in('us','gb')),r,p,LK)
    x=815;f=runb(f,'de',tk(A(PAN,cl=.1,yaw=-.36 if t<3.0 else .30,px=-.9 if t<3.0 else .4,py=.0 if t<3.0 else .6),53,t,.04,.36),t,x,GY6+20,126,2.9,LK,hands=[(.92,.25,.2,.95,-1)]);f=over(f,lambda c:plan(c,x+118+10*s_(t*3+2.9),GY6-95-36*abs(s_(t*14+2.9)),.95,.12*s_(t*9),t,'%d km/h'%(38+int(2.4*ss(u,.5,2.5)))))
    z=mx(1.0,1.30,ss(u,.3,1.6));return cz(f,z,mx(960,800,ss(u,.3,1.6)),mx(560,740,ss(u,.3,1.6)),5*nz(t*3,1),5*nz(t*3,4))
def voda(t,z=1.,cx=960,cy=540):
    M=VOD;y=np.arange(H,dtype=np.float32);w=np.clip((y-650)/300,0,1);mxs=(XX+(w*7*np.sin(y*.09-t*4)+w*4*np.sin(y*.031+t*2.3))[:,None]).astype(np.float32);f=cv2.remap(M.astype(np.float32),mxs,YY+(w*3*np.sin(y*.05+t*3))[:,None].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cz(f,z,cx,cy) if z!=1 else f
def krug(c,x,y,r,a):                                                 # круги на воде
    for q in(1.,.7): c.save();c.translate(x,y);c.scale(1,.22);c.arc(0,0,max(1,r*q),0,7);c.restore();c.set_source_rgba(.75,1,.92,a*q);c.set_line_width(5);c.stroke()
def vspl(c,x,y,d,k=1.):                                              # всплеск
    if not 0<d<1: return
    for j in range(22): a=-math.pi*(.12+.76*((j*7)%22)/21);v=(520+270*((j*5)%7)/6)*k;X=x+math.cos(a)*v*d*.7;Y=y+s_(a)*v*d*1.35+1300*k*d*d;c.arc(X,Y,(15*(1-d)+3)*k,0,7);c.set_source_rgba(.78,1,.94,.9*(1-d));c.fill()
    krug(c,x,y,340*k*d,1-d)
def yas(f,x,y,k,an=0.,mul=1.): return lay(f,YAS,x,y,k*480/YAS.shape[1],an,1.,mul)
def r3a(t):                                                         # край воды: «хватит измерять, прыгай!»
    u=t-5.7;f=soft(voda(t,1.45,960,560),5);jp=ss(t,7.85,8.2);x,y,r=1210,1012,265
    f=BA(f,'de',A(PAN,U=.26,yaw=.15 if t<6.8 else .32,px=.2 if t<6.8 else .9,py=.75 if t<6.8 else 0,cl=.1),t,560,1005,245,LV_,h=6*abs(s_(t*9)),hands=[(-.88,.35,-.2,.95,1)]);f=over(f,lambda c:plan(c,790,770,1.75,-.12+.03*s_(t*5),t,'6.40 m'));f=KL(f,850,868,.86,.2,-1,None,LV_)
    f=BA(f,'gb',tk(A(ANG,U=.24,D=.17,yaw=-.32,px=-.9,by=-.32,bt=.12),54,t,.04,.38),t,x,y,r,LV_,h=12*abs(s_(t*9))+0,rot=.03*s_(t*11),hands=[(-1.18+.15*s_(t*13),-.15,.5,1.,1),(1.02,.2,.4,1.,-1)]);return cz(f,mx(1.02,1.10,u/2.5),960,600,2*nz(t*3,1),2*nz(t*3,4))
CR6=[(0,12.6,.75),(-.9,10.0,.42),(.75,8.2,.42),(-.75,6.7,.42),(.7,5.4,.42),(-.55,4.35,.42),(.3,3.3,.42)]
def pt6(s):                                                          # путь по ящикам: s — номер ящика дробный
    i=int(min(len(CR6)-2,max(0,s)));q=min(1,max(0,s-i));q2=ss(q,.12,.95);a,b=CR6[i],CR6[i+1];d=1/mx(1/a[1],1/b[1],q2);return mx(a[0],b[0],q2),mx(a[2],b[2],q2)+(.62*math.sin(math.pi*q2)),d,q2
def r3b(t):                                                         # прыжки по плавающим ящикам
    u=t-8.2;f=voda(t);IT=[]
    ST6=[('us',0.,2.2),('br',.45,2.2),('gb',.9,2.2),('ca',1.35,2.2),('de',1.75,2.2)];pos={n:(u+.62-dl)*v for n,dl,v in ST6}
    for i in range(1,len(CR6)):
        X,d,z=CR6[i];dip=sum(math.exp(-(pos[n]-i)*4)*.10 for n in pos if i<=pos[n]<i+1.2);x,y=OP(X+.05*s_(t*1.3+i),-.06-dip,d);IT.append((d+.02,'y',x,y,1173*2.55/d/880,.04*s_(t*2+i)+dip*.5*(1 if X>0 else -1),dip))
    for n in pos:
        s=pos[n]
        if s<0: X,z,d=-.5+.3*len(n),.75,13.2
        elif s>=len(CR6)-1: continue
        else: X,z,d,q=pt6(s)
        IT.append((d-.02,'b',n,X,z,d,s))
    for j,(dl,fall) in enumerate(((2.2,9),(2.75,3))):
        s=(u-dl+.9)*2.5
        if s<0: IT.append((13.0,'d',-1.2+1.9*j,.75,13.,None,j,0))
        elif s<fall: X,z,d,q=pt6(min(s,5.6));IT.append((d,'d',X,z,d,q,j,0))
        else: X,z,d,q=pt6(fall);IT.append((d,'d',X-.9,.42-(s-fall)*1.3,d,q,j,(s-fall)/2.5))
    for q in sorted(IT,key=lambda v:-v[0]):
        if q[1]=='y': _,_,x,y,k,a,dip=q;f=over(f,lambda c:krug(c,x,y+4,470*k*(1+dip*3+.05*s_(t*2)),.10+dip*4));f=yas(f,x,y-230*k*.55-0,k*.80,a)
        elif q[1]=='b':
            _,_,n,X,z,d,s=q;x,y=OP(X,z,d);r=590/d*.86;fr=s-int(s) if s>0 else 0;f=BA(f,n,A(AAA,cl=.12+.2*abs(s_(t*7)),px=.5*(-1)**int(max(0,s)),yaw=.3*(-1)**int(max(0,s)),py=.3),t,x,y,r,LV_,sh=0,sq=.12*(1-abs(s_(fr*math.pi))),rot=.12*s_(fr*6.28)*(-1)**int(max(0,s)),hands=[(-1.05,-.45,-.8,.9,1),(1.05,-.45,.8,.9,-1)])
        else:
            _,_,X,z,d,q_,j,dr=q;x,y=OP(X,z,d);S=.0+2.0/d*.9
            if dr>.45: 
                f=over(f,lambda c:vspl(c,x,OP(0,0,d)[1],dr-.25,6/d));continue
            f=dog(f,t+j*.2,gal(t*1.2+j*.3,0),x,y,S*.72,LV_,.95,-1 if j else 1,0,0)
            if dr>0: f=over(f,lambda c:vspl(c,x,OP(0,0,d)[1],dr-.25,6/d))
    return cz(f,1.03,960,560,2*nz(t*2,1),2*nz(t*2,4))
def r3c(t):                                                         # пёс цепляет перчатку Канады
    u=t-11.3;f=soft(voda(t,1.4,1160,560),5);hit=.62;f=yas(f,1120,1010,1.45,.02*s_(t*3));x,y,r=1150,900,225;q=ss(u,.0,hit)*(1-ss(u,.95,1.35));f=BA(f,'ca',A(AAA,yaw=-.35 if u>.2 else .3,px=-.95 if u>.2 else .8,cl=.1+.3*ss(u,.5,.65)),t,x+60*ss(u,hit,hit+.2),y,r,LV_,sh=.3,h=30*abs(s_(u*9))*(u<.5),rot=.10*ss(u,hit,hit+.1),hands=[(1.0,-.2,.6,1.,-1)])
    hx,hy=x-1.35*r+60*ss(u,hit,hit+.2),y-1.05*r;f=KL(f,hx,hy,.98,-.3-.5*ss(u,hit,hit+.1),1,None,LV_);G=PA.pose((0,-425),-.16,.10,.26,mx(-.16,.10,ss(u,.3,hit)),mx(1.1,.15,ss(u,hit-.08,hit)),[(-700,-160,1.),(-760,-130,1.),(300,-330,-.15),(380,-400,-.2)],ear=-.6,lid=0,glow=1.2,droop=.1,swing=-1.2);f=dog(f,t,G,mx(-900,250,q),1010,.95,LV_,1.,1,0,0)
    if u>hit: f=glow(f,hx,hy,80,(60,240,40),.7);f=over(f,lambda c:(scar(c,hx-8,hy,1.25,t,1,.5),splk(c,hx,hy,u-hit)))
    return cz(f,mx(1.03,1.14,ss(u,hit,hit+.3)),mx(960,900,ss(u,.2,.8)),mx(600,640,q),*shk(t,11.3+hit,22))
def splk(c,x,y,d):
    if 0<d<.6: [(c.arc(x+math.cos(a)*380*d,y+s_(a)*300*d+500*d*d,13*(1-d),0,7),c.set_source_rgba(.5,1,.25,1-d),c.fill()) for a in np.linspace(0,6.1,16)]
EY=492                                                              # кромка пола над шахтой
def face_c(t): return A(AAA,U=.30,D=.27,py=-.8,cl=.12,by=-.50)
def r4a(t):                                                         # Канада висит, Бразилия держит
    u=t-12.9;f=OBR*1.;sl=ss(u,0,.45);sw=.10*s_(t*2.6);hx,hy=960,EY-18
    if u<1.0: q=ss(u,.35,.75)
    else: q=1
    bx=mx(1420,1090,q);f=BA(f,'br',A(AAA,yaw=-.34,px=-.9,py=.7,cl=.14,U=.26),t,bx,EY-8,140,LO,sh=.5,rot=-.24*q,h=16*abs(s_(t*14))*(1-q),hands=[(.95,.3,.3,.95,-1)])
    r=132;cx_,cy_=960+130*s_(sw),mx(EY-20,EY+385,sl)+4*s_(t*19);f=over(f,lambda c:(c.move_to(hx,hy+30),c.line_to(cx_-20,cy_-r*1.5),c.set_source_rgb(.10,.10,.14),c.set_line_width(0.1),c.stroke()));f=BA(f,'ca',tk(face_c(t),55,t,.04,.38),t,cx_,cy_,r,LO,sh=0,rot=-sw*1.4,hands=[(-1.05,.0+.25*s_(t*11),-.6+.6*s_(t*11),.95,1)]);X,Y=cx_+20,cy_-2*r-78
    f=KL(f,X,Y+18,.52,-1.2,-1,None,LO);f=KL(f,X+22,Y-16,.50,.9,1,None,LO);f=glow(f,X,Y+18,26,(50,220,40),.5+.2*s_(t*6));f=over(f,lambda c:[(c.arc(960+u_*150,EY+20+900*((t*.9+v)%1)**2,5+3*u_,0,7),c.set_source_rgba(.6,.6,.65,.8),c.fill()) for u_,v in((-.9,.1),(.3,.45),(1.2,.75))])
    return cz(f,mx(1.06,1.26,ss(u,.4,2.8)),mx(960,1000,ss(u,.4,2)),mx(520,500,min(1,u/2)),*shk(t,13.3,14))
def r4b(t):                                                         # крупно: «ты сегодня извинился одиннадцать раз»
    u=t-16.8;f=soft(cz(OBR*1.,1.9,960,470),6);st=3*s_(t*41);f=BA(f,'br',tk(A(SMI,U=.22,D=.15,yaw=-.24,px=-.65,py=.65,by=-.36,bt=-.04),56,t,.03,.32),t,1210,760,265,LO,sh=0,rot=-.10+.01*s_(t*37),hands=[(.95,.35,.3,1.,-1)]);f=BA(f,'ca',A(WORRY,U=.27,D=.24,yaw=.26,px=.65,py=-.8,cl=.03),t,560,1290+st,250,LO,sh=0,rot=.08+.02*s_(t*3));f=KL(f,860,735+st,1.05,-1.0,-1,None,LO);f=KL(f,915,680+st,1.05,.9,1,None,LO);f=glow(f,860,735,60,(50,220,40),.5)
    return cz(f,mx(1.02,1.09,u/3.6),940,590)
def r4c(t):                                                         # вытащил; пёс прыгает
    u=t-20.4;f=OBR*1.;up=ss(u,.05,.55);r=132;cx_=mx(960,470,up);cy_=mx(EY+385,EY-10,min(1,up*1.2))-230*s_(up*math.pi);f=BA(f,'ca',A(AAA if u<.7 else WORRY,yaw=.3,px=.8,cl=.14),t,cx_,cy_,r*.98,LO,sh=.4*(up>=1),rot=-5.8*up*(up<1)+0,hands=[(1.0,.2,.4,.95,-1)] if up>=1 else []);dj=ss(u,1.0,1.5);hg=ss(u,1.45,1.6)
    f=BA(f,'br',A(SMI if u<.95 else AAA,yaw=-.25 if u<.95 else .35,px=-.8 if u<.95 else .9,cl=.05 if u<.95 else .2),t,1130-50*hg,EY-8,140,LO,rot=.05*s_(t*4)-.14*hg,hands=[(-.95,.3,-.3,.95,1)])
    if u>.9: G=PA.pose((0,-425),-.14,.05,.26,-.05,mx(.4,1.1,dj),[(-700,-60,.8),(-760,-30,.8),(300,-330,-.15),(380,-400,-.2)],ear=-.6,lid=0,glow=1.2,droop=.1,swing=-1.2);f=dog(f,t,G,mx(2300,1510,dj),EY+mx(-10,14,dj)-150*s_(dj*math.pi),.52,LO,1.,-1,0,.3)
    if hg>0: f=KL(f,1240,EY-140,.5,.4,-1,None,LO);f=KL(f,1215,EY-70,.5,.2,-1,None,LO)
    return cz(f,1.22,960,480,*shk(t,21.98,24))
def r4d(t):                                                         # обхватил пса: «теперь попробуй „спасибо“»
    u=t-23.3;f=soft(cz(OBR*1.,1.9,1000,470),6);x,y,r=830,1015,280;tl=ss(t,25.55,25.95);G=PA.pose((0,-400),.02,.12,.30,.02+.05*s_(t*13),.75+.3*s_(t*13),[(-560,0,.28),(-640,0,.28),(120,-190,.15),(60,-150,.15)],ear=-.6,lid=.1,glow=1.1,droop=.3);f=dog(f,t,G,1500+14*s_(t*17),1090,1.10,LO,1.,-1,0,0);f=BA(f,'br',tk(A(SMI,U=.21,D=.15,yaw=-.22,px=-.75,by=-.37,bt=-.10,mc=.12),57,t,.02,.28),t,x,y,r,LO,rot=-.05-.10*tl+.012*s_(t*31),hands=[(-.98,.1,-.4,1.,1)]);f=KL(f,x+1.05*r,y-1.05*r,1.1,.5,-1,None,LO);f=KL(f,x+1.12*r,y-.45*r,1.1,.2,-1,None,LO)
    return cz(f,mx(1.03,1.12,u/2.6),mx(980,900,u/2.6),590)
def r4e(t):                                                         # падает вместе с псом
    u=t-25.95;fl_=min(1,u/1.25);f=OBR*1.;Y=EY-8+260*0+1250*fl_*fl_;k=mx(1,.42,fl_);an=-1.2*fl_;dkk=1-.75*fl_
    if fl_<1: 
        G=PA.pose((0,-425),-.14,.05,.26,-.05,1.0,[(-700,-60,.8),(-760,-30,.8),(300,-330,-.15),(380,-400,-.2)],ear=-.6,lid=0,glow=1.2,droop=.1,swing=-1.2);f=dog(f,t,G,1000+360*k,Y+20,.52*k,LO,dkk,-1,0,0);f=BA(f,'br',A(SMI,U=.20,yaw=-.2,px=-.7,py=-.7),t,1010,Y,140*k,LO,sh=0,rot=an*.4,dk=dkk,hands=[(-.98,-.4,-.4,.95,1)])
    x=mx(470,850,ss(u,.25,.65));f=BA(f,'ca',tk(A(AAA,U=.30,py=.85,px=.3,cl=.12,yaw=.12),58,t,.05,.44),t,x,EY-6,132,LO,rot=.24*ss(u,.5,.8)+.02*s_(t*21),hands=[(1.1,.75,.9,.95,-1),(-.98,.2,-.4,.95,1)]);pe=ss(u,1.3,3.2)
    f=over(f,lambda c:pero6(c,1000+70*s_(u*2.4),mx(1150,640,pe),1.35,.5*s_(u*2.4)) if u>1.2 else None);return cz(f,mx(1.16,1.42,ss(u,.8,3.2)),mx(960,900,ss(u,.8,3)),mx(560,500,ss(u,1.2,3)))
def pero6(c,x,y,k,a):                                                # зелёно-жёлтое перо Бразилии
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k)
    for q,cl in((1.,(.10,.62,.25)),(.62,(.98,.82,.12)),(.30,(.12,.35,.85))): c.move_to(0,56*q);c.curve_to(-26*q,20*q,-24*q,-34*q,0,-66*q);c.curve_to(24*q,-34*q,26*q,20*q,0,56*q);c.set_source_rgb(*cl);c.fill_preserve();c.set_source_rgb(.05,.14,.08);c.set_line_width(4 if q==1 else 2);c.stroke()
    c.move_to(0,74);c.line_to(0,-50);c.set_line_width(3);c.stroke();c.restore()
def kor(t,x0=1300,z=1.,cx=960,cy=540): f=BKF[:,x0:x0+W].copy();return cz(f,z,cx,cy)
def sit(t,wag=0.):                                                   # пёс сидит
    return PA.pose((0,-425),-.74,.70,.34,.34+.03*s_(t*3),.16+.08*s_(t*9),[(-210,0,.25),(-280,0,.25),(70,0,.1),(20,0,.1)],tail=(.55+.35*s_(t*15)*wag,.5*s_(t*15)*wag),ear=.35,lid=.05,look=(.6,-.4),glow=.6,droop=.6,swing=.5*s_(t*8))
def low(t,x=0.): br=s_(t*7.5);tr=nz(t*2.2,2);st=lambda p:max(0,s_(t*5+p));return PA.pose((3*tr,-385+7*br),.07,.16,.05,.12+.01*tr,.32+.05*tr,[(-545+30*st(0),-36*st(0),.28),(-625+30*st(3),-36*st(3),.28),(95+30*st(3),-36*st(3),.2),(20+30*st(0),-36*st(0),.2)],tail=(-.2,.3*s_(t*5)),ear=-.62,lid=.3,look=(.8,.2),glow=1+.3*s_(t*8))
def grp(t,k=1.): return (('de',240,150,1),('gb',470,165,0),('ca',905,160,2),('us',690,185,3))
def r5a(t):                                                         # последний пёс прижал их к стене
    u=t-29.2;f=kor(t);wx=mx(1900,1590,ss(u,.2,2.4))
    for n,x,r,p in grp(t): f=BA(f,n,A(AAA,yaw=.42,px=.95,cl=.10+.05*s_(t*17+p)),t,x-40*ss(u,.6,2),GY6+(30 if n in('us','ca') else -6),r,LK,rf=.16,h=3*abs(s_(t*23+p)),rot=.03*s_(t*27+p)-.04)
    f=dog(f,t,low(t),wx,GY6+20,.86,LK,1.,-1,.18);return cz(f,mx(1.04,1.16,ss(u,.5,2.6)),mx(960,1010,ss(u,.5,2.6)),mx(580,640,u/2.6),3*nz(t*3,1),3*nz(t*3,4))
def r5b(t):                                                         # Россия: «Сидеть.»
    u=t-31.8;f=soft(cz(kor(t,2300)*.8,1.5,960,560),5);q=ss(u,0,.4)
    for n,x,r in(('it',360,190),('in',1600,190),('jp',1340,200)): f=BA(f,n,A(WORRY,yaw=.2*(1 if x<900 else -1),px=.4),t,x,985,r,LK,dk=.70)
    f=BA(f,'ru',tk(A(CALM,U=.17,D=.14,by=-.25,bt=.06,lid=.12,px=-.2),59,t,.02,.26),t,890,1012,285,LK,hands=[(-.98,.35,-.2,1.,1),(1.05,mx(.4,-.35,ss(t,32.3,32.55)),.3,1.05,-1)]);return cz(f,1.05+.09*ss(t,32.5,32.8),940,600)
def r5c(t):                                                         # сел
    u=t-33.3;q=ss(u,.05,.45);f=kor(t)
    for n,x,r,p in grp(t): f=BA(f,n,A(WIDE if u>.5 else AAA,yaw=.40,px=.9,cl=.10 if u<.5 else .16,py=.1),t,x-40,GY6+(30 if n in('us','ca') else -6),r,LK,rf=.16,rot=-.02)
    f=dog(f,t,PA.bl(low(t),sit(t,ss(u,.6,1.)),q),1590,GY6+20,.86,LK,1.,-1,.18);return cz(f,mx(1.10,1.16,u/1.5),1040,mx(620,630,u/1.5),*shk(t,33.72,8))
def r5d(t):                                                         # «Дома у нас медведь»
    f=kor(t,1100);u=t-34.8;f=dog(f,t,sit(t,1.),1130,GY6+10,.74,LK,1.,-1,.18);bl_=blink
    f=BA(f,'us',tk(A(WIDE,U=.27,D=.24,yaw=.36,px=.85,py=-.05,cl=.10,mw=.2),60,t,.02,.24),t,290,GY6+34,200,LK,rf=.16);pt=ss(t,35.9,36.2);f=BA(f,'ru',tk(blink(A(CALM,U=.18,D=.14,yaw=-.28,px=-.7,by=-.29),t),61,t,.02,.26),t,1650,GY6+34,212,LK,rf=.16,hands=[(1.0,.35,.2,.95,-1)]);hx,hy=1370+16*s_(t*6)*pt,560+mx(200,0,pt)+8*s_(t*6);f=KL(f,hx,hy,.72,.2,1,None,LK);return cz(f,mx(1.06,1.14,u/4),mx(960,1010,u/4),620)
def r5e(t):                                                         # нас осталось восемь
    u=t-38.9;f=cz(kor(t,1500)*.92,1.15,960,560);R_=(('de',200,890,150),('gb',620,885,150),('jp',1110,890,152),('in',1480,890,150),('ca',395,1012,180),('it',1290,1012,180),('ru',1670,1014,188),('us',850,1014,212))
    for n,x,y,r in R_:
        g=A(SAD,yaw=.16*(1 if x<900 else -1),px=.4*(1 if x<900 else -1),py=.35 if n!='ca' else .8)
        if n=='us': g=tk(A(SAD,U=.19,D=.16,py=.1,by=-.32),62,t,.0,.22)
        f=BA(f,n,blink(g,t,x*.001),t,x,y,r,LK,rf=.12,h=1.5*(1+s_(t*2+x)),post=(lambda c,X,Y,R_:pero6(c,X+.55*R_,Y-.62*R_,1.3,.35)) if n=='ca' else None,hands=[(.62,-.05+.3,.2,.95,-1)] if n=='ca' else [])
    return cz(f,mx(1.02,1.12,u/3.7),mx(960,890,u/3.7),620)*(1-ss(t,42.35,42.6))
T6_=42.6;C6=(1.5,5.7,8.2,11.3,12.9,16.8,20.4,23.3,25.95,29.2,31.8,33.3,34.8,38.9,60)
F6=(r1,r2,r3a,r3b,r3c,r4a,r4b,r4c,r4d,r4e,r5a,r5b,r5c,r5d,r5e)
def scene(t):
    for e,fn in zip(C6,F6):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,9 if t<27.4 else 8)
if __name__=='__main__': glav(scene,T6_,.5)
