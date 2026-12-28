# sc9.py — сцена 9 «Лифт не для тебя»
from rez import *
from sc8 import kei,chai
rech(9,{87:1.7,88:5.4,89:8.7,90:16.7})
LIF=M4('lift');LIF=utka(LIF,1770,765,.30);LL=LI['lift'];L0=4*60+8;TU=(P_.BG0*np.array([.10,.09,.12])).astype(np.float32)
def tabl(f,t,z=None):                                                # надпись над лифтом
    return over(f,lambda c:(c.select_font_face('Anton'),c.set_font_size(48),c.set_source_rgba(1,.75,.6,.6+.4*(s_(t*6)>-.3)),(lambda s:(c.move_to(960-c.text_extents(s).width/2,214),c.show_text(s)))('WAITING' if t<4.7 else 'CASE ONLY'),c.new_path()))
def racia(c,x,y,k,a):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.rectangle(-8,-190,14,110);c.set_source_rgb(.06,.07,.09);c.fill();c.rectangle(-44,-90,88,170);c.set_source_rgb(.16,.19,.17);c.fill_preserve();c.set_source_rgb(.03,.04,.04);c.set_line_width(8);c.stroke();[(c.rectangle(-26,-66+j*16,52,7),c.set_source_rgb(.04,.05,.05),c.fill()) for j in range(5)];c.arc(24,40,9,0,7);c.set_source_rgb(1,.2,.1);c.fill();c.restore()
def gb(f,g,t,x,y,r,**k): return BA(f,'gb',g,t,x,y,r,LL,rf=.18,**k)
def g1(t):
    f=cz(tabl(LIF*1.,t),1.22,1060,560);x,y,r=720,1000,238;tie=ss(t,.1,.3)*(1-ss(t,1.1,1.4));rd=ss(t,1.3,1.6);X,Y=1130,1000;f=shad(f,[(X,Y+20,170,24,.55)]);f=glow(f,X,Y-90,120,(40,150,30),.35);f=over(f,lambda c:(kei(c,X,Y-82,.95),chai(c,X-40,Y-262,.70,t)))
    g=tk(A(SMI,U=.18,D=.14,lid=.2,by=-.36,mc=.08,yaw=mx(0,.22,rd),px=mx(0,.6,rd),py=.3*tie),87,t,.0,.28);f=gb(f,g,t,x,y,r,rot=.015*s_(t*2),hands=[(-.98,.35,-.1,1.,1)]);hx,hy=mx(mx(x+1.0*r,x+.12*r,tie),x+1.12*r,rd),mx(mx(y-.6*r,y-.10*r,tie),y-.98*r,rd)
    if rd>.2: f=over(f,lambda c:racia(c,hx-4,hy+10,.86,-.12))
    f=KL(f,hx+4*s_(t*20)*tie,hy,.80,.1,-1,None,LL);return cz(f,mx(1.0,1.08,t/4.7),mx(960,900,t/4.7),600)*ss(t,0,.3)
def g2(t):                                                          # динамик отвечает
    u=t-4.7;f=soft(cz(LIF*.9,1.7,1200,500),5);am=0
    if 5.4<t<8.0: am=float(V[88][min(len(V[88])-1,int((t-5.4)*30))])
    def fn(c):
        c.rectangle(560,130,800,800);c.set_source_rgb(.17,.19,.23);c.fill_preserve();c.set_source_rgb(.04,.05,.07);c.set_line_width(16);c.stroke();c.rectangle(620,190,680,230);c.set_source_rgb(.16,.01,.01);c.fill_preserve();c.set_line_width(10);c.set_source_rgb(.04,.05,.07);c.stroke();c.select_font_face('Anton');c.set_font_size(140);s='CASE ONLY';e=c.text_extents(s);c.set_source_rgb(1,.22,.10);c.move_to(960-e.width/2-e.x_bearing,360);c.show_text(s);c.new_path()
        c.arc(960,680,205,0,7);c.set_source_rgb(.07,.08,.10);c.fill()
        for j in range(5):
            for i in range(max(1,j*7)): a=i*6.283/max(1,j*7);c.arc(960+j*42*math.cos(a),680+j*42*s_(a),11+4*am,0,7);c.set_source_rgb(.02,.02,.03);c.fill()
        for q in(0,1): c.arc(960,680,225+46*q+26*am,0,7);c.set_source_rgba(1,.3,.15,.55*am*(1-.5*q));c.set_line_width(9);c.stroke()
        for x,y in((600,170),(1320,170),(600,890),(1320,890)): c.arc(x,y,13,0,7);c.set_source_rgb(.45,.48,.55);c.fill()
    f=over(f,fn);return cz(f,1.0+.06*u/3.6,960,540)
