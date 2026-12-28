import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=45.;N=int(SR*D);O=np.zeros((N,2));rs=np.random.RandomState(3)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bandpass',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(2,a,'lowpass',fs=SR,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
def put(x,t,g=1.,p=0.):
    i=int(t*SR);x=x[max(0,-i):];i=max(0,i);x=x[:N-i]
    if len(x):O[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41;O[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
env=lambda t,*k:np.interp(t,[a for a,_ in k],[b for _,b in k])
def thud(f=70,d=.5,n=.5): t=T(d);return np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*22))/22*2))*np.exp(-t*11)+n*lp(rs.randn(len(t)),900)*np.exp(-t*38)*2
def pat(f=190): t=T(.16);return (np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*40))/40*3))*np.exp(-t*30)+.5*lp(rs.randn(len(t)),1400)*np.exp(-t*70))
def whoosh(d=.6,a=300,b=2200,up=1):
    t=T(d);x=rs.randn(len(t));y=np.zeros(len(t));K=12
    for k in range(K):
        u=(k+.5)/K;f=a*(b/a)**(u if up else 1-u);w=np.clip(1-abs(t/d-u)*K/1.6,0,1);y+=bp(x,f*.7,f*1.4)*w
    return y*np.sin(np.pi*t/d)**1.3*2.2
def yelp(f0,f1,d,form=(850,1300,2700),vib=9,sh=.03):
    t=T(d);f=f0*(f1/f0)**(t/d)*(1+sh*np.sin(2*np.pi*vib*t));ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(ph*k)/k for k in range(1,22));s=s+.12*rs.randn(len(t));y=sum(bp(s,q*.86,q*1.14)*g for q,g in zip(form,(1,.6,.35)));return y*np.minimum(1,t*30)*np.minimum(1,(d-t)*14)/ (abs(y).max()+1e-9)
def sting(fs,d=1.6,br=3000):
    t=T(d);y=0
    for f in fs:
        for q in(-.007,0,.006):y=y+sum(np.sin(2*np.pi*f*(1+q)*k*t+k+rs.rand()*6+.8*np.sin(2*np.pi*6.3*t))/k for k in range(1,9))
    y=lp(y,br);return y/abs(y).max()*np.minimum(1,t*60)*np.exp(-t*1.9)
def growl(d,f=46):
    t=T(d);f_=f*(1+.12*np.sin(2*np.pi*.9*t));ph=2*np.pi*np.cumsum(f_)/SR;s=np.sign(np.sin(ph))+np.sin(ph*.5)+.6*rs.randn(len(t));y=bp(s*(1+.6*np.sin(2*np.pi*23*t)),60,520);return y/abs(y).max()*np.sin(np.pi*t/d)**.7
def click(): t=T(.14);return bp(rs.randn(len(t)),1500,6000)*np.exp(-t*90)*3+np.sin(2*np.pi*140*t)*np.exp(-t*45)
S2,S3,S4,S5,S6=7.,14.,20.,31.,36.5;t=T(D)
# гул ламп
h=sum(np.sin(2*np.pi*f*t+f)*g for f,g in((100,1),(200,.7),(300,.45),(400,.25),(1200,.05),(2400,.03)))*(1+.08*np.sin(2*np.pi*.7*t));h+=.25*bp(rs.randn(N),3000,7000)
put(h*env(t,(0,.6),(.5,1),(7,.8),(14,1),(14.7,1),(14.75,.6),(15.7,.6),(15.75,.28),(16.4,.22),(19.6,.2),(20.2,.05),(31,.0),(45,0)),0,.045)
# низкий гул места
dr=sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6
put(dr*env(t,(0,.4),(7,.8),(14,1.),(16.5,1.6),(20,1.8),(31,1.6),(36.2,1.2),(36.6,.0),(41.6,0),(42.4,1.3),(44.7,2.),(44.75,0)),0,.035)
# редкая музыкальная шкатулка
def box(f,d=2.2): u=T(d);return (np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*6)+.2*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*14))*np.exp(-u*2.4)
for i,(a,f) in enumerate(((3.6,587.3),(4.2,698.5),(4.8,880),(5.7,830.6),(7.2,587.3),(7.8,698.5),(8.4,880),(9.3,932.3),(10.2,880),(10.8,698.5),(11.4,659.3),(12.3,554.4),(14.2,587.3),(15.2,554.4),(16.2,523.3))): put(box(f*(1-.004*(i%3))),a,.07,(-.4,.4)[i%2])
# сц. 1
put(whoosh(.35,800,3500),.55,.12);put(click(),1.02,.5,.3);put(thud(110,.4,1.),1.05+.70,.45,.3)
for t0,f,p in((1.30,62,-.4),(1.75,58,.4),(2.25,74,0)):
    L=t0+.702;put(yelp(620 if f!=74 else 860,330,.68),t0+.02,.13,p);put(thud(f),L,.75,p)
    v=15*.702*.34;q=L
    while v>.9:q+=2*v/15;put(thud(f*1.3,.3,.3),q,.75*v/10,p);v*=.34
