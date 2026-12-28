# sc10.py — сцена 10 «Босс»
from rez import *
from sc5 import mech,sled
rech(10,{91:3.15,92:4.8,93:7.85,94:13.70,95:18.4,96:23.4,97:26.4,98:29.4,99:35.75,100:42.0,101:45.5,102:47.4,103:57.7,104:61.2,105:64.8,106:66.9,107:77.0})
VOR=M4('vorota');VOR=utka(VOR,130,770,.32);SHA_=S2.SHA;LZ,LV_=LI['zal'],LI['vor'];L0=99+67.3;zal=UD.zal
def bs(t,tb,k=.84,cx=700,gy=920,dk=.95,li=1.): f=zal(t,li);return UD.putboss(f,t,tb,k,cx,gy,dk)
def bgb(t,tb,z=1.35,cx=820,cy=560,s=5,k=.86,x=720,li=1.): f,Q=bs(t,tb,k,x,930,.9,li);return soft(cz(f,z,cx,cy),s)
def kon(c,x,y,k,a=0.,w=1):                                           # шахматный конь, w=1 белый
    A1,A2=((.96,.93,.85),(.16,.13,.10)) if w else ((.13,.12,.15),(.55,.55,.62));c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.set_line_join(1)
    c.move_to(-44,74);c.curve_to(-40,20,-8,8,-14,-18);c.curve_to(-34,-6,-52,6,-62,2);c.curve_to(-72,-6,-66,-22,-56,-34);c.curve_to(-46,-58,-30,-78,-6,-84);c.line_to(-2,-108);c.line_to(14,-88);c.curve_to(56,-72,62,-10,50,74);c.close_path();c.set_source_rgb(*A1);c.fill_preserve();c.set_source_rgb(*A2);c.set_line_width(8);c.stroke()
    c.rectangle(-60,74,120,26);c.set_source_rgb(*A1);c.fill_preserve();c.set_source_rgb(*A2);c.stroke();c.rectangle(-72,100,144,22);c.set_source_rgb(*A1);c.fill_preserve();c.set_source_rgb(*A2);c.stroke();c.arc(-22,-50,7,0,7);c.fill();c.arc(-58,-10,4,0,7);c.fill();[(c.move_to(18+j*6,-66+j*26),c.curve_to(34+j*5,-56+j*26,38+j*4,-44+j*26,34+j*3,-34+j*26),c.set_line_width(6),c.stroke()) for j in range(4)];c.restore()
def h1(t):                                                          # зал, босс
    up=ss(t,.25,.6);f,Q=bs(t,2.55+t*.95,.90,960,900,.95*mx(.15,1,up),mx(.25,1,up));f=glow(f,*Q(80,-150),120,(120,85,15),.7*(1-up)+.15)
    for n,x,r in(('ru',250,205),('ca',545,185),('us',870,215),('in',1180,190),('jp',1450,190),('de',1720,190)): f=PUT(f,LY(n,A(CALM),t,x,1300+4*s_(t*30+x)*(t>1.6),r),r=r,dk=.07,rim=(255,80,45),rk=1.1)
    return cz(f,mx(1.12,1.0,ss(t,0,2.2)),960,mx(480,560,ss(t,0,2)),*(np.array([10*nz(t*3,1),10*nz(t*3,4)])*ss(t,1.5,1.8)))*ss(t,0,.2)
def h2(t):                                                          # «Целься в глаз!»
    u=t-3.0;f=bgb(t,1.2+u*.4,1.5,1130,500);f=GN(f,'us',tk(A(BRAVE,U=.24,D=.17,by=-.22,bt=.22,yaw=-.34,px=-.8,py=-.3,mw=.28),91,t,.04,.44),t,1200,1012,288,(547,267),False,0,LZ,low=.60);return cz(f,mx(1.03,1.12,u/1.6),940,590)
def h3(t):                                                          # «В который?»
    u=t-4.6;f=bgb(t,1.7+u*.4,1.5,1130,500);e=int(u*5)%3;f=BA(f,'ca',tk(A(WORRY,U=.29,D=.25,yaw=-.25,px=(-.9,-.4,-.75)[e],py=(-.7,-.9,-.2)[e],by=-.48),92,t,.03,.36),t,1180,1012,288,LZ,hands=[(-1.12,-.35+.06*s_(t*12),-.6,1.,1),(1.0,.35,.2,1.,-1)]);return cz(f,mx(1.03,1.10,u/1.6),950,590)
