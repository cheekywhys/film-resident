# sc7.py — сцена 7 «Одна вакцина»
from rez import *
rech(7,{63:1.2,64:3.7,65:6.1,66:8.5,67:11.95,68:14.0,69:16.5,70:20.0,71:21.4,72:24.0,73:29.0,74:35.7,75:38.7})
MED,DM=M4('med'),M4('dverM');MED=utka(MED,1075,598,.17);LM=LI['med'];L0=7*60;USY=OD['usy'].copy()
def usy(q):                                                          # усы зеленеют
    a=USY.copy();A_=a[...,3:];c=a[...,:3]/np.maximum(A_,1e-3);g=c.mean(2,keepdims=True)*1.7;a[...,:3]=(c*(1-q)+np.clip(g*np.array([.45,1.25,.28]),0,1)*q)*A_;OD['usy']=a.astype(np.float32)
def med(t,li=1.): return (MED*li*(.97+.03*mig(t))).astype(np.float32)
def shpr(c,x,y,k,a,v=1.):                                            # шприц с дозой
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.set_line_join(1);c.move_to(0,120);c.line_to(0,215);c.set_line_width(7);c.set_source_rgb(.30,.34,.40);c.stroke();c.move_to(0,120);c.line_to(0,212);c.set_line_width(3);c.set_source_rgb(.92,.97,1);c.stroke()
    c.rectangle(-14,96,28,28);c.set_source_rgb(.85,.90,.95);c.fill_preserve();c.set_source_rgb(.08,.12,.18);c.set_line_width(6);c.stroke();c.rectangle(-9,-190+80*(1-v),18,120);c.set_source_rgb(.85,.90,.95);c.fill_preserve();c.stroke_preserve();c.set_source_rgb(.08,.12,.18);c.stroke();c.rectangle(-44,-204+80*(1-v),88,20);c.set_source_rgb(.90,.94,.98);c.fill_preserve();c.set_source_rgb(.08,.12,.18);c.stroke()
    c.rectangle(-34,-90,68,190);c.set_source_rgba(.80,.95,1,.55);c.fill();y0=96-160*v
    if v>.02: c.rectangle(-30,y0,60,96-y0);c.set_source_rgb(.15,.75,1);c.fill();c.rectangle(-30,y0,18,96-y0);c.set_source_rgba(.75,.97,1,.8);c.fill()
    c.rectangle(-34,-90,68,190);c.set_source_rgb(.08,.12,.18);c.set_line_width(7);c.stroke();c.rectangle(-58,-98,116,16);c.set_source_rgb(.90,.94,.98);c.fill_preserve();c.set_line_width(6);c.set_source_rgb(.08,.12,.18);c.stroke()
    for j in range(5): c.move_to(34,-60+j*32);c.line_to(16,-60+j*32);c.set_line_width(5);c.stroke()
    c.restore()
def m1(t):                                                          # сейф, один шприц
    f=soft(cz(med(t),2.3,960,520),6)
    def fn(c):
        c.rectangle(960,120,760,800);c.set_source_rgb(.20,.24,.30);c.fill_preserve();c.set_source_rgb(.04,.05,.08);c.set_line_width(16);c.stroke();c.rectangle(1030,190,620,660);g=cairo.RadialGradient(1340,520,40,1340,520,460);g.add_color_stop_rgb(0,.55,.95,1);g.add_color_stop_rgb(1,.10,.36,.48);c.set_source(g);c.fill_preserve();c.set_line_width(12);c.set_source_rgb(.04,.05,.08);c.stroke()
        for j in range(5): X=1130+j*105;c.rectangle(X-26,230,52,120);c.set_source_rgba(.04,.16,.22,.55);c.fill();c.rectangle(X-34,740,68,60);c.set_source_rgba(.04,.16,.22,.55);c.fill()
        shpr(c,1340,540,1.25,.0)
    f=over(f,fn);f=glow(f,1340,520,240,(70,150,180),.55+.1*s_(t*3));f=over(f,lambda c:[(c.move_to(1100+j*70,850),c.line_to(1300+j*70,190),c.set_source_rgba(1,1,1,.13),c.set_line_width(34),c.stroke()) for j in(0,3)]);f=BA(f,'de',tk(A(CALM,U=.23,D=.19,yaw=.34,px=.9,py=-.1,by=-.36,bt=-.06),63,t,.0,.26),t,520,1012,278,LM,rot=.01*s_(t*2),hands=[(1.0,.25,.3,.95,-1)]);return cz(f,mx(1.0,1.10,t/3),mx(960,1040,t/3),570)*ss(t,0,.25)
