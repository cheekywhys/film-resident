# zvuk2.py — звук этажа 2. python3 zvuk2.py → zvuk2.wav
import math,re,json,subprocess,os,numpy as np,wave
Z='/home/claude/zak/';D0=85.5
z1=open(Z+'zvuk1.py').read();e2=open(Z+'et2.py').read();z0=open(Z+'zvuk0.py').read()
src=open(Z+'snd.py').read();exec(src[:src.index('S2,S3,S4,S5,S6=')].replace('D=45.','D=D0'));t=T(D)
exec(re.search(r'^_LS2=.*$',e2,re.M).group(0));LS=_LS2;D1,D2,D3=45.6,46.35,73.0;GO,BIN=47.45,79.35
LI={l['n']:l for l in json.load(open(Z+'v/lines.json',encoding='utf8'))['lines']}
exec(z0[z0.index('def load(f)'):z0.index('# ---- голоса')])
def voices(LS,ROOM,dal=()):                                         # ROOM(n) → (доля эха, длина); dal — голоса из темноты
    VO=np.zeros((N,2))
    for n,a in LS.items():
        x=load(Z+'v/'+LI[n]['file'])[:,0];x=sosfilt(butter(2,75,'highpass',fs=SR,output='sos'),x);x=x/rms(x)*.135;i=int(a*SR);k,L=ROOM(n)
        if n in dal: x=sosfilt(butter(2,1900,'lowpass',fs=SR,output='sos'),x);k,L=.95,1.9
        if k>0: ir=rs.randn(int(L*SR))*np.exp(-np.arange(int(L*SR))/SR*5.5/L);ir=lp(ir,3000);ir/=np.sqrt((ir**2).sum());x=np.pad(x,(0,int(L*SR)));x=x+k*fftconvolve(x,ir)[:len(x)]
        x*=.55 if n in dal else 1.;x=np.tanh(x*1.4)/1.4;x=x[:N-i];VO[i:i+len(x)]+=x[:,None]
    return VO
VO=voices(LS,lambda n:(0,.4) if n==45 else (.05,.4) if n in(62,64,65) else (.08,.5),(63,))
exec(z1[z1.index('def cl_('):z1.index('hm_=')])
rain=bp(rs.randn(N),900,7500)*.8+lp(rs.randn(N),500)*2.2;dr_=np.zeros(N)
for _ in range(1500): i=rs.randint(0,N-2400);u=np.arange(1600)/SR;dr_[i:i+1600]+=np.sin(2*np.pi*(1800+rs.rand()*2600)*u)*np.exp(-u*90)*rs.rand()**2
put((rain*.5+dr_*1.3)*env(t,(0,0),(.7,1),(15.9,1),(16.1,1.8),(18.2,1.8),(18.5,.9),(39.0,.9),(39.1,.6),(41.1,.9),(80.6,.9),(80.9,0),(85.5,0)),0,.030)
dr=sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6
put(dr*env(t,(0,0),(D1,0),(D2,1.0),(50.5,1.3),(54,2.0),(60,1.6),(61.2,.7),(70,.6),(D3,1.6),(75,1.2),(80.5,1.9),(80.8,.5),(83.2,.6),(84.4,1.7),(85.4,0)),0,.026)
for k in range(9):
    for q in range(3): put(pat(170+16*k),2.1+.13*(k%6)+q*.36+.3,.16,.5-k*.1)
for a in(11.85,12.3,25.7,27.6,34.7,49.5,52.2,55.2,56.2,71.6): put(pat(200),a,.35)
for k in range(8): put(pat(120),6.4+k*1.9,.10,-.7)
# часы: тиканье и бой
for k in range(14): u=T(.05);put(np.sin(2*np.pi*(2400 if k%2 else 1900)*u)*np.exp(-u*90),16.15+k*.13,.16);put(click(),16.15+k*.13,.10)
bell=lambda f:sum(np.sin(2*np.pi*f*q*T(3.))*g*np.exp(-T(3.)*d) for q,g,d in((.5,.5,1.),(1,1,1.4),(1.19,.6,1.8),(1.5,.4,2.),(2.,.5,2.4),(2.74,.2,4)))
put(bell(262),18.0,.16);put(whoosh(.4,400,2500),15.9,.4)
for k in range(10): put(pat(230),29.4+k*.30,.34*math.exp(-k*.28),-.2)
for k in range(3): put(pat(230),33.6+k*.2,.35,.7)
put(thud(120,.3,1.),34.42,.5,.3);put(whoosh(.35,500,2600),39.0,.4);put(sting((392,466,587),1.8,2600),39.1,.05);put(whoosh(.35,2600,500),41.0,.3)
for a in(D1,D2,D3): cl_(a,.8);put(click(),a+.18,.4);put(click(),a+.4,.7);put(thud(46,1.,.3),a+.42,.75)
hb=lambda a,g:(put(thud(50,.3,.1),a,g),put(thud(44,.3,.1),a+.22,g*.7))
for a in(46.6,48.7,50.4,51.6,52.8,53.8,55.8,57.1,58.4,59.9,60.6,74.2,77.6): hb(a,.36)
for k in range(8):
    for q in range(5): put(pat(150+16*k),GO+.09*(k%4)+q*.27+.2,.13,.2+k*.05)