def h4(t): u=t-6.2;P_.AT[93]=7.85;f=UD.scene1(u) if u<UD.T1 else UD.scene2(u) if u<UD.T3 else UD.scene3(u) if u<UD.T4 else UD.scene4(u);return np.asarray(f,np.float32)
def h5(t):                                                          # Япония рубит щупальце, отрастают два
    u=t-15.25;f,Q=bs(t,1.3+u*.5,.86,560,920);root=Q(300,40);ct=.72;d=u-ct;x,y,r=1290,1015,210;jp=ss(u,.25,.6)*(1-ss(u,1.0,1.35));h=300*jp;sw=ss(u,.62,.78);tipx,tipy=mx(1750,1500,ss(u,0,.4)),mx(260,620,ss(u,0,.5));P=(root,root+(260,-240),(1150,180),(tipx,tipy))
    cp=UD.path(P)[0][92]
    if d<0: B=Buf((1,0,0));spear(B,P,1.15,6,984,wob=18,t=t);f=comp(f,B.B,.9,10)
    else:
        B=Buf((1,0,0));rec=ss(d,0,.35);e=cp+np.array([-120*rec,40*rec]);spear(B,(root,root+(200,-160),e+(-160,-60),e),1.15,6,560,wob=26*math.exp(-d*2)+6,t=t);f=comp(f,B.B,.9,10)
        f=over(f,lambda c:(c.arc(*e,46,0,7),c.set_source_rgb(.30,.75,.16),c.fill_preserve(),c.set_source_rgb(.08,.20,.05),c.set_line_width(7),c.stroke()) if d<1.1 else None)
        a=min(1,d/.75);X,Y=cp[0]+230*a,cp[1]+720*a*a;B=Buf((1,0,0))
        if a<1: spear(B,((X,Y),(X+90,Y-60),(X+200,Y-10),(X+270,Y+90)),1.0,560,984,wob=10,t=t);f=comp(f,B.B,.9,8)
        for sg in(-1,1):                                            # два новых
            g=ss(d,1.05+.12*(sg>0),1.7+.12*(sg>0))
            if g>0: B=Buf((1,0,0));spear(B,(e-np.array([20,0]),e+np.array([70*g,sg*110*g-20]),e+np.array([210*g,sg*230*g-40]),e+np.array([330*g,sg*150*g-90+30*s_(t*6+sg)])),mx(.25,.80,g),430,984,wob=12,t=t);f=comp(f,B.B,.9,8)
        f=over(f,lambda c:[(c.arc(cp[0]+math.cos(a_)*620*d,cp[1]+s_(a_)*420*d+900*d*d,14*max(0,1-d),0,7),c.set_source_rgba(.45,1,.2,max(0,1-d)),c.fill()) for a_ in np.linspace(0,6.2,18)] if d<1 else None)
    f=over(f,lambda c:UD.collar(c,*root,82,t))
    g=A(ANG,U=.23,D=.16,yaw=-.32,px=-.85,py=-.4,cl=.1+.25*(0<d<.35)) if u<1.9 else A(WIDE,U=.27,yaw=-.32,px=-.85,py=-.6,cl=.12);f=BA(f,'jp',g,t,x,y,r,LZ,h=h,rot=mx(.2,-.2,sw)*(1-ss(u,1.1,1.4)));an=mx(1.2,-1.5,sw);X0,Y0=x+mx(110,-150,sw),y-h-r*1.45;f=over(f,lambda c:(sled(c,x-120,y-h-r*1.2,470,2.6,mx(2.6,5.6,sw),.6*(1-ss(u,.8,1.05))) if .68<u<1.05 else None,mech(c,X0,Y0,.86,an)));f=KL(f,X0,Y0+16,.72,an*.4,-1,None,LZ)
    return cz(f,mx(1.03,1.10,ss(u,1.5,2.6)),mx(980,1060,ss(u,1.5,2.6)),540,*shk(t,15.25+ct,16))
def h6(t):
    u=t-18.2;f=bgb(t,1.6+u*.5,1.45,1080,510);x,y,r=1060,1012,285;br=.03*s_(t*9);f=BA(f,'jp',tk(A(ANG,U=.22,D=.17,by=-.28,bt=.08,yaw=-.12,px=-.3*(s_(t*2)>0)),95,t,.0,.28),t,x,y,r,LZ,sq=.02+br*.7,hands=[(1.0,.35,.2,1.,-1)]);f=over(f,lambda c:mech(c,x-1.32*r,y-.45*r,1.2,-.25+.02*s_(t*9)));f=KL(f,x-1.32*r,y-.42*r,1.0,-.2,1,None,LZ);f=over(f,lambda c:[(c.arc(x+sd*150+30*q*sd,y-1.5*r+260*q*q,9*(1-q*.4),0,7),c.set_source_rgba(.75,.9,1,1-q),c.fill()) for sd,q in((1,(t*.9)%1),(-1,(t*.9+.5)%1))]);return cz(f,mx(1.03,1.11,u/3),980,590)
def myaso(t):                                                        # плоть босса крупно
    f,Q=bs(t,1.2+.4*s_(t*.5),1.25,900,1150,.95);return soft(cz(f,2.1,960,760),2.5)