GR7=(('de',.05,6.6,0),('in',-1.5,6.2,1),('gb',1.6,6.3,2),('it',-2.55,5.0,3),('ca',2.65,5.0,4),('ru',-1.35,4.3,5),('jp',1.55,4.3,6),('us',.05,3.7,7))
def m2(t):
    if t<5.55:                                                      # «кто-нибудь ранен?» — все косятся
        u=t-3.0;f=med(t)
        for n,X,d,i in GR7:
            x,y=OP(X,0,d);r=600/d;lk=s_(t*3.6+i*2.3)*ss(t,4.5,4.8);g=blink(A(WORRY if n!='ru' else CALM,px=.95*lk,yaw=.38*lk),t,i*.13)
            if n=='us': g=tk(A(WORRY,U=.24,D=.20,by=-.36,px=.5*s_(t*2)),64,t,.02,.30)
            f=BA(f,n,g,t,x,y,r,LM,rf=.16,rot=.015*s_(t*2+i),hands=[(.7,.35,-.4,.9,-1),(-.9,.4,0,.9,1)] if n=='jp' else [(.92,.62,.2,.9,-1)] if n=='ca' else [])
            if n=='de': f=over(f,lambda c:shpr(c,x-.0*r,y-.42*r,.42,1.57))
        return cz(f,mx(1.14,1.26,u/2.5),960,mx(640,650,u/2.5))
    u=t-5.55;f=soft(cz(med(t),1.6,1180,560),5)                       # «Да. Я.»
    for n,x,s in(('ru',250,-1),('gb',1680,1)): f=BA(f,n,A(WIDE if t>6.6 else WORRY,yaw=-.3*s,px=-.9*s,cl=.08),t,x+70*s*ss(t,6.8,7.3),975,205,LM,dk=.93)
    x,y,r=950,1012,285;of=ss(t,5.75,6.15);f=glow(f,x+.5*r,y-1.0*r,70,(40,170,40),of*.0);f=BA(f,'jp',tk(A(CALM,U=.19,D=.16,by=-.27,bt=.04,px=-.1),65,t,.0,.24),t,x,y,r,LM,post=lambda c,X,Y,R_:scar(c,X+.55*R_,Y-.86*R_,1.2,t,1.,.7),hands=[(mx(.62,1.12,of),mx(.15,.35,of),mx(-.4,.1,of),1.,-1),(-.98,.4,-.1,1.,1)]);return cz(f,mx(1.03,1.13,u/2.5),mx(960,1000,u/2.5),590)
