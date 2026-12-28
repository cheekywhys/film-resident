from pes_rig import *
import time
out=[]
for kind in 'AG':
    P=Pes(kind);row=[]
    for q in(dict(sh=(0,-400),th=-.04,flex=0,nk=.62,hd=.05,jaw=.25,feet=[(-520,0,.35),(-600,0,.35),(60,0,.25),(-10,0,.25)]),
             dict(sh=(0,-400),th=.03,flex=.34,nk=.30,hd=.02,jaw=.5,feet=[(-60,-20,.9),(-130,0,.5),(-170,-60,2.0),(-90,-30,1.6)]),
             dict(sh=(0,-430),th=-.05,flex=-.22,nk=.22,hd=-.06,jaw=1.,feet=[(-960,-90,2.6),(-900,-40,2.3),(380,-150,-.1),(440,-190,-.2)]),
             dict(sh=(0,-330),th=.10,flex=.10,nk=.10,hd=.12,jaw=.45,feet=[(-520,0,.3),(-600,0,.3),(130,0,.15),(60,0,.15)])):
        q.update(t=1.,tail=(.5,.5),ear=0,glow=1.,lid=.1,look=(.3,.2),swing=0.);t=time.time();b=P.render((.62,560,560),q);a=b[...,3:];im=(b[...,:3]+(1-a)*np.array([.45,.5,.56]))*255;row.append(cv2.resize(im[:640,:1080].astype(np.uint8),(720,427),interpolation=cv2.INTER_AREA))
    print(time.time()-t);out.append(np.vstack(row))
cv2.imwrite('/tmp/poz.jpg',np.hstack(out)[...,::-1])
