import sys
from teni import *
size(1920,1080)
def L(f): return cv2.resize(cv2.imread(Z+'e/'+f),(1920,1080),interpolation=cv2.INTER_AREA)[...,::-1].copy()
A=lambda **k:dict(CALM,**k)
def scene(f,row,out,dark=0):
    F._F.clear();bg=L(f)
    if dark:                                                       # Тень: без киви и шарфа — секрет не выдаём
        s_,c=surf();shadow(c,960,470,95,2.2,op=.0,look=(0,.3));bg=lay(bg,s_)
        s_,c=surf()
        for sg in(-1,1): P=[(960+sg*150,500),(960+sg*260,430),(960+sg*330,470)];tubec(c,P,34,20);handc(c,960+sg*336,474,1.2 if sg>0 else 1.94,46,.25,2.2)
        bg=lay(bg,s_)
    for n,g,fr,x,y,r,kw in row:
        kw=dict(kw);S=kw.pop('S',None)
        bg=ten(bg,n,g,fr,x,y,r,**kw) if 'rev' in kw else sharik(bg,n,g,fr,x,y,r,**kw)
    cv2.imwrite(out,bg[...,::-1],[1,93])
if __name__=='__main__':
    scene('komnaty.jpg',(('ru',A(bt=.03,mw=.2,yaw=.2,px=.3),10,765,800,80,{}),('eg',A(mc=-.05,mw=.17,yaw=.1),30,1068,790,80,{}),('in',dict(WORRY,yaw=-.2),42,1385,840,88,{}),('it',dict(SCARE,yaw=.2),60,350,915,104,{}),('gb',A(yaw=.25,px=.4,mc=-.06),22,600,945,110,{}),('br',dict(WORRY,yaw=.05),40,905,900,104,{}),('us',dict(GRIN,yaw=.1),0,1225,980,120,{}),('jp',A(yaw=-.35,px=-.5,mw=.13),80,1530,985,108,{}),('au',dict(ARC,yaw=-.3,px=-.4),50,1775,1015,122,{}),('de',dict(SMIRK,yaw=.3,px=.4),20,150,1030,122,{})),'/tmp/s0.jpg')
    scene('magazin.jpg',(('de',dict(WORRY,yaw=-.35,px=-.5),20,770,905,92,{}),('ru',A(yaw=.1,px=.3),10,1120,840,74,{}),('br',A(yaw=.35,px=.5,mc=-.05,mw=.17),40,610,1015,112,{}),('us',dict(LAUGH,yaw=.15),0,975,1035,138,{'h':46}),('eg',A(yaw=-.4,px=-.5,mc=-.07),30,1260,955,100,{}),('jp',A(yaw=-.3,px=-.4,mw=.13),80,1560,1035,112,{})),'/tmp/s1.jpg')
    scene('komnaty_t.jpg',(('br',dict(SCARE,yaw=.25,px=.3),44,400,975,112,{'h':40}),('us',dict(WIDE,yaw=-.1),4,700,1045,130,{'h':62}),('jp',dict(WORRY,yaw=-.25,px=-.4),84,1230,1010,106,{'h':14}),('in',dict(ARC,yaw=-.35),46,1560,985,112,{'h':34})),'/tmp/s2.jpg',1)