def m3(t):                                                          # «у тебя усы зелёные» — «это песто»
    u=t-8.1;f=soft(cz(med(t),1.6,760,560),5);tn=ss(t,8.5,8.8);usy(1.);f=BA(f,'in',tk(A(WORRY,U=.26,D=.22,yaw=.36,px=.95,py=.05,by=-.45),66,t,.0,.30),t,500,1008,255,LM,hands=[(mx(.95,1.3,ss(t,9.6,9.9)),-.15,.2,.95,-1)])
    it=A(SMI,U=.23,D=.19,yaw=-.24,px=-.75*(1 if (t*.8)%1<.6 else -.6),by=-.43,bt=-.14,mc=.05) if t<13.5 else A(SMI);f=BA(f,'it',tk(it,67,t,.03,.32),t,1290,1012,275,LM,rot=.02*s_(t*3),hands=[(1.0,.6,.2,.95,-1)]);usy(0.)
    f=over(f,lambda c:[(c.arc(1290+sd*(150+40*q),1012-1.5*275+240*q*q,9*(1-q*.4),0,7),c.set_source_rgba(.6,.88,1,1-q),c.fill()) for sd,q in((1,(t*.9)%1),(-1,(t*.9+.5)%1))]);z=ss(t,11.0,11.7);return cz(f,mx(1.03,1.34,z),mx(930,1220,z),mx(590,620,z))
def m4(t):                                                          # «это не песто»
    u=t-13.6;f=soft(cz(med(t),1.6,960,560),5);f=BA(f,'us',A(WIDE,yaw=-.3,px=-.8,cl=.06),t,1560,985,215,LM,dk=.93);f=BA(f,'ru',tk(blink(A(CALM,U=.17,D=.14,lid=.2,by=-.27,bt=.0,mc=-.07,px=.35),t,.3),68,t,.0,.20),t,830,1012,290,LM);return cz(f,mx(1.04,1.12,u/2.3),900,590)
def m5(t):
    if 19.75<=t<21.0:
        f=soft(cz(med(t),1.7,960,560),5);x,y,r=900,1012,285;f=BA(f,'de',tk(A(SAD,U=.20,D=.17,yaw=.1,px=.35),70,t,.0,.24),t,x,y,r,LM);f=over(f,lambda c:shpr(c,1330,720,1.0,.25));f=KL(f,1318,735,1.0,.1,-1,None,LM);f=glow(f,1330,740,120,(40,110,140),.5);return cz(f,1.06+.03*(t-19.75),960,590)
    u=t-15.9;f=soft(cz(med(t),1.6,1160,560),5);x,y,r=900,1012,282;k=70 if t>21 else 69;hd=ss(t,16.0,16.5);dn=ss(t,21.0,21.4);g=tk(A(WORRY,U=.27,D=.23,px=mx(.7,-.5,dn)+.15*s_(t*5),py=mx(0,.35,dn),yaw=mx(.12,-.12,dn),by=-.47,bt=-.17,mw=.17),71 if t>21 else 69,t,.0,.24)
    hx,hy=x-mx(1.25,1.02,hd)*r,y-mx(.9,.45,hd)*r;f=glow(f,hx-30,hy,95,(60,230,40),.45+.2*s_(t*6));f=KL(f,hx,hy,1.05,-.8,1,None,LM);f=over(f,lambda c:scar(c,hx-26,hy-4,1.1,t,1,.4));f=BA(f,'ca',g,t,x+2*s_(t*37),y,r,LM,rot=.02*s_(t*2.4),hands=[(1.0,-.05+.02*s_(t*23),.4,1.,-1)]);z=ss(t,21.9,23.1);return cz(f,mx(1.04+.02*u*(t<19.75),1.38,z),mx(940,820,z),mx(590,660,z))
def m6(t):                                                          # кому?
    u=t-23.3;f=soft(cz(med(t),1.5,960,540),5);w=s_((t-25.2)*2.1)*ss(t,25.4,25.8)
    f=BA(f,'de',A(SAD,U=.24,D=.21,px=.95*w,yaw=.35*w,by=-.44,bt=-.18,cl=.02),t,960,930,215,LM);X,Y=960+230*w,900;f=glow(f,X,Y-20,130,(40,110,150),.5)
    f=BA(f,'jp',tk(A(CALM,U=.19,D=.16,yaw=.34,px=.9,by=-.26,bt=.10),72,t,.0,.26),t,430,1012,265,LM,post=lambda c,X_,Y_,R_:scar(c,X_+.66*R_,Y_-.80*R_,1.2,t,1.,.7),hands=[(1.02,mx(.4,-.05,ss(t,23.9,24.2)),.3,.95,-1)]);usy(1.);f=BA(f,'it',A(WORRY,U=.23,yaw=-.34,px=-.9,py=.1),t,1490,1012,265,LM,hands=[(1.0,.6,.2,.95,-1)]);usy(0.)
    f=over(f,lambda c:shpr(c,X,Y-20,.80,-.5*w));f=KL(f,X-8,Y+6,.80,.1,-1,None,LM);return cz(f,mx(1.02,1.14,ss(t,25.2,28.2)),960,mx(560,640,ss(t,25.2,28.2)))
