import sys
from shariki import *
size(1920,1500);bg=np.zeros((1500,1920,3),np.uint8);bg[:]=(226,196,120)
pos=lambda t:(5.5*t,.75*abs(math.sin(t*6)),.10*math.sin(t*6),.75)
pos2=lambda t:(-3.5*t,.5*abs(math.sin(t*7)),0,-.7)
for j,n in enumerate(('ru','gb','eg','in','au','nz','fr','ca')):
    r=105;x=120+240*j
    for i,(p,tt) in enumerate(((pos,1.42),(pos,1.76),(pos2,1.5))):
        S=sim(p,n,2.2)(tt);q=p(tt);bg=sharik(bg,n,dict(GRIN if i else WIDE,yaw=q[3],px=.5 if i<2 else -.5),int(tt*30)+j,x,470+i*490,r,h=q[1]*r,rot=q[2],S=S)
cv2.imwrite('/tmp/beg.jpg',bg[...,::-1],[1,92])