put(sting((1244,1318,1396,1760),1.8,5200),50.7,.08);put(growl(1.8,46),53.2,.36);put(sting((1480,1568,2093,2217),1.2,7000),54.35,.14);put(growl(1.5,44),57.0,.22)
u=T(.9);put(np.sin(2*np.pi*np.cumsum(330*np.exp(-u*1.1))/SR)*np.sin(np.pi*u/.9),59.95,.10)          # Тень сдувается до вежливой
put(whoosh(.22,700,3500),60.72,.45);put(thud(180,.15,1.),60.85,.35)                                  # хлоп — раскрыла зонт
ding(66.0,.035);put(whoosh(.3,500,1500),69.15,.18);put(whoosh(.3,1500,500),70.3,.14)
put(whoosh(.5,3500,200),D3+.05,.6);put(zv(587,.8),73.7,.05);put(zv(440,1.2),73.92,.06);put(click(),74.15,.5)
for k,a in enumerate((75.2,76.0,76.35,77.3)): put(zv((2637,2349,2793,2349)[k],.5),a,.035,-.2)       # чашка с ложечкой
for k in range(8): put(thud(90+9*k,.25,.8),BIN+.38+.05*k,.40,.5);put(yelp(420+60*k,560+60*k,.22),BIN+.36+.05*k,.05,.5)
for k in range(12): metal(79.85+k*.045,.10,.5)
put(zv(1318,1.6),80.05,.07,.4);put(whoosh(.6,300,5000),79.95,.6,.4);put(sting((554,587,622),2.2,2400),82.3,.045);put(sting((1108,1174,1661),1.2,5200),84.0,.10);hb(83.9,.3)
ir=rs.randn(int(.8*SR),2)*np.exp(-np.arange(int(.8*SR))/SR*6)[:,None];ir=np.c_[lp(ir[:,0],3500),lp(ir[:,1],3500)];ir/=np.sqrt((ir**2).sum(0));FX=O+.13*np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]]
MU=np.zeros((N,2));ML='/mnt/user-data/uploads/ClaudeAnimationBase/music_lib/';FL={f.split(' - ')[0]:ML+f for f in os.listdir(ML)};exec(z0[z0.index('def mus('):z0.index("mus('Carousel")])
mus('Carousel Canoodle',60.,1.9,15.95,.058,.25,.2);mus('Carousel Canoodle',76.,18.5,D1+.1,.056,.3,.2)
mus('On The Eve',52.,D1+.5,60.0,.056,1.,.4);mus('Carousel Canoodle',10.,61.2,D3,.036,.8,.1);mus('Death Duel',14.,D3+.6,BIN,.058,1.2,.2);mus('Racecar',30.,BIN,80.8,.075,.08,.12);mus('On The Eve',10.,81.,85.4,.052,.6,.3)
def final(VO,FX,MU,out):
    ev=np.sqrt(np.convolve(VO[:,0]**2,np.ones(4800)/4800,'same'));dk=np.clip(ev/.05,0,1);dk=np.convolve(dk,np.ones(9600)/9600,'same');MU=MU*(1-.45*dk)[:,None];FX=FX*(1-.35*dk)[:,None]
    M=VO+FX*.62+MU;M=np.tanh(M*1.25)/1.25;M*=.90/abs(M).max();w=wave.open(Z+out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((M*32767).astype('<i2').tobytes());w.close()
    for a in range(0,int(D),6): print(a,[round(float(20*np.log10(np.sqrt((x[a*SR:(a+6)*SR]**2).mean())+1e-6)),1) for x in(VO,FX*.62,MU)])
c0=int(1.9*SR);fi=np.minimum(1,np.arange(N-c0)/SR/.12)[:,None];D=D-1.9;final(VO[c0:],FX[c0:]*fi,MU[c0:],'zvuk2.wav')