def g3(t):
    u=t-8.3;f=soft(cz(LIF*1.,1.5,1000,560),4);f=BA(f,'gb',tk(A(CALM,U=.25,D=.18,by=-.44,bt=.02,mc=-.09,px=.45),89,t,.0,.28),t,960,1012,288,LL,rot=-.03*ss(t,8.6,8.8),hands=[(1.0,.1,.4,1.,-1),(-.98,.4,-.1,1.,1)]);return cz(f,mx(1.03,1.12,u/2.6),960,590)
def glaz(f,x,y,r,o,px,py,t,li=1.):                                   # огромный жёлтый глаз в темноте
    if o<=0: return f
    def fn(c):
        c.save();c.translate(x,y);c.move_to(-r*1.25,0);c.curve_to(-r*.6,-r*1.15*o,r*.6,-r*1.15*o,r*1.25,0);c.curve_to(r*.6,r*1.0*o,-r*.6,r*1.0*o,-r*1.25,0);c.close_path();c.clip_preserve();g=cairo.RadialGradient(px*r*.4,py*r*.4,r*.1,0,0,r*1.2);g.add_color_stop_rgb(0,1*li,.92*li,.25*li);g.add_color_stop_rgb(.55,.95*li,.66*li,.06*li);g.add_color_stop_rgb(1,.45*li,.18*li,.03*li);c.set_source(g);c.fill()
        for j in range(12): a=j*.52+.2;c.move_to(r*1.2*math.cos(a),r*1.0*s_(a));c.curve_to(r*.9*math.cos(a+.1),r*.8*s_(a+.1),r*.8*math.cos(a-.12),r*.7*s_(a-.12),r*.62*math.cos(a),r*.6*s_(a));c.set_source_rgba(.75,.10,.05,.6);c.set_line_width(r*.022);c.stroke()
        X,Y=px*r*.42,py*r*.42;c.save();c.translate(X,Y);c.arc(0,0,r*.52,0,7);c.set_source_rgb(.98*li,.55*li,.03);c.fill();c.scale(.26,1);c.arc(0,0,r*.50,0,7);c.restore();c.set_source_rgb(.02,.01,.02);c.fill();c.arc(X-r*.2,Y-r*.24,r*.09,0,7);c.set_source_rgba(1,1,.9,.9);c.fill();c.restore()
        c.save();c.translate(x,y);c.move_to(-r*1.25,0);c.curve_to(-r*.6,-r*1.15*o,r*.6,-r*1.15*o,r*1.25,0);c.curve_to(r*.6,r*1.0*o,-r*.6,r*1.0*o,-r*1.25,0);c.close_path();c.set_source_rgb(.05,.02,.04);c.set_line_width(r*.09);c.stroke();c.restore()
    return glow(over(f,fn),x,y,r*1.2,(105,75,12),.5*o*li)
def slz(c,t,x,y,r):                                                      # слизь капает на каску
    q=(t-13.35)/.42
    if 0<q<1: c.save();c.translate(x-30,-30+(y-2.35*r)*q*q+40*q);c.scale(1,1.7);c.arc(0,0,17,0,7);c.restore();c.set_source_rgb(.45,1,.2);c.fill()
    if q>=1: [(c.save(),c.translate(x-30+j*24,y-2.12*r+abs(j)*7+26*min(1,(q-1)*(.5+.3*(j%2)))),c.scale(1,1.6),c.arc(0,0,17,0,7),c.restore(),c.set_source_rgb(.45,1,.2),c.fill()) for j in(-1,0,1)]
def g4(t):                                                          # пьёт чай, а сзади открывается глаз
    u=t-10.9;dk=1-.55*ss(t,11.0,11.15)*(1 if s_(t*40)>-.4 or t>11.6 else .3);f=soft(cz(TU,1.35,1000,540),4);o=ss(t,12.5,13.3)*(1-.95*max(0,1-abs(t-14.1)/.10));f=glaz(f,1330,420,250,o,-.45*ss(t,13.3,13.7),.5*ss(t,13.3,13.7),t,.9);sp=ss(t,11.4,11.8)*(1-ss(t,13.2,13.6));x,y,r=780,1012,275
    f=BA(f,'gb',A(CALM,U=.17,D=.14,lid=mx(.2,.95,sp),by=-.36,mc=.02 if t<13.9 else -.06,px=.3 if t<13.9 else .5+.4*ss(t,14.0,14.3),mw=.15),t,x,y,r,LL,dk=.80*dk+.2,hands=[(-.98,.4,-.1,1.,1)]);X,Y=mx(x+1.18*r,x+.36*r,sp),mx(790,775,sp);f=over(f,lambda c:chai(c,X,Y,1.05,t,-.25*sp));f=KL(f,X+78,Y+4,.9,.1,-1,None,LL)
    f=over(f,lambda c:slz(c,t,x,y,r));return cz(f,mx(1.02,1.14,u/3.6),mx(940,1010,u/3.6),mx(580,540,u/3.6))
