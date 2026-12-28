# odet.py — крупное лицо + живая одежда (пружины). odet(bg,имя,лицо,кадр,X,Y,r,h,sq,rot,S) — S из sim()
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film as F
from film import *
FS=1.24                                                           # лицо крупнее
_m,_p,_f=Face.m,Face.pen,Face.fill
FY=[.0]
def m(s,x,y,p=.5): return _m(s,x*FS,y*FS+FY[0],p)
Face.m=m; Face.pen=lambda s,L,P,w=.014,col=INK,br=PEN,k=.6,**kw:_p(s,L,P,w*FS,col,br,k,**kw)
_st=Layer.stroke
def fill(s,L,Q,col,w=.02,lock=False):
    f=lambda name,c,sz,P,**kw:_st(L,name,c,sz*FS,P,**kw)
    L.stroke=f;_f(s,L,Q,col,w,lock);del L.stroke
Face.fill=fill
OD={k:np.array(Image.open(A2+f'od_{k}.png')).astype(np.float32)/255 for k in('hat','star','pero0','pero1','pero2','puchok','konec0','konec1','uzel','hvat','tirol','perko0','perko1','kolpak','usy','gaucho','kudri','montera','beret','medved','blangkon','bambuk','vyazanka','shlem','krylo','boroda','usy2','gor','lapa','telo','chashka','btelo','bgol','bnoga','bhvost','muleta','viking','lyzhi','venec','papaha','hvz','hvp')}
for k in OD:OD[k][...,:3]*=OD[k][...,3:]
def bend(im,ax,ay,vert,k,wob=0.,ph=0.):                           # изгиб от корня: k — увод кончика в точках
    if abs(k)<.6 and abs(wob)<.6: return im,0
    pad=int(abs(k)+abs(wob))+4;h,w=im.shape[:2]
    if vert:
        yy,xx=np.mgrid[0:h,0:w+2*pad].astype(np.float32);u=np.clip((ay-yy)/max(1,ay),0,1);mx=xx-pad-(k*u*u+wob*np.sin(u*4.2-ph)*u);my=yy+.18*abs(k)*u*u-.0*u;return cv2.remap(im,mx,my,cv2.INTER_LINEAR),(pad,0)
    yy,xx=np.mgrid[0:h+2*pad,0:w].astype(np.float32);u=np.clip((xx-ax)/max(1,w-ax),0,1);my=yy-pad-(k*u*u+wob*np.sin(u*5.5-ph)*u);return cv2.remap(im,xx,my,cv2.INTER_LINEAR),(0,pad)
def sim(pos,n,T,wind=lambda t:0.,off=None,cap=1.1,gh=6.2):
    """pos(t) → x,h (в радиусах), угол, поворот; считает отставание одежды. Возвращает S(t)"""
    dt=1/240.;N_=int(T/dt)+2;q=np.array([pos(i*dt) for i in range(N_)],float);v=np.gradient(q[:,0:2],dt,axis=0);k_=np.ones(9)/9;v=np.c_[[np.convolve(v[:,j],k_,'same') for j in(0,1)]].T;a=np.gradient(v,dt,axis=0);a=np.clip(np.c_[[np.convolve(a[:,j],k_,'same') for j in(0,1)]].T,-60,60);w=np.gradient(q[:,2],dt);yw=np.gradient(q[:,3],dt)
    P=dict(hat=(150,9),hatb=(210,8),p0=(95,5.),p1=(118,5.5),p2=(140,6),p3=(108,5),p4=(88,4.6),p5=(126,5.4),p6=(100,5),puch=(170,7),k0=(46,4.2),k1=(38,3.6));O={};
    for name,(K_,D) in P.items():
        x=u=0.;o=np.zeros(N_);g=.030 if name[0]=='p' else .017 if name[0]=='h' else .05
        for i in range(N_):
            t=i*dt;f=-g*a[i,0]*9-.55*v[i,0]*(3. if name[0]=='k' else 1.)-w[i]*2.2-yw[i]*1.6+wind(t)*(1+.35*math.sin(t*17+len(name)+K_))*(1.6 if name[0] in'pk' else .5);u+=(K_*(-x)*.45+f*6-D*u)*dt;x+=u*dt;o[i]=x
        O[name]=o
    y=u=0.;L=np.zeros(N_);R_=np.zeros(N_);r_=0.;ur=0.               # цилиндр подлетает над головой
    for i in range(N_):
        gr=-gh-a[i,1]*1.0+(0 if off is None else off(i*dt));u+=gr*dt;y+=u*dt
        if y<0: y=0;u=-u*.28 if u<-1.2 else 0
        y=min(y,cap);u=min(u,0) if y>=cap else u;L[i]=y;ur+=(-90*r_*(1 if y<.05 else .15)-6*ur+(3.*u*(y>.05)*math.sin(i*dt*3+1)))*dt;r_+=ur*dt;R_[i]=r_
    O['up']=L;O['ur']=R_;O['wy']=np.interp(np.arange(N_),np.arange(N_),v[:,1])
    return lambda t:{k:o[min(N_-1,max(0,int(t/dt)))] for k,o in O.items()}
