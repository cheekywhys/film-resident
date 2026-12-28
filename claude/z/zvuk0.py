# zvuk0.py — звук этажа 0: голоса + музыка из music_lib + звуки кодом. python3 zvuk0.py → zvuk0.wav
import math,re,json,subprocess,os,numpy as np,wave
Z='/home/claude/zak/';src=open(Z+'snd.py').read()
D0=79.5
exec(src[:src.index('S2,S3,S4,S5,S6=')].replace('D=45.','D=D0'))
from scipy.signal import resample_poly
e0=open(Z+'et0.py').read();exec(re.search(r'^LS=.*$',e0,re.M).group(0));exec(re.search(r'^TB,TC.*?#',e0,re.M).group(0)[:-1]);exec(re.search(r'^HOLE,DROP=.*$',e0,re.M).group(0));exec(re.search(r'^L1,L2,L3,EY=.*$',e0,re.M).group(0));exec("PD={"+e0.split("PD={",1)[1].split("\n",1)[0]);HT=56.6
LI={l['n']:l for l in json.load(open(Z+'v/lines.json',encoding='utf8'))['lines']};t=T(D)
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
def rms(x): x=np.asarray(x);a=abs(x)>.01;return np.sqrt((x[a]**2).mean()) if a.any() else 1.
# ---- голоса: все к одной громкости
VO=np.zeros((N,2))
for n,a in LS.items():
    x=load(Z+'v/'+LI[n]['file'])[:,0];x=sosfilt(butter(2,75,'highpass',fs=SR,output='sos'),x);x=x/rms(x)*.135;w=LI[n]['who'];i=int(a*SR)
    if n in(8,9): d=int(.11*SR);y=np.zeros(len(x)+4*d);[y.__iadd__(np.pad(x,(k*d,(4-k)*d))*g) for k,g in enumerate((1,.34,.17,.08,.04))];x=y      # шахта: эхо
    if n>=10 and w!='NAR':
        ir=rs.randn(int(.5*SR))*np.exp(-np.arange(int(.5*SR))/SR*11);ir=lp(ir,3000);ir/=np.sqrt((ir**2).sum());x=x+.10*fftconvolve(x,ir)[:len(x)]
    if n==21: x*=1.25
    x=np.tanh(x*1.4)/1.4;x=x[:N-i];VO[i:i+len(x)]+=x[:,None]
# ---- звуки
def hum(): return sum(np.sin(2*np.pi*f*t+f)*g for f,g in((100,1),(200,.7),(300,.45),(400,.25),(1200,.05)))+.25*bp(rs.randn(N),3000,7000)
put(hum()*env(t,(0,0),(.4,1),(6.2,1),(6.5,0),(28.9,0),(29.2,.9),(L1,.9),(L1+.4,.6),(L2+.4,.35),(L3+.4,.10),(72,.05),(72.2,.8),(76,.5),(78.5,0),(79.5,0)),0,.026)
dr=sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6
put(dr*env(t,(0,.6),(4,1.1),(6.2,1.6),(6.5,0),(22.95,0),(23.2,1.4),(28.7,1.7),(28.9,.4),(44,.5),(60,.5),(L1,.8),(L2,1.2),(L3,1.9),(71.9,2.2),(72.1,1.2),(78.4,1.8),(79.4,0)),0,.026)
def cl_(a,g=.8): put(click(),a,g);put(thud(48,.8,.2),a+.02,g*.6)
for a in(1.68,1.93,4.03): cl_(a,.45)
cl_(4.1,.8);put(sting((1108,1174),1.3,2600),4.9,.05);put(growl(1.2,42),5.0,.12)
def zv(f,d=1.6): u=T(d);return (np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*6)+.2*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*14))*np.exp(-u*3)
# луг: птички, прыжки, толчок
bird=lambda f:np.sin(2*np.pi*np.cumsum(f+f*.18*np.sin(2*np.pi*22*T(.16)))/SR)*np.sin(np.pi*T(.16)/.16)
for k in range(26): put(bird(rs.choice([3100,3600,4200,2700])),6.7+rs.rand()*15,.018,rs.rand()*1.6-.8)
for k in range(3): put(pat(180),6.75+k*.33+.31,.45,-.6+.3*k)
for a in(14.62+.36,17.75): put(thud(105,.35,.8),a,.55,-.15)
put(thud(120,.35,1.),7.52,.75,-.2);put(yelp(420,300,.22),7.56,.06,-.3)
for a,p in((8.7,0),(10.15,-.3),(12.7,-.5),(15.2,-.2),(16.0,-.2),(16.72,-.2),(21.65,0)): put(pat(210),a,.35,p)
for k in range(12): put(pat(330),12.45+k*.165,.12,-.5)
f_=1.2;last=0
for k in range(400):                                               # таймер фотоаппарата пищит всё чаще
    a=20.0+k*.01
    if a>22.4: break
    ph=(a*(2+3*(a-20)))%1
    if last>.8 and ph<.2: u=T(.06);put(np.sin(2*np.pi*1760*u)*np.exp(-u*40),a,.10,-.8)
    last=ph
