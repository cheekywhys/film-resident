import cv2,numpy as np
def sheet(idx,out,c=5):
    R=[]
    for i in idx:
        a=cv2.imread(f'f1/{i:05d}.jpg');a=np.zeros((1080,1920,3),np.uint8) if a is None else a;a=cv2.resize(a,(400,225),interpolation=cv2.INTER_AREA);cv2.putText(a,f'{i/30:.1f}',(5,218),0,.6,(0,255,255),2);R.append(a)
    while len(R)%c:R.append(np.zeros_like(R[0]))
    cv2.imwrite(out,np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]))
sheet(range(0,1240,24),'/tmp/s1.jpg');sheet(range(1240,2460,24),'/tmp/s2.jpg')
