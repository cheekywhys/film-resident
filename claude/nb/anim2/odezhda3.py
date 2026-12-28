# odezhda3.py — шляпы uy ar es fr en той же кистью
import sys;ARG=sys.argv[1:];sys.argv=['odezhda.py','нет']
exec(open('odezhda.py').read().replace('u+w*.6+(v-u-w*1.2)*i/3','u+w*.85+(v-u-w*1.7)*i/3').replace('L.stroke(LIN,col,w*.22,','L.stroke(LIN,col,w*.30,'))
def crv(*K_,n=14): return [(x,y) for x,y,_ in smooth([(a,b,.5) for a,b in K_],step=9)]
sh=soft
def curls(L,pts,cols,r=(10,20)):                                   # завитки
    for x,y in pts:
        q=r[0]+(r[1]-r[0])*rnd.random();a=rnd.random()*6.28;d=1 if rnd.random()<.5 else -1
        L.stroke(RIG,cols[rnd.randrange(len(cols))],4.5,[(x+q*(1-i/11)*math.cos(a+d*i*.62),y+q*(1-i/11)*math.sin(a+d*i*.62),.35+.45*math.sin(i/9*3.1)) for i in range(10)],speed=6000,lock=True,opaque=.85)
def inpts(p,n):
    o=[];x0,x1=min(a for a,b in p),max(a for a,b in p);y0,y1=min(b for a,b in p),max(b for a,b in p)
    while len(o)<n:
        q=(x0+(x1-x0)*rnd.random(),y0+(y1-y0)*rnd.random())
        if inside(p,*q):o.append(q)
    return o