def h7(t):
    u=t-21.2
    if u<1.15:                                                      # чёрный конь на цепочке
        f=myaso(t);sw=.16*s_(t*2.4)
        def fn(c):
            X,Y=960+260*s_(sw),250+430*math.cos(sw)
            for j in range(15): q=j/14;px=960+(X-960)*q;py=60+(Y-150-60)*q;c.save();c.translate(px,py);c.scale(1,1.5);c.arc(0,0,15,0,7);c.restore();c.set_source_rgb(.10,.08,.04);c.set_line_width(13);c.stroke();c.save();c.translate(px,py);c.scale(1,1.5);c.arc(0,0,15,0,7);c.restore();c.set_source_rgb(.95,.78,.30);c.set_line_width(6);c.stroke()
            kon(c,X,Y+30,2.0,-sw,0);q=(t*.9)%1;X2,Y2=X+60,Y-90;[(c.move_to(X2+math.cos(a)*70*s_(q*math.pi),Y2+s_(a)*70*s_(q*math.pi)),c.line_to(X2-math.cos(a)*70*s_(q*math.pi),Y2-s_(a)*70*s_(q*math.pi)),c.set_source_rgba(1,1,.9,.9),c.set_line_width(7),c.stroke()) for a in(0,1.57)]
        return cz(over(f,fn),1.0+.10*u,960,600)
    f=bgb(t,2.4,1.45,1080,510);q=ss(t,22.45,22.75);f=BA(f,'de',A(WORRY,U=mx(.20,.31,q),D=mx(.17,.27,q),ps=mx(.1,.055,q),by=mx(-.3,-.5,q),bt=-.18*q,yaw=-.28,px=-.8,py=-.35,cl=.10*q),t,1040,1012,288,LZ);return cz(f,mx(1.03,1.14,(t-22.35)/.9),980,590)
def h8(t):                                                          # «Не стрелять! Это мой друг!»
    u=t-23.2;f=bgb(t,2.0+u*.3,1.25,760,540,3.5);k=ss(u,0,.25);x,y,r=mx(1700,960,k),1012,280;f=BA(f,'de',tk(A(AAA,U=.28,D=.24,by=-.44,bt=.02,yaw=.12,px=.5,mw=.26),96,t,.05,.44),t,x,y,r,LZ,h=60*s_(k*math.pi),rot=.03*s_(t*9),hands=[(-1.28,-.25+.03*s_(t*15),-1.0,1.05,1),(1.28,-.25-.03*s_(t*15),1.0,1.05,-1)]);return cz(f,mx(1.02,1.10,u/3),960,590)
def h9(t):
    u=t-26.2;f=soft(cz(zal(t),1.4,1200,560),5);f=BA(f,'jp',A(CALM,yaw=-.3,px=-.7),t,1600,970,195,LZ,dk=.9);f=BA(f,'ca',A(SAD,yaw=.25,px=.6),t,330,975,195,LZ,dk=.9);f=GN(f,'us',tk(A(ANG,U=.25,D=.18,by=-.20,bt=.26,yaw=-.25,px=-.7,mw=.28),97,t,.05,.46),t,960+3*s_(t*43),1012,285,(100,620),False,0,LZ,low=.62);return cz(f,mx(1.03,1.13,u/2.8),950,590,2*nz(t*3,1),2*nz(t*3,4))
def h10(t):                                                         # «двадцать лет мы играем по почте»
    u=t-29.0;f=bgb(t,mx(2.0,2.3,u/6),1.45,1080,510,4,li=.85);x,y,r=1090,1012,280;sh_=ss(t,30.6,31.1);f=BA(f,'de',tk(A(SAD,U=.21,D=.17,by=-.40,bt=-.18,yaw=mx(-.05,-.24,sh_),px=mx(-.1,-.7,sh_),py=-.25*sh_),98,t,.0,.24),t,x,y,r,LZ,rot=.012*s_(t*1.5),hands=[(1.0,.35,.2,1.,-1)]);X,Y=mx(x-1.0*r,x-1.42*r,sh_),mx(y-.4*r,y-1.05*r,sh_)+5*s_(t*2);f=over(f,lambda c:kon(c,X,Y-70,1.05,.05*s_(t*2),1));f=KL(f,X,Y+22,1.0,-.1,1,None,LZ);f=glow(f,X,Y-70,90,(90,80,50),.35*sh_);return cz(f,mx(1.02,1.16,u/6.2),mx(980,950,u/6),590)
