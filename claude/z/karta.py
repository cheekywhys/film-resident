# karta.py — плакат с картой мира, на которой забыли Новую Зеландию → e/karta.jpg (3840x2160). Данные Natural Earth (общественное достояние)
import sys;sys.path.append('/usr/local/lib/python3.13/site-packages')
import shapefile,cairo,math,random,cv2,numpy as np
S='/tmp/gp/x/geopandas/datasets/naturalearth_lowres/naturalearth_lowres';W,H=3840,2160
def P(lon,lat):
    a=math.radians(max(-58,min(84,lat)));y=1.25*math.log(math.tan(math.pi/4+.4*a));lon=(lon+180+0)%360 if abs(lon)<180 else lon+180;return 260+lon/360*(W-520),1240-y*(W-520)/(2*math.pi)*.97
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s);c.set_source_rgb(.45,.27,.13);c.paint();c.set_source_rgb(.30,.17,.07);c.rectangle(70,70,W-140,H-140);c.fill();c.set_source_rgb(.96,.91,.78);c.rectangle(95,95,W-190,H-190);c.fill();c.set_source_rgb(.62,.83,.91);c.rectangle(170,170,W-340,H-340);c.fill()
c.save();c.rectangle(170,170,W-340,H-340);c.clip();c.set_source_rgba(1,1,1,.35);c.set_line_width(4)
for lo in range(-180,181,30): c.move_to(P(lo+(.01 if lo<0 else -.01),84)[0],170);c.line_to(P(lo+(.01 if lo<0 else -.01),84)[0],H-170);c.stroke()
for la in range(-45,76,15): c.move_to(170,P(0,la)[1]);c.line_to(W-170,P(0,la)[1]);c.stroke()
r=shapefile.Reader(S,encoding='latin1');nm=[f[0] for f in r.fields[1:]];CO=((.98,.80,.42),(.95,.62,.45),(.70,.82,.48),(.86,.62,.78),(.97,.89,.55),(.55,.76,.60),(.93,.72,.66));c.set_line_join(1)
for sh in r.shapeRecords():
    d=dict(zip(nm,sh.record));n=d.get('name') or d.get('NAME')
    if n in('New Zealand','Antarctica'): print('нет:',n);continue
    q=sh.shape;pts=q.points;pa=list(q.parts)+[len(pts)];rn=random.Random(n+'a');c.new_path()
    for a,b in zip(pa,pa[1:]):
        L=[P(*p) for p in pts[a:b-1]]
        if len(L)<3: continue
        M=[((L[k][0]+L[k-1][0])/2,(L[k][1]+L[k-1][1])/2) for k in range(len(L))]          # скруглённые берега
        c.move_to(*M[0])
        for k in range(len(L)): e=M[(k+1)%len(L)];p=L[k];m=M[k];c.curve_to(m[0]+(p[0]-m[0])*.8,m[1]+(p[1]-m[1])*.8,e[0]+(p[0]-e[0])*.8,e[1]+(p[1]-e[1])*.8,*e)
        c.close_path()
    c.set_source_rgb(*rn.choice(CO));c.fill_preserve();c.set_source_rgb(.33,.22,.14);c.set_line_width(5);c.stroke()
c.restore();c.set_source_rgb(.33,.22,.14);c.set_line_width(9);c.rectangle(170,170,W-340,H-340);c.stroke()
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy();n=np.random.RandomState(1).normal(0,3,(H,W,1));a=np.clip(a+n,0,255).astype(np.uint8);cv2.imwrite('/home/claude/zak/e/karta.jpg',a,[1,88]);print('Новая Зеландия была бы',P(174,-41),'Австралия',P(134,-25))