u=T(.5);put(bp(rs.randn(len(u)),1500,9000)*np.exp(-u*14)*2,22.42,.55);put(click(),22.42,1.);put(zv(2093,.8),22.44,.06)
put(whoosh(.35,3000,250),HOLE-.05,.6);put(thud(42,1.2,.5),HOLE,1.);u=T(.7);put(np.sin(2*np.pi*np.cumsum(900*np.exp(-u*1.6))/SR)*np.minimum(1,u*30)*np.exp(-u*2),DROP,.12)
for k,(f,p) in enumerate(((620,-.6),(760,.5),(540,-.2),(880,.2),(690,.7))): put(yelp(f,f*.45,1.0,vib=11,sh=.05),DROP+.04*k,.085,p)
# шахта: ветер
w_=bp(rs.randn(N),300,2600)*(1+.5*np.sin(2*np.pi*.9*t))*env(t,(0,0),(24.3,0),(24.7,1),(28.7,1.15),(28.88,0),(80,0));put(w_,0,.22);put(whoosh(.5,300,3000),28.4,.5)
FT=(2*3.9/15)**.5
for n,a in LT.items():
    b=a+FT;p=PD[n][0]/3;f=dict(us=52,ru=56,jp=95).get(n,74);put(whoosh(.35,1800,500),a+.25,.10,p);put(thud(f,.5,.7),b,.95 if n=='us' else .55,p);put(yelp(480 if n!='ru' else 200,300,.20),b+.01,.05 if n!='ru' else 0,p);v=15*FT*.34;q=b
    while v>.9: q+=2*v/15;put(thud(f*1.3,.3,.3),q,.40*v/10,p);v*=.34
cl_(32.2,.25);cl_(36.6,.25)
for k in range(5): put(whoosh(.35,500,1700),38.0+k*.45,.12,.3*(-1)**k)
put(pat(260),40.22,.5,.3);put(zv(880),40.3,.05);put(whoosh(.3,500,2500),TF-.1,.30);put(zv(554.4,2.4),43.3,.06);put(zv(523.3,2.4),43.65,.06)
for k in range(9): put(pat(170+20*(k%4)),44.65+k*.11,.22,rs.rand()-.5)
put(sting((146.8,155.6,220),2.2,1400),47.5,.055)
for a in(48.75,50.25): put(pat(240),a,.3,-.2)
u=T(.5);put(bp(rs.randn(len(u)),2500,8000)*np.sin(np.pi*u/.5)*.6,50.0,.18,-.2)                # шорох обоев
put(thud(115,.35,1.),51.62,.8,-.1);put(yelp(700,480,.25),51.64,.09,-.4)
for a in(55.36,56.82,57.9,59.3): put(pat(180),a,.45)
for j in range(10): put(zv(660*2**([0,2,4,7,9,12,14,16,19,24][j]/12),.7),HT+.07*j,.055,-.8+.04*j)
for a in(L1,L2,L3): cl_(a,.8);put(click(),a+.18,.4);put(click(),a+.40,.7);put(thud(46,1.,.3),a+.42,.75)
hb=lambda a,g:(put(thud(50,.3,.1),a,g),put(thud(44,.3,.1),a+.22,g*.7))
for a in(64.2,65.9,66.8,67.6,68.3,68.9,69.4): hb(a,.42)
put(sting((1244,1318,1396,1760),2.4,5200),EY,.10);put(growl(2.2),67.8,.20);put(growl(1.6,50),69.7,.42);put(sting((1480,1568,2093,2217),1.4,7000),69.95,.18)
for k,(f,p) in enumerate(((560,-.6),(700,.5),(900,.1),(640,-.2),(800,.7),(480,.3))): put(yelp(f,f*1.45,1.0,vib=11,sh=.05),70.62+.05*k,.10,p)
put(whoosh(.8,250,3500),71.2,.5)
for n_ in range(10):
    fq=2.7+.25*(n_%4)
    for k in range(20):
        a=TH+(k+.4*n_%1)/fq
        if a<77.9: put(pat(150+16*n_),a,.075,(n_-5)/7)
