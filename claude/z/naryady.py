# naryady.py — лист нарядов: python3.12 naryady.py файл.jpg
import sys
from shariki import *
size(1920,2020)
def sheet(rows,out,W_=1920,H_=2020,r=172,bgf='hall3.jpg'):
    h=img(bgf);bg=np.zeros((H_,W_,3),np.uint8);rh=H_//len(rows)
    for i in range(len(rows)): bg[i*rh:(i+1)*rh]=cv2.resize(h[1080-rh-40:1080-40] if h.shape[0]>=rh+40 else h,(W_,rh))
    for i,row in enumerate(rows):
        for j,(n,g,fr) in enumerate(row): bg=sharik(bg,n,g,fr,W_*(j+.5)/len(row),(i+1)*rh-60,r)
    cv2.imwrite(out,bg[...,::-1],[1,93])
if __name__=='__main__':
    sheet(((('ru',dict(CALM,bt=.03,mw=.2,mc=-.02),10),('gb',dict(SMIRK,px=.2),20),('eg',dict(CALM,mc=.05,mw=.2,lid=.6),30)),(('in',GRIN,40),('au',LAUGH,50),('nz',dict(CALM,mc=.05,mw=.17),60)),(('fr',WORRY,70),('ca',dict(CALM,mc=.02),80),('us',dict(GRIN,px=.3),90))),os.path.abspath(sys.argv[1]) if sys.argv[1][0]!='/' else sys.argv[1])
