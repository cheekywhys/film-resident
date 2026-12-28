import sys,os;sys.path.insert(0,'/home/claude/z')
from shariki import *
import core,odet as OQ
from belee import white
from PIL import Image
W,H=1920,1080;size(W,H)
def ld(n):
    a=np.array(Image.open(A2+f'od_{n}.png')).astype(np.float32)/255;a[...,:3]*=a[...,3:];return a
K,AV,KU,PE=[ld(n) for n in('kaska','avto','kulak','pes')]
OQ.OD['kaska']=K
_h,_w=K.shape[:2];_X,_Y=np.meshgrid(np.arange(_w),np.arange(_h));_c=_Y-(176-.16*(_X-320));_L=K*np.clip(_c/2,0,1).astype(np.float32)[...,None];_e=np.exp(-(_c/8.)**2).astype(np.float32)*_L[...,3];_L[...,:3]=np.clip(_L[...,:3]+_e[...,None]*np.array([1.,.45,.1],np.float32),0,1);OQ.OD['kniz']=_L
for n in('star','perko0','perko1','uho','babochka','pero0','pero1','pero2'): OQ.OD[n]=np.zeros((8,8,4),np.float32)+0
OQ.OD.update({k:np.zeros_like(OQ.OD['uzel'])[:8,:8] for k in('star',)})
Zr=np.zeros((400,200,4),np.float32)
for k in('perko0','perko1','babochka','pero0','pero1','pero2'): OQ.OD[k]=Zr
for n in('us','de','gb','ca','fr','br','it'): HAT[n]=('kniz' if n=='ca' else 'kaska',320,340,.93,-.56)
nb=np.array(Image.open(A2+'nude_br.png').convert('RGB')).astype(np.float32)/255;core.SHEET['br']=(np.clip(juicy(np.clip(white(nb),0,1)),0,1)*255+.5).astype(np.uint8)
bg=np.array(Image.open('/home/claude/z/re/tun.png').convert('RGB').resize((W,H)))
f=bg.astype(np.float32)
# глубина: дальний конец в красной мгле
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((xx-990)/420)**2+((yy-520)/300)**2);m=np.exp(-d**2)[...,None]
f=f*(1-.35*m)+np.array([150,14,8],np.float32)*.75*m;bg=np.clip(f,0,255).astype(np.uint8)
# лазерная сетка
P0=np.array([(549,814),(1447,762),(1396,139),(514,220)],float)
def pt(u,v): a=P0[0]*(1-u)+P0[1]*u;b=P0[3]*(1-u)+P0[2]*u;return a*(1-v)+b*v
L=[];N_=6
for i in range(-3,9):                                              # косая сетка
    for sg in(1,-1):
        u0=i/5.;a=(u0,0);b=(u0+sg*.72,1);q=[]
        for t in np.linspace(0,1,201):
            u=a[0]+(b[0]-a[0])*t
            if 0<=u<=1:q.append((u,t))
        if len(q)>8:L.append((pt(*q[0]),pt(*q[-1])))
