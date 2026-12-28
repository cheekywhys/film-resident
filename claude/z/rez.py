# rez.py — общий набор сцен 4-12
import sys;ARZ=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/home/claude/z')
from sc3 import *
import sc3 as S3,sc2 as S2,pr as P_,udar as UD,odet as OQ
import pes_rig as PR,pes_ani as PA
os.chdir('/home/claude/z');P_.paste4=paste5;OQ.paste=paste5;OD['probka']=P_._n
MO,ZO=UD.MO,S3.ZO;OF_=S3.OF_
from udar import spear,front,wound,run,drop,splash,pud,lip,collar,flash,BLD,GRIN,SHK
SAD=dict(CALM,U=.17,D=.15,by=-.38,bt=-.17,mc=-.11,mw=.18,py=.25);ANG=dict(CALM,U=.20,D=.18,by=-.22,bt=.22,mc=-.10,mw=.22);SMI=dict(CALM,U=.20,D=.13,by=-.38,bt=-.05,mc=.13,mw=.26);AAA=dict(SCARE,U=.29,D=.26,by=-.50,bt=-.15,mw=.26,cl=.36);SHY=dict(WORRY,mw=.14)
def M4(q):
    p='/home/claude/z/re/m4_%s.png'%q;p=p if os.path.exists(p) else '/home/claude/p4/%s.png'%q;a=np.array(Image.open(p).convert('RGBA')).astype(np.float32)
    return a if q=='yashik' else cv2.resize(a[...,:3],(W,H),interpolation=cv2.INTER_AREA if a.shape[1]>W else cv2.INTER_CUBIC)