def h11(t):                                                         # босс замер. «Твой… ход.»
    u=t-35.2;am=0
    if 0<(t-35.75)*30<len(V[99])-1: am=float(V[99][int((t-35.75)*30)])
    f,Q=bs(t,2.35+.25*s_(u*.7)-.55*am*.0,1.35,960,1290,.95,.8);ex,ey=Q(80,-150);mz=ss(u,.2,1.);f=glow(f,ex,ey,200,(120,90,20),.35);f=cz(f,mx(1.0,1.14,u/3.8),mx(960,ex,.4),mx(540,ey+120,.5),am*5*s_(t*60),am*4*s_(t*71));X,Y=300,1010
    f=PUT(f,LY('de',A(SAD,yaw=.36,px=.9,py=-.6,by=-.42),t,X,Y+60,190),r=190,dk=.8,**LZ);f=over(f,lambda c:(kon(c,X+260,Y-190+4*s_(t*2),.72,.05,1)));f=KL(f,X+260,Y-128+4*s_(t*2),.68,-.1,-1,None,LZ);return f
GX0,GX1,GY0,GY1=629,1290,262,742                                      # проём ворот
def slab(c,x0,x1,yb,H_=700):                                         # падающие ворота
    g=cairo.LinearGradient(0,yb-H_,0,yb);g.add_color_stop_rgb(0,.20,.22,.27);g.add_color_stop_rgb(1,.38,.41,.47);c.rectangle(x0,yb-H_,x1-x0,H_);c.set_source(g);c.fill();w=x1-x0
    for j in range(5): c.rectangle(x0+w*(.03+.19*j),yb-H_,w*.16,H_-w*.13);c.set_source_rgba(.05,.06,.09,.45);c.fill()
    c.rectangle(x0,yb-w*.10,w,w*.10);c.set_source_rgb(.08,.08,.09);c.fill();n=12
    for j in range(n+1): a=x0+w/n*j;c.move_to(a,yb);c.line_to(a+w/n*.5,yb);c.line_to(a+w/n*.9,yb-w*.10);c.line_to(a+w/n*.4,yb-w*.10);c.close_path();c.set_source_rgb(.95,.70,.06);c.fill()
    c.rectangle(x0,yb-6,w,10);c.set_source_rgb(.03,.03,.04);c.fill()
def vor(t,yb,li=1.,dent=0.):
    f=(VOR*li).astype(np.float32);al=.5+.5*s_(t*8)
    if yb>GY0:
        def fn(c): c.rectangle(GX0,GY0,GX1-GX0,yb-GY0);c.clip();slab(c,GX0,GX1,yb)
        f=over(f,fn)
        if dent>0:
            def dn(c):
                for j,(x,y,s) in enumerate(((830,480,1.),(1090,560,.8),(950,390,.7))): r=70*s*min(1,dent*1.5-j*.3); (c.arc(x,y,r,0,7),c.set_source_rgba(.75,.80,.88,.45),c.fill_preserve(),c.set_source_rgba(.05,.06,.08,.8),c.set_line_width(6),c.stroke(),c.arc(x+r*.2,y+r*.2,r*.6,0,7),c.set_source_rgba(.05,.06,.09,.4),c.fill()) if r>4 else None
            f=over(f,dn)
    for x in(520,1398): f=glow(f,x,300,95,(210,30,14),.75*al)
    return f
def h12(t):                                                         # ворота падают, Россия ловит
    u=t-39.0;ca=2.15;yb=mx(GY0+10,430,ss(u,.35,ca)**2) if u<ca else 430+10*math.exp(-(u-ca)*8)*s_((u-ca)*50);f=vor(t,yb);rn=ss(u,1.35,ca);x=mx(300,960,rn);y=mx(1010,748,rn);r=mx(200,102,rn);w=t*15
    P=(('us',560,985,175),('jp',1380,965,160),('de',1690,1000,170),('ca',1085,1005,165))
    if rn>=1: f=BA(f,'ru',A(ANG,U=.22,D=.15,yaw=0,by=-.22,bt=.10,mc=-.10,cl=.03),t,960,748,102,LV_,sq=.10*math.exp(-(u-ca)*5)+.03,hands=[(-1.12,-1.02,-.3,1.1,1),(1.12,-1.02,.3,1.1,-1)])
    for n,X,Y,R in P: f=BA(f,n,A(AAA,yaw=(960-X)/1500,px=(960-X)/700,py=-.7,cl=.14),t,X,Y,R,LV_,rf=.15,h=3*abs(s_(t*13+X)))
    if 0<rn<1: f=BA(f,'ru',A(ANG,yaw=.3,px=.7,py=-.4),t,x,y,r,LV_,h=.25*r*abs(s_(w)),rot=.1*s_(w))
    f=over(f,lambda c:[(c.arc(960+sg*(120+260*q)+0,440+60*j+500*q*q,6,0,7),c.set_source_rgba(1,.75,.2,1-q),c.fill()) for sg in(-1,1) for j in range(3) for q in(max(0,min(1,(u-ca)*2-.1*j)),)] if ca<u<ca+.6 else None)
    return cz(f,mx(1.04,1.18,ss(u,1.3,2.4)),960,mx(560,600,ss(u,1.3,2.4)),*(np.array(shk(t,39+ca,22))+np.array([2,2])*s_(t*50)*(u<ca)))
