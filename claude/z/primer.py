# primer.py — проверка набора: вертикальный кадр шортса. python3.12 primer.py файл.jpg
import sys
from shariki import *
size(1080,1920); bg=np.zeros((1920,1080,3),np.uint8); g=np.linspace(0,1,1920)[:,None]; bg[:]=(np.array([255,214,150])*(1-g)+np.array([120,170,215])*g)[:,None,:]
pos=lambda t:(t*3.,.5*abs(math.sin(t*7)),.1*math.sin(t*7),.4); s=sim(pos,'us',2.)
for n,l,x,y,r in(('br',GRIN,300,760,190),('jp',WORRY,790,760,170),('de',SMIRK,290,1330,190),('it',LAUGH,790,1330,190),('us',dict(WIDE,yaw=.4,px=.5),540,1800,200)): bg=sharik(bg,n,l,ord(n[0]),x,y,r,S=s(1.5) if n=='us' else None,hand=1. if n=='us' else 0.)
cv2.imwrite(os.path.abspath(sys.argv[1]) if sys.argv[1][0]=='/' else Z+sys.argv[1],bg[...,::-1],[1,94])
