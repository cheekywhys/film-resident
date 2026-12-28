# sc2.py — сцена 2 «Высадка». sc2.py s лист.jpg t… | r от до папка(полный путь)
import sys;ARGU=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/home/claude/z')
from pr import *
import pr as P_,film as FM,core
os.chdir('/home/claude/z')
def paste5(bg,im,M,k=1.,dark=0.,al=1.):                             # как paste4, но холст любого размера
    h,w=im.shape[:2];Hh,Ww=bg.shape[:2];q=(np.array([(0,0),(w,0),(w,h),(0,h)],float)@M[:,:2].T)+M[:,2];x0,y0=np.maximum(np.floor(q.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+1,(Ww,Hh))
    if x1<=x0 or y1<=y0: return bg
    N=M.copy();N[:,2]-=(x0,y0);d=abs(M[0,0])+abs(M[0,1]);v=cv2.warpAffine(im,N.astype(np.float32),(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if d<.7 else cv2.INTER_LINEAR)*al;r=bg[y0:y1,x0:x1];a=v[...,3:];r*=1-a;r[...,:3]+=v[...,:3]*(1-dark);r[...,3:]+=a;return bg
P_.paste4=paste5;OQ.paste=paste5;OD['probka']=P_._n
core.SHEET['pl']=np.load('/home/claude/s2/pl.npy');FM.BR['pl']=FM.BR.get('pl',FM.BR['it']);KRY=np.load('/home/claude/s2/krylo.npy')
for n,(m,g_) in dict({'in':((1.35,1.12,.72),(1,.62,.12))},jp=((1.0,1.0,1.12),(1,.25,.3)),it=((.80,1.30,.80),(.45,1,.5)),pl=((1.25,.92,.92),(.95,.95,1))).items():
    OD['k_'+n]=tint(KA,m,g_);HAT[n]=('k_'+n,320,340,.93,-.56);GUN[n]=tint(AV,m);GK[n]=(1.,1.,1)
for k in('pavlin','puchok','konec0','konec1','uzel'): OD[k]=np.zeros_like(OD[k])
for n in('ru','fr'): GUN[n]=tint(AV,(.95,.95,.9));GK[n]=(1.,1.05,1)
CLK=KU
def LY(n,g,t,x,y,r,h=0.,sq=0.,rot=0.,gun=0,hands=(),cut=False,S=None,pre=None,post=None):
    """шар слоем в своём окошке → (слой, x0, y0). hands (u,v,угол,размер,отраж)"""
    m=int(r*2.35);x0,y0=int(x)-m,int(y-h-r)-m;Lx,Ly=x-x0,y-y0;b=np.zeros((2*m,2*m,4),np.float32)
    if n=='pl':
        for sg in(-1,1): k=r/280*.98;a=rot+sg*(.12+.05*s_(t*2.3+sg));c,s=math.cos(a)*k,s_(a)*k;M=np.array([[c*sg,-s],[s*sg,c]]);b=paste5(b,KRY,np.c_[M,np.array([Lx+sg*.50*r,Ly-h-r*.92])-M@np.array([60,420.])])
    if n=='jp':
        def kat(c): c.translate(Lx,Ly-h-r);c.rotate(rot+.62);c.rectangle(-.055*r,-1.98*r,.11*r,.98*r);c.set_source_rgb(.13,.11,.17);c.fill_preserve();c.set_source_rgb(.03,.02,.05);c.set_line_width(.025*r);c.stroke();[(c.move_to(-.05*r,(-1.92+j*.16)*r),c.line_to(.05*r,(-1.85+j*.16)*r),c.set_source_rgb(.85,.83,.78),c.set_line_width(.03*r),c.stroke()) for j in range(4)];c.rectangle(-.14*r,-1.02*r,.28*r,.07*r);c.set_source_rgb(.90,.68,.22);c.fill_preserve();c.set_source_rgb(.2,.1,.02);c.set_line_width(.02*r);c.stroke()
        b=cai(b,kat)
    if pre: b=cai(b,lambda c:pre(c,Lx,Ly-h,r))
    b=hero(n,g,t,Lx,Ly,r,h=h,sq=sq,rot=rot,gun=gun,cut=cut,b=b,S=S or ST(t,1.))
    if post: b=cai(b,lambda c:post(c,Lx,Ly-h,r))
    for q in hands:
        u,v,an,k,fl=q[:5];cR,sR=math.cos(rot),s_(rot);X,Y=Lx+(u*cR-v*sR)*r,Ly-h-r*(1-sq)+(u*sR+v*cR)*r;b=put(b,KU,X,Y,r/300*k,an+rot,None,fl)
    return b,x0,y0
def cai(b,fn):
    h,w=b.shape[:2];sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(sf);fn(c);q=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)[...,[2,1,0,3]].astype(np.float32)/255;return (b*(1-q[...,3:])+q).astype(np.float32)
def PUT(f,l,rim=(90,130,150),rk=.8,off=None,tn=(1,1,1),dk=1.,r=200):
    b,x0,y0=l;Hh,Ww=f.shape[:2];a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(b.shape[1],Ww-x0),min(b.shape[0],Hh-y0)
    if a1<=a0 or b1<=b0: return f
    b=b[b0:b1,a0:a1];off=off or max(3,int(r*.045));a=b[...,3];up=cv2.GaussianBlur(np.roll(a,off,0),(0,0),off*.6);ri=(np.clip(a-up,0,1)*a)[...,None];q=f[y0+b0:y0+b1,x0+a0:x0+a1];q*=1-b[...,3:];q+=b[...,:3]*np.array(tn,np.float32)*(255*dk)+ri*np.array(rim,np.float32)*rk;return f
def REF(f,l,gy,k=.2):
    b,x0,y0=l;g0=int(gy)+1;h=min(150,H-g0,int(gy)-y0)
    if h<6: return f
    r=np.zeros((h,b.shape[1],4),np.float32);ys=2*gy-np.arange(g0,g0+h)-y0;ys=ys.astype(int);ok=(ys>=0)&(ys<b.shape[0]);r[ok]=b[ys[ok]];r=cv2.GaussianBlur(r,(0,0),4,sigmaY=8);a0,a1=max(0,-x0),min(b.shape[1],W-x0)
    if a1<=a0: return f
    fd=(k*np.clip(1-np.arange(h)/float(h),0,1))[:,None,None].astype(np.float32);r=r[:,a0:a1];q=f[g0:g0+h,x0+a0:x0+a1];q*=1-r[...,3:]*fd;q+=r[...,:3]*255*fd;return f
AT={19:5.95,20:8.95,21:14.85,22:17.35,23:19.95,24:23.15,25:29.6,26:37.7,27:43.55,28:46.6,29:48.65}
V.clear()
for l in json.load(open('/home/claude/s1/v/lines.json',encoding='utf8'))['lines']:
    if l['ch']!=2: continue
    w_=wave.open('/home/claude/s1/v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));V[l['n']]=np.clip(np.convolve(e_,[.25,.5,.25],'same')/(np.percentile(e_,92)+1e-6),0,1)
P_.AT=AT
ld_=lambda n,p:np.array(Image.open('/home/claude/z/re/'+n if os.path.exists('/home/claude/z/re/'+n) else '/home/claude/s2/'+p).convert('RGBA')).astype(np.float32)
def pl(n,p): a=ld_(n,p);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA if a.shape[1]>W else cv2.INTER_CUBIC);return a
GOR,VER,SAL,SHA,VHO=[pl(f's2_{q}.png',f'p_{q}.png') for q in('gorod','vert','salon','shahta','vhod')];SAL,SHA,VHO=SAL[...,:3],SHA[...,:3],VHO[...,:3]
cz=lambda f,z,cx,cy,dx=0.,dy=0.:(lambda hw,hh:cv2.warpAffine(f,np.float32([[z,0,960-min(max(cx+dx,hw),W-hw)*z],[0,z,540-min(max(cy+dy,hh),H-hh)*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))(960/z,540/z)
soft=lambda f,s:cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//3,H//3),interpolation=cv2.INTER_AREA),(0,0),s/3),(W,H))
over=lambda f,fn:(lambda B:(B.draw(fn),f*(1-B.B[...,3:])+B.B[...,:3]*255)[1])(Buf((1,0,0)))
shk=lambda t,t0,a,k=7:(lambda d:(a*math.exp(-d*k)*s_(d*90),a*math.exp(-d*k)*s_(d*113+1)) if d>0 else (0,0))(t-t0)
def utka(a,x,y,k,dk=.9,fl=1):                                        # жёлтая резиновая уточка в фоне (спрятана по одной в сцене)
    def fn(c):
        c.save();c.translate(x,y);c.scale(k*fl,k);c.set_line_join(1);c.move_to(-88,-52);c.curve_to(-112,-20,-96,30,-52,40);c.line_to(46,40);c.curve_to(104,34,104,-36,66,-52);c.curve_to(40,-60,-20,-20,-88,-52);c.close_path();c.set_source_rgb(1,.80,.08);c.fill_preserve();c.set_source_rgb(.35,.20,.02);c.set_line_width(9);c.stroke();c.arc(48,-76,46,0,7);c.set_source_rgb(1,.84,.14);c.fill_preserve();c.set_source_rgb(.35,.20,.02);c.stroke();c.move_to(88,-88);c.curve_to(126,-92,130,-66,88,-60);c.close_path();c.set_source_rgb(1,.42,.05);c.fill_preserve();c.set_source_rgb(.35,.20,.02);c.stroke();c.arc(58,-90,8,0,7);c.set_source_rgb(.05,.04,.05);c.fill();c.arc(-14,2,34,.2,2.6);c.set_source_rgb(.85,.58,.02);c.set_line_width(8);c.stroke();c.restore()
    h,w=a.shape[:2];B=Buf((1,0,0));B.draw(fn);q=B.B[:h,:w];o=a.astype(np.float32).copy();o[...,:3]=o[...,:3]*(1-q[...,3:])+q[...,:3]*255*dk;return o
# ---------- часы и счётчик
T0=11.2                                                             # часы пошли на слове «fourteen»
def hud(f,t,n=12):
    if t<T0-.5: return f
    q=ss(t,T0-.5,T0-.15);left=max(0,14*60-max(0,t-T0));m,s=int(math.ceil(left))//60,int(math.ceil(left))%60;tx='%02d:%02d'%(m,s);pu=1+.22*max(0,1-abs(t-T0)/.18)
    def fn(c):
        c.select_font_face('Anton');y=mx(-90,34,q)
        def plate(x,w,h): c.new_path();c.move_to(x+14,y);c.line_to(x+w,y);c.line_to(x+w-14,y+h);c.line_to(x,y+h);c.close_path();c.set_source_rgba(.03,.03,.05,.74);c.fill_preserve();c.set_source_rgba(.95,.16,.10,.9);c.set_line_width(3);c.stroke()
        plate(1575,300,84);c.set_font_size(62*pu);e=c.text_extents('00:00');c.set_source_rgb(1,.22,.14) if left>60 else c.set_source_rgb(1,.9,.2)
        w0=30*pu
        for i,ch in enumerate(tx): ee=c.text_extents(ch);X=1668+(i-2)*0+[0,40,76,104,144][i]-22;c.move_to(X+(16-ee.width/2-ee.x_bearing),y+66);c.show_text(ch)
        c.new_path();c.arc(1612,y+42,17,0,7);c.set_source_rgb(1,.22,.14);c.set_line_width(5);c.stroke();a=-1.57+t*6.283;c.move_to(1612,y+42);c.line_to(1612+12*math.cos(a),y+42+12*s_(a));c.stroke()
        plate(45,262,84);c.set_font_size(46);c.set_source_rgb(.96,.96,.98);c.move_to(80,y+60);c.show_text('ALIVE');c.set_font_size(62);c.set_source_rgb(.45,1,.35);c.move_to(210,y+66);c.show_text(str(n))
    return over(f,fn)
# ---------- планы
def rotor(c,x,y,k,t,al=1.):
    for i in range(7): a=t*47+i*.16;w=math.cos(a)*560*k;c.move_to(x-w,y-6*k*s_(a));c.line_to(x+w,y+6*k*s_(a));c.set_source_rgba(.62,.70,.82,(.20-.022*i)*al);c.set_line_width(11*k);c.stroke()
    c.save();c.translate(x,y);c.scale(1,.055);c.arc(0,0,560*k,0,7);c.restore();c.set_source_rgba(.6,.7,.85,.13*al);c.fill()
def heli(f,x,y,k,an,t,lit=1.):                                       # вертолёт из Блендера + винт + прожектор
    M=cv2.getRotationMatrix2D((1050,560),-math.degrees(an),k);M[:,2]+=np.array([x-1050,y-560]);p=VER/255.;b=cv2.warpAffine(np.dstack([p[...,:3]*p[...,3:],p[...,3]]).astype(np.float32),M.astype(np.float32),(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR)
    T_=lambda u,v:M@np.array([u,v,1.])
    f=f*(1-b[...,3:])+b[...,:3]*255*lit
    def fn(c):
        X,Y=T_(1185,208);c.save();c.translate(X,Y);c.rotate(an);rotor(c,0,0,k,t);c.restore();X,Y=T_(330,262);[ (c.move_to(X-62*k*math.cos(t*61+i),Y-62*k*s_(t*61+i)),c.line_to(X+62*k*math.cos(t*61+i),Y+62*k*s_(t*61+i)),c.set_source_rgba(.7,.78,.9,.30),c.set_line_width(7*k),c.stroke()) for i in(0,1.57)]
    f=over(f,fn);bl_=max(0,s_(t*7));X,Y=T_(318,258)
    f=f+np.exp(-((XX-X)**2+(YY-Y)**2)/(2*(26*k+4)**2))[...,None]*np.array([255,40,20])*bl_
    return f,T_(1650,688)
_s=np.random.default_rng(3);ZV=[(_s.uniform(0,1920),_s.uniform(0,330),_s.uniform(.6,2.)) for _ in range(120)]
def nebo(t):
    v=np.clip(YY/420,0,1)[...,None];f=(np.array([10,14,34])*(1-v)+np.array([62,48,74])*v).astype(np.float32);d=np.hypot(XX-1480,YY-150);f+=np.exp(-(d/190)**2)[...,None]*np.array([90,100,130])*.8
    def fn(c):
        for x,y,r in ZV: c.arc(x,y,r*(.8+.3*s_(t*3+x)),0,7);c.set_source_rgba(1,1,1,.7);c.fill()
        g=cairo.RadialGradient(1455,125,8,1480,150,82);g.add_color_stop_rgb(0,1,1,.94);g.add_color_stop_rgb(1,.86,.87,.84);c.arc(1480,150,80,0,7);c.set_source(g);c.fill();[(c.arc(1480+a,150+b,q,0,7),c.set_source_rgba(.62,.64,.66,.35),c.fill()) for a,b,q in((-25,-18,17),(22,14,22),(-8,34,11),(34,-28,9))]
        for i in range(9): X=(i*290+t*16)%2500-300;Y=235+38*s_(i*2.3);[(c.save(),c.translate(X+j*62,Y+13*s_(j*2+i)),c.scale(1.9,.42),c.arc(0,0,54+12*s_(j+i),0,7),c.restore(),c.set_source_rgba(.20,.20,.32,.33),c.fill()) for j in range(5)]
    return over(f,fn)
def p1(t):                                                          # город, вертолёт идёт к башне
    u=t/5.2;z=mx(1.0,1.30,u);f=nebo(t);a=GOR[...,3:]/255*np.clip((YY-188-10*np.sin(XX/210))/95,0,1)[...,None];f=f*(1-a)+GOR[...,:3]*a*(1+.03*s_(t*3)) ;hz=np.exp(-((YY-222)/80)**2)[...,None];f+=hz*np.array([78,48,44])*.75
    q=ss(u,0,1);x,y,k=mx(-330,905,q**.8),mx(430,275,q),mx(1.05,.23,q**.75);an=.10*(1-q)+.03*s_(t*2.2);f=cz(f,z,mx(960,950,u),mx(540,480,u));f,(nx,ny)=heli(f,x,y+10*s_(t*2.7),k,an,t,1.1)
    pd=(np.array([950,475])-np.array([mx(960,950,u),mx(540,480,u)]))*z+np.array([960,540])
    def beam(c):                                                    # луч прожектора на площадку
        d=np.array([mx(nx+900,pd[0],q)-nx,mx(ny+520,pd[1],q)-ny]);l=np.hypot(*d);n_=np.array([-d[1],d[0]])/l*mx(150,52,q);g=cairo.LinearGradient(nx,ny,nx+d[0],ny+d[1]);g.add_color_stop_rgba(0,1,.97,.82,.55);g.add_color_stop_rgba(1,1,.97,.82,.03);c.move_to(nx,ny);c.line_to(*(np.array([nx,ny])+d+n_));c.line_to(*(np.array([nx,ny])+d-n_));c.close_path();c.set_source(g);c.fill();c.arc(nx,ny,16*k+4,0,7);c.set_source_rgba(1,1,.95,.95);c.fill()
    return over(f,beam)*ss(t,0,.35)
DS=(3.25,4.35,5.5,6.8,8.2,9.6);SEAT=[('gb',-1,0),('fr',-1,1),('it',-1,2),('pl',-1,3),('au',-1,4),('br',1,4),('ru',1,0),('ca',1,1),('de',1,2),('jp',1,3),('in',1,5)]
SPT=lambda X,Z_,d:np.array([960+1173*X/d,481+1173*(1.75-Z_)/d])
def salon(t,li=1.):
    p=.80+.20*s_(t*5);f=SAL*li*np.array([1.05,.98,.98])*(.93+.07*p);return f.astype(np.float32)
IDLE=lambda n,t,i:blink(A({'gb':SMIRK,'ru':CALM,'fr':dict(CALM,by=-.40,mc=-.12),'it':GRIN,'pl':GRIN,'au':SMIRK,'br':CALM,'ca':WORRY,'de':CALM,'jp':dict(CALM,U=.15,D=.12),'in':GRIN}.get(n,CALM),px=.5*s_(t*1.1+i*2)),t,i*.13)
RL=dict(rim=(190,60,40),rk=.55,tn=(1.,.95,.94))
def p2(t):                                                          # салон: США в проходе
    u=t-5.2;f=salon(t);sh_=lambda i:3*s_(t*17+i*2)+4*s_(t*3.1+i);Q=sorted([(DS[k],n,sg,i) for i,(n,sg,k) in enumerate(SEAT)],reverse=True)
    for d,n,sg,i in Q:
        x,y=SPT(sg*1.86,.58,d);r=.46*1173/d*(1.12 if n=='ru' else 1);g=IDLE(n,t,i);g=dict(g,yaw=-sg*.34,px=-sg*.75);l=LY(n,g,t,x,y+sh_(i)*.5*3/d,r,rot=.03*s_(t*3.1+i)-sg*.03);f=PUT(f,l,r=r,dk=mx(.98,.62,(d-3)/6.6),**RL)
    x,y=SPT(0,0,4.0);y+=6;r=172;hop=5*abs(s_(t*6.2));f=shad(f,[(x,y,r,r*.18,.6)]);g=tk(A(BRAVE,yaw=.10*s_(t*2.1),px=.35*s_(t*1.7)),19,t,.03);l=LY('us',g,t,x,y,r,h=hop,rot=.025*s_(t*3.1),gun=1);f=REF(f,l,y,.16);f=PUT(f,l,r=r,**RL)
    return cz(f,mx(1.0,1.22,ss(u,.1,3.2)),960,mx(560,700,ss(u,.1,3.2)),4*nz(t*1.3,1),4*nz(t*1.3,4))
def sbg(t,z,cx,cy,b=7): return soft(cz(salon(t,1.08),z,cx,cy),b)
def sek(c,x,y,k,t,go):                                              # секундомер
    c.save();c.translate(x,y);c.scale(k,k);c.rectangle(-13,-122,26,26);c.set_source_rgb(.75,.77,.80);c.fill();c.rectangle(-22,-134,44,16);c.set_source_rgb(.88,.14,.10);c.fill();c.arc(0,0,100,0,7);c.set_source_rgb(.72,.74,.78);c.fill_preserve();c.set_source_rgb(.10,.10,.13);c.set_line_width(9);c.stroke();c.arc(0,0,80,0,7);c.set_source_rgb(.98,.98,.94);c.fill()
    for i in range(12): a=i*.5236;c.move_to(66*math.cos(a),66*s_(a));c.line_to((52 if i%3==0 else 59)*math.cos(a),(52 if i%3==0 else 59)*s_(a));c.set_source_rgb(.12,.12,.15);c.set_line_width(7 if i%3==0 else 4);c.stroke()
    c.move_to(0,0);c.arc(0,0,60,-1.571,-1.571+6.283*14/60);c.close_path();c.set_source_rgba(1,.15,.10,.38);c.fill();a=-1.571+max(0,go)*6.283/4;c.move_to(-12*math.cos(a),-12*s_(a));c.line_to(66*math.cos(a),66*s_(a));c.set_source_rgb(.9,.10,.08);c.set_line_width(7);c.set_line_cap(1);c.stroke();c.arc(0,0,8,0,7);c.fill();c.arc(-30,-34,22,3.6,5.2);c.set_source_rgba(1,1,1,.8);c.set_line_width(9);c.stroke();c.restore()
def p3(t):                                                          # Германия и секундомер
    u=t-8.45;f=sbg(t,1.7,1250,560);x,y,r=800,1000,290;ck=max(0,1-abs(t-T0)/.10);up=ss(u,.35,.8);gx,gy=mx(1330,1180,up),mx(1150,690,up)
    g=tk(A(CALM,by=-.30,yaw=.22 if t<11.6 else .05,px=.65 if t<11.6 else 0,py=.1 if t<11.6 else 0,U=.19,D=.15),20,t);f=shad(f,[(x,y,r,r*.18,.5)]);l=LY('de',g,t,x,y,r,rot=.018*s_(t*3.1),h=3*abs(s_(t*6)),hands=[(-.80,.50,-.3,.95,1)]);f=PUT(f,l,r=r,**RL)
    f=over(f,lambda c:sek(c,gx,gy-60,1.42,t,t-T0));b=np.zeros((H,W,4),np.float32);b=put(b,KU,gx+4,gy+88,1.22,.05,None,-1);b=put(b,KU,gx+10+90*(1-ss(u,1.6,2.6)),gy-262-120*(1-ss(u,1.6,2.6))+16*ck,.80,.5,None,-1) if u>1.3 and u<3.6 else b;f=comp(f,b,.5,9)
    return cz(f,mx(1.02,1.14,ss(u,0,5.6)),mx(960,1010,ss(u,.3,2.)),600,4*nz(t*1.3,1),4*nz(t*1.3,4)+10*ck)
def p4(t):                                                          # Канада и Польша
    u=t-14.6;f=sbg(t,1.6,600,560);pt=ss(t,17.25,17.45);f=shad(f,[(560,1010,250,45,.5),(1360,1010,265,48,.5)])
    g=tk(A(WORRY,U=.24,D=.21,yaw=mx(.10,.38,ss(t,16.8,17.3)),px=mx(.2,.9,ss(t,16.8,17.3))),21,t);l=LY('ca',g,t,560,1010,250,rot=.02*s_(t*3.1),h=4*abs(s_(t*7)),hands=[(-.62,.62,.2,.9,1),(.62,.62,-.2,.9,-1)]);f=PUT(f,l,r=250,**RL)
    lf=pt*abs(s_((t-17.3)*6))*22*(t<19.7);g=tk(A(GRIN,yaw=mx(-.05,-.28,pt),px=mx(-.3,-.8,pt),U=.21,by=-.32),22,t,.03,.42);l=LY('pl',g,t,1360,1010,262,rot=.02*s_(t*3+1)-.05*pt,h=lf,hands=[(mx(-.92,-1.16,pt),mx(.40,-.05,pt),.5*pt,.95,1),(.90,.45,-.3,.95,-1)]);f=PUT(f,l,r=262,**RL)
    return cz(f,mx(1.06,1.16,ss(u,0,1.))+.06*pt,mx(700,1180,pt),600,4*nz(t*1.3,1),4*nz(t*1.3,4))
def lanch(c,x,y,k,t,op):                                            # ланчбокс: крышка, спагетти, пар
    c.save();c.translate(x,y);c.scale(k,k)
    if op>0:
        for i in range(17): X=-104+i*13;c.move_to(X,-52);c.curve_to(X-14,-96-14*s_(i*2.1),X+26,-104+12*s_(i*1.7),X+10,-54);c.set_source_rgb(.98,.82,.38);c.set_line_width(11);c.stroke_preserve();c.set_source_rgb(1,.92,.60);c.set_line_width(4);c.stroke()
        for a,b,q in((-60,-88,21),(10,-104,25),(66,-84,20)): c.arc(a,b,q,0,7);c.set_source_rgb(.52,.20,.10);c.fill_preserve();c.set_source_rgb(.22,.07,.03);c.set_line_width(4);c.stroke();c.arc(a-6,b-7,q*.3,0,7);c.set_source_rgb(.80,.42,.25);c.fill()
        c.move_to(-46,-108);c.curve_to(-20,-122,40,-130,60,-104);c.curve_to(30,-104,-10,-94,-46,-108);c.set_source_rgb(.88,.13,.08);c.fill()
        for i in range(5): q=(t*.6+i*.2)%1;c.arc(-60+i*30+14*s_(t*3+i),-130-150*q,12+18*q,0,7);c.set_source_rgba(1,1,1,.26*(1-q));c.fill()
    c.rectangle(-130,-58,260,120);c.set_source_rgb(.10,.58,.28);c.fill();c.rectangle(-43,-58,86,120);c.set_source_rgb(.96,.96,.93);c.fill();c.rectangle(43,-58,87,120);c.set_source_rgb(.86,.14,.14);c.fill();c.rectangle(-130,-58,260,120);c.set_source_rgb(.10,.07,.10);c.set_line_width(9);c.stroke();c.rectangle(-122,-50,244,14);c.set_source_rgba(1,1,1,.35);c.fill()
    c.save();c.translate(-130,-58);c.rotate(-1.9*op);c.rectangle(0,-22,260,24);c.set_source_rgb(.12,.66,.32);c.fill_preserve();c.set_source_rgb(.10,.07,.10);c.set_line_width(8);c.stroke();c.restore();c.restore()
def p5(t):                                                          # Франция ворчит, Италия с обедом
    u=t-19.75;f=sbg(t,1.6,1380,560);q=ss(t,22.85,23.05);op=ss(t,22.95,23.2);f=shad(f,[(570,1010,255,46,.5),(mx(1370,1290,q),1010,262,48,.5)])
    g=tk(A(CALM,by=-.38,bt=.05,mc=-.12,lid=.5,yaw=mx(.0,.32,q),px=mx(-.4*s_(t*1.6),.9,q),py=mx(.3 if u<1.2 else -.3,.1,q)),23,t) if t<23.3 else A(WIDE,yaw=.32,px=.9,U=.25,cl=.12);l=LY('fr',g,t,570,1010,250,rot=.03*s_(t*3.1),hands=[(-.55,.45+.05*s_(t*9),.4,.9,1),(.90,.05,-.6,.9,-1)] if t<22.9 else [(-.75,.5,.2,.9,1)]);f=PUT(f,l,r=250,**RL)
    g=tk(A(GRIN,yaw=-.15*q,px=mx(.4,-.4,q),U=.22,by=-.36,mw=.26),24,t,.04,.40);hp=26*abs(s_((t-22.9)*5))*(t>22.9)*(t<24.6);l=LY('it',g,t,mx(1370,1290,q),1010,260,h=hp,rot=.02*s_(t*3+2));f=PUT(f,l,r=260,**RL)
    Y=mx(1260,900,q)-hp*.8;f=over(f,lambda c:lanch(c,1672,Y,1.22,t,op));b=np.zeros((H,W,4),np.float32);b=put(b,KU,1508,Y+22,.92,-.2,None,1);b=put(b,KU,1836,Y+22,.92,.2,None,-1);f=comp(f,b,.5,9)
    fl_=max(0,1-abs((t-24.55)%.5-.1)/.12)*(t>24.5);f=f*np.array([1-.3*fl_,1+.25*fl_,1-.2*fl_]);return cz(f,mx(1.06,1.14,ss(u,0,1.))+.02*q,mx(720,1230,q),600,4*nz(t*1.3,1),4*nz(t*1.3,4))
def shaft(sc,li=1.):                                                # шахта бесконечной лентой, sc — прокрутка в точках
    s=int(sc)%1080;return (np.roll(SHA,-s,0)*li*np.array([.92,.98,1.05])).astype(np.float32)
def rope(c,x,y0,y1,t,i=0):
    n=30;c.move_to(x,y0);[c.line_to(x+5*s_(j*.5+t*5+i)*(j/n),y0+(y1-y0)*j/n) for j in range(1,n+1)];c.set_source_rgb(.08,.07,.07);c.set_line_width(13);c.stroke_preserve();c.set_source_rgb(.62,.52,.36);c.set_line_width(7);c.stroke_preserve();c.set_dash([9,9],-y0);c.set_source_rgb(.82,.72,.52);c.set_line_width(3);c.stroke();c.set_dash([])
KH=dict(rim=(130,165,190),rk=.9,tn=(.96,1.,1.04))
def hang(f,n,x,y,r,t,i,g=None,up=0,rt=None):                        # висит на верёвке: две руки над головой, скачками вниз
    sw=.10*s_(t*1.9+i*1.7) if rt is None else rt;f=over(f,lambda c:rope(c,x,-20,H+20,t,i));g=g or A(BRAVE if n not in('ca','fr') else WORRY,px=.5*s_(t*1.3+i),py=.5);l=LY(n,g,t,x+14*s_(t*1.9+i),y+r,r,rot=sw,sq=.03*s_(t*6+i),hands=[(.04,-1.42,.1,.85,1),(-.02,-1.08,-.1,.85,-1)] if up==0 else [(.0,1.05,0,.85,1)]);return PUT(f,l,r=r,**KH)
def lamp(f,L):                                                      # фонарики на касках
    for x,y,a in L:
        d=np.hypot(XX-x,YY-y);an=np.arctan2(YY-y,XX-x)-a;an=(an+np.pi)%(2*np.pi)-np.pi;f=f*(1+.75*(np.exp(-(an/.22)**2)*np.clip(1-d/900,0,1)*np.clip(d/60,0,1))[...,None])
    return f
def p6(t):                                                          # спуск по тросам
    u=t-25.05;f=shaft(u*430,mx(.80,.62,ss(u,0,4)));tp=np.clip(1-YY/500,0,1)[...,None]**2;f+=tp*np.array([60,75,100])*(1-ss(u,0,2.2));L=[]
    dy=lambda i,sp:mx(-520,0,ss(u,i*.22,1.2+i*.22));H_=[('in',420,250,104,3),('br',1480,290,108,4),('it',700,430,112,5),('jp',1210,470,116,2),('de',955,300,110,6)]
    for n,x,y,r,i in H_: f=hang(f,n,x,y+dy(i,1)+18*s_(t*2.4+i),r,t,i)
    f=lamp(f,[(960+520*math.cos(t),500,1.57+.3*s_(t*1.7)),(500,420,1.5+.35*s_(t*1.3+1)),(1400,430,1.6+.35*s_(t*1.5+2))])
    y=640+dy(1,1)+14*s_(t*2.2);f=hang(f,'us',560,y,178,t,1,A(BRAVE,px=.6*s_(t*1.5),py=.6))
    # Канада запутался и едет вниз головой
    q=ss(u,.9,1.9);y=690+dy(3,1);x=1385+26*s_(t*2.2);f=over(f,lambda c:rope(c,1385,-20,H+20,t,9));l=LY('ca',A(SCARE,U=.27,D=.25,cl=.18+.08*s_(t*9),px=.8*s_(t*3)),t,x,y+172,172,rot=math.pi*q+.18*s_(t*3)+.0,hands=[(-1.05,.25*s_(t*11),.5,.85,1),(1.05,-.25*s_(t*11),-.5,.85,-1)])
    f=PUT(f,l,r=172,**KH);f=over(f,lambda c:[(c.save(),c.translate(x,y),c.rotate(math.pi*q+.18*s_(t*3)+a),c.scale(1,.30),c.arc(0,0,176,-.1,3.24),c.restore(),c.set_source_rgb(.10,.08,.07),c.set_line_width(13),c.stroke_preserve(),c.set_source_rgb(.72,.62,.44),c.set_line_width(7),c.stroke()) for a in(.35,-.30)])
    return cz(f,1.02+.03*u/4.4,960,540,3*nz(t*2,1),3*nz(t*2,4))
def bag(c,x,y,k,an):                                                # баул на тросе
    c.save();c.translate(x,y);c.rotate(an);c.scale(k,k);c.move_to(-46,-96);c.line_to(0,-170);c.line_to(46,-96);c.set_source_rgb(.10,.09,.08);c.set_line_width(12);c.stroke();c.new_path();c.move_to(-120,-92);c.curve_to(-150,-20,-146,70,-112,104);c.line_to(112,104);c.curve_to(146,70,150,-20,120,-92);c.close_path();g=cairo.LinearGradient(-140,0,140,0);g.add_color_stop_rgb(0,.34,.40,.22);g.add_color_stop_rgb(.4,.46,.52,.30);g.add_color_stop_rgb(1,.20,.25,.13);c.set_source(g);c.fill_preserve();c.set_source_rgb(.07,.08,.05);c.set_line_width(10);c.stroke()
    for X in(-62,62): c.rectangle(X-13,-94,26,198);c.set_source_rgb(.62,.44,.20);c.fill_preserve();c.set_source_rgb(.10,.07,.03);c.set_line_width(5);c.stroke()
    c.rectangle(-30,-20,60,44);c.set_source_rgb(.86,.82,.70);c.fill();c.set_source_rgb(.75,.10,.08);c.arc(0,2,13,0,7);c.fill();c.restore()
def p7(t):                                                          # Россия на балке: «верёвка для багажа»
    u=t-29.35;f=cz(shaft(330,.78),1.7,900,560);f=soft(f,3.5);y0=885;f=over(f,lambda c:(c.rectangle(-10,y0,1940,72),c.set_source_rgb(.20,.22,.25),c.fill(),c.rectangle(-10,y0,1940,11),c.set_source_rgb(.50,.54,.58),c.fill(),c.rectangle(-10,y0+72,1940,12),c.set_source_rgb(.05,.06,.07),c.fill(),[(c.arc(80+i*180,y0+42,9,0,7),c.set_source_rgb(.42,.45,.48),c.fill()) for i in range(11)]))
    by=mx(260,1330,ss(u,.1,2.9)**1.2);sw=.07*s_(t*2.3);f=over(f,lambda c:(rope(c,1430,-20,by-200,t,3),bag(c,1430,by,1.35,sw)))
    jp=ss(t,31.98,32.12);x,y,r=780,y0+6,285;cr=ss(t,31.85,32.0)*(1-jp);g=tk(A(CALM,yaw=mx(.22,0,ss(t,31.4,31.7)),px=mx(.75,0,ss(t,31.4,31.7)),py=mx(.35,.0,ss(t,31.4,31.7)),U=.17,D=.13,by=-.24,mc=.04),25,t,0,.26);fall=max(0,t-32.12);yy=y-190*s_(min(1,fall/.34)*math.pi/2)*(fall>0)+4200*max(0,fall-.14)**2;xx=x+420*fall*1.6
    f=shad(f,[(x,y,r,r*.16,.5*(1-jp))]);l=LY('ru',g,t,xx,yy,r,sq=.18*cr,rot=.012*s_(t*3)+.10*fall,S=dict(ST(t,1.),up=.5*min(1,fall*3),wy=-2*min(1,fall*4)));f=PUT(f,l,r=r,**KH);return cz(f,mx(1.0,1.10,ss(u,.2,2.4)),mx(960,900,ss(u,.2,2.4)),590)
def p8(t):                                                          # летит мимо остальных
    u=t-32.55;f=cv2.blur(shaft(1500+u*4200,.70),(1,61));L=[('de',470,430,150,1),('fr',1470,560,160,2)];pas=.52
    for n,x,y,r,i in L: lk=ss(u,pas-.12,pas+.05);f=hang(f,n,x,y-60*u,r,t,i,A(SCARE if u>pas-.12 else WORRY,U=.26,D=.24,px=(.9 if x<960 else -.9)*(u>.25),yaw=(.35 if x<960 else -.35)*(u>.25),py=mx(-.95,.95,ss(u,pas-.16,pas+.16)),cl=.10+.18*lk),rt=.10*s_(t*7)*lk)
    y=mx(-420,1700,(u/1.05)**1.25);l=LY('ru',A(CALM,U=.16,D=.12,by=-.26,mc=.05,px=0),t,960,y+215,215,rot=.05*s_(t*5),S=dict(ST(t,1.6),up=.55,wy=-3.5));f=over(f,lambda c:[(c.move_to(960-190+i*54,y-260-50*(i%3)),c.line_to(960-190+i*54,y-760),c.set_source_rgba(1,1,1,.22),c.set_line_width(5),c.stroke()) for i in range(8)]);f=PUT(f,l,r=215,**KH);return cz(f,1.03,960,540,7*nz(t*3,1),7*nz(t*3,4))
HP=lambda X,Z_,d:np.array([960+1173*(X-.1)/d,617+1173*(1.25-Z_)/d])
def hall(t,op=0.):
    f=VHO*np.array([1.,1.,1.04])*1.05
    if op>0:                                                        # вторая дверь справа уходит вверх
        x0,x1,y0,y1=1396,1607,425,757;q=f[y0:y1,x0:x1].copy();h=y1-y0;k=int(h*op);n=np.zeros_like(q)+np.array([5,16,9]);v=np.linspace(0,1,h)[:,None,None];n=n+v**2*np.array([14,58,22])*(.8+.2*s_(t*11))
        if k<h: n[:h-k]=q[k:]
        f[y0:y1,x0:x1]=n
    return f.astype(np.float32)
def yama(c,x,y,a,q):                                                # вмятина в полу
    if q<=0: return
    c.save();c.translate(x,y);c.scale(1,.26);c.arc(0,0,a*1.05*q,0,7);c.set_source_rgb(.03,.035,.045);c.fill();c.arc(0,-14,a*.92*q,0,7);c.set_source_rgb(.085,.095,.11);c.fill()
    for i in range(13):
        b=i*.483+.2;c.move_to(a*q*math.cos(b),a*q*s_(b));p=a
        for j in range(3): p+=a*(.26+.16*s_(i*3+j))*q;b+=.16*s_(i*5+j*2);c.line_to(p*math.cos(b),p*s_(b))
        c.set_source_rgb(.02,.025,.03);c.set_line_width(11-i%3*3);c.stroke()
    c.restore();[(c.save(),c.translate(x+a*1.12*math.cos(i*.7),y+a*.30*s_(i*.7)),c.rotate(i),c.move_to(-24,8),c.line_to(-4,-20),c.line_to(26,2),c.line_to(8,18),c.close_path(),c.set_source_rgb(.21,.225,.24),c.fill_preserve(),c.set_source_rgb(.04,.045,.05),c.set_line_width(4),c.stroke(),c.restore()) for i in range(9)] if q>.9 else 0
def pyl(c,x,y,d,k=1.):
    if not 0<d<1.7: return
    for i in range(20): a=i*.314;v=(300+130*s_(i*2.7))*k;q=1-math.exp(-d*3);c.arc(x+v*q*math.cos(a)*1.7,y-abs(s_(a))*v*q*.62-30*q,(34+58*q)*k*(1+.3*s_(i*4)),0,7);c.set_source_rgba(.50,.50,.52,.30*(1-d/1.7));c.fill()
def p9(t):                                                          # удар, вмятина, остальные приземляются
    u=t-33.6;f=hall(t);X,Y,r=930,935,205;h0=.16;d=u-h0;f=over(f,lambda c:yama(c,X,Y,235,min(1,max(0,d)/.05)))
    if d<0: y=mx(-300,Y,u/h0);l=LY('ru',A(CALM,U=.16,D=.12,by=-.26),t,X,y,r,S=dict(ST(t,1.),up=.5));f=PUT(f,l,r=r,**KH)
    else:
        sq=.48*math.exp(-d*6)*math.cos(d*19)*(d<1.2)+.0;ex=lambda i:.62+.17*i
        M_=[('us',430,820,150,0),('de',1330,800,142,1),('jp',1600,850,155,2),('gb',250,960,185,3),('in',1420,1010,195,4)]
        for n,x,y,rr,i in M_:                                       # съезжают по тросам
            q=min(1,max(0,d-ex(i))/.42);yy=mx(-420,y,q*q);ld=d-ex(i)-.42
            if d>ex(i)-.05: f=over(f,lambda c:rope(c,x,-20,min(yy-rr*2,H),t,i)) if ld<.25 else f;f=shad(f,[(x,y,rr,rr*.18,.55*q)]);l=LY(n,A(BRAVE if n!='in' else GRIN,px=.8*np.sign(X-x),yaw=.28*np.sign(X-x),py=.25),t,x,yy,rr,sq=.24*math.exp(-max(0,ld)*8)*(ld>0),hands=[(.04,-1.42,.1,.85,1),(-.02,-1.08,-.1,.85,-1)] if ld<.05 else []);f=REF(f,l,y,.16) if ld>0 else f;f=PUT(f,l,r=rr,**KH)
        g=A(SCARE,U=.23,D=.20,cl=.05,px=0,ps=.05,mw=.16) if d<.35 else blink(A(CALM,px=mx(0,-.8,ss(d,1.7,1.9)),yaw=mx(0,-.25,ss(d,1.7,1.9)),mc=.03),t);l=LY('ru',g,t,X,Y+26,r,sq=max(-.12,sq),rot=.10*s_(d*21)*(.55<d<1.0),S=dict(ST(t,1.),up=.45*math.exp(-d*4)));f=PUT(f,l,r=r,**KH);PB_=Buf((1,0,0));PB_.draw(lambda c:pyl(c,X,Y,d,1.25)) if 0<d<1.7 else None;pb=cv2.resize(cv2.GaussianBlur(cv2.resize(PB_.B,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),6.5),(W,H)) if 0<d<1.7 else PB_.B;f=f*(1-pb[...,3:])+pb[...,:3]*255
    f=f*(1+.8*max(0,1-abs(d)/.05));return cz(f,1.10-.05*ss(d,.2,1.5),960,620,*shk(t,33.76,48,5))
def plan_(c,x,y,k,t):                                               # планшет с картой
    c.save();c.translate(x,y);c.rotate(-.08);c.scale(k,k);c.rectangle(-190,-130,380,260);c.set_source_rgb(.12,.13,.16);c.fill_preserve();c.set_source_rgb(.03,.03,.05);c.set_line_width(9);c.stroke();c.rectangle(-168,-108,336,216);c.set_source_rgb(.02,.13,.10);c.fill();c.set_source_rgb(.30,1,.55);c.set_line_width(6)
    for a,b,w,h in((-140,-80,80,56),(-30,-84,70,44),(70,-80,74,70),(-140,16,64,66),(-40,30,90,50),(80,28,62,54)): c.rectangle(a,b,w,h);c.stroke()
    c.move_to(-20,96);c.line_to(-20,2);c.line_to(-160,2);c.set_source_rgb(1,.80,.15);c.set_line_width(9);c.set_dash([16,11],-t*60);c.stroke();c.set_dash([]);c.move_to(-160,2);c.line_to(-138,-13);c.line_to(-138,17);c.close_path();c.fill()
    if (t*2.2)%1<.6: c.move_to(-128,-36);c.line_to(-100,-8);c.move_to(-100,-36);c.line_to(-128,-8);c.set_source_rgb(1,.18,.12);c.set_line_width(12);c.stroke()
    c.arc(-20,92,11+3*s_(t*8),0,7);c.set_source_rgb(.35,.75,1);c.fill();c.restore()
def p10(t):                                                         # Индия с картой
    u=t-37.35;f=soft(cz(hall(t),1.55,760,520),6);tn_=ss(t,40.1,40.35);f=shad(f,[(820,1010,275,50,.5),(1560,960,190,36,.5)])
    l=LY('ru',blink(A(CALM,yaw=-.35,px=-.9,py=.2),t,.3),t,1590,960,190,rot=.01*s_(t*3));f=PUT(f,l,r=190,dk=.85,**KH);l=LY('us',blink(A(BRAVE,yaw=.35,px=.9,py=.25,by=mx(-.27,-.40,tn_)),t,.6),t,190,960,190,rot=.01*s_(t*3+1));f=PUT(f,l,r=190,dk=.85,**KH)
    g=tk(A(GRIN if t<40.2 else WORRY,yaw=mx(.12,-.02,tn_),px=mx(.55,0,ss(t,41.2,41.5)),py=mx(.75,0,ss(t,41.2,41.5)),U=.22,by=-.38),26,t,.02);l=LY('in',g,t,820,1010,275,rot=.02*s_(t*2.6),h=4*abs(s_(t*5)));f=PUT(f,l,r=275,**KH);X,Y=1130+5*s_(t*2.6),800+8*s_(t*3.1)
    f=over(f,lambda c:plan_(c,X,Y,1.12,t));f+=np.exp(-((XX-X)**2+(YY-Y)**2)/(2*230.**2))[...,None]*np.array([8,42,24]);b=np.zeros((H,W,4),np.float32);b=put(b,KU,X-216,Y+60,.95,-.1,None,1);px_=X+mx(120,-60,.5+.5*s_(t*2.2));b=put(b,KU,px_+70,Y+60+10*s_(t*4),.85,.6,None,-1);f=comp(f,b,.0,9);return cz(f,mx(1.03,1.13,ss(u,.2,5.5)),mx(960,930,u/6),600)
STZ=2.35
def p11(t):                                                         # Британия перешагивает ступеньку не глядя
    u=t-43.3;cx,cy=1180,700;bg=cz(hall(t),STZ,cx,cy);TO=lambda x,y:((x-cx)*STZ+960,(y-cy)*STZ+540+0);f=soft(bg,1.2)
    d=lambda q:mx(6.75,8.55,q);w=ss(u,.35,2.6);X=mx(.35,2.35,w);dd=mx(6.55,8.6,w);on=dd>7.62;jm=max(0,1-abs(dd-7.6)/.42);hh=.21 if on else 0;x,y=TO(*HP(X,hh,dd));r=.62*1173/dd*STZ;hop=abs(s_(u*8.4))*.05*r*(w<1)+jm*.55*r
    ang=[('us',-.55,6.3,A(BRAVE,yaw=.35,px=.9,by=-.36)),('in',-1.35,6.6,A(WORRY,yaw=.35,px=.9))]
    for n,XX_,d_,g in ang: a,b=TO(*HP(XX_,0,d_));rr=.62*1173/d_*STZ;f=shad(f,[(a,b,rr,rr*.18,.5)]);f=PUT(f,LY(n,blink(g,t),t,a,b,rr,rot=.01*s_(t*3)),r=rr,**KH)
    f=shad(f,[(x,y,r,r*.17,.55*(1-jm*.6))]);g=tk(A(SMIRK,U=.18,D=.14,yaw=mx(-.20,-.05,w),px=mx(-.7,-.2,w),by=-.36),27,t,0,.28);l=LY('gb',g,t,x,y,r,h=hop,rot=.06*s_(u*8.4)*(w<1),sq=.10*max(0,1-abs(dd-7.95)/.22),hands=[(mx(.95,1.02,.5),-.10+.05*s_(t*6),.9,.85,-1)] if .4<u<2.9 else []);f=PUT(f,l,r=r,**KH);return cz(f,1.02+.04*ss(u,0,3),960,mx(560,540,w))
def p12(t):                                                         # Япония: «ты бывал здесь?»
    u=t-46.35;f=soft(cz(hall(t),1.7,1350,560),6);sw=ss(t,48.45,48.62);sp=ss(t,49.55,49.8);f=shad(f,[(520,1010,262,48,.5),(1370,1010,262,48,.5)])
    g=tk(A(CALM,U=mx(.17,.12,ss(u,.2,.5)),D=.12,yaw=.36,px=.85,by=-.22,bt=.10),28,t,-.02,.24);l=LY('jp',g,t,mx(480,540,ss(u,0,1.)),1010,258,rot=.03*ss(u,0,.8));f=PUT(f,l,r=258,**KH)
    st=u<.55;g=A(SMIRK,yaw=.38,px=.8,U=.17) if st else tk(A(SMIRK if t<48.5 else GRIN,yaw=-.32,px=mx(-.8,.9,ss(t,49.7,49.85)),U=mx(.24,.22,sw),D=.20,by=-.46,bt=-.12,mw=.26),29,t,.05,.30)
    def pot(c,X,Y,r): 
        if t>48.4: q=min(1,(t-48.4)/1.3);c.save();c.translate(X-.72*r,Y-1.30*r+.62*r*q*q);c.move_to(0,-34);c.curve_to(8,-14,17,-6,17,4);c.arc(0,4,17,0,math.pi);c.curve_to(-17,-6,-8,-14,0,-34);c.set_source_rgb(.55,.85,1);c.fill_preserve();c.set_source_rgb(.08,.16,.35);c.set_line_width(4);c.stroke();c.restore()
    l=LY('gb',g,t,1370,1010,262,rot=.02*s_(t*3)*(not st),h=0,sq=.05*math.exp(-max(0,u-.55)*6)*(not st),hands=[(-.12,.80,.0,.8,1)] if t>48.5 else [],post=pot);f=PUT(f,l,r=262,**KH);z=mx(1.03,1.10,u/3.5);return cz(f,z+.10*ss(t,49.5,49.7),mx(900,1040,sw),600)
def p13(t):                                                         # дверь открылась, Канада споткнулся
    u=t-50.1;op=ss(u,.25,.95);f=hall(t,op);f+=np.exp(-((XX-1500)**2+(YY-640)**2)/(2*240.**2))[...,None]*np.array([10,60,24])*op
    WK=[('jp',1.9,7.3,.0),('gb',4.35,9.1,.0),('us',3.3,8.3,.1),('ru',.5,6.6,.35),('de',2.5,6.9,.3),('fr',-.4,6.1,.5),('it',-1.3,6.4,.65),('pl',-2.2,6.7,.8),('br',-2.9,6.1,.7),('au',-1.8,5.6,.9),('in',1.2,6.0,.5)];Q=[]
    for i,(n,X,d,dl) in enumerate(WK): q=max(0,u-.75-dl*.7);X2=min(4.75,X+1.2+q*3.3);d2=min(9.95,d+.3+q*2.2);Q.append((d2,n,X2,i,q))
    tr=2.15;q=u*1.0;cX=mx(-1.7,1.55,min(1,u/tr));cd=mx(4.7,7.25,min(1,u/tr))
    Q.append((cd if u<tr else 7.9,'ca',cX if u<tr else mx(1.55,2.35,ss(u,tr,tr+.3)),20,1))
    for d2,n,X2,i,q in sorted(Q,reverse=True):
        if d2>9.8 and X2>4.4: continue
        hh=.21 if d2>7.65 and X2>.3 else 0;x,y=HP(X2,hh,d2);r=.56*1173/d2*(1.1 if n=='ru' else 1);hop=abs(s_(t*8+i*1.3))*.10*r*(q>0);rot=.07*s_(t*8+i*1.3)*(q>0);sq=0;g=A(BRAVE if n not in('fr','in') else WORRY,yaw=.30,px=.8);hs=[]
        if n=='gb': g=A(SMIRK,yaw=-.1,px=-.3)
        if n=='ca':
            g=A(CALM,yaw=.2,px=.6,py=-.4,mc=.10) if u<tr-.05 else A(SCARE,U=.28,D=.26,cl=.28);k=ss(u,tr-.05,tr+.32);rot=mx(rot,1.75,k) if u>tr-.05 else rot;hop=r*.75*s_(k*math.pi) if u>tr-.05 else hop
            if u>tr+.32: g=A(WORRY,lid=1 if u<tr+.8 else 0,U=.05 if u<tr+.8 else .24,D=.03 if u<tr+.8 else .22);sq=.22*math.exp(-(u-tr-.32)*7);rot=1.75
            if u>tr-.05: hs=[(-.9,-.6,.5,.9,1),(.9,-.6,-.5,.9,-1)]
        if x-r>W: continue
        f=shad(f,[(x,y,r,r*.17,.5)]);l=LY(n,g,t,x,y,r,h=hop,rot=rot,sq=sq,hands=hs);f=PUT(f,l,r=r,**KH)
    z=mx(1.0,1.55,ss(u,1.2,2.6));return cz(f,z,mx(960,1260,ss(u,1.2,2.6)),mx(560,690,ss(u,1.2,2.6)),*shk(t,50.1+tr+.32,14))*(1-ss(t,T-.22,T))
T=54.0;C=(5.2,8.45,14.6,19.75,25.05,29.35,32.55,33.6,37.35,43.3,46.35,50.1,T+1)
def scene(t):
    for e,fn in zip(C,(p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13)):
        if t<e: return hud(np.asarray(fn(t),np.float32),t)
if __name__=='__main__':
    cv2.setNumThreads(1);VQ=(VG_*.6+.4).astype(np.float32);go=lambda t:np.clip(scene(t)*VQ,0,255).astype(np.uint8)
    if ARGU[1]=='s':
        import time;L=[]
        for x in ARGU[3:]: t0=time.time();L.append(cv2.resize(go(float(x)),(800,450),interpolation=cv2.INTER_AREA));print(x,round(time.time()-t0,1),end=' ',flush=True)
        if len(L)%2: L.append(L[-1]*0)
        cv2.imwrite(ARGU[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)])[...,::-1],[1,90])
    else:
        a,b,o=int(ARGU[2]),int(ARGU[3]),ARGU[4];os.makedirs(o,exist_ok=True)
        for i in range(a,b):
            f=f'{o}/{i:04d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',go(i/30)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
