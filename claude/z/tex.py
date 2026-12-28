# tex.py — картинки для 3D-мест «Закулисья»: обои, этикетки (все марки выдуманы). python3 tex.py
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,random,math,glob,os
random.seed(2);np.random.seed(2);D='tex/'
FT=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f];FN=next((f for f in FT if 'DejaVuSans-Bold' in f),FT[0])
F=lambda s:ImageFont.truetype(FN,s)
def nz(w,h,q,oct=4):
    o=np.zeros((h,w),np.float32);a=1;t=0
    for k in range(oct): m=np.random.rand(max(2,h//q+1),max(2,w//q+1)).astype(np.float32);m[-1]=m[0];m[:,-1]=m[:,0];o+=a*cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;q=max(2,q//2)
    return o/t
def wall():                                                       # обои: полоса с узором-стрелкой, 1,2 м на 1024 точки
    S=1024;im=Image.new('RGB',(S,S),(214,178,74));d=ImageDraw.Draw(im)
    for i in range(8): x=i*128;d.rectangle((x+52,0,x+75,S),fill=(203,165,62));d.line((x+50,0,x+50,S),fill=(184,146,48),width=3);d.line((x+77,0,x+77,S),fill=(184,146,48),width=3)
    for i in range(8):
        for j in range(9):
            cx=i*128;cy=j*128+(64 if i%2 else 0)
            for q,c,w in((0,(176,136,42),7),(16,(190,150,54),5)): d.line((cx-26+q*.4,cy+22-q,cx,cy-8-q,cx+26-q*.4,cy+22-q),fill=c,width=w)
            d.ellipse((cx-6,cy+20,cx+6,cy+32),fill=(170,128,38))
            if i==0:
                for q,c,w in((0,(176,136,42),7),(16,(190,150,54),5)): d.line((S-26+q*.4,cy+22-q,S,cy-8-q,S+26-q*.4,cy+22-q),fill=c,width=w)
    a=np.array(im).astype(np.float32);a*=(.93+.14*nz(S,S,8,2))[...,None];Image.fromarray(a.clip(0,255).astype(np.uint8)).save(D+'wall.png')
def star(d,x,y,r,c,n=5,k=.42): d.polygon([(x+(r if i%2==0 else r*k)*math.sin(i*math.pi/n),y-(r if i%2==0 else r*k)*math.cos(i*math.pi/n)) for i in range(2*n)],fill=c)
def txt(d,x,y,t,s,c,o=None,w=0):
    f=F(s)
    while d.textlength(t,font=f)>470: s-=4;f=F(s)
    d.text((x,y),t,font=f,fill=c,anchor='mm',stroke_width=w,stroke_fill=o)
def box_(n,bg,name,sub,art,c2=(255,255,255),W=512,H=720):
    im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im);d.ellipse((-80,-190,W+80,250),fill=c2);txt(d,W//2,120,name,110,bg if sum(c2)>500 else (255,255,255),(255,255,255) if sum(c2)<500 else None,0);art(d,W//2,450);d.rectangle((0,H-72,W,H),fill=c2);txt(d,W//2,H-36,sub,46,bg if sum(c2)>500 else (255,255,255));im.save(D+n+'.png')
def bowl(c,b=(255,255,255)):
    def f(d,x,y):
        for i in range(60): a=random.random()*6.28;r=130*math.sqrt(random.random());X=x+r*1.15*math.cos(a);Y=y-40+r*.45*math.sin(a);d.ellipse((X-24,Y-24,X+24,Y+24),fill=c,outline=tuple(int(q*.7) for q in c),width=4);d.ellipse((X-8,Y-8,X+8,Y+8),fill=tuple(int(q*.6) for q in c))
        d.pieslice((x-180,y-160,x+180,y+170),0,180,fill=b,outline=(60,60,80),width=5)
    return f
def sun_(c): 
    def f(d,x,y): star(d,x,y,190,(255,255,255),14,.72);star(d,x,y,165,c,14,.72);d.ellipse((x-62,y-20,x-30,y+20),fill=(20,20,30));d.ellipse((x+30,y-20,x+62,y+20),fill=(20,20,30));d.arc((x-60,y-10,x+60,y+80),10,170,fill=(20,20,30),width=11)
    return f
def fruit(c):
    def f(d,x,y): [(d.ellipse((X-85,Y-85,X+85,Y+85),fill=c,outline=(255,255,255),width=7),d.ellipse((X-50,Y-55,X-20,Y-25),fill=(255,255,255))) for X,Y in((x-80,y+20),(x+80,y+20),(x,y-85))];d.polygon(((x,y-165),(x+80,y-225),(x+50,y-150)),fill=(40,150,50))
    return f
def toast(d,x,y): d.rounded_rectangle((x-170,y-60,x+170,y+130),50,fill=(214,220,230),outline=(60,60,80),width=7);[d.rounded_rectangle((x+q-60,y-170,x+q+60,y-20),26,fill=(228,160,76),outline=(140,80,30),width=7) for q in(-75,75)];d.rectangle((x-170,y-40,x+170,y+60),fill=(214,220,230));d.ellipse((x+90,y+40,x+140,y+90),fill=(220,40,40))
def cow(d,x,y): d.ellipse((x-130,y-130,x+130,y+130),fill=(255,255,255),outline=(30,30,40),width=8);d.ellipse((x-110,y-90,x-20,y+10),fill=(30,30,40));d.ellipse((x-85,y+20,x+85,y+120),fill=(250,170,180));[d.ellipse((x+q-16,y-50,x+q+16,y-10),fill=(255,255,255) if q<0 else (30,30,40)) for q in(-55,55)];[d.ellipse((x+q-12,y+55,x+q+12,y+85),fill=(170,80,100)) for q in(-35,35)]
def bub(d,x,y): [(d.ellipse((x+a-r,y+b-r,x+a+r,y+b+r),fill=(180,225,255),outline=(255,255,255),width=8),d.ellipse((x+a-r*.5,y+b-r*.6,x+a-r*.15,y+b-r*.25),fill=(255,255,255))) for a,b,r in((-90,40,85),(80,60,100),(10,-80,75),(120,-90,40),(-110,-90,45))]
box_('b0',(214,30,38),'CRUNCHO','BIG BOX',bowl((246,186,60)));box_('b1',(250,176,16),'SUNNY O','MORE SUN',sun_((255,120,20)),(200,40,30));box_('b2',(20,92,196),'MOO','100% MOO',cow);box_('b3',(16,140,72),'FROOTY','VERY FRUITY',fruit((236,50,60)));box_('b4',(120,40,160),'NIGHT-O','CEREAL',bowl((240,120,190)));box_('b5',(20,150,170),'SUDS','EXTRA CLEAN',bub);box_('b6',(236,104,20),'OJ','NO PULP',fruit((255,160,30)));box_('toaster',(36,52,120),'TOASTER','12 PACK? WHY NOT',toast,(255,255,255),720,620)
def lab(n,bg,t,c,st=None,W=1024,H=300):                            # круговая этикетка, рисунок дважды
    im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
    if st: [d.rectangle((i*64,0,i*64+31,H),fill=st) for i in range(16)]
    d.rectangle((0,0,W,22),fill=c);d.rectangle((0,H-22,W,H),fill=c)
    for x in(256,768): d.ellipse((x-215,H//2-108,x+215,H//2+108),fill=c);txt(d,x,H//2,t,92,bg if not st else (255,255,255))
    im.save(D+n+'.png')
lab('l0',(255,255,255),'FIZZ',(210,24,36));lab('l1',(255,224,60),'ZAP',(30,60,170));lab('l2',(255,255,255),'BEANS',(20,120,70));lab('l3',(250,236,200),'NUTTY',(150,70,24));lab('l4',(230,30,40),'SOUP',(255,250,235));lab('l5',(255,255,255),'POP!',(214,26,36),(226,40,48));lab('l6',(120,215,255),'GLUG',(16,70,170))
def bag(n,bg,t,c):
    im=Image.new('RGB',(512,680),bg);d=ImageDraw.Draw(im);[d.polygon(((256,360),(256+900*math.cos(a),360+900*math.sin(a)),(256+900*math.cos(a+.14),360+900*math.sin(a+.14))),fill=tuple(min(255,int(q*1.16)+14) for q in bg)) for a in[i*.2856 for i in range(22)]];d.ellipse((30,200,482,400),fill=c);txt(d,256,300,t,130,(255,255,255),(0,0,0),0)
    for x,y in((150,500),(270,540),(380,490)): d.ellipse((x-70,y-46,x+70,y+46),fill=(250,204,92),outline=(200,140,40),width=6);d.arc((x-45,y-26,x+45,y+30),190,340,fill=(222,164,56),width=6)
    im.save(D+n+'.png')
bag('g0',(206,28,36),'CHIPZ',(30,40,120));bag('g1',(24,130,70),'CHIPZ',(190,30,40));bag('g2',(30,90,200),'PUFFS',(240,120,20));bag('g3',(250,190,30),'NACHO',(200,40,30))
def sign(n,t,bg,c,W=900,H=420,st=0):
    im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im);d.rounded_rectangle((16,16,W-16,H-16),36,outline=c,width=12);f=F(300 if len(t)<3 else 210)
    while d.textlength(t,font=f)>W-110: f=F(f.size-8)
    d.text((W/2,H/2),t,font=f,fill=c,anchor='mm')
    if st: [star(d,x,y,30,c) for x in(66,W-66) for y in(66,H-66)]
    im.save(D+n+'.png')
sign('s0','$0',(216,20,30),(255,250,235),st=1);sign('s1','FREE!',(24,50,140),(255,250,235),st=1);sign('s2','TAKE MORE',(250,196,20),(190,20,30));sign('s3','$0',(250,206,30),(200,16,26),300,180);wall()
# ---- этажи 2–4
def sky():                                                         # нарисованное небо: крупные мазки, облака, следы валика
    W,H=3072,1024;a=np.zeros((H,W,3),np.uint8)
    for y in range(H): a[y]=(np.array([92,178,226])*(1-y/H)+np.array([206,232,238])*(y/H)).astype(np.uint8)
    for i in range(5200):
        x,y=random.randrange(W),random.randrange(H);l=random.randint(60,190);t=y/H;c=np.array([92,178,226])*(1-t)+np.array([206,232,238])*t;c=np.clip(c+random.uniform(-20,20),0,255);ang=random.uniform(-.25,.25);cv2.line(a,(x,y),(int(x+l*math.cos(ang)),int(y+l*math.sin(ang))),tuple(int(q) for q in c),random.randint(8,26),cv2.LINE_AA)
    for cx,cy,s in((420,300,1.),(1180,190,.7),(1750,370,1.2),(2500,230,.95),(2920,430,.7),(820,520,.6)):
        for i in range(210): an=random.random()*6.28;r=random.random()**.6;x=cx+240*s*r*math.cos(an);y=cy+70*s*r*math.sin(an)-30*s*abs(math.sin(x*.012));q=random.choice(((255,255,255),(244,248,250),(226,236,242),(210,224,236)) if y<cy+25*s else ((226,232,240),(198,214,230)));cv2.ellipse(a,(int(x),int(y)),(int(random.randint(26,64)*s),int(random.randint(12,28)*s)),random.randint(-20,20),0,360,q,-1,cv2.LINE_AA)
    Image.fromarray(a).save(D+'sky.png')
sky()
def door(n,num): 
    im=Image.new('RGB',(256,128),(240,236,220));d=ImageDraw.Draw(im);d.text((128,64),num,font=F(92),fill=(20,20,24),anchor='mm');im.save(D+n+'.png')
for i,q in enumerate(('A','B','A','XX','1','2')): door('n%d'%i,q)
def plate(n,t,bg,c,W=900,H=260,fn=None,s=170,ring=1):
    im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
    if ring: d.rectangle((14,14,W-14,H-14),outline=c,width=10)
    f=ImageFont.truetype(fn or FN,s)
    while d.textlength(t,font=f)>W-80: s-=6;f=ImageFont.truetype(fn or FN,s)
    d.text((W/2,H/2),t,font=f,fill=c,anchor='mm');im.save(D+n+'.png')
plate('exxit','EXXIT',(16,120,60),(255,255,255));plate('tel','TELEPHONE',(248,246,236),(24,24,28),900,150,None,120,0);plate('queue','QUEUE HERE',(20,24,60),(255,250,235),900,300);plate('formA','FORM A',(238,232,214),(30,30,36),700,220);plate('formB','FORM B',(238,232,214),(30,30,36),700,220);plate('wait','WAIT: 300 YEARS',(24,8,8),(255,70,30),1200,220,None,150,0)
def form():
    im=Image.new('RGB',(420,594),(250,248,240));d=ImageDraw.Draw(im);d.text((210,60),'FORM',font=F(60),fill=(30,30,40),anchor='mm')
    for i in range(11): d.line((40,130+i*36,random.randint(250,380),130+i*36),fill=(90,90,110),width=7)
    d.ellipse((260,470,370,560),outline=(200,40,50),width=10);im.save(D+'form.png')
form()
def clock():
    im=Image.new('RGB',(512,512),(250,248,240));d=ImageDraw.Draw(im);d.ellipse((6,6,506,506),outline=(30,30,36),width=22)
    for i in range(12): a=i*math.pi/6;d.line((256+205*math.sin(a),256-205*math.cos(a),256+(150 if i%3==0 else 178)*math.sin(a),256-(150 if i%3==0 else 178)*math.cos(a)),fill=(20,20,26),width=16)
    d.line((256,256,256,96),fill=(20,20,26),width=16);d.line((256,256,150,196),fill=(20,20,26),width=22);d.line((256,300,256,70),fill=(210,30,40),width=6);d.ellipse((238,238,274,274),fill=(210,30,40));im.save(D+'clock.png')
clock()
# ---- этажи 5–7
def ck():
    im=Image.new('RGB',(512,512),(246,240,228));d=ImageDraw.Draw(im)
    for i in range(8):
        for j in range(8):
            if i%2 or j%2: d.rectangle((i*64,j*64,i*64+63,j*64+63),fill=(196,24,34) if i%2 and j%2 else (226,122,120))
    im.save(D+'cloth.png')
ck()
CJ=next(iter(glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc')),FN)
plate('et1','1 ЭТАЖ',(116,148,120),(190,24,30),900,300,None,210,0);plate('jp1','出口なし',(20,70,160),(255,255,255),1000,260,CJ,190);plate('jp2','無限駅',(250,250,246),(26,26,34),1000,360,CJ,230,0);plate('jp3','次は 同じ駅   0:04',(10,12,16),(255,150,30),1500,220,CJ,140,0);plate('jp4','の り ば  7',(16,120,70),(255,255,255),900,240,CJ,150)
def note():
    im=Image.new('RGB',(420,560),(250,246,226));d=ImageDraw.Draw(im);f=F(44)
    for i,t in enumerate(('ОБЪЯВЛЕНИЕ','','Лифт не','работает.','И не будет.')): d.text((210,70+i*84),t,font=f,fill=(30,30,60),anchor='mm')
    im.save(D+'note.png')
note()
def vend():
    im=Image.new('RGB',(600,900),(236,244,250));d=ImageDraw.Draw(im);cs=[(214,30,40),(250,180,20),(30,130,70),(30,90,200),(240,110,30),(130,60,170),(90,190,220),(250,250,250)]
    for r in range(4):
        d.rectangle((0,196+r*225,600,222+r*225),fill=(90,100,120))
        for c in range(7): x=22+c*80;q=random.choice(cs);d.rounded_rectangle((x,64+r*225,x+58,194+r*225),14,fill=q,outline=(40,40,50),width=3);d.rectangle((x+20,42+r*225,x+38,66+r*225),fill=(240,240,240));d.ellipse((x+8,100+r*225,x+50,142+r*225),fill=(255,255,255));d.rectangle((x+12,202+r*225,x+46,216+r*225),fill=(255,230,60))
    im.save(D+'vend.png')
vend()
# ---- этаж 9: карта, где кого-то забыли
def mapau():
    W,H=1100,800;im=Image.new('RGB',(W,H),(120,186,210));d=ImageDraw.Draw(im)
    for i in range(12): d.line((0,i*70+20,W,i*70+20),fill=(136,198,220),width=3);d.line((i*100+20,0,i*100+20,H),fill=(136,198,220),width=3)
    G=[(113.7,-22.6),(114.2,-26.3),(113.4,-26.1),(115,-30.2),(115.7,-31.9),(115,-34.2),(118,-35),(121,-33.8),(124,-33),(126,-32.3),(129,-31.6),(131.2,-31.5),(133.6,-32.1),(135.5,-34.6),(137.8,-32.7),(137,-35.2),(138.4,-34.6),(139.7,-36.9),(141,-38.1),(143.6,-38.8),(145,-38),(146.4,-39.1),(150,-37.5),(151.3,-33.8),(153,-31),(153.5,-28.2),(153,-25),(150.8,-23.3),(149,-20.6),(146.4,-19),(145.4,-15),(143.6,-14.4),(142.5,-10.8),(141.6,-13.5),(141,-17.4),(139.3,-17.5),(136,-15),(136.8,-12.2),(132.7,-11.4),(130.7,-12.5),(129.6,-14.9),(126.9,-13.9),(124,-16.3),(122.2,-18.1),(119,-20),(116.8,-20.6)]
    q=lambda a:(70+(a[0]-112)*15.5,90+(-a[1]-9)*17.5);d.polygon([q(a) for a in G],fill=(232,150,70),outline=(120,60,30));d.line([q(a) for a in G]+[q(G[0])],fill=(120,60,30),width=7)
    T=[(144.7,-40.8),(148.2,-40.9),(148,-43.2),(146.2,-43.6),(145.2,-42.2)];d.polygon([q(a) for a in T],fill=(232,150,70),outline=(120,60,30))
    d.text((360,330),'ME!',font=F(84),fill=(120,40,20),anchor='mm');x,y=930,600
    for i in range(18): a=i*.349;d.arc((x-105,y-120,x+105,y+120),i*20,i*20+11,fill=(190,40,40),width=8)
    d.text((x,y),'?',font=F(150),fill=(190,40,40),anchor='mm');d.rectangle((0,0,W-1,H-1),outline=(110,70,40),width=22);im.save(D+'map.png')
mapau()
def fam():
    im=Image.new('RGB',(400,300),(196,230,240));d=ImageDraw.Draw(im);d.rectangle((0,200,400,300),fill=(110,170,80));cs=[(200,40,50),(30,140,70),(240,240,240),(240,190,40),(30,70,170)]
    for i,c in enumerate(cs): d.ellipse((30+i*62,140,95+i*62,205),fill=c,outline=(30,30,40),width=4)
    im.save(D+'fam.png')
fam()
