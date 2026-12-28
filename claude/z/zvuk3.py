# zvuk3.py — звук этажа 3 (пустыня). python3 zvuk3.py → zvuk3.wav
Z='/home/claude/zak/';_s=open(Z+'zvuk2.py').read()
exec(_s[:_s.index('VO=voices(')].replace('D0=85.5','D0=96.5').replace("e2=open(Z+'et2.py')","e2=open(Z+'et3.py')").replace('_LS2','_LS3').replace('D1,D2,D3=45.6,46.35,73.0;GO,BIN=47.45,79.35',''))
DK=lambda n:(.10,.7) if 77<=n<=88 else (.16,.45) if n>=90 and n<92 else (0,.4) if n==92 else (.05,.35)
VO=voices(LS,DK);a=int(LS[87]*SR);VO[a:a+SR*2]*=1.25
exec(_s[_s.index("exec(z1[z1.index('def cl_("):_s.index('rain=')])
hb=lambda a,g:(put(thud(50,.3,.1),a,g),put(thud(44,.3,.1),a+.22,g*.7))
wind=bp(rs.randn(N),250,1400)*(1+.5*np.sin(t*.7)+.3*np.sin(t*1.9+1));put(wind*env(t,(0,.6),(1,1),(28.9,1.2),(29.3,.7),(46.2,.7),(47.2,0),(96.5,0)),0,.030)
for k,n_ in enumerate((.55,.72,.85,1.,1.1,1.25,1.35,1.5)): put(whoosh(.5,2600,300),n_+.35,.20);put(thud(70+5*k,.35,1.),n_+.86,.42,.6*(-1)**k);put(yelp(380+50*k,240+40*k,.4),n_+.30,.035)
for a in(1.95,3.2,4.6,2.9,3.2,3.4,6.5,7.6,8.4): put(pat(190),a+.4,.28)
sand=lambda:bp(rs.randn(int(.13*SR)),700,3800)*np.hanning(int(.13*SR))
for k in range(44): put(sand(),16.4+k*.288+.05*rs.rand(),.20,.7*math.sin(k*2.1))
for a in(17.9,20.3,22.8,25.2): put(zv(2300,.12),a,.030,.4);put(zv(2700,.10),a+.14,.025,.4)          # птичка на камне
for k in range(8): put(sand(),27.7+k*.15,.34)
for k in range(7): put(sand(),N1_+k*.145,.32) if (N1_:=29.1) else 0
put(thud(62,.7,1.2),30.15,1.0);put(thud(130,.25,1.),30.15,.6);put(bell_(150),30.16,.16) if (bell_:=lambda f:sum(np.sin(2*np.pi*f*q*T(2.2))*g*np.exp(-T(2.2)*d) for q,g,d in((1,1,1.8),(1.5,.5,2.4),(2.7,.3,4)))) is not None else 0
for k in range(12): put(click(),30.3+rs.rand()*1.2,.16,rs.rand()-.5)
put(whoosh(.7,2200,300),30.55,.3);put(thud(80,.3,1.),31.25,.5)
for k in range(9): put(zv((2093,2637,3136)[k%3],.4),31.3+k*.24,.022,.4*math.sin(k))
for k in range(5):
    for q in range(3): put(sand(),33.8+k*.13+q*.3,.18)
for k in range(5): put(bp(rs.randn(int(.12*SR)),1500,6000),35.6+k*.45,.05)                             # ноготь по штукатурке
buzz=(np.sign(np.sin(2*np.pi*100*t))*.4+np.sin(2*np.pi*200*t)+.4*np.sin(2*np.pi*1200*t));put(buzz*env(t,(39.0,0),(39.4,.5),(42,1),(42.8,1.6),(43.1,.8),(46.2,1.4),(47.1,1.8),(47.17,0)),0,.012)
for a in(41.7,45.0): put(click(),a,.35);put(zv(120,.2),a,.05)
put(sting((740,784,831),1.6,3000),42.3,.07);put(growl(1.3,44),46.2,.42);put(sting((1244,1318,1396,1760),1.0,5200),46.35,.12);cl_(47.15,.9);put(thud(42,1.2,.3),47.17,.9)
dr=sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6
put(dr*env(t,(47.1,0),(47.3,1.1),(56,1.),(69.5,1.3),(70.95,1.9),(71.0,.0),(72.4,.0),(73.2,2.2),(75.9,3.),(76.2,2.4),(80.7,2.),(81.1,0)),0,.026)
a=49.6
while a<71.0: hb(a,.30+.10*(a-49)/22);a+=1.35-.45*(a-49)/22
for a in(72.7,73.35,73.95,74.5,75.0,75.45,75.8): hb(a,.5)
for q in(.0,1.6): put(bp(rs.randn(int(1.1*SR)),300,900)*np.hanning(int(1.1*SR)),69.6+q*.4,.05,.6)       # чужое дыхание рядом
put(sting((1480,1568,2093,2217),1.4,7000),75.95,.16);put(growl(2.4,46),76.0,.5)
for k in range(8):
    for q in range(14): put(pat(150+16*k),76.35+.09*(k%4)+q*.29,.15,-.2-k*.05);put(sand(),76.4+.09*(k%4)+q*.29,.12)
for k in range(8): put(thud(90+7*k,.2,.8),81.45+.05*k,.30,.3*(-1)**k)
for k in range(8): metal(81.5+k*.05,.07)
put(whoosh(.5,500,200),81.9,.3);put(thud(60,.4,.5),82.05,.45);ding(82.1,.05)
hum_=lp(rs.randn(N),220)*3+np.sin(2*np.pi*58*t);put(hum_*env(t,(82,0),(82.6,1),(94.2,1),(94.35,.4),(96.2,.5),(96.4,0)),0,.030)
put(growl(1.0,42),93.3,.10)
for k in range(6): u=T(.17);put(np.sign(np.sin(2*np.pi*930*u))*np.minimum(1,(.17-u)*80),94.35+k*.333,.075)   # перегруз
put(sting((554,587,622),1.8,2400),94.4,.07);put(thud(44,.8,.3),94.35,.6)
ir=rs.randn(int(.8*SR),2)*np.exp(-np.arange(int(.8*SR))/SR*6)[:,None];ir=np.c_[lp(ir[:,0],3500),lp(ir[:,1],3500)];ir/=np.sqrt((ir**2).sum(0));FX=O+.10*np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]]
MU=np.zeros((N,2));ML='/mnt/user-data/uploads/ClaudeAnimationBase/music_lib/';FL={f.split(' - ')[0]:ML+f for f in os.listdir(ML)};exec(z0[z0.index('def mus('):z0.index("mus('Carousel")])
MUS(mus) if (MUS:=lambda m:0) is None else 0
mus('Carousel Canoodle',30.,1.7,30.1,.058,.3,.05);mus('On The Eve',30.,33.,47.1,.046,1.2,.05);mus('On The Eve',52.,48.2,70.9,.050,2.,.05);mus('Death Duel',14.,75.95,81.1,.064,.1,.25);mus('Carousel Canoodle',90.,82.2,94.3,.050,.4,.05)
_f=_s[_s.index('def final('):_s.index('c0=int(')];exec(_f)
if __name__=='__main__': final(VO,FX,MU,'zvuk3.wav')