# сц. 2 — прыжки
for ph,f,p in((.33,170,-.4),(.66,215,.4),(0,150,0)):
    for k in range(20):
        a=(k-ph)/2.1
        if .05<a<3.7: put(pat(f*(1+.04*rs.randn())),S2+a,.22,p)
put(growl(1.5,40),S2+.6,.16,-.8);put(sting((1108,1174),1.2,2600),S2+.8,.035,-.7)
put(sting((146.8,155.6,220,311),2.4,1500),S2+3.9,.13);put(yelp(300,210,.5,(600,1000,2500)),S2+4.55,.10);put(yelp(520,700,.35),S2+5.5,.12)
# сц. 3 — лампы
for a in(.7,1.7): put(click(),S3+a,.8);put(click(),S3+a+.18,.4);put(click(),S3+a+.40,.7);put(thud(48,.9,.2),S3+a+.42,.5);O[int((S3+a+.42)*SR):int((S3+a+.42)*SR)+1]+=0
def hb(a,g): put(thud(50,.3,.1),a,g);put(thud(44,.3,.1),a+.22,g*.7)
for a in(16.0,16.9,17.7,18.4,19.0): hb(a,.45)
put(sting((1244,1318,1396,1760),2.2,5200),S3+2.75,.14);put(growl(1.9),S3+3.5,.34);put(sting((1480,1568,2093,2217),1.4,7000),S3+4.95,.24)
for f,a,p in((560,0,-.5),(640,.05,.5),(900,.08,0)): put(yelp(f,f*1.5,.9,vib=11,sh=.05),S3+4.98+a,.16,p)
put(whoosh(.7,200,3000),S3+5.35,.35)
# погоня — 162 удара в минуту
B=60/162.
for k in range(int((S6-S4)/B)):
    a=S4+k*B
    if a>S6-.3:break
    if 25.7<a<27.0: continue
    put(thud(64 if k%4 else 52,.35,.6),a,.42);put(pat(330)*.6+0,a+B/2,.12,(-.5,.5)[k%2])
    if k%2: n=T(.12);put(bp(rs.randn(len(n)),1200,7000)*np.exp(-n*34),a,.35)
    for j in range(2):
        f=[73.4,73.4,87.3,77.8,73.4,65.4,69.3,77.8][(k*2+j)%8]*(1 if a<S5 else 1.122);u=T(B/2);s=lp(np.sign(np.sin(2*np.pi*f*u))+.5*np.sign(np.sin(2*np.pi*f*2.01*u)),900)*np.exp(-u*9);put(s,a+j*B/2,.13)
    if k%16==0:put(sting((587,622,880),1.8,3500),a,.06)
for ph,f,p in((.4,170,0),(0,150,-.4),(.75,215,.4)):
    for k in range(32):
        a=(k-ph)/2.7
        if 0<a<11 and not(f==170 and a>4.7): put(pat(f),S4+a,.14,p)