def beams(L,w,glow=1.):
    g=np.zeros((H//4,W//4,3),np.float32);s=np.zeros((H,W,3),np.uint8)
    for a,b in L:
        p,q=[(int(v[0]*16),int(v[1]*16)) for v in(a,b)];cv2.line(s,p,q,(255,34,20),int(w*2.4),cv2.LINE_AA,4)
    core_=np.zeros_like(s)
    for a,b in L:
        p,q=[(int(v[0]*16),int(v[1]*16)) for v in(a,b)];cv2.line(core_,p,q,(255,225,205),max(1,int(w*.9)),cv2.LINE_AA,4)
    sm_=cv2.resize(s,(W//4,H//4),interpolation=cv2.INTER_AREA);G=cv2.addWeighted(cv2.GaussianBlur(sm_,(0,0),3),1.25*glow,cv2.GaussianBlur(sm_,(0,0),14),1.9*glow,0)
    return cv2.add(cv2.add(cv2.resize(G,(W,H),interpolation=cv2.INTER_CUBIC),s),core_)
B=beams(L,5);bg=cv2.add(bg,B)
s,c=surf()                                                          # излучатели
for a,b in L:
    for x,y in(a,b): c.arc(x,y,9,0,7);c.set_source_rgb(.10,.10,.13);c.fill_preserve();c.set_source_rgb(1,.25,.15);c.set_line_width(4);c.stroke()
bg=lay(bg,s)
def spr(bg,im,cx,cy,k,an=0,ax=None,flip=1,rim=None,tint=1.):
    im=im.copy();h,w=im.shape[:2]
    if tint!=1: im[...,:3]*=tint
    if rim:                                                         # цветной свет по краю
        dx,dy,col,st=rim;a=im[...,3];r=np.clip(a-cv2.GaussianBlur(np.roll(a,(dy,dx),(0,1)),(0,0),abs(dx)*.45+3),0,1)*a;im[...,:3]=np.clip(im[...,:3]+(r*st)[...,None]*np.array(col,np.float32),0,a[...,None])
    co,si=math.cos(an)*k,math.sin(an)*k;M=np.array([[co*flip,-si],[si*flip,co]]);ax=ax or(w/2,h/2);return paste(bg,im,np.c_[M,np.array([cx,cy])-M@np.array(ax,float)])
# отряд бежит от лазеров
for n,g,x,y,r,rot,fr in(('ca',dict(ARC,yaw=.05,px=.1,py=-.7),1140,775,84,.10,9),('gb',dict(WIDE,yaw=-.25,px=-.4),800,770,88,-.14,31),('br',dict(SCARE,yaw=.1,px=-.1),968,812,102,.10,17)):
    bg=soft(bg,x,y+4,r*1.05,r*.2,.6);bg=sharik(bg,n,g,fr,x,y,r,h=r*.16,rot=rot)
# каска, срезанная лазером
def half(bg,top,cx,cy,k,an):
    im=K.copy();h,w=im.shape[:2];X,Y=np.meshgrid(np.arange(w),np.arange(h));cut=Y-(176-.16*(X-320));m=np.clip((-cut if top else cut)/2,0,1).astype(np.float32);im*=m[...,None]
    e=np.exp(-(cut/7.)**2).astype(np.float32)*K[...,3]*(m>0);im[...,:3]=np.clip(im[...,:3]+e[...,None]*np.array([1.,.45,.1],np.float32),0,1);im[...,3]=np.maximum(im[...,3],0);return spr(bg,im,cx,cy,k,an)
bg=half(bg,True,1165,585,.30,.42)
# пёс
bg=spr(bg,PE,-150,1130,.80,-.05,(0,1000),rim=(-16,10,(1.,.16,.08),1.5))
# США
UX,UY,UR=1500,1058,299
bg=soft(bg,UX,UY-6,UR*1.05,60,.75)
g=dict(SCARE,U=.29,D=.28,ps=.065,yaw=-.24,px=-.55,py=.05,cl=.46,cu=-.08,mw=.27,my=.29)
im0=bg.copy();bg=sharik(bg,'us',g,31,UX,UY,UR,rot=.07)
# красный свет сзади на США
a=(np.abs(bg.astype(np.int16)-im0).max(2)>6).astype(np.float32);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)))
r_=np.clip(a-cv2.GaussianBlur(np.roll(a,(10,20),(0,1)),(0,0),11),0,1)*a;r_=cv2.GaussianBlur(r_,(0,0),2)
bg=np.clip(bg+r_[...,None]*np.array([190,26,10]),0,255).astype(np.uint8)
# автомат в руках, ствол в пасти
bg=spr(bg,AV,1005,905,.66,.09,(420,170),rim=(0,8,(1.,.3,.15),.5))
bg=spr(bg,KU,960,868,.62,.12);bg=spr(bg,KU,1118,985,.66,.30)
# искры и осколки
rng=np.random.default_rng(3);s,c=surf()
for i in range(90):
    x,y=rng.uniform(480,1450),rng.uniform(150,800);l=rng.uniform(6,26);an=rng.uniform(0,6.28);c.move_to(x,y);c.line_to(x+l*math.cos(an),y+l*math.sin(an));c.set_source_rgba(1,.62,.2,rng.uniform(.4,1));c.set_line_width(rng.uniform(2,4.5));c.set_line_cap(1);c.stroke()
for x,y,r,an in((1800,560,22,.7),(1835,650,20,1.0),(1840,760,17,1.3)):
    c.save();c.translate(x,y);c.rotate(an);c.move_to(0,-r*1.9);c.curve_to(r*1.2,-r*.2,r,r,0,r);c.curve_to(-r,r,-r*1.2,-r*.2,0,-r*1.9);c.restore();c.set_source_rgb(.62,.86,1);c.fill_preserve();c.set_source_rgb(.08,.16,.30);c.set_line_width(5);c.stroke()
bg=lay(bg,s);bg=vign(bg,.35)
cv2.imwrite('/home/claude/z/re/obl_kod.png',bg[...,::-1]);cv2.imwrite('/tmp/o.jpg',cv2.resize(bg,(1280,720),interpolation=cv2.INTER_AREA)[...,::-1],[1,92])
