# smes.py — смесь: край своим цветом + сочнее краски. import smes после belee
from belee import *
import film as F, belee, core
def holes(n):
    a=np.array(Image.open(A2+n+'.png')).astype(np.float32)/255;w=a[...,3:];b=cv2.GaussianBlur(a[...,:3]*w,(0,0),14)/np.maximum(cv2.GaussianBlur(w[...,0],(0,0),14)[...,None],1e-3);return a[...,:3]*w+np.clip(b,0,1)*(1-w)
F.BR['de']=(['#23212b','#4b4752','#14121a'],('#2f86d0','#9fe0ff','#123f70'),('#1d1a22','#6a5a4c'));F.BR.update(uy=(['#eee9dc']*3,('#4f8a3a','#b6e07a','#1f4a1c'),('#4a2814','#8a5a34')),ar=(['#8ccbf0','#b5e0fa','#4f9fd0'],('#5a3a1c','#b98a4a','#2a1a0c'),('#1f1826','#5d4a6a')),es=(['#d8323a','#f0686a','#9c1822'],('#3f2614','#a8703a','#1c1008'),('#1f1826','#5d4a6a')),fr=(['#e9e6e4']*3,('#3b7fd0','#a6d8ff','#143c78'),('#4a2c18','#8a5c38')),id=(['#d8323a','#f0686a','#9c1822'],('#4a2a14','#a8743a','#201008'),('#1f1512','#5a4034')),tw=(['#d8323a','#f0686a','#9c1822'],('#2a1c14','#8a6a4a','#120a08'),('#17131a','#4e4456')),ca=(['#eee9dc']*3,('#3b7fd0','#a6d8ff','#143c78'),('#8a4a1e','#c98a4a')),pl=(['#eee9dc']*3,('#4f8a8a','#b6e8e0','#1f4a4c'),('#7a4a22','#c08a50')),isl=(['#3a78cc','#7ab0ee','#1c3f80'],('#2f86d0','#9fe0ff','#123f70'),('#c8862a','#f0c060')),at=(['#d8323a','#f0686a','#9c1822'],('#4f8a3a','#b6e07a','#1f4a1c'),('#6a4020','#a87040')),zw=(['#d8323a','#f0686a','#9c1822'],('#3a2010','#9a6430','#180c04'),('#17131a','#4e4456')),ge=(['#eee9dc']*3,('#4a2c14','#a8703a','#201006'),('#17131a','#4e4456')),en=(['#eee9dc']*3,('#2f9a9a','#a4f0e4','#0f4c50'),('#a8561e','#e0954a')))
F.BR['it']=(['#e9e2d2']*3,('#5a3a1c','#b98a4a','#2a1a0c'),('#2a1a12','#7a5434'))
NOV=('uy','ar','es','fr','en','id','tw','ca','pl','isl','at','zw','ge')
for n in('de','it')+NOV: core.SHEET[n]=(np.clip(white(holes(n)),0,1)*255+.5).astype(np.uint8)
def juicy(a,s=1.17,v=1.05):
    m=a.max(2,keepdims=True);g=a.mean(2,keepdims=True);sat=(m-a.min(2,keepdims=True));k=1+(s-1)*np.clip(sat*3,0,1);return np.clip((g+(a-g)*k)*(1+(v-1)*np.clip(sat*3,0,1)),0,1)
def own(rgb,al,sig=9,dk=.36,strict=.30):                          # тушь → тёмный оттенок соседнего цвета
    mx=rgb.max(2);sat=mx-rgb.min(2);ink=np.clip((strict-mx)/.08,0,1)*np.clip((.13-sat)/.04,0,1)*(al>.02);w=(1-np.clip(ink*3,0,1))*al;w=(w>.9)*1.*np.clip((mx-.16)/.1,0,1)
    num=cv2.GaussianBlur(rgb*w[...,None],(0,0),sig);den=cv2.GaussianBlur(w.astype(np.float32),(0,0),sig);far=cv2.GaussianBlur(rgb*w[...,None],(0,0),sig*4)/np.maximum(cv2.GaussianBlur(w.astype(np.float32),(0,0),sig*4),1e-4)[...,None];q=np.where(den[...,None]>.01,num/np.maximum(den,1e-4)[...,None],far);q=np.clip(edge(q,dk),0,1);return rgb*(1-ink[...,None])+q*ink[...,None]
def edge(q,dk):                                                   # белое → серо-синее, цветное → глубокий свой
    m=q.max(2,keepdims=True);s=(m-q.min(2,keepdims=True))/np.maximum(m,1e-3);g=q.mean(2,keepdims=True);c=np.clip(g+(q-g)*1.35,0,1)*dk;w=np.clip((.25-s)/.2,0,1);return c*(1-w)+np.array([.33,.33,.43],np.float32)*m*w
