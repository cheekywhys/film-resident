# oblozhka.py out.jpg — обложка «Закулисья»: США бежит на нас, за спиной глаза, на полу шапки пропавших
import sys;out=sys.argv[1];sys.argv=['x']
from et11 import *
from odet import OD
def hat(bg,k,X,Y,w,an,sh=1.):
    im=OD[k];q=w/im.shape[1];a=im[...,3];ys=np.where(a.max(1)>.3)[0];b=ys[-1];c,s=math.cos(an)*q,math.sin(an)*q;B=np.array([[c,-s],[s,c]])
    u,cc=surf();cc.save();cc.translate(X+w*.03,Y-w*(.13 if k!="tyurban" else .08));cc.scale(1,.17)
    g=cairo.RadialGradient(0,0,w*.1,0,0,w*.62);g.add_color_stop_rgba(0,.04,.02,0,.85*sh);g.add_color_stop_rgba(.65,.04,.02,0,.6*sh);g.add_color_stop_rgba(1,.04,.02,0,0);cc.set_source(g);cc.arc(0,0,w*.62,0,7);cc.fill();cc.restore();bg=lay(bg,u)
    return paste(bg,im,np.c_[B,np.array([X,Y-w*.10])-B@[im.shape[1]/2,b-im.shape[0]*.12]])
L=im_('komnaty.jpg');D=light(im_('komnaty_tt.jpg'),.55);z=1.18;M=np.float32([[z,0,960-930*z],[0,z,500-520*z]]);L,D=[cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_CUBIC) for i in(L,D)]
EX,EY=905,395
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((xx-EX)/1.15)**2+((yy-EY))**2);m=np.clip((d-300)/470,0,1);m=(m*m*(3-2*m))[...,None];bg=(L.astype(np.float32)*m*1.24+D*(1-m)*.10);g_=bg.mean(2,keepdims=True);bg=np.clip(g_+(bg-g_)*1.25,0,255).astype(np.uint8)
s,c=surf()
for sg in(-1,1):
    ex,ey=EX-30+sg*140,EY-20;g=cairo.RadialGradient(ex,ey,80,ex,ey,210);g.add_color_stop_rgba(0,1,.95,.7,.42);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.arc(ex,ey,260,0,7);c.fill()
    c.save();c.move_to(ex-sg*170,ey-20);c.line_to(ex+sg*170,ey-165);c.line_to(ex+sg*170,ey+200);c.line_to(ex-sg*170,ey+200);c.close_path();c.clip();c.save();c.translate(ex,ey);c.scale(100,122);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(1,.99,.94);c.fill();c.restore()
    c.set_source_rgb(.02,.02,.03);c.arc(ex+22,ey+38,25,0,7);c.fill()
bg=lay(bg,s)
bg=hat(bg,'kolpak',330,760,250,-.35);bg=hat(bg,'tyurban',1035,1015 if 0 else 850,215,.12)
u_=OD['uho']
for sg in(1,-1):                                                    # уши разметались по полу
    k=.62;an=.16+sg*-1.15;c_,s_=math.cos(an)*k,math.sin(an)*k;B=np.array([[c_*sg,-s_],[s_*sg,c_]]);bg=paste(bg,u_,np.c_[B,np.array([420+sg*165,905+sg*30])-B@[u_.shape[1]/2,40]])
bg=hat(bg,'ushanka',420,1010,430,.16)
g=dict(SCARE,U=.31,D=.29,ps=.06,yaw=-.10,px=-.25,py=.0,cl=.50,cu=-.10,mw=.26,my=.27)
bg=ball(bg,'us',g,31,1435,1050,330,34,-.03,.13,None,dark=0.)
s,c=surf()                                                          # пот
for x,y,r,a in((1075,560,26,-.9),(1050,690,20,-1.2),(1800,600,26,.9),(1835,730,20,1.2)):
    c.save();c.translate(x,y);c.rotate(a);c.move_to(0,-r*1.9);c.curve_to(r*1.2,-r*.2,r,r,0,r);c.curve_to(-r,r,-r*1.2,-r*.2,0,-r*1.9);c.restore();c.set_source_rgb(.62,.86,1);c.fill_preserve();c.set_source_rgb(.08,.16,.30);c.set_line_width(5);c.stroke()
bg=lay(bg,s);bg=vign(bg,.30);cv2.imwrite(out,bg[...,::-1],[1,96])
