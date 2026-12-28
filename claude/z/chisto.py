# chisto.py — чистые цвета: python3.12 chisto.py A|B файл.jpg ; A — ровный флаг и мягкая тень, B — то же + лёгкий след кисти
import sys
V=sys.argv[1]; OUTF=sys.argv[2]; sys.argv=['x']
from odet import *
import odet as Q, core, cairo
SW,SH,K=core.SW,core.SH,core.K; INKC2=(.114,.102,.169)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def ctx(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(s);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND);return s,c
def arr(s): a=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(np.float32)/255;return a[...,[2,1,0,3]].copy()
def P(x,y): y=max(-.999,min(.999,y));la=math.asin(y);c_=math.cos(la);lo=math.asin(max(-1,min(1,x/max(c_,.05)))) if abs(x)<c_ else math.copysign(math.pi/2,x);return SW/2+lo*K,SH/2+la*K
def path(c,p,m=1): 
    for i,q in enumerate(p): (c.move_to if i==0 else c.line_to)(*q)
    c.close_path()
def dens(p,n=24): 
    o=[]
    for (a,b),(d,e) in zip(p,p[1:]+p[:1]): o+=[(a+(d-a)*i/n,b+(e-b)*i/n) for i in range(n)]
    return o
circ=lambda x,y,r,n=72:[(x+r*math.cos(i*2*math.pi/n),y+r*math.sin(i*2*math.pi/n)) for i in range(n)]
star=lambda x,y,r,n=5,k=.42:[(x+(r if i%2==0 else r*k)*math.cos(-math.pi/2+i*math.pi/n),y+(r if i%2==0 else r*k)*math.sin(-math.pi/2+i*math.pi/n)) for i in range(2*n)]
def fl(c,p,col): path(c,[P(*q) for q in dens(p)]);c.set_source_rgb(*hx(col));c.fill()
def sheet(n):
    s,c=ctx(SW,SH)
    if n=='us':
        for i in range(13): a=SH/2+math.asin(max(-1,-1+2*i/13))*K;b=SH/2+math.asin(min(1,-1+2*(i+1)/13))*K;c.rectangle(0,a-.5 if i else 0,SW,(b-a+1) if i else b);c.set_source_rgb(*hx('#c8202f' if i%2==0 else '#ffffff'));c.fill()
        c.rectangle(SW/2-2.25*K,0,2.35*K,SH/2+math.asin(1/13)*K);c.set_source_rgb(*hx('#21407f'));c.fill()
        for r in range(6):
            for q in range(5):
                x=-.80+q*.20+(r%2)*.10;y=-.80+r*.15
                if x<.03 and x*x+y*y<.93: fl(c,star(x,y,.056),'#ffffff')
    if n=='br':
        c.set_source_rgb(*hx('#0ea048'));c.paint();fl(c,[(-.84,0),(0,-.60),(.84,0),(0,.60)],'#ffd91c');fl(c,circ(0,0,.35),'#1d3f9c')
        arc=[(-.35+.70*i/40,.02-.16*math.sin(math.pi*i/40*.55+.25)+.12*(i/40)) for i in range(41)];b=[(x,y-.035) for x,y in arc if x*x+(y-.035)**2<.349**2]+[(x,y+.035) for x,y in arc[::-1] if x*x+(y+.035)**2<.349**2];path(c,[P(*q) for q in b]);c.set_source_rgb(1,1,1);c.fill()
        for x,y,r in((-.2,.12,.022),(-.1,.2,.026),(.02,.15,.02),(.08,.26,.026),(.16,.17,.022),(-.02,.29,.02),(.2,.08,.016),(-.24,.03,.016),(-.13,.09,.015)): fl(c,star(x,y,r),'#ffffff')
    if n=='jp': c.set_source_rgb(1,1,1);c.paint();fl(c,circ(0,0,.52),'#d8152b')
    X=lambda lo:SW/2+lo*K;Y=lambda la:SH/2+la*K
    def band(la,lb,col,sh):
        g=cairo.LinearGradient(0,Y(lb),0,Y(lb)+26);g.add_color_stop_rgba(0,.1,.08,.2,.42);g.add_color_stop_rgba(1,.1,.08,.2,0);c.set_source(g);c.rectangle(0,Y(lb),SW,26);c.fill();c.rectangle(0,Y(la),SW,Y(lb)-Y(la));c.set_source_rgb(*hx(col));c.fill()
    def line(la,w,col): c.set_line_width(w);c.set_source_rgb(*(hx(col) if isinstance(col,str) else col));c.move_to(0,Y(la));c.line_to(SW,Y(la));c.stroke()
    def gem(lo,r,col):
        kx=1/math.cos(.95);c.save();c.translate(X(lo),Y(-.96));c.scale(kx,1);c.arc(0,0,r,0,7);c.restore();c.set_source_rgb(*hx(col));c.fill_preserve();c.set_line_width(4.5);c.set_source_rgb(*INKC2);c.stroke();c.save();c.translate(X(lo)-r*.3*kx,Y(-.96)-r*.38);c.scale(kx,1);c.arc(0,0,r*.24,0,7);c.restore();c.set_source_rgba(1,1,1,.9);c.fill()
    if n=='jp':
        band(-1.16,-.74,'#ffffff',0);line(-1.09,8,'#d8152b');line(-.81,8,'#d8152b');c.save();c.translate(X(0),Y(-.95));c.scale(1/math.cos(.95),1);c.arc(0,0,27,0,7);c.restore();c.set_source_rgb(*hx('#d8152b'));c.fill()
    if n=='br':
        band(-1.16,-.76,'#ffc21f',0);line(-1.08,11,'#ffe98a');line(-.81,12,'#d98a10');[gem(lo,30 if lo==0 else 19,('#e0263e','#2196f0','#14b562')[i%3] if lo else '#16bb60') for i,lo in enumerate((-2.1,-1.5,-.95,-.45,0,.45,.95,1.5,2.1))]
    if n!='us': line(-1.16,6,INKC2);line(-.74 if n=='jp' else -.76,6,INKC2)
    return arr(s)[...,:3]