MIX=True
OD0={k:v.copy() for k,v in OD.items()};SH0={k:v.copy() for k,v in core.SHEET.items()};OD1={};SH1={}
for k,v in OD0.items():
    A=v[...,3:];c=np.clip(v[...,:3]/np.maximum(A,1e-3),0,1)
    if k in('tirol',): pass
    c=juicy(c); 
    if k not in('puchok','kudri','montera','medved','gor','lapa','telo','btelo','bgol','bnoga','bhvost'): c=own(c.astype(np.float32),A[...,0].astype(np.float32),dk=.42 if k=='usy' else .36)
    OD1[k]=np.concatenate([c*A,A],2).astype(np.float32)
for n in('us','br','jp','de','it')+NOV:
    c=juicy(SH0[n].astype(np.float32)/255)
    if n in('jp','br'): c=own(c.astype(np.float32),np.ones(c.shape[:2],np.float32))
    SH1[n]=(np.clip(c,0,1)*255+.5).astype(np.uint8)
def mild():                                                       # тень светлее и без сиреневой грязи
    for k,q in list(core._RES.items()):
        if len(q)==9: continue
        for v in range(3):
            m=q[3][0][v];u=m[...,:3]*m[...,3:]+(1-m[...,3:])*.6;g=u.mean(2,keepdims=True);u=g+(u-g)*.40;u=np.clip(.17+.86*u,0,1.15);q[3][0][v]=np.dstack([u,np.ones(u.shape[:2],np.float32)]).astype(np.float32)
        core._RES[k]=tuple(q)+(1,)
MM0={}
for k in(1.35,1.): setres(k)
RES0={k:(q[:3]+([[i.copy() for i in g] for g in q[3]],)+q[4:]) for k,q in core._RES.items()}
mild();RES1={k:q[:8] for k,q in core._RES.items()}
def useres(on): core._RES.clear();core._RES.update(RES1 if on else RES0);setres(1.35);setres(1.)
_bi=core.ballimg
def ball2(name,yaw,pitch,roll,v,fc,red=0):
    if not MIX: return _bi(name,yaw,pitch,roll,v,fc,red)
    II=core.II;z=[np.zeros_like(i) for i in II];core.II=z
    try: im=_bi(name,yaw,pitch,roll,v,fc,red); base=_bi(name,yaw,pitch,roll,v,np.zeros_like(fc),red)
    finally: core.II=II
    i=II[v];al=i[...,3:];b=base[...,:3];w=(base[...,3]>.97).astype(np.float32);q=cv2.GaussianBlur(b*w[...,None],(0,0),core.R*.035)/np.maximum(cv2.GaussianBlur(w,(0,0),core.R*.035),1e-4)[...,None]
    q=np.clip(edge(np.clip(q,0,1),.34),0,1);r=np.sqrt(core.X0**2+core.Y0**2)[...,None];hatch=np.clip((.955-r)/.02,0,1);al=al*(1-.45*hatch)   # штриховка мягче
    return core.over(im,np.concatenate([q*al,al],2).astype(np.float32))
F.ballimg=ball2
def setmix(on):
    global MIX
    MIX=on;useres(on)
    for k in OD: OD[k]=(OD1 if on else OD0)[k]
    for n in SH1: core.SHEET[n]=(SH1 if on else SH0)[n]
    F._F.clear()
setmix(True)
SM=dict(U=.15,D=.19,tilt=.10,ps=.13,by=-.33,bt=.05,ba=.05,bw=.08,lid=.8,mw=.24,mc=.07,mt=-.04,my=.36,px=.5)
LAUGH=dict(GRIN,U=.13,D=-.115,by=-.40,mw=.36,cl=.34,my=.17)
if __name__=='__main__':
    import od_film as OF
    L3=(('us',dict(CALM,mc=.05,mw=.2),430,0),('br',GRIN,960,40),('jp',WORRY,1490,80));L2=(('de',SM,610,20),('it',LAUGH,1310,60))
    for on in(0,1):
        setmix(bool(on))
        for j,L in enumerate((L3,L2)):
            b=img('hall3.jpg').copy()
            for n,g,x,fr in L: b=odet(b,n,g,fr,x,950,212 if j==0 else 232)
            cv2.imwrite(f'/tmp/sm{on}{j}.jpg',b[...,::-1],[1,95])
        cv2.imwrite(f'/tmp/sm{on}2.jpg',OF.fr_(348)[...,::-1],[1,95])
