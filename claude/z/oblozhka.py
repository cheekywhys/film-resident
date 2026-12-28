# oblozhka.py out.jpg — обложка «Закулисья»: США бежит на нас, за спиной глаза, на полу шапки пропавших
import sys;out=sys.argv[1];sys.argv=['x']
from et11 import *
from odet import OD
def hat(bg,k,X,Y,w,an,sh=1.):
    im=OD[k];q=w/im.shape[1];a=im[...,3];ys=np.where(a.max(1)>.3)[0];b=ys[-1];c,s=math.cos(an)*q,math.sin(an)*q;B=np.array([[c,-s],[s,c]])
    u,cc=surf();cc.save();cc.translate(X+w*.03,Y-w*(.13 if k!="tyurban" else .08));cc.scale(1,.17)
    g=cairo.RadialGradient(0,0,w*.1,0,0,w*.62);g.add_color_stop_rgba(0,.04,.02,0,.85*sh);g.add_color_stop_rgba(.65,.04,.02,0,.6*sh);g.add_color_stop_rgba(1,.04,.02,0,0);cc.set_source(g);cc.arc(0,0,w*.62,0,7);cc.fill();cc.restore();bg=lay(bg,u)
    return paste(bg,im,np.c_[B,np.array([X,Y-w*.10])-B@[im.shape[1]/2,b-im.shape[0]*.12]])
L=im_('komnaty.jpg');D=light(im_('komnaty_tt.jpg'),.55);z=1.10;M=np.float32([[z,0,900-960*z],[0,z,478-500*z]]);L,D=[cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_CUBIC) for i in(L,D)]
EX,EY=885,470
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((xx-EX)/1.15)**2+((yy-EY))**2);m=np.clip((d-215)/300,0,1);m=(m*m*(3-2*m))[...,None];bg=(L.astype(np.float32)*m*1.22+D*(1-m)*.10);g_=bg.mean(2,keepdims=True);bg=np.clip(g_+(bg-g_)*1.25,0,255).astype(np.uint8)
def ruka(c,P,F_,w=30.):                                              # длинная чёрная рука: плечо-локоть-кисть, пальцы с когтями
    def tb(L,w0,w1):                                                # гладкая сужающаяся трубка
        L=[np.array(p,float) for p in L];Q=[];n=len(L)
        for k in range(n-1):
            a,b_,c_,d_=L[max(k-1,0)],L[k],L[k+1],L[min(k+2,n-1)]
            for u in np.linspace(0,1,14,endpoint=k==n-2): Q.append(.5*((2*b_)+(-a+c_)*u+(2*a-5*b_+4*c_-d_)*u*u+(-a+3*b_-3*c_+d_)*u**3))
        Q=np.array(Q);t=np.gradient(Q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;nn=np.c_[-t[:,1],t[:,0]];r=np.linspace(w0,w1,len(Q))[:,None];A_=Q+nn*r;B_=Q-nn*r
        c.move_to(*A_[0]);[c.line_to(*p) for p in A_[1:]];[c.line_to(*p) for p in B_[::-1]];c.close_path()
    for pas in(0,1):                                                # 0 — светлая кайма, 1 — чёрное тело
        def go():
            if pas==0: c.set_source_rgb(.62,.50,.24);c.set_line_width(9);c.set_line_join(1);c.stroke()
            else: c.set_source_rgb(.035,.03,.04);c.fill()
        tb(P,w*1.05,w*.62);go()
        for x,y,r in((P[len(P)//2][0],P[len(P)//2][1],w*1.12),(P[-1][0],P[-1][1],w*1.35)): c.new_path();c.arc(x,y,r,0,7);go()
        for f in F_: tb([P[-1]]+list(f),w*.60,w*.05);go();[ (c.new_path(),c.arc(q[0],q[1],w*.50*(1-.25*j),0,7),go()) for j,q in enumerate(f[:-1])]
def ruki(bg,L):
    s,c=surf();[ruka(c,*q) for q in L];a_=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);a_[:]=np.clip(a_*np.clip((d-215)/150,0,1)[...,None],0,255).astype(np.uint8);s.mark_dirty();o=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,3].astype(np.float32)/255;sh=cv2.GaussianBlur(np.roll(o,(26,20),(0,1)),(0,0),14)[...,None];bg=np.clip(bg*(1-.45*sh),0,255).astype(np.uint8);return lay(bg,s)
s,c=surf()
for sg in(-1,1):
    ex,ey=EX-10+sg*128,EY-25;g=cairo.RadialGradient(ex,ey,80,ex,ey,210);g.add_color_stop_rgba(0,1,.95,.7,.30);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.arc(ex,ey,260,0,7);c.fill()
    c.save();c.move_to(ex-sg*170,ey-20);c.line_to(ex+sg*170,ey-165);c.line_to(ex+sg*170,ey+200);c.line_to(ex-sg*170,ey+200);c.close_path();c.clip();c.save();c.translate(ex,ey);c.scale(92,112);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,.99,.94);c.fill();c.restore()
    c.set_source_rgb(.02,.02,.03);c.arc(ex+22,ey+38,25,0,7);c.fill()
bg=lay(bg,s)
bg=hat(bg,'kolpak',165,790,235,-.30);bg=hat(bg,'tyurban',745,905,250,-.10)
u_=OD['uho']
for sg in(1,-1):                                                    # уши разметались по полу
    k=.62;an=.16+sg*-1.15;c_,s_=math.cos(an)*k,math.sin(an)*k;B=np.array([[c_*sg,-s_],[s_*sg,c_]]);bg=paste(bg,u_,np.c_[B,np.array([420+sg*165,905+sg*30])-B@[u_.shape[1]/2,40]])
bg=hat(bg,'ushanka',420,1010,430,.16)
bg=ruki(bg,[([(720,520),(440,235),(395,600)],[((292,628),(212,700),(182,818)),((318,700),(262,800),(262,922)),((395,730),(392,840),(410,962)),((470,695),(532,790),(548,912)),((492,610),(585,650),(640,752))],31.)])
g=dict(SCARE,U=.31,D=.29,ps=.06,yaw=-.10,px=-.25,py=.0,cl=.50,cu=-.10,mw=.26,my=.27)
bg=ball(bg,'us',g,31,1435,1050,330,34,-.03,.13,None,dark=0.)
bg=ruki(bg,[([(930,560),(925,900),(1080,800)],[((1140,712),(1222,690),(1300,735)),((1172,768),(1262,770),(1332,832)),((1172,832),(1252,862),(1300,942)),((1142,882),(1198,940),(1222,1022)),((1075,712),(1108,635),(1176,600))],30.)])
s,c=surf()                                                          # пот
for x,y,r,a in((1150,420,24,-.7),(1790,470,22,.6),(1800,600,26,.9),(1835,730,20,1.2)):
    c.save();c.translate(x,y);c.rotate(a);c.move_to(0,-r*1.9);c.curve_to(r*1.2,-r*.2,r,r,0,r);c.curve_to(-r,r,-r*1.2,-r*.2,0,-r*1.9);c.restore();c.set_source_rgb(.62,.86,1);c.fill_preserve();c.set_source_rgb(.08,.16,.30);c.set_line_width(5);c.stroke()
bg=lay(bg,s);bg=vign(bg,.30);cv2.imwrite(out,bg[...,::-1],[1,96])
