# bystro.py — те же мазки, но кисть не перечитывается с диска на каждый мазок. Подключать ДО shariki
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'anim2'))
import hand,math
from lib import brushsettings,helpers;from lib.eotf import eotf
IX={k:v.index for k,v in brushsettings.settings_dict.items()};_H={}
from hand import B,BR,rgb,smooth,STAT
_old=hand.Layer.stroke;_T={};_K={}
def setc(b,col):
    if col not in _H: h=helpers.rgb_to_hsv(*rgb(col));_H[col]=helpers.transform_hsv(h,eotf()) if eotf()!=1. else h
    for k,v in zip(('color_h','color_s','color_v'),_H[col]): b.set_base_value(IX[k],v)
def stroke(s,name,col,size,P,lock=False,erase=False,speed=900,**kw):
    key=(name,lock,erase,tuple(sorted(kw)))
    if key not in _K:
        if name not in _T:_T[name]=open(BR+name+'.myb').read()
        bi=B.BrushInfo(_T[name])
        if lock: bi.set_base_value('lock_alpha',1.0)
        if erase: bi.set_base_value('eraser',1.0)
        _K[key]=[B.Brush(bi),None,None,{}]
    q=_K[key];b=q[0];I=b.brushinfo
    if q[1]!=col: setc(b,col);q[1]=col
    if q[2]!=size: b.set_base_value(IX['radius_logarithmic'],math.log(size));q[2]=size
    for k,v in kw.items():
        if q[3].get(k)!=v: b.set_base_value(IX[k],v);q[3][k]=v
    pts=smooth(P);sb=s.s.backend;st=b.stroke_to
    for att in range(4):
        x,y,_=pts[0];s.s.begin_atomic();b.reset()
        st(sb,float(x),float(y),0.,0.,0.,10.,1.,0.,0.);st(sb,float(x),float(y),0.,0.,0.,.01,1.,0.,0.);px,py=x,y
        for x,y,p in pts:
            st(sb,float(x),float(y),float(max(0,min(1,p))),0.,0.,max(.004,math.hypot(x-px,y-py)/speed),1.,0.,0.);px,py=x,y
        st(sb,float(px),float(py),0.,0.,0.,.02,1.,0.,0.)
        if any(r[2]>0 and r[3]>0 for r in s.s._backend.end_atomic()): return
hand.Layer.stroke=stroke