def g5(t):                                                          # медленно поворачивается и смотрит вверх
    u=t-14.6;q=ss(t,14.9,16.2);f=soft(cz(TU,1.35,1000,540),4);f=glaz(f,1330,420,250,1.,-.45,.5,t,.9);x,y,r=780,1012,275;f=BA(f,'gb',A(WORRY,U=mx(.18,.31,q),D=mx(.15,.28,q),ps=mx(.11,.05,q),by=mx(-.36,-.52,q),bt=-.12*q,lid=0,yaw=.42*q,px=mx(.5,.95,q),py=-.75*q,mc=-.06,mw=.14),t,x+2*s_(t*47)*q,y,r,LL,dk=.86,rot=.05*q,hands=[(-.98,.4,-.1,1.,1)]);X,Y=x+1.18*r+3*s_(t*51)*q,790;f=over(f,lambda c:chai(c,X,Y,1.05,t,.10*s_(t*45)*q));f=over(f,lambda c:slz(c,t,x,y,r));f=KL(f,X+78,Y+4,.9,.1,-1,None,LL);return cz(f,1.14,1010,540)
def boss9(t,k=.95,gy=960,dk=.10):                                    # силуэт в темноте, светится глаз
    f=soft(cz(TU,1.0,960,540),3);b,Q,ro=UD.bossL(1.3+t*.35,k,1150,gy);f=PUT(f,(b,0,0),r=260,dk=dk,rim=(110,40,40),rk=.35);return f,Q
def g6(t):                                                          # «Швейцария. Ты как будто… подрос»
    u=t-16.4;f,Q=boss9(t,1.10,1010,.09);ex,ey=Q(80,-150);f=glaz(f,ex,ey,175,1-.95*max(0,1-abs(t-19.0)/.10),-.7,.6,t,1.);f=glow(f,ex,ey,330,(60,42,8),.5);x,y,r=430,1015,225;f=BA(f,'gb',tk(A(SMI,U=.30,D=.26,ps=.05,by=-.50,bt=-.16,yaw=.34,px=.85,py=-.85,mc=.02),90,t,.0,.26),t,x+2*s_(t*47),y,r,LL,rot=-.10,hands=[(-.98,.4,-.1,1.,1)]);X,Y=x+1.2*r+3*s_(t*51),830;f=over(f,lambda c:chai(c,X,Y,.86,t,.10*s_(t*45)));f=KL(f,X+64,Y+4,.74,.1,-1,None,LL);return cz(f,mx(1.03,1.14,u/4.6),mx(900,860,u/4.6),mx(560,620,u/4.6))
def g7(t):                                                          # чашка падает так же, как колба
    if t<21.7:                                                      # щупальце обвило
        u=t-21.0;f,Q=boss9(t,1.10,1010,.12);ex,ey=Q(80,-150);f=glaz(f,ex,ey,175,1,-.7,.6,t);x,y,r=430,1015,225;w=ss(u,.05,.28);x+=26*s_(u*60)*w;f=BA(f,'gb',A(AAA,U=.31,D=.28,cl=.38*w+.06,yaw=.30,px=.85,py=-.6),t,x,y-18*w,r,LL,rot=-.10-.10*w,hands=[(-1.1,-.4,-.7,1.,1),(1.1,-.5,.7,1.,-1)]);B=Buf((1,0,0));sp_=((2150,760),(1500,330),(mx(1300,760,w),mx(300,1040,w)),(mx(1250,x-1.15*r,w),mx(500,y-.55*r,w)));spear(B,sp_,1.15,6,984,wob=12,t=t);f=comp(f,B.B,.4,10,dk=.9);X,Y=x+1.35*r,830+900*max(0,u-.25)**2;f=over(f,lambda c:chai(c,X,Y,.86,t,2.2*max(0,u-.2),0));return cz(f,1.14,880,620,*shk(t,21.2,18))
    u=t-21.7;T_=1.35                                                # крупно, замедленно
    if u<T_: f=soft(cz(LIF*.6,1.7,900,640),7);q=u/T_;y=mx(240,760,q*q*.6+q*.4);f=over(f,lambda c:(chai(c,960,y,2.4,t,-.5+3.0*q,0),[(c.arc(960+(j-3)*46+70*s_(j*2+q*3),y-150-90*s_(j*1.7)-120*q+240*q*q,17-2*(j%3),0,7),c.set_source_rgb(.68,.34,.10),c.fill_preserve(),c.set_source_rgb(.28,.12,.03),c.set_line_width(4),c.stroke()) for j in range(7)]));return cz(f,1.0+.05*q,960,540)
    d=u-T_;f=cz(LIF*.6,1.3,900,760)
    def oskc(c):
        c.save();c.translate(960,880);c.scale(1,.24);c.arc(0,0,190*ss(d,0,.35)+4,0,7);c.restore();c.set_source_rgb(.45,.20,.05);c.fill()
        r_=np.random.default_rng(5)
        for j in range(26):
            a=r_.uniform(-3.0,-.14);v=r_.uniform(500,1500);X=960+math.cos(a)*v*d;Y=min(890+r_.uniform(-20,40),870+s_(a)*v*d+1700*d*d);q=r_.uniform(16,46);p=r_.uniform(0,6)+d*r_.uniform(4,12)*(Y<880);c.save();c.translate(X,Y);c.rotate(p);c.move_to(-q,-q*.5);c.curve_to(-q*.2,-q*.8,q*.5,-q*.7,q,-q*.2);c.line_to(q*.2,q*.8);c.close_path();c.restore();c.set_source_rgb(.96,.95,.92);c.fill_preserve();c.set_source_rgb(.12,.12,.15);c.set_line_width(4);c.stroke()
    f=over(f,oskc);return cz(f,1.05,960,640,*shk(t,21.7+T_,18))
