import sys;sys.path.insert(0,'/home/claude/m/chem');import bystro
from shariki import *
size(1920,1000);b=np.zeros((1000,1920,3),np.uint8);g=np.linspace(0,1,1000)[:,None];b[:]=(np.array([196,226,240])*(1-g)+np.array([120,178,140])*g)[:,None,:]
for n,l,x,y,r in(('id',GRIN,230,480,165),('tw',SMIRK,640,480,165),('ca',WORRY,1040,480,165),('pl',LAUGH,1560,480,165),('es',dict(SMIRK,sed=1.),300,900,165),('us',dict(SCARE,nohat=1),760,960,165),('de',SMIRK,1250,960,165)): b=sharik(b,n,l,ord(n[0]),x,y,r)
cv2.imwrite(sys.argv[1],b[...,::-1],[1,93])
