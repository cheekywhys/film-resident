# sc11.py — сцена 11 «Город»
from rez import *
from sc5 import mech
rech(11,{108:1.6,109:4.0,110:7.8,111:10.1,112:12.25,113:16.4,114:20.8,115:27.4})
ULI=M4('ulica');ULI=utka(ULI,1500,665,.26);LU=LI['ulica'];L0=61.6;heli=S2.heli;nebo=S2.nebo
SKY=np.clip((ULI[...,2]-ULI[...,1])/10,0,1)*(YY<520)*(np.abs(XX-960)<330) if 0 else None
def flame(c,x,y,k,t,sd=0):                                           # огонь: три слоя языков
    for q,cl in((1.,(.93,.20,.04,.80)),(.70,(1,.52,.06,.90)),(.42,(1,.90,.35,.95))):
        c.move_to(x-90*k*q,y)
        for j in range(6): a=(j+.5)/6;h=(170+80*s_(t*9+j*2.1+sd)+50*s_(t*17+j*3.7+sd))*q*(1-1.1*abs(a-.5))*k;X=x+(a-.5)*180*k*q;c.curve_to(X-16*k*q,y-h*.35,X-12*k*q+14*k*s_(t*7+j+sd),y-h*.8,X+16*k*s_(t*6+j*2+sd),y-h);c.curve_to(X+14*k*q,y-h*.6,X+15*k*q,y-h*.25,X+15*k*q,y-h*.12)
        c.line_to(x+90*k*q,y);c.close_path();c.set_source_rgba(*cl);c.fill()
FIR=((-4.6,8.1,1.5),(-3.9,17,2.2),(4.3,13.4,1.7),(2.6,24,2.4),(-1.6,31,2.6),(6.6,18,2.0),(-7.4,12,1.6))
def ul(t,li=1.,fw=0.,col=(1,1,1),sm=1):
    f=(ULI*li*(.94+.06*s_(t*11)*s_(t*7))).astype(np.float32)
    if fw>0: f=f*(1+.35*fw*np.array(col))+np.array(col)*18*fw
    L=[]
    for i,(X,d,h) in enumerate(FIR): x,y=OP(X,.35,d+3.2);L.append((x,y,h*1173/(d+3.2)/210,i))
    for x,y,k,i in L: f=glow(f,x,y-90*k,190*k,(120,52,10),.55+.12*s_(t*13+i))
    if sm:
        def sk(c):
            for x,y,k,i in L:
                for j in range(6): q=(t*.22+j/6+i*.17)%1;c.arc(x+90*k*q*s_(i+j)+70*q*k,y-200*k-620*k*q,(50+150*q)*k,0,7);c.set_source_rgba(.07,.05,.06,.26*(1-q)*min(1,q*5));c.fill()
        f=over(f,sk)
    return over(f,lambda c:[flame(c,x,y,k,t,i*1.7) for x,y,k,i in L]+[(c.arc((x+260*s_(j*1.3+t*.7))%W,y-((t*130+j*97)%620),2.6,0,7),c.set_source_rgba(1,.7,.2,.8),c.fill()) for x,y,k,i in L[:5] for j in range(5)])
_sp={}
def spr(i,ph,up=0):                                                  # заражённый готовой картинкой
    if (i,ph,up) not in _sp:
        g=dict(ZG,cl=.40 if not up else .26,mw=.33,U=.24 if not up else .27,D=.18 if not up else .24,lid=.1 if not up else 0,py=0 if not up else -.95,pitch=0);a=.25 if ph else -.05;B=Buf((1,0,0));ZO.zombi(B,i,g,.4+i+ph*.5,960,800,170,.07*(1 if ph else -1),0,[(.82,-.35-a if not up else .3,-1.1 if not up else 0,0,1),(-.82,-.35+a if not up else .3,-1.1 if not up else 0,1,-1)]);_sp[i,ph,up]=(B.B[300:900,600:1320]*np.array([1.06,.94,.86,1],np.float32)).copy()
    return _sp[i,ph,up]