def ink(c,w=5.5): c.set_line_width(w);c.set_source_rgb(*INKC2);c.stroke()
def lg(x0,y0,x1,y1,*S):
    g=cairo.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(o,*q) for o,q in S];return g
SHD=(.16,.10,.34)
def cyl(c,x0,x1): return lg(x0,0,x1,0,(0,(*SHD,.30)),(.16,(*SHD,.0)),(.26,(1,1,1,.20)),(.40,(1,1,1,0)),(.62,(*SHD,.0)),(1,(*SHD,.52)))
def hat():
    s,c=ctx(560,480);cx,cy,w0,w1,h=280,400,138,166,300
    el=lambda a,b,y:(c.save(),c.translate(cx,y),c.scale(a,b),c.arc(0,0,1,0,7),c.restore())
    el(228,52,cy);c.set_source_rgb(*hx('#21407f'));c.fill_preserve();c.set_source(lg(cx-228,0,cx+228,0,(0,(1,1,1,.12)),(.35,(1,1,1,0)),(.6,(*SHD,0)),(1,(*SHD,.45))));c.fill_preserve();ink(c);el(168,34,cy+4);c.set_source_rgba(.05,.05,.2,.35);c.fill()
    side=lambda u,v:(cx+(w0+(w1-w0)*v**1.4)*math.sin(u),cy-6-h*v+(30*(1-v)+24*v)*math.cos(u));N=7
    def seg(a,b,v0,v1): return [side(a,v0+(v1-v0)*j/14) for j in range(15)]+[side(a+(b-a)*j/10,v1) for j in range(1,11)]+[side(b,v1+(v0-v1)*j/14) for j in range(1,15)]+[side(b+(a-b)*j/10,v0) for j in range(1,10)]
    H=math.pi/2
    for i in range(N): a=-H+math.pi*i/N;path(c,seg(a,a+math.pi/N+.004,0,1));c.set_source_rgb(*hx('#d3202f' if i%2==0 else '#ffffff'));c.fill()
    path(c,seg(-H,H,0,.29));c.set_source_rgb(*hx('#21407f'));c.fill();path(c,seg(-H,H,0,1));c.set_source(cyl(c,cx-w1,cx+w1));c.fill_preserve();ink(c)
    for v in(.29,): c.new_path();[(c.move_to if j==0 else c.line_to)(*side(-H+math.pi*j/30,v)) for j in range(31)];ink(c,4)
    el(w1,24,cy-6-h);c.set_source_rgb(*hx('#efe9f4'));c.fill_preserve();c.set_source(lg(0,cy-30-h,0,cy+18-h,(0,(*SHD,.45)),(1,(*SHD,.05))));c.fill_preserve();ink(c);return arr(s)