def bumpy(P_,r,amp,n):                                              # волнистый край вдоль замкнутой линии
    S_=[0]
    for a,b in zip(P_,P_[1:]):S_.append(S_[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    o=[];cx=sum(a for a,_ in P_)/len(P_);cy=sum(b for _,b in P_)/len(P_)
    for i in range(n*8):
        s=S_[-1]*i/(n*8);k=max(j for j in range(len(S_)) if S_[j]<=s);k=min(k,len(P_)-2);u=(s-S_[k])/max(1e-6,S_[k+1]-S_[k]);x=P_[k][0]+(P_[k+1][0]-P_[k][0])*u;y=P_[k][1]+(P_[k+1][1]-P_[k][1])*u
        tx,ty=P_[k+1][0]-P_[k][0],P_[k+1][1]-P_[k][1];d=math.hypot(tx,ty)+1e-6;nx,ny=ty/d,-tx/d
        if (x-cx)*nx+(y-cy)*ny<0:nx,ny=-nx,-ny
        e=amp*abs(math.sin(math.pi*i/8));o.append((x+nx*e,y+ny*e))
    return o
def uy():                                                           # шляпа гаучо: корень (300,262)
    L=Layer();b=el(300,250,262,58);pf(L,b,'#9a5a28',11,150,0,ln=36);sh(L,el(300,276,220,34,.2,2.9,12),'#4a230e',40,.5);sh(L,el(280,238,220,34,2.7,4.0,8),'#e2a766',24,.45);ink(L,b,5)
    for t in(.8,1.2,1.7,2.1):ink(L,el(300,250,248,49,t,t+.26,6),2.2)
    B_=Layer();c=crv((168,248),(172,190),(186,128),(214,108),(300,98),(386,108),(414,128),(428,190),(432,248))+crv((432,248),(300,284),(168,248));pf(B_,c,'#a8652e',11,130,1.4,ln=36)
    sh(B_,[(408,130),(416,190),(420,250)],'#45200c',54,.55);sh(B_,[(212,130),(204,180),(202,230)],'#efb877',26,.45);sh(B_,[(240,116),(300,112),(360,118)],'#6b3817',18,.5)
    bd=crv((170,212),(300,246),(430,212))+[(432,248)]+crv((432,248),(300,284),(168,248));pf(B_,bd,'#3f9fe0',8,60,.05,ln=20);sh(B_,[(418,222),(420,250)],'#153f7a',40,.5);sh(B_,[(210,236),(214,256)],'#bfe4ff',20,.4)
    ink(B_,crv((170,212),(300,246),(430,212)),3.6);ink(B_,crv((168,248),(300,284),(432,248)),3.6);ink(B_,c,5);out(L,'gaucho',600,340,[B_])
def ar():                                                           # кудри + повязка: корень (340,262); центр шара (340,460)
    C_=lambda a,r:(340+r*math.cos(math.radians(a)),460+r*math.sin(math.radians(a)))
    base=[C_(a,296+44*math.sin(math.radians(a-180))) for a in range(188,353,6)]
    p=bumpy(base+base[-1:],0,34,11)+[C_(352,246),C_(340,238)]+crv((564,340),(520,296),(430,282),(340,280),(250,282),(160,296),(116,340))+[C_(200,238),C_(188,250)]
    L=Layer();pf(L,p,'#2a2030',11,60,1.2,ln=24);I_=inpts(p,300);curls(L,I_,['#4b3a55','#5d4a6a','#3a2c40','#17111c','#6f5b80'],(12,25))
    sh(L,[C_(a,300) for a in range(310,350,8)],'#0d0912',60,.45);sh(L,[C_(a,330) for a in range(215,262,9)],'#8d79a6',26,.35);ink(L,p+p[:1],5)
    for x,y in I_[:46]:
        q=15+J(4);a=rnd.random()*6.28;ink(L,[(x+q*(1-i/12)*math.cos(a+i*.6),y+q*(1-i/12)*math.sin(a+i*.6)) for i in range(9)],2.2,True)
    B_=Layer();t=crv((112,318),(200,266),(340,250),(480,266),(568,318));u=crv((580,362),(486,306),(340,290),(194,306),(100,362));b=t+u;pf(B_,b,'#fbf7ec',8,70,.05,ln=24)
    for k in(.17,.83):
        B_.stroke(LIN,'#4aa9e6',9,[(x*(1-k)+X*k,y*(1-k)+Y*k,.8) for (x,y),(X,Y) in zip(t[::3],u[::-1][::3])],lock=True)
    sh(B_,[(560,330),(520,306)],'#6f7db4',34,.5);ink(B_,b+b[:1],8);out(L,'kudri',680,480,[B_])
def es():                                                           # монтера тореро: корень (270,262)
    L=Layer();p=crv((92,262),(60,226),(34,176),(48,122),(98,104),(140,122),(176,96),(270,82),(364,96),(400,122),(442,104),(492,122),(506,176),(480,226),(448,262))+crv((448,262),(270,300),(92,262));pf(L,p,'#2b2436',11,60,.4,ln=24)
    I_=inpts(p,300);curls(L,I_,['#4a4060','#5c5078','#393049','#16111e','#75679a'],(8,15));sh(L,[(470,130),(474,190),(440,250)],'#0c0812',60,.5);sh(L,[(78,126),(64,160)],'#9c8dc4',26,.4);sh(L,[(190,116),(270,104),(340,112)],'#8a7bb0',20,.35)
    for a in(((146,124),(132,170),(140,214),(158,262)),((394,124),(408,170),(400,214),(382,262))):sh(L,crv(*a),'#07050b',22,.7);ink(L,crv(*a),4.6)
    ink(L,p+p[:1],5);B_=Layer();b=crv((94,256),(270,292),(446,256))+crv((452,284),(270,322),(88,284));pf(B_,b,'#e0a21c',7,50,.03,ln=18);ink(B_,b+b[:1],3.6)
    for i in range(17):x=112+i*20;y=272+34*math.sin((x-90)/360*3.14);B_.stroke(LIN,'#8a4d0c',4.5,[(x-4,y-9,.7),(x+5,y+9,.7)],lock=True)
    F_=Layer();cx,cy=424,246                                         # гвоздика
    for r,n,c in((58,9,'#b3142a'),(42,8,'#dc2238'),(26,6,'#ff5060')):
        for i in range(n):
            a=i*6.283/n+r;q=el(cx+r*.62*math.cos(a),cy+r*.62*math.sin(a),r*.46,r*.46,0,6.28,14);pf(F_,q,c,6,8,a,ln=9);ink(F_,q,2.2)
    out(L,'montera',540,340,[B_,F_])
def fr():                                                           # берет: корень (300,262)
    L=Layer();p=crv((150,262),(84,250),(36,214),(34,160),(92,112),(210,82),(340,74),(470,92),(552,138),(574,190),(540,236),(450,262))+crv((450,262),(300,290),(150,262));pf(L,p,'#d0213a',12,190,-.05,ln=46)
    sh(L,[(560,170),(540,220),(450,250)],'#5e0a1e',60,.55);sh(L,[(60,216),(150,248),(300,262),(430,252)],'#7a0f26',30,.45);sh(L,[(90,146),(190,108),(300,96)],'#ff8f8f',26,.5)
    for a in(((300,104),(210,130),(130,180)),((312,104),(330,160),(326,220)),((330,100),(430,130),(500,180))):sh(L,crv(*a),'#8f1229',14,.45);ink(L,crv(*a)[3:],1.8)
    ink(L,p+p[:1],5);B_=Layer();b=crv((148,250),(300,280),(452,250))+crv((458,282),(300,316),(142,282));pf(B_,b,'#8f1229',8,50,.03,ln=20);ink(B_,b+b[:1],4)
    S_=Layer();q=crv((304,104),(300,76),(310,48),(326,46),(326,76),(328,104));pf(S_,q,'#b81a32',6,8,1.5,ln=9);ink(S_,q,3.6);out(L,'beret',610,340,[B_,S_])
def en():                                                           # медвежья шапка гвардейца: корень (230,470)
    base=crv((66,470),(40,380),(36,250),(70,130),(140,60),(230,38),(320,60),(390,130),(424,250),(420,380),(394,470));p=bumpy(base,0,9,34)+crv((394,470),(230,506),(66,470))
    L=Layer();pf(L,p,'#2c2430',12,40,1.4,ln=30)
    for i,(x,y) in enumerate(inpts(p,620)):
        a=math.atan2(y-300,(x-230)*1.0)*.0+1.5708+(x-230)/200*-.55;l=26+20*rnd.random();L.stroke(RIG,('#4a3d52','#3a2f42','#5d4e68','#15101a','#74638a')[i%5],4.5,[(x,y,.7),(x+l*.5*math.cos(a)+J(4),y+l*.5*math.sin(a),.6),(x+l*math.cos(a)+J(6),y+l*math.sin(a),.05)],speed=6000,lock=True,opaque=.85)
    sh(L,[(372,130),(396,260),(384,420)],'#0a070e',86,.5);sh(L,[(116,130),(82,240),(84,350)],'#9b88b4',34,.4);ink(L,p+p[:1],4.6)
    for i in range(0,len(base),3):
        x,y=base[i];s=-1 if x<230 else 1;ink(L,[(x,y),(x+s*7,y+14),(x+s*4,y+26)],2.6)
    P_=Layer();q=crv((388,430),(424,360),(440,280),(430,214),(410,250),(388,330),(372,410));pf(P_,q,'#f8f3e6',7,30,1.4,ln=20);pf(P_,crv((436,300),(441,270),(430,214),(410,250),(398,296)),'#d8243a',7,16,1.4,ln=16);ink(P_,q+q[:1],3.6)
    B_=Layer();b=crv((62,456),(230,492),(398,456))+crv((400,484),(230,522),(60,484));pf(B_,b,'#e3a51f',7,50,.03,ln=18);ink(B_,b+b[:1],3.6)
    for i in range(16):x=80+i*20;y=470+36*math.sin((x-62)/336*3.14);ink(B_,el(x,y,8,8,0,6.28,8),1.8)
    out(L,'medved',470,530,[P_,B_])
def ser(k):                                                          # чёрное без лилового, готовая od_*.png
    a=np.array(Image.open(f'od_{k}.png')).astype(float);c=a[...,:3];m=c.max(2);t=(m<190)&(c[...,2]>c[...,0]-4) if k=='montera' else (m<140)&((m-c.min(2))<60);w=t[...,None]*.6;g=c.mean(2,keepdims=True);a[...,:3]=c*(1-w)+w*g*[.93,.92,1.03];Image.fromarray(a.clip(0,255).astype('uint8')).save(f'od_{k}.png')
CH_=dict(ar='kudri',es='montera',en='medved')
def go(f):
    rnd.seed(3+ord(f[0]));globals()[f]()
    if f in CH_:ser(CH_[f])
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:p.map(go,ARG or ['uy','ar','es','fr','en'],chunksize=1)
