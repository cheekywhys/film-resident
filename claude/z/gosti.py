# gosti.py — гости свадьбы без лиц: наши же живописные шарики в тюрбанах → sp/gost0…3.png
import sys;sys.argv=['x']
from kash import *
import colorsys
size(800,900);F.W,F.H=800,900
SH=core.SHEET;w0=SH['jp'];H_,W_=w0.shape[:2];print(w0.shape,w0.dtype)
wh=w0[:,40:300].copy();pl=np.concatenate([wh,wh[:,::-1]]*8,1)[:,:W_].astype(np.float32)/255
def hue(im,d,s=1.):
    a=im.copy();al=np.maximum(a[...,3:],1e-4);r=(a[...,:3]/al if a[...,:3].max()<=1.001 else a[...,:3]);h=cv2.cvtColor(np.clip(r,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);h[...,0]=(h[...,0]+d)%360;h[...,1]=np.clip(h[...,1]*s,0,1);a[...,:3]=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)*al;return a
T0,P0=OD['tyurban'].copy(),OD['pavlin'].copy()
for k,(sk,dr,tb) in enumerate((((1.,.93,.78),(.85,.10,.22),40),((.98,.90,.74),(.06,.50,.42),190),((1.,.94,.82),(.42,.12,.55),-40),((.99,.91,.76),(.95,.45,.05),110))):
    s=pl*np.array(sk,np.float32);y=np.arange(H_)[:,None];b=H_*.60+8*np.sin(np.arange(W_)*.045)[None,:];m=np.clip((y-b)/3,0,1)[...,None];g_=np.clip(1-np.abs(y-b)/11,0,1)[...,None];s=s*(1-m)+(pl**1.6*np.array(dr,np.float32)*1.1)*m;s=s*(1-np.clip(g_*2,0,1))+pl*np.array((.98,.74,.22),np.float32)*np.clip(g_*2,0,1)
    SH[f'g{k}']=(s.clip(0,1)*255).astype(np.uint8) if w0.dtype==np.uint8 else s
    def spr0(n,g,fr,big=0,half=None): setres(1.);im=F.ballimg(f'g{k}',0,.02,0,0,np.zeros((core.S,core.S,4),np.float32));return np.clip(im,0,1),280.,im.shape[0]
    OD_.sprite=spr0;OD_.OD['tyurban']=hue(T0,tb);OD_.OD['pavlin']=P0
    R_=[OD_.odet(np.full((900,800,3),c,np.uint8),'in',dict(F0,yaw=0,pitch=.02),0,400,840,215,shade=0).astype(np.float32) for c in(0,255)]
    al=np.clip(1-(R_[1]-R_[0]).mean(2)/255,0,1);rgb=np.clip(R_[0]/np.maximum(al[...,None],1e-3),0,255);cv2.imwrite(Z+f'sp/gost{k}.png',np.dstack([rgb[...,::-1],al*255]).astype(np.uint8))
print('ok')
