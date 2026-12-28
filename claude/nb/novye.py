import sys
from shariki import *
size(1920,1500);b=cv2.resize(img('hall3.jpg'),(1920,1500)) if 0 else np.zeros((1500,1920,3),np.uint8);g=np.linspace(0,1,1500)[:,None];b[:]=(np.array([196,226,240])*(1-g)+np.array([120,178,140])*g)[:,None,:]
for n,l,x,y,r in(('uy',SMIRK,230,680,170),('ar',GRIN,600,680,170),('es',dict(CALM,mc=.05,mw=.2),970,680,170),('fr',WORRY,1330,680,170),('en',dict(SMIRK,px=-.5),1690,680,170),('br',GRIN,400,1380,190),('de',SMIRK,960,1380,190),('it',LAUGH,1520,1380,190)): b=sharik(b,n,l,ord(n[0]),x,y,r)
cv2.imwrite(sys.argv[1],b[...,::-1],[1,93])