def rub(t,g,hx=0.,yb=338,z=1.,bgk=1.):                               # Россия под воротами крупно, лицом к подъёмнику
    f=soft(cz(zal(t,.8),1.25,960,560),4);x,y,r=960,1012,268;tr=2.2*s_(t*43);f=over(f,lambda c:slab(c,-40,1960,yb+tr,700));f=BA(f,'ru',g,t,x+tr,y,r,LV_,sq=.05+.008*s_(t*9),hands=[(-1.18,-1.32,-.4,1.15,1),(1.18,-1.32,.4,1.15,-1)]);return over(f,lambda c:[(c.arc(x+sd*160+34*q*sd,y-1.35*r+300*q*q,10*(1-q*.4),0,7),c.set_source_rgba(.75,.9,1,1-q),c.fill()) for sd,q in((1,(t*.8)%1),(-1,(t*.8+.5)%1),(1,(t*.8+.7)%1))])
def h13(t): u=t-41.6;return cz(rub(t,tk(A(ANG,U=.19,D=.15,by=-.27,bt=.04,px=.2,lid=.1),100,t,.0,.22)),mx(1.02,1.10,u/3.7),960,590)
def h14(t): u=t-45.3;f=soft(cz(vor(t,440),1.5,1100,560),5);f=BA(f,'us',tk(A(AAA,U=.28,by=-.44,bt=-.05,yaw=.30,px=.85,py=-.2),101,t,.05,.44),t,880,1012,285,LV_,hands=[(1.15,-.25+.1*s_(t*14),.5,1.05,-1),(-1.0,.3,-.2,1.,1)]);return cz(f,mx(1.03,1.10,u/1.9),960,590,2*nz(t*3,1),2*nz(t*3,4))
def h15(t): u=t-47.2;return cz(rub(t,tk(A(SMI,U=.17,D=.13,lid=.2,by=-.32,bt=-.06,mc=.07),102,t,.0,.18),yb=mx(338,350,u/2.2)),1.12+.03*u,960,600)
def h16(t):                                                         # пробегают под воротами
    u=t-49.4;f=vor(t,442+6*s_(t*40));f=BA(f,'ru',A(ANG,U=.17,D=.13,by=-.24,bt=.10,mc=-.10,lid=.2),t,960,748,102,LV_,sq=.06,hands=[(-1.12,-1.02,-.3,1.1,1),(1.12,-1.02,.3,1.1,-1)])
    for n,dl,x0,sg in(('jp',.1,1500,1),('de',.55,420,-1),('us',1.05,1600,1),('ca',1.9,300,-1)):
        q=(u-dl)/.95
        if q>=1: continue
        q=max(0,q);x=mx(x0,960+sg*205,q);y=mx(1015,752,q);r=mx(190,84,q);f=BA(f,n,A(AAA,yaw=-.3*sg,px=-.8*sg,cl=.18),t,x,y,r,LV_,h=.25*r*abs(s_(u*13+x0))*(q>0),rot=.08*s_(u*13)*(q>0),dk=mx(1,.8,q))
    e=ss(u,1.7,2.8);f=f*(1-.25*e);return cz(f,mx(1.10,1.24,u/3),960,mx(600,620,u/3))