def hatstar(): s,c=ctx(100,100);path(c,star(50,52,37));c.set_source_rgb(1,1,1);c.fill_preserve();ink(c,3.2);return arr(s)
def pero(col,dk,li):
    s,c=ctx(140,350);H=300;ctr=lambda v:70+10*math.sin(v*2.2);wd=lambda v:47*math.sin(math.pi*min(1,v*.93+.07))**.62
    p=[(ctr(v)-wd(v),330-H*v) for v in [i/40 for i in range(4,41)]]+[(ctr(v)+wd(v),330-H*v) for v in [1-i/40 for i in range(0,37)]]
    path(c,p);c.set_source_rgb(*hx(col));c.fill();c.save();path(c,p);c.clip()
    for i in range(9):                                             # ровные полосы-бородки
        v=.12+i*.10
        for sg in(-1,1): c.move_to(ctr(v),330-H*v);c.curve_to(ctr(v)+sg*20,330-H*v-14,ctr(v)+sg*40,330-H*v-34,ctr(v)+sg*56,330-H*v-62);c.set_line_width(7);c.set_source_rgba(*hx(dk),.75);c.stroke()
    c.save();c.translate(ctr(.8),330-H*.8);c.scale(25,36);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx(dk));c.fill();c.save();c.translate(ctr(.8),330-H*.79);c.scale(14,22);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*hx(li));c.fill()
    c.set_source(lg(24,0,120,0,(0,(1,1,1,.22)),(.4,(1,1,1,0)),(.55,(*SHD,0)),(1,(*SHD,.38))));c.paint();c.restore()
    c.new_path();[(c.move_to if j==0 else c.line_to)(ctr(j/20*.93),332-H*j/20*.93) for j in range(21)];c.set_line_width(6);c.set_source_rgb(*hx('#fff6d8'));c.stroke();path(c,p);ink(c,5);return arr(s)
def puch():
    s,c=ctx(180,200);c.move_to(66,192);c.curve_to(62,140,24,120,34,78);c.curve_to(42,26,138,26,146,78);c.curve_to(156,120,118,140,114,192);c.close_path();c.set_source_rgb(*hx('#2b2540'));c.fill_preserve();c.set_source(lg(30,0,150,0,(0,(1,1,1,.05)),(.28,(.75,.70,1,.42)),(.42,(1,1,1,0)),(1,(0,0,0,.35))));c.fill_preserve();ink(c)
    for x in(70,90,110): c.move_to(x,176);c.curve_to(x+(x-90)*.3,140,x+(x-90)*.9,100,x+(x-90)*.5,56);c.set_line_width(2.4);c.set_source_rgba(.05,.03,.12,.8);c.stroke()
    c.move_to(58,150);c.curve_to(76,162,104,162,122,150);c.line_to(120,130);c.curve_to(104,142,76,142,60,130);c.close_path();c.set_source_rgb(*hx('#d8152b'));c.fill_preserve();ink(c,4);return arr(s)
def konec(k):
    s,c=ctx(325,100);n=40;f=lambda u:45+9*math.sin(u*5.2+k*2);wd=lambda u:15+17*u;up=[(10+300*i/n,f(i/n)-wd(i/n)) for i in range(n+1)];lo=[(10+300*(1-i/n),f(1-i/n)+wd(1-i/n)) for i in range(n+1)];p=up+[(290,f(1))]+lo
    path(c,p);c.set_source_rgb(1,1,1);c.fill();c.save();path(c,p);c.clip()
    for sg in(-1,1): c.new_path();[(c.move_to if i==0 else c.line_to)(10+300*i/n,f(i/n)+sg*(wd(i/n)-9)) for i in range(n+1)];c.set_line_width(7);c.set_source_rgb(*hx('#d8152b'));c.stroke()
    c.set_source(lg(0,20,0,90,(0,(1,1,1,0)),(.5,(*SHD,.02)),(1,(*SHD,.38))));c.paint();c.set_source(lg(10,0,310,0,(0,(*SHD,.30)),(.14,(*SHD,0)),(.42,(*SHD,.20)),(.58,(*SHD,0)),(1,(*SHD,0))));c.paint();c.restore();path(c,p);ink(c,5);return arr(s)
