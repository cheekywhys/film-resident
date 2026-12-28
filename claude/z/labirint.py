# labirint.py — жёлтый лабиринт сверху, без потолка → e/labirint.jpg. Запуск: PART=X /home/claude/bl/bin/python -W ignore labirint.py labirint .75 14 x.jpg
exec(open('/home/claude/zak/mesto.py').read())
M=[l for l in open(Z+'labirint.txt').read().split('\n') if l];C=2.;H0=len(M);W0=len(M[0]);h=1.7
wall=pic('wp','wall',.75,0,1,1/1.5);stain(wall,None,.55);sk=mat('sk2',(.20,.095,.03),.35,coat=.4);top=noise(mat('tp',(.4,.3,.12),.9),(1,1,1),30,3,(.050,.034,.012),(.095,.066,.024),.3,.005)
carp=noise(mat('carp2',(.4,.3,.1),1.),(1,1,1),160,2,(.17,.115,.03),(.50,.37,.13),1.,.02,.36,.62);wh=col('pl',(.86,.80,.62),.35);ceil=noise(mat('ce2',(.7,.6,.36),.95),(1,1,1),70,3,(.44,.36,.17),(.86,.78,.52),.7,.01,.36,.52);lm=mat('lm9',(1,1,1),.4,em=(1,.95,.72),es=5)
box(0,0,-.05,60,40,.1,carp,0);random.seed(5);X=lambda i:(i-W0/2+.5)*C;Y=lambda j:(H0/2-j-.5)*C
for j in range(-6,H0+6):
    for i in range(-6,W0+6):
        q=M[j][i] if 0<=j<H0 and 0<=i<W0 else '#';x,y=X(i),Y(j)
        if q=='#':
            box(x,y,h/2,C,C,h,wall,0);box(x,y,h+.03,C+.0004,C+.0004,.06+.002*((i*7+j*13)%5),top,0)
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                u,v=i+a,j-b
                if 0<=v<H0 and 0<=u<W0 and M[v][u]!='#': box(x+a*(C/2+.015),y+b*(C/2+.015),.10,.05 if a else C,.05 if b else C,.20,sk,.005)
        else:
            area(x,y,h+1.6,1.2,1.2,150 if (i+j)%2==0 else 14,(1,.92,.62))
            if (i*7+j*3)%5==0: [box(x+random.uniform(-.7,.7),y+random.uniform(-.7,.7),.015,random.uniform(.2,.42),random.uniform(.25,.5),.012,wh if random.random()<.6 else ceil,.004,(0,0,random.random()*3)) for _ in range(random.randint(1,3))]
from bpy import ops
area(0,0,24,40,26,1100,(1,.92,.64));cam((0,-4.6,27),(0,-.15,0),32.4)
k=float(os.environ.get('K','1'));rend(Z+'e/labirint_b.jpg',4480,2520,k,14,False,.35,(.5,.42,.22),.16)