def rech(ch,at):
    AT.clear();AT.update(at)
    for l in json.load(open('/home/claude/s1/v/lines.json',encoding='utf8'))['lines']:
        if l['ch']!=ch: continue
        w_=wave.open('/home/claude/s1/v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));V[l['n']]=np.clip(np.convolve(e_,[.25,.5,.25],'same')/(np.percentile(e_,92)+1e-6),0,1)
def hudL(f,left,n): return hud(f,S2.T0+840-left,n)                   # left — сколько секунд осталось
LI=dict(moroz=dict(rim=(170,220,255),rk=.9,tn=(.93,1.,1.05)),kor=dict(rim=(235,60,40),rk=.8,tn=(1.03,.93,.92)),voda=dict(rim=(130,220,190),rk=.9,tn=(.92,1.,.98)),med=dict(rim=(190,240,230),rk=.7,tn=(.97,1.02,1.01)),ekr=dict(rim=(90,170,230),rk=.9,tn=(.90,.97,1.06)),lift=dict(rim=(170,185,215),rk=.8,tn=(.97,.99,1.03)),zal=dict(rim=(225,50,30),rk=.9,tn=(1.03,.94,.93)),vor=dict(rim=(190,120,90),rk=.8,tn=(1.,.97,.95)),ulica=dict(rim=(255,150,60),rk=1.,tn=(1.05,.96,.90)),salon=dict(rim=(255,90,50),rk=.8,tn=(1.04,.94,.90)),rass=dict(rim=(255,190,130),rk=1.,tn=(1.06,.99,.92)))
def BA(f,n,g,t,x,y,r,li,sh=.5,rf=0.,dk=1.,al=1.,**k):                 # шар с тенью и отражением
    if sh and y<H+60: f=shad(f,[(x,y+k.get('sy',0),r,r*.17,sh)])
    k.pop('sy',0);l=LY(n,g,t,x,y,r,**k)
    if rf: f=REF(f,l,y,rf)
    return PUT(f,l,r=r,dk=dk,**li)
def GN(f,n,g,t,x,y,r,tg,on,k,li,h=0.,low=.46): return STR(f,n,g,t,x,y,r,tg,on,k,kw=li,h=h,low=low)
def KL(f,x,y,k,an=0.,fl=1,im=None,li=None):                          # кулак или предмет отдельно
    im=KU if im is None else im;m=int(max(im.shape)*k*.75)+8;b=np.zeros((2*m,2*m,4),np.float32);b=put(b,im,m,m,k,an,None,fl);return PUT(f,(b,int(x)-m,int(y)-m),r=80*k,**(li or OF_))
def lay(f,b,x,y,k=1.,an=0.,al=1.,mul=1.,fl=1):                       # картинка RGBA 0..255 → на кадр, центр x,y
    h,w=b.shape[:2];co,si=math.cos(an)*k,math.sin(an)*k;M=np.float32([[co*fl,-si,x-co*fl*w/2+si*h/2],[si*fl,co,y-si*fl*w/2-co*h/2]]);q=cv2.warpAffine(b.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR);a=q[...,3:]/255*al;return f*(1-a)+q[...,:3]*al*mul
def premul(a): a=a.copy();a[...,:3]*=a[...,3:]/255.;return a
def glow(f,x,y,s,c,k=1.):
    x0,x1,y0,y1=max(0,int(x-3*s)),min(W,int(x+3*s)),max(0,int(y-3*s)),min(H,int(y+3*s))
    if x1<=x0 or y1<=y0: return f
    f[y0:y1,x0:x1]+=np.exp(-((XX[y0:y1,x0:x1]-x)**2+(YY[y0:y1,x0:x1]-y)**2)/(2*s*s))[...,None]*np.array(c,np.float32)*k;return f
ZG=S3.ZG
def scar(c,x,y,k,t,a=1.,an=.5):                                       # светящаяся царапина
    for w,q in((26,.18),(15,.35),(7,1.)):
        for j in(-1,0,1): c.save();c.translate(x+j*17*k,y+abs(j)*3*k);c.rotate(an);c.move_to(0,-26*k);c.curve_to(5*k,-8*k,-5*k,8*k,1*k,26*k);c.restore();c.set_line_cap(1);c.set_line_width(w*k*.8);c.set_source_rgba(.35 if w>8 else .75,1,.2 if w>8 else .55,q*a*(.8+.2*s_(t*7)));c.stroke()
def zerno(f,t,k=5.): return f+np.random.default_rng(int(t*30)).standard_normal((H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]*k
def dog(f,t,q,x,y,S,li=LI['kor'],dk=1.,fl=1,rf=.2,sh=.6,D=[None]):     # пёс: q поза, x,y точка пола, S размер, fl −1 влево
    if D[0] is None: D[0]=PR.Pes('D')
    PR.W,PR.H=W,H;q=dict(q);q['t']=t;X=x if fl>0 else W-x;B=D[0].render((S,X,y),q)
    if fl<0: B=np.ascontiguousarray(B[:,::-1])
    if sh: f=shad(f,[(x-150*S*fl,y+4,430*S,40*S,sh)])
    if rf: f=refl(f,B,y,rf)
    b=bb(B[...,3],6)
    if b is None: return f
    y0,y1,x0,x1=b;b=B[y0:y1,x0:x1];f=PUT(f,(b,x0,y0),r=260*S,dk=dk,**li);e=np.clip(np.minimum(b[...,:1],b[...,1:2])-b[...,2:3]-.25,0,1)*1.6+np.clip(b[...,1:2]-np.maximum(b[...,:1],b[...,2:3])-.2,0,1)*1.6;e=np.clip(e,0,1);f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-e)+b[...,:3]*255*e;return f
def dogp(f,q,x,y,S,fl=1): return f
def glav(fr,T_,VK=.6):
    if len(ARZ)<3: return
    cv2.setNumThreads(1);VQ=(VG_*VK+1-VK).astype(np.float32);go=lambda t:np.clip(fr(t)*VQ,0,255).astype(np.uint8)
    if ARZ[1]=='s':
        import time;L=[]
        for x in ARZ[3:]: t0=time.time();L.append(cv2.resize(go(float(x)),(800,450),interpolation=cv2.INTER_AREA));cv2.putText(L[-1],x,(360,24),0,.7,(255,255,255),2);print(x,round(time.time()-t0,1),end=' ',flush=True)
        if len(L)%2: L.append(L[-1]*0)
        cv2.imwrite(ARZ[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)])[...,::-1],[1,90])
    else:
        a,b,o=int(ARZ[2]),int(ARZ[3]),ARZ[4];os.makedirs(o,exist_ok=True)
        for i in range(a,min(b,int(round(T_*30)))):
            f=f'{o}/{i:04d}.jpg'
            if os.path.exists(f): continue
            for q in(0,.004,-.004,.03,-.03):                            # редкий сбой одного кадра: взять соседний миг и записать в журнал
                try: im=go(max(0,i/30+q));break
                except Exception as e: print('СБОЙ КАДРА',i,q,repr(e)[:200],flush=True)
            cv2.imwrite(f+'.t.jpg',im[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
