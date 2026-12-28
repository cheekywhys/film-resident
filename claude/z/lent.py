# lent.py <этаж> <лист> [шаг кадров черновика=10] [от] [до] — лист из готового черновика
import sys,cv2,numpy as np,glob
m,out=sys.argv[1:3];st=int(sys.argv[3]) if len(sys.argv)>3 else 10;a=int(sys.argv[4]) if len(sys.argv)>4 else 0;b=int(sys.argv[5]) if len(sys.argv)>5 else 10**6
F=[f for f in sorted(glob.glob(f'/home/claude/zak/ch/{m}/?????.jpg'))][a:b:st];R=[]
for f in F: im=cv2.resize(cv2.imread(f),(320,180),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{int(f[-9:-4])/10:.1f}',(4,174),0,.5,(0,255,255),1);R.append(im)
c=8
while len(R)%c: R.append(np.zeros_like(R[0]))
cv2.imwrite(out,np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]),[1,86])