def h17(t):                                                         # удар в спину; не отпускает
    T_=53.0;hit=t-T_;drp=56.45;x,y,r=960,1012,268;yb=338+18*ss(hit,.1,1.5)+3*s_(t*43)
    f,Q=bs(t,4.1+(t-52.4)*.5 if t<55 else 5.3,.95,640,900,.85,.75);f=soft(cz(f,1.2,860,520),4);st=ss(hit,0,.07)
    if t>=drp:                                                      # ворота упали
        d=t-drp;f=soft(cz(VOR*.6,1.3,960,560),3)*0+np.array([10,10,14]);yb2=mx(360,1110,min(1,(d/.16)**2));f=over(f,lambda c:slab(c,-40,1960,yb2,1300));f=over(f,lambda c:[(c.arc(960+(j-10)*105,1040-170*s_(min(1,d*2.2)*math.pi/2)*(.5+.5*((j*7)%5)/4),(60+120*d),0,7),c.set_source_rgba(.55,.52,.50,.30*max(0,1-d*1.7)),c.fill()) for j in range(21)] if d>.14 else None);ql=min(1,max(0,(d-.05)/.45));f=KL(f,960,mx(560,960,ql*ql),.95,.5+1.2*(1-ql),1,OD['ushanka'],LV_);return cz(f,1.03,960,560,*shk(t,drp+.15,34))
    f=over(f,lambda c:slab(c,-40,1960,yb,700))
    if hit<0:
        f=BA(f,'ru',A(ANG,U=.18,D=.14,by=-.25,bt=.08,mc=-.09,lid=.15),t,x+2*s_(t*43),y,r,LV_,sq=.055,hands=[(-1.18,-1.32,-.4,1.15,1),(1.18,-1.32,.4,1.15,-1)]);B=Buf((1,0,0));q=ss(t,52.5,52.95);spear(B,((300,-200),(200,200),(mx(100,330,q),mx(500,200,q)),(mx(200,520,q),mx(760,420,q))),1.2,6,984,wob=16,t=t);f0=f;f=comp(f,B.B,.9,10,dk=.9);return cz(f,1.10,960,590)
    sett=math.exp(-hit*7);trm=s_(hit*47)*2.2;wx,wy=x+.40*r+trm,y-.50*r;sm=ss(hit,1.5,2.0);g=dict(SHK,U=.29,D=.27,cl=mx(.30,.06,ss(hit,.1,.5)),px=0,py=mx(-.1,.6,ss(hit,.3,.6))) if hit<1.4 else A(SMI,U=.19,D=.15,lid=mx(.1,.45,sm),by=-.36,bt=-.14,mc=.07*sm,px=.1)
    B=Buf((1,0,0));spear(B,((-200,700),(120,40),(x-r*.9,y-r*2.0),(x-.05*r,y-r*.9)),1.5,6,mx(500,640,st),wob=8*(1+4*sett),t=t);f=comp(f,B.B,.8,12,dk=.8)
    l=LY('ru',g,t,x+trm+20*sett*st,y,r,sq=.055+.08*sett,rot=.05*st*math.exp(-hit*2),hands=[]);f=shad(f,[(x,y,r,r*.17,.5)]);f=PUT(f,l,r=r,**LV_);b,x0,y0=l;msk=np.zeros((H,W,1),np.float32);h_,w_=b.shape[:2];Y0,X0=max(0,y0),max(0,x0);Y1,X1=min(H,y0+h_),min(W,x0+w_);msk[Y0:Y1,X0:X1]=b[Y0-y0:Y1-y0,X0-x0:X1-x0,3:]
    Bq=Buf((1,0,0))
    def bl(c):
        wound(c,wx,wy,66*st,1,1.05,.2);[run(c,wx+dx,wy+36,r*l*ss(hit,.10+dl,1.6+dl),w_,j*1.7,-.05) for j,(dx,l,w_,dl) in enumerate(((-50,.42,24,0),(-14,.56,31,.12),(26,.46,22,.05),(56,.34,25,.2)))];m=ss(hit,.7,2.);run(c,x-.10*r,y-.52*r,r*.42*m,19,2.,-.08)
    Bq.draw(bl);q=Bq.B*np.clip(msk,0,1);f=f*(1-q[...,3:])+q[...,:3]*255;F=Buf((1,0,0));tx,ty=wx+r*mx(.1,1.30,st)+20*sett*math.cos(hit*34),wy+r*mx(0,.36,st)+8*s_(hit*5);front(F,wx,wy,58,((wx-54,wy-4),(wx+r*.40,wy-12),(wx+r*.88,wy-r*.02),(tx,ty)),1.22,wob=5+18*sett,t=t)
    def bl2(c):
        lip(c,wx,wy,60*st+1);[run(c,mx(wx,tx,u_)+10,wy+r*(.15-.08*u_)+(ty-wy)*u_*u_,r*l*ss(hit,.15+.1*j,1.2+.1*j),w_,j,.02) for j,(u_,l,w_) in enumerate(((.18,.28,23),(.42,.19,18),(.66,.14,13)))]
        for j in range(4): ph=(hit*1.3+j*.27)%1;hit>.5+.1*j and drop(c,(mx(wx,tx,.2),mx(wx,tx,.45),wx-20,x-.12*r)[j],wy+.4*r+(H-wy-.4*r)*ph*ph,10-2*(j%3),0,1.1)
        splash(c,wx+30,wy,hit,1.,.15)
    F.draw(bl2);f=comp(f,F.B,.55,12);f=spin(f,lambda c:pud(c,wx+10,y+30,120*ss(hit,.7,2.8)))
    for sg in(-1,1): f=KL(f,x+sg*1.18*r+trm,y-r*(1-.055)-1.32*r+8*st,1.03,.4*sg,-sg,None,LV_)
    cq=ss(t,54.6,55.9)                                              # мимо него успевает Канада
    if 0<cq<1: f=BA(f,'ca',A(AAA,U=.30,yaw=-.3,px=-.8,py=-.3,cl=.12),t,mx(2150,1500,cq) if cq<.6 else mx(2150,1500,.6)+900*(cq-.6)*1.5,1060,200,LV_,h=30*abs(s_(t*12)))
    f=f*(1+.8*max(0,1-abs(hit-.02)/.05));return cz(f,mx(1.10,1.02,st)+.08*ss(hit,.4,2.4),mx(960,1000,st),mx(590,600,st),*shk(t,T_,30))