def m7(t):                                                          # Италия колет Японию
    u=t-28.3;f=soft(cz(med(t),1.5,960,540),5);gr=ss(t,28.45,28.7);jb=ss(t,31.95,32.1);bk=ss(t,33.2,34.2);v=1-ss(t,32.12,32.6);usy(1.);hl=1-ss(t,32.5,33.4)
    jx=600-30*jb*math.exp(-max(0,t-32.1)*3);f=BA(f,'jp',A(CALM,U=.20,D=.17,yaw=.30,px=.85,by=-.28,bt=.08) if t<32.0 else A(SCARE,U=.29,D=.26,yaw=.28,px=.8,cl=.13,by=-.5),t,jx,1012,268,LM,rot=-.05*jb*(1-ss(t,32.8,33.3)),post=lambda c,X_,Y_,R_:scar(c,X_+.66*R_,Y_-.80*R_,1.2,t,hl,.7) if hl>0 else None,hands=[(-1.0,.35,-.2,.95,1)])
    ix=mx(1330,1210,jb)+900*bk*bk;f=BA(f,'it',tk(A(SMI,U=.19,D=.13,yaw=-.28,px=-.75,by=-.37,bt=-.12,mc=.10),73,t,.02,.30),t,ix,1012,272,LM,rot=.02*s_(t*2)-.04*jb,h=10*abs(s_(t*9))*bk,hands=[(1.0,.55,.2,.95,-1)]);usy(0.)
    sx,sy=mx(mx(960,1040,gr),900,jb)+900*bk*bk,mx(690,790,jb);an=mx(.2,1.35,ss(t,31.5,31.9))
    if t<33.4: f=glow(f,sx,sy,110,(40,110,150),.45*v);f=over(f,lambda c:shpr(c,sx,sy,.80,an,v));f=KL(f,sx+26,sy-4,.92,.2,-1,None,LM)
    if t>32.1: f=over(f,lambda c:[(c.arc(jx+.0*u,1012-268,268*(1.02+.9*q),0,7),c.set_source_rgba(.4,.9,1,.5*(1-q)),c.set_line_width(10),c.stroke()) for q in(min(1,(t-32.12)*1.6),) if q<1])
    return cz(f,mx(1.03,1.12,u/6),mx(960,mx(930,820,bk),u/6),590,*shk(t,32.08,10))
GL=(612,1308,196,742)                                                # стекло двери
def ten(f,l,al=.80,bl=5,cl=(10,40,38)):                              # тень на матовом стекле
    b,x0,y0=l;a=np.zeros((H,W),np.float32);h,w=b.shape[:2];X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h);a[Y0:Y1,X0:X1]=b[Y0-y0:Y1-y0,X0-x0:X1-x0,3];a=cv2.GaussianBlur(a,(0,0),bl);m=np.zeros((H,W),np.float32);m[GL[2]:GL[3],GL[0]:GL[1]]=1;a=(a*m*al)[...,None];return f*(1-a)+np.array(cl,np.float32)*a
