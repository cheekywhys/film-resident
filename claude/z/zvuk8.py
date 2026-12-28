# zvuk8.py — звук этажа 8 (свадьба): барабаны и напев делаем сами, 120 ударов в минуту. python3 zvuk8.py → zvuk8.wav
ET,D0='8',71.6;DK=lambda n:(.06,.5) if n<201 else (.2,.8);DAL=(201,)
exec(open('/home/claude/zak/zv.py').read())
FXO=O.copy();O[:]=0                                                    # сначала музыка на своей дорожке
B=.5;dhol=lambda a,g:(lambda u:put(np.sin(2*np.pi*np.cumsum(62+70*np.exp(-u*28))/SR)*np.exp(-u*9),a,g))(T(.45))
tak=lambda a,g,p=.2:(lambda u:put((np.sin(2*np.pi*390*u)*.6+rs.randn(len(u))*.5)*np.exp(-u*48),a,g,p))(T(.14))
def sit(f,a,d,g,p=0.):
    u=T(d);v=f*(1+.006*np.sin(2*np.pi*5.5*u)*np.minimum(1,u*4));ph=2*np.pi*np.cumsum(v)/SR;put(sum(np.sin(ph*k)/k**.9*np.exp(-u*(2.0+k*.8)) for k in range(1,8)),a,g,p)
S0=293.66;SC=[1,16/15,5/4,4/3,3/2,8/5,15/8,2];f_=lambda n:S0*SC[n%7]*(2**(n//7))
MEL=[(0,1,4),(1,.5,5),(1.5,.5,4),(2,1,3),(3,1,2),(4,.5,3),(4.5,.5,4),(5,1,2),(6,1,1),(7,1,0),(8,1,4),(9,.5,7),(9.5,.5,6),(10,1,5),(11,1,4),(12,.5,3),(12.5,.5,2),(13,1,1),(14,2,0)]
def muz(a0,a1,g=1.):
    b=0;n=int((a1-a0)/B)
    for k in range(n):
        a=a0+k*B;dhol(a,.30*g*(1.2 if k%4==0 else .85));tak(a+B*.5,.10*g,.3);tak(a+B*.75,.07*g,-.3) if k%2 else tak(a+B*.25,.05*g)
        if k%4==3: dhol(a+B*.5,.22*g)
        put(zv(4200,.10),a+B*.5,.010*g,.5)
    k=0
    while k*8*2<n:
        for s_,d,q in MEL:
            a=a0+(k*16+s_)*B
            if a<a1-.1: sit(f_(q),a,min(1.6,d*B*1.9),.030*g,-.2);sit(f_(q)*2,a,min(1.2,d*B*1.5),.010*g,.3)
        k+=1
muz(1.0,34.5);muz(43.8,58.95,1.1)
for k in range(5): a=34.5+k*1.6;[dhol(a+q,.22-.03*k) for q in(0,.75)]    # музыка «заедает»
[sit(f_(q),34.5+k*.8,1.6,.022) for k,q in enumerate((4,4,3,4,4,3,1,1,0))]
u=T(1.0);put(sum(np.sin(2*np.pi*np.cumsum(f_(4)*k*np.exp(-u*1.6))/SR)/k for k in range(1,6))*(1-u)*np.minimum(1,u*50),59.0,.05)   # пластинка сдохла
MU+=O*env(t,(0,.0),(.9,0),(1.0,1),(60.2,1),(60.3,0),(D,0))[:,None]*.55;O[:]=FXO
hops([.3+.12*k+.35*q for k in range(4) for q in range(3)],.18);put(whoosh(.8,300,4000),.0,.4)
for a in(1.5,3.0,5.3,6.6,9.2,14.2,15.7,17.0,20.0,28.4,29.7,31.4,49.3,53.5,55.5,57.0): put(pat(200),a,.24)
shum(1.,58.9,.010,300,1600,.5,.1)
put(growl(1.6,46),4.3,.3);[put(shu(.45,2500,9000),a,.14,-.6) for a in(5.55,7.95,10.4)];put(whoosh(.6,1500,200),12.2,.25)
for q in range(12): put(whoosh(.18,700,2600),24.3+q*.27,.09,.4*(-1)**q)
put(thud(120,.2,1.),25.97,.4);dron((30,0),(35,.6),(41,1.1),(43.6,0),(60.2,0),(60.6,1.2),(63.1,2.2),(63.6,.3),(68.5,.7),(71.4,.1))
ohi(34.8,0,.05);ohi(37.0,1,.08)
put((np.sign(np.sin(2*np.pi*100*t))*.5+np.sin(2*np.pi*200*t))*env(t,(0,0),(49.8,0),(51,1),(52.6,1),(52.9,.1),(58.8,.1),(58.95,3),(60.2,2.4),(60.25,0),(D,0)),0,.012)
for k in range(60): put(click(),58.95+rs.rand()*1.2,.4,rs.rand()-.3);put(shu(.05,2000,9000),58.95+rs.rand()*1.1,.35,.3)
put(whoosh(.5,300,2600),57.0,.35);put(thud(160,.12,1.),58.5,.7);put(thud(80,.3,1.),59.1,.6);shelk(60.25,1.);put(thud(38,1.4,.2),60.25,.9)
for a in(61.3,62.0,62.6,63.0): hb(a,.38)
put(growl(1.5,46),61.6,.3);put(whoosh(.45,2500,300),63.2,.35)
for k,f in enumerate((294,367,441,587)): put(np.sin(2*np.pi*f*T(4.4))*np.sin(np.pi*T(4.4)/4.4),64.4,.016)
[dhol(64.8+k*.5,.05) for k in range(8)]
mus('On The Eve',52.,61.,71.4,.040,.6,.3)
end(.12)