def klet(t,yb=742,dent=0.,li=1.): return vor(t,yb,li,dent)
def kbg(t,z,cx,cy,s=5,d=0.): f=cz(VOR*np.array([.80,.92,1.05])*.9,z,cx,cy);return soft(f,s)
LKL=dict(rim=(170,210,255),rk=.9,tn=(.96,1.,1.05))
def knst(c,x,y,k,on=0,t=0):                                          # стойка с кнопкой лифта
    c.save();c.translate(x,y);c.scale(k,k);c.rectangle(-52,-60,104,420);c.set_source_rgb(.18,.21,.26);c.fill_preserve();c.set_source_rgb(.04,.05,.07);c.set_line_width(9);c.stroke();c.save();c.scale(1,.42);c.arc(0,-150,88,0,7);c.restore();c.set_source_rgb(.90,.70,.10);c.fill_preserve();c.set_source_rgb(.04,.05,.07);c.stroke();c.save();c.scale(1,.5);c.arc(0,-150+(26 if on else 0),58,0,7);c.restore();c.set_source_rgb(*((.35,1,.4) if on else (.12,.62,.22)));c.fill_preserve();c.set_source_rgb(.02,.16,.05);c.set_line_width(7);c.stroke();c.select_font_face('Anton');c.set_font_size(38);c.set_source_rgb(.95,.95,.9);c.move_to(-32,60);c.show_text('LIFT');c.new_path();c.move_to(0,86);c.line_to(-22,122);c.line_to(22,122);c.close_path();c.set_source_rgb(.4,1,.45);c.fill();c.restore()
def h18(t):                                                         # «лифту нужен кто-то на кнопке»
    u=t-57.0;f=kbg(t,1.7,960,420);f=BA(f,'us',A(SAD,yaw=.3,px=.7),t,330,975,200,LKL,dk=.93);f=over(f,lambda c:knst(c,1500,700,1.05));po=ss(t,57.8,58.1);f=BA(f,'ca',tk(A(SMI,U=.25,D=.21,by=-.46,bt=-.10,yaw=.20,px=.6*(s_(t*1.7)>-.3)),103,t,.02,.34),t,880,1012,278,LKL,h=7*abs(s_(t*7)),hands=[(-1.0,.3,-.2,1.,1)]);f=KL(f,mx(1150,1360,po)+16*s_(t*11)*po,mx(930,610,po),1.0,-.2,-1,None,LKL);return cz(f,mx(1.02,1.09,u/3.8),1000,580)
def h19(t):
    u=t-60.9;f=kbg(t,1.7,960,420);cl=ss(t,60.95,61.15);f=BA(f,'ca',A(WORRY,yaw=.25,px=.7),t,330,985,215,LKL);x,y,r=980,1012,275;f=over(f,lambda c:knst(c,1500,700,1.05));f=KL(f,1330,mx(560,620,cl),.95,-.2,-1,None,LKL) if t<61.4 else f;f=BA(f,'de',tk(A(CALM,U=.20,D=.16,lid=.08,by=-.36,bt=-.10,yaw=-.24,px=-.6,mc=.05),104,t,.0,.24),t,x,y,r,LKL,hands=[(1.32,mx(-.6,-.40,cl),.3,1.05,-1),(-1.02,.1,-.3,1.,1)]);return cz(f,mx(1.02,1.10,u/3.5),970,590)
def h20(t): u=t-64.4;f=kbg(t,1.7,760,420);f=BA(f,'jp',A(SAD,yaw=.25,px=.6),t,1530,980,205,LKL,dk=.93);f=BA(f,'us',tk(A(SAD,U=.23,D=.19,by=-.40,bt=-.18,yaw=.10,px=.4),105,t,.0,.26),t,860,1012,285,LKL);return cz(f,mx(1.04,1.12,u/2),940,590)
def h21(t):                                                         # «девяносто девять секунд»
    u=t-66.4;f=kbg(t,1.7,960,420);x,y,r=860,1012,275;f=over(f,lambda c:knst(c,1330,690,1.15,t>71.2));X=1330;pr=ss(t,71.15,71.25);wk=A(SMI,U=.19,D=.14,by=-.36,bt=-.12,mc=.07,px=.25,yaw=.06);f=BA(f,'de',tk(wk,106,t,.0,.24),t,x,y,r,LKL,rot=.01*s_(t*1.7),hands=[(-1.0,.3,-.2,1.,1)]);f=KL(f,X,mx(560,628,pr)+3*s_(t*2),1.05,.1,-1,None,LKL);return cz(f,mx(1.02,1.16,u/5),mx(980,930,u/5),580,*shk(t,71.22,6))
