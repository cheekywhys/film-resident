# oboi.py — стена финала: под клочком чистые обои; делает fc/stena_chisto.png (без клочка) и fc/klok.png (сам клочок)
import cv2,numpy as np,os
Z='/home/claude/zak/';a=cv2.resize(cv2.imread(Z+'e/stena.jpg'),(5760,1080));g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);g=cv2.subtract(g,cv2.GaussianBlur(g,(0,0),25))
X0,X1,Y0,Y1=2372,2850,150,560;R=cv2.matchTemplate(g[560:760,600:5200],g[560:760,X0:X1],cv2.TM_CCOEFF_NORMED)[0];b=[]
for k in np.argsort(-R)[:3000]:
    d=int(k)+600-X0
    if abs(d)>500 and all(abs(d-q)>30 for q,_ in b): b.append((d,float(R[k])))
print(b[:6]);d=b[0][0];s=a[Y0:Y1,X0+d:X1+d].astype(np.float32);h,w=s.shape[:2]
lo=lambda im:cv2.GaussianBlur(im,(0,0),60);L=np.linspace(0,1,w)[None,:,None];e0=a[Y0:Y1,X0-30:X0].astype(np.float32).mean(1,keepdims=True);e1=a[Y0:Y1,X1:X1+30].astype(np.float32).mean(1,keepdims=True);t0=s[:,:30].mean(1,keepdims=True);t1=s[:,-30:].mean(1,keepdims=True);sm=lambda q:cv2.GaussianBlur(q,(1,61),0).reshape(h,1,3)
k=(sm(e0)/sm(t0))*(1-L)+(sm(e1)/sm(t1))*L;s=s*k;m=np.zeros((h,w),np.float32);m[8:-14,14:-14]=1;m=cv2.GaussianBlur(m,(0,0),7)[...,None];c=a.copy();c[Y0:Y1,X0:X1]=np.clip(s*m+a[Y0:Y1,X0:X1]*(1-m),0,255).astype(np.uint8);cv2.imwrite(Z+'e/stena_chisto.jpg',c,[1,95])
cv2.imwrite('/tmp/o.jpg',np.vstack([a[60:620,2000:3400],c[60:620,2000:3400]]))
