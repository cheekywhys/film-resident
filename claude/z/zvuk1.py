# zvuk1.py — звук этажа 1. python3 zvuk1.py → zvuk1.wav (устроен как zvuk0.py)
import math,re,json,subprocess,os,numpy as np,wave
Z='/home/claude/zak/';src=open(Z+'snd.py').read();D0=82.
exec(src[:src.index('S2,S3,S4,S5,S6=')].replace('D=45.','D=D0'))
z0=open(Z+'zvuk0.py').read();e1=open(Z+'et1.py').read()
exec(re.search(r'^_LS=.*$',e1,re.M).group(0));LS=_LS;exec(re.search(r'^TH1=.*?#',e1,re.M).group(0)[:-1]);TDU,TBK,TOFF=29.62,33.0,38.75;D1,D2,D3=40.95,42.95,58.35
LI={l['n']:l for l in json.load(open(Z+'v/lines.json',encoding='utf8'))['lines']};t=T(D)
exec(z0[z0.index('def load(f)'):z0.index('# ---- голоса')])
VO=np.zeros((N,2))
for n,a in LS.items():
    x=load(Z+'v/'+LI[n]['file'])[:,0];x=sosfilt(butter(2,75,'highpass',fs=SR,output='sos'),x);x=x/rms(x)*.135;i=int(a*SR)
    k=.09;L=.45
    if n==38: k,L=.35,1.0
    if n==40: x=sosfilt(butter(2,1900,'lowpass',fs=SR,output='sos'),x)*.95;k,L=.95,1.9       # из темноты, издалека
    if n==39: k=.25;L=.9
    if n==44: k=.05
    ir=rs.randn(int(L*SR))*np.exp(-np.arange(int(L*SR))/SR*5.5/L);ir=lp(ir,3000);ir/=np.sqrt((ir**2).sum());x=np.pad(x,(0,int(L*SR)));x=x+k*fftconvolve(x,ir)[:len(x)]
    x*=.55 if n==40 else 1.
    x=np.tanh(x*1.4)/1.4;x=x[:N-i];VO[i:i+len(x)]+=x[:,None]
def cl_(a,g=.8): put(click(),a,g);put(thud(48,.8,.2),a+.02,g*.6)
def zv(f,d=1.6): u=T(d);return (np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*6)+.2*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*14))*np.exp(-u*3)
def ding(a,g=.10,p=0): put(zv(1760,.9),a,g,p);put(zv(2217,1.1),a+.09,g,p)                    # касса «дзынь»
def metal(a,g=.2,p=0): u=T(.35);put(sum(np.sin(2*np.pi*f*u+f)*w for f,w in((820,1),(1370,.7),(2140,.6),(3310,.4)))*np.exp(-u*15)*.5+bp(rs.randn(len(u)),2500,8000)*np.exp(-u*40),a,g,p)
def scr(a,d,g): u=T(d);put(bp(rs.randn(len(u)),180,900)*(1+.6*np.sin(2*np.pi*31*u))*np.sin(np.pi*u/d)*2,a,g)      # магазин со скрежетом растёт
def quack(a,g=.2,f=520): u=T(.24);w=np.sign(np.sin(2*np.pi*np.cumsum(f*(1.15-.9*u))/SR));put(bp(w*np.sin(np.pi*u/.24)**.5,500,3200),a,g)
hm_=sum(np.sin(2*np.pi*f*t+f)*g for f,g in((100,1),(200,.7),(300,.45),(400,.25)))+.25*bp(rs.randn(N),3000,7000);put(hm_*env(t,(0,0),(.35,.0),(.9,1),(D1,1),(D1+.4,.6),(D2+.4,.3),(D3+.4,.1),(74.4,.1),(74.6,0),(82,0)),0,.022)
dr=sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6
put(dr*env(t,(0,.4),(.4,0),(D1,0),(D2,.9),(52,1.2),(56.5,1.9),(58.6,.5),(62.5,.6),(63.2,1.5),(70,1.9),(74.4,2.1),(74.6,.5),(78,.7),(80.4,1.7),(81.6,1.9),(82,0)),0,.026)
for a in(.36,.52,.71): cl_(a,.6)
for k in range(10): 
    for q in range(3): put(pat(170+16*k),.85+.09*(k%5)+q*.33+.33,.16,(k-5)/7)
for a in(2.65,4.05,9.35): put(pat(200),a,.45,-.2)
ding(2.15,.09,-.2);ding(7.5,.08,-.2)
for k,a in enumerate(TH1):
    put(whoosh(.3,500,2500),a,.22,-.2);metal(a+.42,.22,-.3);put(zv((988,1109,1319,1480)[k%4],.6),a+.42,.05,-.3);scr(a+.42,.28 if a<17 else .45,.30)