put(growl(2.6,50),72.2,.34,-.6);put(growl(2.6,44),75.6,.42,-.2);put(whoosh(.9,250,3000),72.8,.35,-.5);put(yelp(620,900,.5),73.4,.07,.2);put(yelp(800,1000,.5,vib=13),76.4,.08,.4)
cl_(78.3,.9);put(thud(38,1.2,.5),78.32,1.);put(sting((1108,1174),1.0,2400),78.6,.05)
ir=rs.randn(int(1.1*SR),2)*np.exp(-np.arange(int(1.1*SR))/SR*5.2)[:,None];ir=np.c_[lp(ir[:,0],3200),lp(ir[:,1],3200)];ir/=np.sqrt((ir**2).sum(0));wet=np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]]*env(t,(0,1),(6.4,1),(6.5,.15),(24.3,.15),(24.5,1),(79.5,1))[:,None];FX=O+.20*wet
# ---- музыка: тихо под голосом, но всегда слышно
MU=np.zeros((N,2));ML='/mnt/user-data/uploads/ClaudeAnimationBase/music_lib/';FL={f.split(' - ')[0]:ML+f for f in os.listdir(ML)}
def mus(nm,ss,a,b,g,fi=.4,fo=.5):
    x=load(FL[nm])[int(ss*SR):int((ss+b-a)*SR)];x=x/rms(x)*g;u=np.arange(len(x))/SR;x*=(np.clip(u/fi,0,1)*np.clip((b-a-u)/fo,0,1))[:,None];i=int(a*SR);x=x[:N-i];MU[i:i+len(x)]+=x
mus('Carousel Canoodle',0.,TB-.05,HOLE+.05,.060,.15,.06)
mus('Death Duel',62.,HOLE+.7,TD+.1,.070,.2,.15)
mus('On The Eve',6.,TD+2.6,L1+.5,.056,1.2,1.2)
mus('Death Duel',14.,L1+.4,71.95,.052,1.2,.2)
mus('Racecar',24.,TH-.1,78.4,.085,.08,.12)
for i,(a,f) in enumerate(((.6,587.3),(1.4,698.5),(2.2,880),(3.2,830.6),(4.2,587.3),(5.0,554.4))): i0=int(a*SR);x=zv(f,2.2)*.05;MU[i0:i0+len(x)]+=x[:,None]
ev=np.sqrt(np.convolve(VO[:,0]**2,np.ones(4800)/4800,'same'));dk=np.clip(ev/.05,0,1);k_=np.ones(9600)/9600;dk=np.convolve(dk,k_,'same');MU*=(1-.45*dk)[:,None];FX*=(1-.35*dk)[:,None]
M=VO*1.0+FX*.62+MU;M=np.tanh(M*1.25)/1.25;M*=.90/abs(M).max();w=wave.open(Z+'zvuk0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((M*32767).astype('<i2').tobytes());w.close()
for nm,x in(('голос',VO),('звуки',FX*.62),('музыка',MU)): print(nm,'дБ',round(20*np.log10(rms(x)),1))
for a in range(0,79,8): print(a,[round(20*np.log10(np.sqrt((x[a*SR:(a+8)*SR]**2).mean())+1e-6),1) for x in(VO,FX*.62,MU)])