def uzel(): s,c=ctx(90,80);c.save();c.translate(45,40);c.scale(30,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source(lg(15,20,75,64,(0,(*SHD,0)),(.5,(*SHD,.05)),(1,(*SHD,.40))));c.fill_preserve();ink(c,5);c.move_to(31,35);c.curve_to(40,45,52,44,61,36);ink(c,3);return arr(s)
def hvat():
    s,c=ctx(200,200);c.move_to(48,126);c.curve_to(34,60,70,38,100,38);c.curve_to(136,38,166,64,152,126);c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source(lg(60,40,156,130,(0,(*SHD,0)),(.55,(*SHD,.02)),(1,(*SHD,.38))));c.fill_preserve();ink(c)
    for x in(81,102,123): c.move_to(x,64);c.line_to(x+1,86);ink(c,3.4)
    for x,l in((58,46),(86,54),(114,54),(140,44)): c.new_path();c.arc(x,122,15.5,math.pi,0);c.line_to(x+15,118+l*.7);c.arc(x,118+l*.7,15,0,math.pi);c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source(lg(x-15,0,x+16,0,(0,(*SHD,0)),(.6,(*SHD,.02)),(1,(*SHD,.34))));c.fill_preserve();ink(c,4.4)
    return arr(s)
N=dict(hat=hat(),star=hatstar(),pero0=pero('#ffcf1c','#f39a12','#fff3a6'),pero1=pero('#12a94f','#0a7a38','#98ec70'),pero2=pero('#2168e0','#143f9e','#86c9ff'),puchok=puch(),konec0=konec(0),konec1=konec(1),uzel=uzel(),hvat=hvat())
OLD=dict(OD)
def tex(new,old,k):                                               # след кисти: только яркость старых мазков, без цвета
    ao=old[...,3:];l=(old[...,:3]/np.maximum(ao,1e-3)).mean(2);a=(ao[...,0]>.98).astype(np.float32);b=cv2.GaussianBlur(l*a,(0,0),9)/np.maximum(cv2.GaussianBlur(a,(0,0),9),1e-3);d=np.clip((l-b)*a,-.18,.18);d=cv2.GaussianBlur(d,(0,0),.8);return np.concatenate([np.clip(new[...,:3]*(1+k*d[...,None]),0,1)*1.,new[...,3:]],2)
for k in OD: OD[k]=N[k] if V=='A' else tex(N[k],OLD[k],.55)
for n in('us','br','jp'):
    new=sheet(n);o=core.SHEET[n].astype(np.float32)/255
    if V=='B': new=tex(np.dstack([new,np.ones(new.shape[:2],np.float32)]),np.dstack([o,np.ones(o.shape[:2],np.float32)]),.62)[...,:3]
    core.SHEET[n]=(np.clip(new,0,1)*255+.5).astype(np.uint8)
# тень и контур шара — гладкие, без штрихов
def smooth_():
    for k,(R_,S_,C_,q,x,y,z,d) in list(core._RES.items()):
        yy_,xx_=np.mgrid[0:S_,0:S_].astype(np.float32);X=(xx_-C_)/R_;Y=(yy_-C_)/R_;rr=np.sqrt(X*X+Y*Y);w=(rr<.96).astype(np.float32)
        m=np.mean([a[...,:3]*a[...,3:]+(1-a[...,3:])*.6 for a in q[0]],0);sg=R_*.10;b=cv2.GaussianBlur(m*w[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(w,(0,0),sg),1e-3)[...,None];b=np.clip(b*1.06,0,1.12)
        t=.026+.014*np.clip((X+Y)*.8,0,1);al=np.clip((rr-(1-t))*R_/1.6+.5,0,1)*np.clip((1.004-rr)*R_/1.4+.5,0,1);I_=np.dstack([np.full_like(rr,c_) for c_ in INKC2]+[al]).astype(np.float32)
        # блик оставляем, мелкие царапины блика сглажены
        core._RES[k]=(R_,S_,C_,[[np.dstack([b,np.ones_like(rr)]).astype(np.float32)]*3,q[1],[I_]*3],x,y,z,d)
setres(1.35);setres(1.);smooth_();core.MM,core.GG,core.II=core._RES[1.][3];F._F.clear()
def snap():
    b=img('hall3.jpg').copy()
    for (n,g,x) in (('us',dict(CALM,mc=.05,mw=.2),430),('br',GRIN,960),('jp',WORRY,1490)): b=odet(b,n,g,{'us':0,'br':40,'jp':80}[n],x,950,212)
    return b
if __name__=='__main__': cv2.imwrite(OUTF,snap()[...,::-1],[1,95])