put(growl(2.4,52),S4+.2,.30);put(whoosh(.45,250,2600),S4+1.9,.45,-.5);put(yelp(420,900,.45),S4+2.05,.12,-.5);put(thud(80,.4,.9),S4+2.55,.55,-.5)
put(whoosh(.62,300,3200),S4+4.12,.55,.3);put(thud(90,.35,1.4),S4+4.75,.8);put(sting((1568,1661,2217),1.,7000),S4+4.76,.13);put(yelp(760,980,.98,vib=13,sh=.07),S4+4.8,.22);put(whoosh(.85,2600,200),S4+5.7,.6);put(yelp(980,240,.8,vib=12,sh=.05),S4+5.75,.24)
put(thud(38,1.1,.5),S4+6.55,1.);u=T(.4);put(np.sin(2*np.pi*(260*u-300*u*u))*np.exp(-u*9),S4+6.72,.3);put(growl(1.2,38),S4+6.9,.42)
put(thud(120,.2,1.2),S4+7.02,.45,-.7);put(box(293.7),S4+7.05,.12);put(growl(2.2,55),S4+8.6,.36)
put(growl(3.,48),S5+.6,.28);put(whoosh(.9,300,5000),S6-.75,.5);put(yelp(700,1100,.6),S6-.9,.10)
# магазин: весёлая музычка, потом «садится»
def muz():
    L=int(9*SR);y=np.zeros(L);b=60/118.;ch=[(261.6,329.6,392,493.9),(220,261.6,329.6,392),(293.7,349.2,440,523.3),(196,246.9,293.7,349.2)];mel=[783.99,659.3,783.99,987.8,880,783.99,659.3,0,698.5,880,1046.5,880,987.8,783.99,587.3,0]
    def ad(x,a,g): i=int(a*SR);x=x[:L-i];y[i:i+len(x)]+=x*g
    for k in range(17):
        c=ch[(k//4)%4];ad(lp(np.sin(2*np.pi*c[0]/2*T(.4))*np.exp(-T(.4)*6),500),k*b,.5)
        for f in c: ad(np.sin(2*np.pi*f*T(.25))*np.exp(-T(.25)*13),(k+.5)*b,.09)
        n=T(.05);ad(bp(rs.randn(len(n)),6000,12000)*np.exp(-n*90),k*b,.14);ad(bp(rs.randn(len(n)),6000,12000)*np.exp(-n*120),(k+.5)*b,.09)
        for j in(0,1):
            f=mel[(k*2+j)%16]
            if f:q=T(.5);ad((np.sin(2*np.pi*f*q+1.2*np.sin(2*np.pi*f*2*q)*np.exp(-q*9)))*np.exp(-q*6),(k+j*.5)*b,.17)
    return y
m=muz();rate=np.interp(np.arange(int(8.2*SR))/SR,[0,5.0,5.6,6.6,7.4,8.2],[1,1,.86,.55,.30,.12]);pos=np.cumsum(rate);x=np.interp(pos,np.arange(len(m)),m);u=np.arange(len(x))/SR;x=bp(x,250,5000)*np.interp(u,[0,.3,1.2,1.8,5.4,7.,8.2],[0,.35,.5,1,1,.7,.1]);put(x,S6+.15,.95)
put(thud(70),S6+.74,.6,-.3);put(thud(82),S6+1.0,.5,.3);put(box(1318.5,1.),S6+2.25,.14);put(box(1760,1.4),S6+2.38,.14);put(yelp(420,760,.5,(700,1200,2600)),S6+2.45,.12,-.3)
for k in range(8):
    a=2.5+(k+1)*np.pi/5.6
    if a<7: put(pat(160),S6+a,.16,-.3)
put(growl(1.6,42),S6+4.4,.14,-.9);put(sting((1108,1174),1.2,2600),S6+4.95,.05,-.8);put(yelp(860,640,.3),S6+5.1,.10,.3)
for a in(5.45,5.7,5.95): put(click(),S6+a,.7);put(thud(46,.8,.2),S6+a+.02,.45)
for k in range(6): put(pat(230),S6+5.65+k*.24,.18,.2)
put(sting((1244,1318,1396),1.6,5200),S6+6.5,.10);hb(S6+6.6,.5);hb(S6+7.2,.55);put(growl(1.5,50),S6+7.0,.45);put(yelp(620,1000,.7,vib=12,sh=.06),S6+7.45,.20,-.3);put(whoosh(.7,200,4000),S6+7.55,.5,-.3)
O[int((S6+8.32)*SR):]*=np.exp(-np.arange(N-int((S6+8.32)*SR))/SR*60)[:,None]
put(box(293.7,.6),S6+8.3,.0)
# отклик коридора
ir=rs.randn(int(1.1*SR),2)*np.exp(-np.arange(int(1.1*SR))/SR*5.2)[:,None];ir=np.c_[lp(ir[:,0],3200),lp(ir[:,1],3200)];ir/=np.sqrt((ir**2).sum(0));w=np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]];O=O+.20*w
O=np.tanh(O*1.15)/1.0;O*=.89/abs(O).max();wv=wave.open('/home/claude/zak/snd.wav','wb');wv.setnchannels(2);wv.setsampwidth(2);wv.setframerate(SR);wv.writeframes((O*32767).astype('<i2').tobytes());wv.close()