put(whoosh(.35,500,2600),TDU,.3);quack(TDU+.42,.24);scr(TDU+.5,.8,.6);put(thud(44,.8,.5),TDU+1.2,.5)
put(thud(80,.35,1.),30.7,.6)
for k in range(11): put(whoosh(.28,1800,500),TBK+.09*k,.13,-.3);metal(TBK+.09*k+.6,.13,-.6)
scr(33.4,1.3,.30)
for a in(38.4,): quack(a-1.2,.10,430);put(thud(120,.2,1.),38.8,.35,-.1)
put(whoosh(.45,300,3500),TOFF+.08,.7);put(thud(46,1.1,.6),TOFF+.52,1.);metal(TOFF+.52,.35,.3);ding(TOFF+.62,.07,.3)
for a in(D1,D2,D3): cl_(a,.8);put(click(),a+.18,.4);put(click(),a+.4,.7);put(thud(46,1.,.3),a+.42,.75)
put(yelp(520,760,.4),D1+.5,.07,.5)
for k in range(5): put(pat(140),52.0+k*.35+.3,.40-.04*k,-.05)
hb=lambda a,g:(put(thud(50,.3,.1),a,g),put(thud(44,.3,.1),a+.22,g*.7))
for a in(44.,46.,48.,50.,53.4,55.2,56.4,61.2,62.2,64.6,66.4): hb(a,.36)
put(sting((1244,1318,1396,1760),1.8,5200),56.95,.09);put(growl(1.3,46),57.4,.34);put(sting((1480,1568,2093,2217),1.0,7000),57.8,.14);put(whoosh(.35,3500,200),58.0,.7)
put(zv(587,.8),62.0,.05);put(zv(440,1.2),62.22,.06);put(click(),62.45,.5)                       # лампочка России погасла
put(growl(1.8,48),65.4,.12);put(growl(2.4,46),69.9,.34)
put(metal(71.62,.4,.3) or np.zeros(10),71.6,0);put(thud(70,.4,1.),71.64,.7,.3)
for k in range(9):
    for q in range(5): put(pat(150+16*k),71.8+.2*k+q*.2,.14,(k-4)/6)
for k,(f,p) in enumerate(((560,-.4),(700,.5),(900,.1),(640,-.2),(800,.6))): put(yelp(f,f*1.4,.9,vib=11,sh=.05),71.8+.35*k,.09,p)
put(thud(60,.9,.9),74.45,1.1);metal(74.45,.4)
for a in(76.0,78.0,79.4): hb(a,.25)
put(sting((554,587,622),2.2,2400),78.7,.05);cl_(80.2,.3);cl_(80.4,.8);put(sting((1108,1174,1661),1.4,5200),80.4,.13)
ir=rs.randn(int(.9*SR),2)*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];ir=np.c_[lp(ir[:,0],3500),lp(ir[:,1],3500)];ir/=np.sqrt((ir**2).sum(0));FX=O+.15*np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]]
MU=np.zeros((N,2));ML='/mnt/user-data/uploads/ClaudeAnimationBase/music_lib/';FL={f.split(' - ')[0]:ML+f for f in os.listdir(ML)}
exec(z0[z0.index('def mus('):z0.index("mus('Carousel")])
mus('Carousel Canoodle',22.,.9,D1+.1,.062,.3,.25)
mus('On The Eve',30.,D1+.5,58.2,.054,1.2,.3)
mus('Death Duel',14.,60.,71.6,.062,2.,.2)
mus('Racecar',24.,71.6,74.5,.080,.08,.1)
mus('On The Eve',6.,74.9,81.9,.052,.8,.3)
ev=np.sqrt(np.convolve(VO[:,0]**2,np.ones(4800)/4800,'same'));dk=np.clip(ev/.05,0,1);dk=np.convolve(dk,np.ones(9600)/9600,'same');MU*=(1-.45*dk)[:,None];FX*=(1-.35*dk)[:,None]
M=VO+FX*.62+MU;M=np.tanh(M*1.25)/1.25;M*=.90/abs(M).max();w=wave.open(Z+'zvuk1.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((M*32767).astype('<i2').tobytes());w.close()
for a in range(0,82,6): print(a,[round(20*np.log10(np.sqrt((x[a*SR:(a+6)*SR]**2).mean())+1e-6),1) for x in(VO,FX*.62,MU)])