def m8(t):                                                          # дверь закрылась; тень на стекле
    u=t-34.4;f=DM*1.;sl=ss(u,0,.30);tr=ss(t,42.2,44.6);jr=tr*(s_(t*47)*.6+s_(t*31)*.4)
    if sl<1: 
        a,b,y0,y1=470,1450,130,860;n=int((b-a)*(1-sl));q=cv2.resize(MED,(W,H))[y0:y1,a:b]*.9;d=f[y0:y1,a:b].copy();f[y0:y1,a:b]=q;f[y0:y1,a+n:b]=d[:,:b-a-n]
    x,y,r=990,735,mx(150,168,tr);l=LY('it',A(CALM,cl=.0),t,x+9*jr,y,r,h=6*abs(s_(t*3))*(1-tr),rot=.05*s_(t*2)*(1-tr)+.20*jr+.10*tr,hands=[(mx(1.05,1.15,tr),mx(.0+.3*s_(t*4)*(t<42),-.55,tr),.3,.95,-1),(-1.05,mx(.4,-.5,tr),-.2,.95,1)])
    if u>.3:
        f=ten(f,l,.82,4)
        if tr>.25: B=Buf((1,0,0));ZO.zombi(B,0,dict(ZG),t,x+9*jr,y,r*1.02,.12*jr,0,[(.86,mx(.2,-.6,tr),-1.2,0,1),(-.86,mx(.2,-.6,tr),-1.2,1,-1)]);f=ten(f,(B.B,0,0),.85*ss(tr,.25,.7),4)
        if tr>.5: f=over(f,lambda c:[(c.arc(x+9*jr+sg*.30*r,y-1.12*r,12,0,7),c.set_source_rgba(.9,1,.25,.85*ss(tr,.5,.8)),c.fill()) for sg in(-1,1)]);f=glow(f,x,y-1.1*r,90,(70,120,20),.5*tr)
    f=over(f,lambda c:(lanch(c,1420,905,.92,t,0.),None)) if t<45.4 else f;f=cz(f,1.0,960,540)
    hit=[36.0,36.45,36.9];kn=max(0,1-min(abs(t-h) for h in hit)/.09);sd=ss(t,42.8,43.6)
    f=BA(f,'ru',A(SAD,yaw=.2,px=.6,py=.0),t,mx(-250,190,ss(t,43.4,44.2)),1015,200,LI['lift'],h=8*abs(s_(t*9))*(43.4<t<44.2));xj,yj=mx(420,480,ss(u,0,.6)),1018;px_=.85
    f=BA(f,'jp',tk(A(ANG,U=.24,D=.19,yaw=.30,px=.8,py=-.25,by=-.36,bt=.02,mc=-.09) if t<41.9 else A(SAD,yaw=.26*(1-sd),px=.7*(1-sd)+.4*sd,py=.6*sd,lid=.7*sd),74,t,.02,.32),t,xj+(0 if t<44.6 else 0),yj,225,LI['lift'],rot=.03*kn,hands=[(mx(1.45,1.05,ss(t,37.8,38.3)),mx(-.75,.3,ss(t,37.8,38.3))-.1*kn,.1,1.,-1),(-.95,.35,-.2,.95,1)])
    if t>45.4: q=ss(t,45.4,45.9);X,Y=mx(1420,770,q),mx(905,900,q);f=over(f,lambda c:lanch(c,X,Y,.92,t,0.))
    z=mx(1.02,1.14,ss(t,38.4,41.5));z2=ss(t,42.0,44.0);return cz(f,mx(z,1.30,z2)-.18*ss(t,44.6,45.6),mx(960,960,z2),mx(560,510,z2)+60*ss(t,44.6,45.6),*(np.array(shk(t,34.68,16))+3*kn))*(1-ss(t,46.95,47.2))
T7_=47.2;C7=(3.0,8.1,13.6,15.9,23.3,28.3,34.4,60)
def scene(t):
    for e,fn in zip(C7,(m1,m2,m3,m4,m5,m6,m7,m8)):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,8 if t<43.9 else 7)
if __name__=='__main__': glav(scene,T7_,.45)