def h22(t):
    u=t-71.6
    if u<1.9:                                                       # снизу: клеть уходит вверх
        f=klet(t,742,ss(u,0,1.9)*1.1);q=ss(u,.1,1.9);f=f*np.array([.85,.80,.85]);x,y,r=1330,985,190;l_=1-q;f=glow(f,1330,200,420,(60,80,95),l_);f=over(f,lambda c:knst(c,1590,800,.95,1));f=BA(f,'de',A(SMI,U=.24,D=.20,by=-.42,bt=-.16,py=-.95,px=-.05,mc=.05),t,x,y,r,LKL,hands=[(1.35,-.45,.2,1.05,-1)],rf=.15);k=math.exp(-((u*2.1)%1)*6);return cz(f,mx(1.10,1.16,q),1010,590,10*k*s_(t*60),7*k*s_(t*77))
    v=u-1.9;s=(t*620)%1080;y=(np.arange(H)-s).astype(int)%H;f=(SHA_[y]*np.array([.8,.9,1.05])).astype(np.float32);f=cv2.blur(f,(1,31)) 
    def pf(c): c.rectangle(420,860,1080,70);c.set_source_rgb(.20,.22,.27);c.fill_preserve();c.set_source_rgb(.04,.05,.07);c.set_line_width(10);c.stroke();[(c.move_to(430+j*90,930),c.line_to(480+j*90,930),c.line_to(516+j*90,864),c.line_to(466+j*90,864),c.close_path(),c.set_source_rgb(.93,.70,.08),c.fill()) for j in range(12)]
    f=over(f,lambda c:[(c.rectangle(x,-10,22,880),c.set_source_rgb(.12,.14,.18),c.fill(),c.rectangle(x+4,-10,5,880),c.set_source_rgb(.42,.46,.55),c.fill()) for x in(436,1462)]);f=over(f,pf)
    for n,x,r,g in(('jp',640,135,A(SAD,py=.95,px=.4,lid=.2)),('ca',1290,132,A(SAD,py=.95,px=-.4,U=.24)),('us',965,150,A(SAD,py=.95,px=0,U=.21))): f=BA(f,n,g,t,x,862+3*s_(t*31),r,LKL,hands=[(-.9,.3,0,.95,1),(.9,.3,0,.95,-1)])
    return cz(f,mx(1.10,1.18,v/2),960,mx(700,730,v/2),2*s_(t*37),2*s_(t*43))
def h23(t):                                                         # «Конь бьёт ферзя. Мат, старый друг.»
    u=t-75.5;up=ss(u,0,.35);f,Q=bs(t,2.2+.3*s_(u*.6),1.10,1230,1050,.95,.72);ex,ey=Q(80,-150);f=glow(f,ex,ey,240,(120,88,18),.40);x,y,r=520,1012,235;pl=ss(t,78.0,78.5);f=BA(f,'de',tk(A(SMI,U=.20,D=.15,by=-.38,bt=-.16,yaw=.30,px=.8,py=-.45,mc=.08),107,t,.0,.22),t,x,y,r,LZ,rot=.012*s_(t*1.7),hands=[(-1.0,.3,-.2,1.,1)])
    X,Y=mx(x+1.25*r,x+1.65*r,pl),mx(y-.55*r,y-.95*r,pl)+4*s_(t*2);f=over(f,lambda c:kon(c,X,Y-62,.95,.04*s_(t*2),1));f=KL(f,X,Y+18,.86,-.1,-1,None,LZ);tp=ss(t,79.6,81.2);B=Buf((1,0,0));rt=Q(300,40);spear(B,((2100,1000),(1700,1050),(mx(1700,1250,tp),mx(1050,900,tp)),(mx(1750,X+130,tp),mx(900,Y-40,tp))),.95,6,984,wob=10,t=t);f=comp(f,B.B,.8,10)
    return cz(f,mx(1.02,1.18,u/7),mx(960,900,u/7),mx(560,600,u/7))*(1-ss(t,81.9,82.9))
T10_=83.2;C10=(3.0,4.6,6.2,15.25,18.2,21.2,23.2,26.2,29.0,35.2,39.0,41.6,45.3,47.2,49.4,52.4,57.0,60.9,64.4,66.4,71.6,75.5,99)
F10=(h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19,h20,h21,h22,h23)
def scene(t):
    n=6 if t<13.0 else 5 if t<56.65 else 4 if t<82.0 else 3
    for e,fn in zip(C10,F10):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,n)
if __name__=='__main__': glav(scene,T10_,.5)