def rot3(p,y,pi,r):
    x,Y,z=p;c,n=math.cos(pi),math.sin(pi);Y,z=Y*c+z*n,-Y*n+z*c;c,n=math.cos(y),math.sin(y);x,z=x*c+z*n,-x*n+z*c;c,n=math.cos(r),math.sin(r);return x*c-Y*n,x*n+Y*c,z
HAT=dict(us=('hat',280,400,.95,-.74),de=('tirol',300,318,.86,-.70),it=('kolpak',260,362,.86,-.72),uy=('gaucho',300,268,.90,-.68),ar=('kudri',340,262,.90,-.80),es=('montera',270,278,.92,-.66),fr=('beret',300,272,.92,-.70),en=('medved',230,470,.80,-.68),id=('blangkon',270,268,.92,-.68),tw=('bambuk',310,262,.88,-.66),ca=('vyazanka',240,316,.92,-.64),pl=('shlem',240,262,.94,-.66),isl=('viking',300,270,.90,-.66),at=('lyzhi',240,310,.92,-.62),zw=('venec',300,290,.92,-.66),ge=('papaha',270,276,.90,-.66))
def odet(bg,n,g,fr,X,Y,r,h=0,sq=0.,rot=0.,S=None,dark=0.,shade=.55,hand=0.):
    g=dict(g);S=S or {k:0. for k in('hat','hatb','p0','p1','p2','p3','p4','p5','p6','puch','k0','k1','up','ur','wy')}
    yw,pi,ro=g.get('yaw',0),g.get('pitch',.02),g.get('roll',0);wy=1-sq;wx=1/max(.45,wy)**.6;k=r/280.;c,s=math.cos(rot),math.sin(rot);A=np.array([[k*wx,0],[0,k*wy]])@np.array([[c,-s],[s,c]]);O=np.array([X,Y-h-r*wy]);t=fr/FPS
    if shade: bg=soft(bg,X,Y-r*.02,r*.92*wx*(1-cl(h/(r*9),0,.6)),r*.17,shade*(1-cl(h/(r*7),0,.8)));shade=0
    def put(bg,im,ax,ay,p,ang,sx=1.,sy=1.,dk=0.):                 # p — точка корня в радиусах; ang — поворот
        c_,s_=math.cos(ang),math.sin(ang);B=A@np.array([[c_,-s_],[s_,c_]])@np.diag([sx,sy]);q=O+A@(np.array(p[:2])*280);return paste(bg,im,np.c_[B,q-B@[ax,ay]],dark=max(dark,dk))
    back=[];front=[]
    if n=='br':
        for i,(a,co,L_) in enumerate(((-1.02,2,.80),(1.02,2,.80),(-.70,1,.95),(.70,1,.95),(-.36,0,1.06),(.36,0,1.06),(0,1,1.18))):
            kk=S['p%d'%i];p=rot3((math.sin(a)*.62,-.78+.10*abs(a),-.12),yw,pi,ro);cs=math.cos(yw);ang=a*(cs if abs(cs)>.25 else .25)+ro+kk*.52+.03*math.sin(t*2.1+i*1.7);im,o=bend(OD[f'pero{co}'],70,330,1,cl(kk*135,-150,150),5+10*min(1,abs(kk)),t*9+i)
            back.append((im,70+(o[0] if o else 0),330,p,ang,.86,L_*(1-.06*cl(S['wy'],-3,3)),.12 if i<4 else 0))
    if n=='pl':                                                     # гусарские крылья за спиной
        for sd,kk in((-1,S['p1']),(1,S['p2'])):
            p=rot3((sd*.52,-.10,-.30),yw,pi,ro);im,o=bend(OD['krylo'],60,420,1,cl(-kk*sd*60,-70,70),4,t*5+sd);px=60+(o[0] if o else 0);back.append((im,px,420,p,ro+sd*(.10+.05*math.sin(t*2.3+sd))+kk*.22,sd*.98,.98*(1-.05*cl(S['wy'],-3,3)),.04))
    if n=='jp':
        p=rot3((0,-.90,-.16),yw,pi,ro);im,o=bend(OD['puchok'],90,190,1,cl(S['puch']*60,-60,60));back.append((im,90+(o[0] if o else 0),190,p,ro+S['puch']*.30,.98,.98*(1-.07*cl(S['wy'],-3,3)),0))
        kn=rot3((.66*g.pop('kn',1),-.80,-.30),yw,pi,ro);dst=back if kn[2]<.12 else front
        for j,base in((1,.62),(0,.18)):
            kk=S[f'k{j}'];sd=1 if kn[0]>=-.15 else -1;lie=cl(-kk*sd,-1.3,1.5);an=(base+.55-.95*max(0,-lie*-1)*0);drop=1.05*math.exp(-abs(kk)*1.6);ang=(base*.6+drop+.10*math.sin(t*3+j*2)-.10*cl(S['wy'],-4,4)*-1);w_=cl(kk,-2,2)
            dirn=1 if (w_ if abs(w_)>.25 else kn[0])>=0 else -1;im,o=bend(OD[f'konec{j}'],10,45,0,0,10+16*min(1.5,abs(kk)),t*(9+9*min(1.4,abs(kk)))+j*1.3);im2=im if dirn>0 else im
            back.append((im2,10,45+(o[1] if o else 0),kn,ang if dirn>0 else math.pi-ang,.80,.80*(1 if dirn>0 else -1),0)) if dst is back else front.append((im2,10,45+(o[1] if o else 0),kn,ang if dirn>0 else math.pi-ang,.80,.80*(1 if dirn>0 else -1),0))
        (back if dst is back else front).append((OD['uzel'],45,40,kn,ro,.95,.95,0))
    for a in back: bg=put(bg,*a[:7],dk=a[7])
    FY[0]=.05 if n in HAT else .04;g['by']=g.get('by',-.33)*(.84 if n!='us' else .92)
    if g.get('cl',0)-g.get('cu',0)<.05: g['mw']=g.get('mw',.15)*1.3
    im,R_,S_=sprite(n,g,fr,r>300);kb=280./R_;B=A*kb;bg=paste(bg,im,np.c_[B,O-B@[S_/2,S_/2]],dark=dark)
    for a in front: bg=put(bg,*a[:7],dk=a[7])
    if g.get('sed',0)>.02:                                          # седая борода и усы
        q_=g['sed'];m_=rot3((0,.30,.93),yw,pi,ro);im,o=bend(OD['boroda'][::-1],220,560,1,cl(S['hatb']*40,-60,60));im=im[::-1];px=220+(o[0] if o else 0);bg=put(bg,im,px,40,m_,ro+S['hat']*.10+.03*math.sin(t*2),1.05*q_,1.05*q_);m_=rot3((0,.20,.97),yw,pi,ro);bg=put(bg,OD['usy2'],150,50,m_,ro+S['hat']*.05,1.1*q_,1.1*q_)
    if n in('it','ge'):                                                    # усы сидят на лице и поворачиваются вместе с ним
        m_=rot3((0,.17,.97),yw,pi,ro)
        if m_[2]>.12: bg=put(bg,OD['usy'],150,50,m_,ro+S['hat']*.05+.02*math.sin(t*3),.98*max(.2,math.cos(yw)),.98)
    if n in HAT and not g.get('nohat'):
        up=S['up'];hk,hax,hay,hs,hy=HAT[n];b=rot3((0,hy,.10),yw*.0,pi,ro);b=(b[0]+S['hat']*.05,b[1]-up,b[2]);ang=ro+S['hat']*.20+S['ur']*.5
        if up<.35:                                                 # тень полей на лбу
            sh=np.zeros((200,480,4),np.float32);cv2.ellipse(sh,(240,70),(205,58),0,0,360,(0,0,0,.40*(1-up/.35)),-1);sh=cv2.GaussianBlur(sh,(0,0),11);q=rot3((0,-.74,.1),0,pi,ro);bg=put(bg,sh,240,70,(q[0],q[1]+.09),ro)
        if n=='de':
            for j,(xx_,a0) in enumerate(((128,.42),(150,.78))):    # перья за лентой
                q=np.array([xx_,-40])*hs;c_,s_=math.cos(ang),math.sin(ang);i2,o2=bend(OD[f'perko{j}'],50,250,1,cl(S['p%d'%j]*70,-80,80),4,t*8+j);bg=put(bg,i2,50+(o2[0] if o2 else 0),250,(b[0]+(q[0]*c_-q[1]*s_)/280,b[1]+(q[0]*s_+q[1]*c_)/280),ang+a0+S['p%d'%j]*.4,.95,.95)
        im,o=bend(OD[hk],hax,hay,1,cl(S['hatb']*42,-90,90));px=o[0] if o else 0
        bg=put(bg,im,hax+px,hay,b,ang,hs,hs*(1-.05*cl(S['wy'],-4,4)))
        for l0 in((-1.05,0,1.05,2.1,3.14,4.2) if n=='us' else ()):                      # звёзды на ленте крутятся вместе с головой
            lo=l0+yw;z=math.cos(lo)
            if z>.12:
                off=np.array([143*math.sin(lo),-47+26*z-26])*.95;c_,s_=math.cos(ang),math.sin(ang);q=(b[0]+(off[0]*c_-off[1]*s_)/280,b[1]+(off[0]*s_+off[1]*c_)/280);bg=put(bg,OD['star'],50,52,q,ang,.80*z,.80)
        if hand>.02:                                              # ладошка держит поля
            e=ease(hand);off=np.array([190,8])*.95;c_,s_=math.cos(ang),math.sin(ang);q=(b[0]+(off[0]*c_-off[1]*s_)/280+(1-e)*.7,b[1]+(off[0]*s_+off[1]*c_)/280+(1-e)*.75);bg=put(bg,OD['hvat'],100,126,q,.38+.05*math.sin(t*20)*e,.82*min(1,e*2),.82*min(1,e*2))
    return bg