def g8(t):                                                          # утащило в темноту
    u=t-23.55;q=min(1,u/.75);q=q*q;f=TU*mx(2.4,.9,q);f=soft(f,2);x,y=P_.P3(-.2,0,mx(3.6,13,q));r=mx(215,40,q);B=Buf((1,0,0));spear(B,((1010,470),(1250,420),(x+r*2.2,y-r*1.6),(x+r*.8,y-r*.6)),mx(.9,.22,q),6,700,wob=8,t=t);f=comp(f,B.B,.4,6,dk=mx(.55,.12,q));B=Buf((1,0,0));spear(B,((x+r*1.02,y-r*.85),(x+r*.5,y-r*.25),(x-r*.4,y-r*.15),(x-r*1.05,y-r*.6)),mx(.9,.22,q),520,984,wob=3,t=t);f=PUT(f,LY('gb',A(AAA,U=.31,cl=.42),t,x,y,r,rot=.35*s_(u*14),hands=[(-1.15,.55,-1.2,1.,1),(1.15,.55,1.2,1.,-1)]),r=r,dk=mx(.95,.12,q),**LL);f=comp(f,B.B*np.array([1,1,1,1],np.float32),.4,6,dk=mx(.9,.15,q));return f*(1-ss(u,.72,.8))
def g9(t):                                                          # кейс, бабочка, лифт приехал пустым
    u=t-24.4;op=ss(u,.95,1.6);f=(LIF*mx(.42,.75,op)).astype(np.float32);f=tabl(f,t)
    a,b,y0,y1=702,1218,268,742;n=int((b-a)/2*op*.94)
    if n>2: m=960;L=f[y0:y1,a:m].copy();R=f[y0:y1,m:b].copy();yy=np.linspace(0,1,y1-y0)[:,None,None];f[y0:y1,a:b]=np.array([150,175,195])*(1.05-.35*yy);w=m-a;f[y0:y1,a:m-n]=L[:,n:];f[y0:y1,m+n:b]=R[:,:w-n if b-m-n==w-n else b-m-n];f=glow(f,960,520,260,(90,110,125),.6*op);f=glow(f,960,820,130,(55,66,75),op)
    sl=ss(u,0,.7);X,Y=mx(1500,1090,sl),930;f=shad(f,[(X,Y+18,160,22,.6)]);f=glow(f,X,Y-80,110,(40,150,30),.45);f=over(f,lambda c:kei(c,X,Y-78,.90,.06*s_(u*20)*(1-sl)));q=min(1,u/.55);bx,by=700,mx(300,962,q*q);b=OD['babochka'];f=KL(f,bx,by,.55,.3+4*(1-q),1,b,LL)
    return cz(f,mx(1.04,1.22,ss(u,.3,3.8)),mx(960,940,ss(u,.3,3.8)),mx(600,650,ss(u,.3,3.8)))*(1-ss(t,28.2,28.45))
T9_=28.45;C9=(4.7,8.3,10.9,14.6,16.4,21.0,23.55,24.4,60)
def scene(t):
    for e,fn in zip(C9,(g1,g2,g3,g4,g5,g6,g7,g8,g9)):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,7 if t<24.9 else 6)
if __name__=='__main__': glav(scene,T9_,.45)