def bl(f,b,x,y,k,an=0.,dk=1.,fl=1):                                  # y — точка пола
    h,w=b.shape[:2];co,si=math.cos(an)*k,math.sin(an)*k;M=np.array([[co*fl,-si],[si*fl,co]]);M=np.c_[M,np.array([x,y])-M@np.array([360,500.])];q=(np.array([(0,0),(w,0),(w,h),(0,h)],float)@M[:,:2].T)+M[:,2];x0,y0=np.maximum(np.floor(q.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+1,(W,H))
    if x1<=x0 or y1<=y0: return f
    M[:,2]-=(x0,y0);v=cv2.warpAffine(b,M.astype(np.float32),(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR);r=f[y0:y1,x0:x1];r*=1-v[...,3:];r+=v[...,:3]*255*dk;return f
_t=np.random.default_rng(9);TOL=[(_t.uniform(-6.2,6.2),_t.uniform(0,1),int(_t.integers(0,5)),_t.uniform(0,6.28),_t.uniform(.8,1.1)) for _ in range(64)]
def crowd(f,t,dn,df=30.,n=64,up=0,gap=0.):                            # толпа от dn до df метров
    for X,q,i,p,s in sorted(TOL[:n],key=lambda v:-v[1]):
        d=dn+(df-dn)*q**1.6;X2=X if gap<=0 else (X+gap*(1 if X>0 else -1));x,y=OP(X2,0,d);k=600/d*s/170;w=t*6+p;f=bl(f,spr(i,int((t*3.2+p)%2),up),x+(10*s_(w) if not up else 0)*k,y-abs(s_(w))*26*k*(not up),k,.10*s_(w)*(not up),mx(1.,.60,min(1,(d-3)/22)),1 if p>3 else -1)
    return f
def k1(t):                                                          # улица, толпа, вертолёт улетает
    f=ul(t);f,_=heli(f,mx(1120,1010,t/1.4),mx(330,250,t/1.4)+8*s_(t*3),.30,-.05,t,1.2);f=crowd(f,t,9.5-.5*t);return cz(f,mx(1.0,1.10,t/1.4),960,560)*ss(t,0,.12)
def tr(t,z=1.5,cx=960,cy=560,s=5,cr=8.,li=1.,**k): f=ul(t,li,sm=0,**k);f=crowd(f,t,cr,24,34) if cr else f;return soft(cz(f,z,cx,cy),s)
def k2(t): u=t-1.4;f=tr(t);f=BA(f,'jp',tk(A(CALM,U=.18,D=.15,by=-.24,bt=.12,px=.5*(t<1.7)),108,t,.0,.24),t,960,1012,288,LU);return cz(f,mx(1.03,1.12,u/1.8),960,590)
def k3(t):                                                          # «Он улетает без нас!»
    u=t-3.1;f=soft(cz(ul(t),1.3,960,430),3);f,_=heli(f,mx(1330,1480,u/2.6),mx(330,190,u/2.6),mx(.62,.46,u/2.6),-.08,t,1.2);f=BA(f,'us',tk(A(AAA,U=.29,D=.25,by=-.44,bt=.0,yaw=.28,px=.75,py=-.75),109,t,.06,.46),t,640,1012,280,LU,h=14*abs(s_(t*10)),hands=[(1.15,-.75+.12*s_(t*15),.5,1.05,-1),(-1.05,-.5+.12*s_(t*15),-.6,1.,1)]);return cz(f,mx(1.02,1.07,u/2.6),960,560)
def k4(t):                                                          # окружают
    u=t-5.7;f=ul(t);f=crowd(f,t,mx(7.6,5.2,u/1.8),24)
    for n,X,Y,r,s in(('jp',760,905,135,-1),('ca',1170,905,132,1),('us',960,965,150,0)): f=BA(f,n,A(AAA if n!='jp' else ANG,yaw=.4*s+.3*s_(t*4)*(s==0),px=.9*s+.8*s_(t*4)*(s==0),cl=.12),t,X,Y,r,LU,h=5*abs(s_(t*11+X)))
    for j,(i,X) in enumerate(((0,-250),(3,2170))): q=ss(u,.1,1.8);f=bl(f,spr(i,int(t*3)%2),X+(420 if X<0 else -420)*q,1120-14*abs(s_(t*7+j)),1.7,.08*s_(t*7+j),.9,1 if j else -1)
    return cz(f,mx(1.0,1.14,u/1.9),960,mx(570,640,u/1.9),3*nz(t*3,1),3*nz(t*3,4))
def shop(c):                                                         # пульт салютов
    c.rectangle(1170,250,600,640);c.set_source_rgb(.62,.07,.07);c.fill_preserve();c.set_source_rgb(.10,.02,.03);c.set_line_width(14);c.stroke();c.rectangle(1170,250,600,130);c.set_source_rgb(.16,.03,.06);c.fill_preserve();c.stroke();c.select_font_face('Anton');c.set_font_size(92);c.set_source_rgb(1,.82,.25);c.move_to(1215,350);c.show_text('FIREWORKS');c.new_path()
CB=[(.95,.2,.15),(1,.75,.1),(.2,.75,.3),(.2,.5,1),(.8,.3,.9)]
def knop(c,t,on=0.):
    for j in range(20): x,y=1235+(j%5)*118,455+(j//5)*112;l=on and s_(t*31+j*2.3)>-.2;c.arc(x,y+(7 if l else 0),41,0,7);cl=CB[(j*3+j//5)%5];c.set_source_rgb(*[min(1,v*(1.25 if l else .62)) for v in cl]);c.fill_preserve();c.set_source_rgb(.12,.02,.03);c.set_line_width(8);c.stroke();l and (c.arc(x,y,60,0,7),c.set_source_rgba(*cl,.25),c.fill())
def k5(t):                                                          # «Канада. Нажми что-нибудь.»
    u=t-7.6;f=tr(t,1.5,1100,560);f=BA(f,'ca',A(WORRY,yaw=-.30,px=-.8,U=.25),t,1500,1000,225,LU);f=BA(f,'us',tk(A(CALM,U=.21,D=.17,by=-.30,bt=.02,yaw=.28,px=.8),110,t,.0,.26),t,760,1012,285,LU,hands=[(-1.0,.3,-.2,1.,1)]);return cz(f,mx(1.03,1.11,u/2.3),1000,590)
def k6(t):                                                          # «Правда? А что?»
    u=t-9.9;f=over(tr(t,1.5,1250,560),shop);f=over(f,lambda c:knop(c,t));q=ss(t,10.15,10.4);f=BA(f,'ca',tk(A(GRIN,U=mx(.24,.31,q),D=mx(.2,.25,q),ps=.13,by=-.50,bt=-.12,yaw=.12,px=.7*(s_(t*4)>0),mw=.26),111,t,.02,.32),t,700,1012,282,LU,h=16*abs(s_(t*9))*q,hands=[(1.05,-.35,.5,1.,-1),(-1.05,-.35,-.5,1.,1)]);f=over(f,lambda c:[(c.save(),c.translate(700+sg*88+10,1012-300-40),c.rotate(t*2),[(c.line_to(17*(1 if j%2 else .4)*math.cos(j*.785),17*(1 if j%2 else .4)*s_(j*.785))) for j in range(8)],c.close_path(),c.restore(),c.set_source_rgba(1,1,1,.9*q),c.fill()) for sg in(-1,1)]);return cz(f,mx(1.02,1.09,u/2.2),1000,580)
def k7(t): u=t-12.1;f=tr(t,1.5,900,560);f=BA(f,'us',tk(A(AAA,U=.30,D=.26,by=-.40,bt=.14,yaw=.22,px=.6,mw=.32),112,t,.08,.50),t,960,1012,292,LU,h=10*abs(s_(t*13)),rot=.03*s_(t*17));return cz(f,mx(1.10,1.24,ss(u,.1,.3)),960,600,7*nz(t*4,1),7*nz(t*4,4))
def k8(t):                                                          # лупит по всем кнопкам
    u=t-13.1;f=over(tr(t,1.5,1250,560),shop);f=over(f,lambda c:knop(c,t,1));x=720;f=BA(f,'ca',A(GRIN,U=.28,D=.2,by=-.44,yaw=.30,px=.85,cl=.36,mw=.30),t,x,1012,275,LU,h=18*abs(s_(t*14)),rot=.05*s_(t*14))
    for sg in(0,1): j=int(t*9+sg*.5)*7%20;f=KL(f,1235+(j%5)*118,455+(j//5)*112+60*abs(s_(t*28+sg*1.57)),.95,-.3+.6*sg,-1,None,LU)
    return cz(f,1.04+.04*u,1040,580,4*nz(t*4,1),4*nz(t*4,4))
FWC=((1,.35,.2),(1,.85,.25),(.35,1,.45),(.4,.7,1),(.95,.45,1),(1,1,.9))
FW=[(_t.uniform(200,1720),_t.uniform(90,480),_t.uniform(.7,1.3),int(_t.integers(0,6)),_t.uniform(-.1,.1)) for _ in range(40)]
def salut(f,t,t0,rate=6.,al=1.,sy=1.):                               # разрывы салюта, начиная с t0
    s=np.zeros((H,W,3),np.uint8);any_=0
    for j,(x,y,k,ci,o) in enumerate(FW):
        for rep in(0,1,2):
            d=t-t0-j/rate-rep*40/rate-o
            if not -.35<d<1.3: continue
            any_=1;cl=FWC[ci]
            if d<0: q=(d+.35)/.35;cv2.line(s,(int(x*16),int((1000-(1000-y*sy)*q)*16)),(int(x*16),int((1000-(1000-y*sy)*max(0,q-.12))*16)),(255,220,150),4,cv2.LINE_AA,4);continue
            R=340*k*(1-math.exp(-d*3.2));fa=max(0,1-d/1.3)
            for m in range(34): a=m*.1848+j;r_=R*(1 if m%2 else .62);X=x+math.cos(a)*r_;Y=y*sy+s_(a)*r_*.92+90*d*d;X2=x+math.cos(a)*r_*mx(.35,.86,min(1,d*1.4));Y2=y*sy+s_(a)*r_*.92*mx(.35,.86,min(1,d*1.4))+75*d*d;c_=tuple(int(255*v*fa) for v in cl);cv2.line(s,(int(X*16),int(Y*16)),(int(X2*16),int(Y2*16)),c_,max(1,int(6*k*fa+1)),cv2.LINE_AA,4);cv2.circle(s,(int(X*16),int(Y*16)),int((7*k*fa+1)*16),tuple(int(min(255,120+255*v)*fa) for v in cl),-1,cv2.LINE_AA,4)
    if not any_: return f
    g=cv2.GaussianBlur(cv2.resize(s,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9);return f+(s.astype(np.float32)+cv2.resize(g,(W,H)).astype(np.float32)*1.5)*al
def fwc(t): return FWC[int(t*4.5)%6]
def k9(t):                                                          # небо взрывается, все смотрят вверх
    u=t-14.6;up=int(u>.75);f=ul(t,1.05,.8*ss(u,.1,.3),fwc(t));f0=f;f=salut(f,t,14.35,8);f=crowd(f,t,7.2,26,60,up);f=f*(1+.10*np.array(fwc(t)));return cz(f,mx(1.12,1.0,ss(u,0,1.7)),960,mx(620,540,ss(u,0,1.7)),*shk(t,14.75,12))
def k10(t):                                                         # «Простите, люди!»
    u=t-16.3;f=soft(cz(salut(ul(t,1.05,.7,fwc(t),sm=0),t,14.35,8,1.,1.),1.3,960,420),3);f=BA(f,'ca',tk(A(GRIN,U=.27,D=.2,by=-.46,bt=-.14,px=.3*s_(t*3),py=-.2,mw=.30),113,t,.05,.42),t,960,1012,285,LU,h=8*abs(s_(t*8)),hands=[(-1.1,-.45+.12*s_(t*11),-.6,1.,1),(1.1,-.45-.12*s_(t*11),.6,1.,-1)]);f=f*(1+.10*np.array(fwc(t)));return cz(f,mx(1.03,1.10,u/1.9),960,590)
def k11(t):                                                         # заражённые любуются
    u=t-18.2;f=soft(cz(salut(ul(t,1.05,.7,fwc(t),sm=0),t,14.35,8),1.3,960,420),3)
    for j,(i,x,y,k) in enumerate(((1,330,1010,1.35),(4,1600,1010,1.35),(2,1290,1060,1.6),(3,640,1060,1.6),(0,960,1120,1.95))): f=bl(f,spr(i,0,1),x,y+6*s_(t*2+j),k,.03*s_(t*1.7+j),1.02)
    f=f*(.92+.22*np.array(fwc(t)));return cz(f,mx(1.02,1.10,u/2.4),960,mx(600,560,u/2.4))
def k12(t): u=t-20.6;f=soft(cz(salut(ul(t,1.05,.6,fwc(t),sm=0),t,14.35,6),1.4,1100,460),4);f=BA(f,'us',A(WORRY,yaw=.26,px=.8),t,330,990,215,LU);f=BA(f,'ca',A(WORRY,yaw=-.26,px=-.8),t,1590,990,215,LU);f=BA(f,'jp',tk(A(CALM,U=.19,D=.16,by=-.25,bt=.12,py=-.35),114,t,.0,.26),t,960,1012,280,LU);f=over(f,lambda c:mech(c,1310,860,1.15,.25));f=KL(f,1310,880,1.0,.2,-1,None,LU);return cz(f,mx(1.03,1.12,u/1.6),960,590)
def rope(c,P,sag=0.,w=9):
    c.move_to(*P[0]);a,b=np.array(P[0]),np.array(P[1]);m=(a+b)/2+np.array([0,sag]);c.curve_to(*(a*.5+m*.5),*(b*.5+m*.5),*b);c.set_line_cap(1);c.set_source_rgb(.08,.07,.08);c.set_line_width(w+6);c.stroke_preserve();c.set_source_rgb(.82,.70,.46);c.set_line_width(w);c.stroke()
def k13(t):                                                         # бросок меча с тросом
    u=t-22.1;f=ul(t,1.05,.5,fwc(t));f=salut(f,t,14.35,5,.8);f=crowd(f,t,8.,24,46,1);hx,hy=1300+10*s_(t*2),250+8*s_(t*3);f,_=heli(f,hx,hy,.58,-.04,t,1.2);sk=(hx-30,hy+295*.58);th=ss(u,.55,1.05);x,y,r=620,1000,190;p0=(x+1.1*r,y-1.3*r);tip=(mx(p0[0],sk[0],th),mx(p0[1],sk[1],th)-120*s_(th*math.pi));
    if u>.55: f=over(f,lambda c:rope(c,(p0,tip),160*(1-ss(u,1.05,1.3)),7))
    f=over(f,lambda c:mech(c,*(tip if u>.55 else (p0[0]+30*ss(u,0,.4)*-3,p0[1])),.55,mx(-1.2,.9,ss(u,.3,.6))+(7*th if th<1 else 0)+(1.57-.9)*(th>=1)))
    f=BA(f,'us',A(AAA,yaw=.3,px=.7,py=-.8,cl=.1),t,330,1015,165,LU);f=BA(f,'ca',A(AAA,yaw=.1,px=.5,py=-.8,cl=.1),t,930,1015,160,LU);f=BA(f,'jp',A(ANG,yaw=.32,px=.8,py=-.7,cl=.12),t,x,y,r,LU,rot=mx(-.15,.15,ss(u,.4,.65)));f=KL(f,*p0,.66,.3,-1,None,LU);return cz(f,mx(1.0,1.08,u/1.9),mx(960,1010,u/1.9),540,*shk(t,23.15,10))
def k14(t):                                                         # полетели на тросе
    u=t-24.0;q=ss(u,.1,2.6);f=ul(t,1.05,.4,fwc(t));f=salut(f,t,14.35,5,.7);f=crowd(f,t,6.6,24,50,1);f=cz(f,mx(1.12,1.0,q),960,mx(640,480,q));sw=.16*s_(u*2.4+.4);hx,hy=960+30*s_(t*1.3),mx(210,130,q);f,_=heli(f,hx,hy,.66,-.05+.02*s_(t*2),t,1.2);ax,ay=hx-30,hy+195;Ls=mx(560,330,q)*1.0;P=lambda s:(ax+s_(sw)*Ls*s,ay+math.cos(sw)*Ls*s);f=over(f,lambda c:rope(c,((ax,ay),P(1.35)),0,8))
    for n,s,sg,r in(('ca',1.32,1,92),('us',.98,-1,96),('jp',.62,1,90)): X,Y=P(s);f=BA(f,n,A(AAA,U=.30,cl=.3 if n!='jp' else .06,yaw=-.2*sg,px=-.4*sg,py=.6),t,X+sg*r*.85,Y+r*.9,r,LU,sh=0,rot=-sw+.10*s_(t*5+s*4),hands=[(sg*1.0,.2,.5*sg,.9,-sg)]);f=KL(f,X,Y-r*.35,.36,.3*sg,sg,None,LU)
    return cz(f,1.02,960,540)
def k15(t):                                                         # пилот — Новая Зеландия
    u=t-27.0;f=nebo(t);f=soft(cz(salut(f,t,14.35,4,.7),1.2,960,420),4)
    def cab(c):
        c.set_fill_rule(1);c.rectangle(-10,-10,1940,1100);c.move_to(150,880);c.line_to(260,150);c.curve_to(600,70,1320,70,1660,150);c.line_to(1770,880);c.close_path();c.set_source_rgb(.10,.13,.10);c.fill_preserve();c.set_source_rgb(.03,.04,.04);c.set_line_width(14);c.stroke();c.set_fill_rule(0);c.rectangle(930,80,46,800);c.set_source_rgb(.10,.13,.10);c.fill_preserve();c.set_source_rgb(.03,.04,.04);c.set_line_width(8);c.stroke();c.rectangle(0,870,1920,220);c.set_source_rgb(.12,.14,.15);c.fill()
        for j in range(8): X=140+j*235;c.arc(X,975,70,0,7);c.set_source_rgb(.03,.04,.05);c.fill_preserve();c.set_source_rgb(.45,.48,.50);c.set_line_width(8);c.stroke();a=-2.4+1.6*(.5+.5*s_(t*1.3+j));c.move_to(X,975);c.line_to(X+54*math.cos(a),975+54*s_(a));c.set_source_rgb(1,.45,.12) if j%2 else c.set_source_rgb(.4,1,.5);c.set_line_width(7);c.stroke()
    f=over(f,cab);f=BA(f,'nz',tk(blink(A(GRIN,U=.22,D=.16,by=-.40,mw=.30,yaw=.12*s_(t*2),px=.2*s_(t*2)),t,.2),115,t,.03,.36),t,900,1030+4*s_(t*9),285,LU,rot=.03*s_(t*3),hands=[(1.12,-.35+.06*s_(t*7),.4,1.,-1)]);return cz(f,mx(1.02,1.10,u/4),940,590,3*nz(t*1.3,1),3*nz(t*1.3,4))*(1-ss(t,30.75,31.0))
T11_=31.0;C11=(1.4,3.1,5.7,7.6,9.9,12.1,13.1,14.6,16.3,18.2,20.6,22.1,24.0,27.0,99);F11=(k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14,k15)
def scene(t):
    for e,fn in zip(C11,F11):
        if t<e: return hudL(np.asarray(fn(t),np.float32),L0-t,3)
if __name__=='__main__': glav(scene,T11_,.4)
