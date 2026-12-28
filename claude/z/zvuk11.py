# zvuk11.py — звук финала. python3 zvuk11.py → zvuk11.wav
ET,D0='11',185.6;DK=lambda n:(.35,1.6) if n in(228,229,230) else (0,.4) if n>=269 else (.10,.55) if n<258 else (.05,.35)
exec(open('/home/claude/zak/zv.py').read())
# старый счёт → новый: после разговора у двери всё на 13,2 с раньше
RT=lambda a:a if a==D or a<67.1 else a-13.2 if a>124.4 else min(max(a,67.1),111.2)
put0,env0,mus0=put,env,mus
def put(x,a,*k,**w): return put0(x,RT(a),*k,**w)
def env(t_,*K): return env0(t_,*[(RT(a),v) for a,v in K])
def mus(n,f,a,b,*k,**w): return mus0(n,f,RT(a),RT(b),*k,**w)
put(whoosh(.5,300,3500),.2,.35);put(thud(90,.3,1.),1.0,.6)
def fanf(a,L,g=.05):
    for f,q,d in L: u=T(d);put(sum(np.sign(np.sin(2*np.pi*f*k*u))*w for k,w in((1,.5),(1.005,.4)))*np.minimum(1,u*40)*np.minimum(1,(d-u)*12),a+q,g*.5)
fanf(.9,((392,0,.16),(392,.18,.16),(392,.36,.16),(523,.54,.5),(466,1.06,.2),(523,1.28,.9)))
roar=bp(rs.randn(N),350,2600)*(1+.3*np.sin(t*7))*env(t,(0,0),(.5,.9),(4.6,1.),(4.9,0),(D,0));put(roar,0,.035)      # трибуны, которых нет: обрываются
for a in(1.7,2.5,3.2,3.9): put(pat(200),a+.42,.3)
shum(.5,9.2,.006,3000,9000,.3,2.)
lamp=(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t)+.15*np.sin(2*np.pi*1200*t));put(lamp*env(t,(0,0),(9,0),(12,1),(17.9,1),(18,0),(27.4,0),(27.6,1),(46.55,1),(46.6,0),(154,0),(154.2,1),(181.3,1),(181.4,0),(D,0)),0,.006)
ohi(12.5,0,.06);put(shu(.3,600,5000),16.95,.2)
bird=lambda a:[put(zv(2600+500*rs.rand(),.09),a+.11*q,.016,.5) for q in range(3)]
[bird(a) for a in(18.5,20.1,22.2,23.7,25.5)];shum(18.,27.4,.006,300,1500,.4,.4)
put(whoosh(.35,500,2600),27.55,.3);put(shu(.5,400,6000),27.98,.5);put(thud(150,.12,.9),28.6,.35)
for k in range(4): put(whoosh(.35,900,4000),32.15+1.3*k,.3);put(click(),32.2+1.3*k,.6)
for k,(a,L_) in enumerate(((32.2,(262,330,392)),(33.5,(294,349,440)),(34.8,(330,392,494)),(36.1,(349,440,523,659)))): [put(zv(f,2.0),a+.06*j,.045) for j,f in enumerate(L_)]
for k in range(9): put(zv((523,587,659,698,784,880,988,1046,1175)[k],1.1),38.4+.36*k,.045);put(click(),38.4+.36*k,.35)
for a in(43.0,43.9,44.8,45.6,46.3): hb(a,.36)
shelk(46.6,.9);dron((46.6,0),(47.2,.9),(49.6,.7),(52,.1),(181.4,0),(181.9,1.2),(185.6,1.6),(188.5,.4),(195,.5),(198.2,.9),(198.4,0))
[put(pat(130),48.4+.42*k,.20,.5) for k in range(4)]
shum(49.6,64.,.012,2500,9000,1.,2.);[put(shu(.12,2000,8000),50+rs.rand()*13,.07,rs.rand()) for _ in range(30)]                 # сажа осыпается
u=T(1.3);put(np.sign(np.sin(2*np.pi*np.cumsum(90+40*np.sin(u*7))/SR))*np.sin(np.pi*u/1.3)**.5,64.6,.02);put(whoosh(1.2,300,3500),64.7,.35);[put(zv(f,3.),65.2+.12*j,.05) for j,f in enumerate((392,494,587,784))]
shum(65.,153.,.006,300,1500,.8,.8);[bird(a) for a in(66.,102.9,107.9+20.7,133.,138.3,143.6,148.9)]
# вставки (время новое)
for k,(a,o) in enumerate(((67.1,.42),(69.0,.22),(70.8,.22))):       # гасит свет — дверь — вылетел — луг
    cl_n=click();put0(cl_n,a+o-.02,.9);put0(thud(46,.6,.3),a+o,.45);put0(whoosh(.55,400,3200),a+o+.15,.35);put0(yelp(520+50*k,300,.45),a+o+.2,.05);put0(pat(210),a+o+.82,.35);[put0(zv(f,1.1),a+o+.95+.05*j,.045) for j,f in enumerate((659,784,1046))]
put0(whoosh(.3,600,3000),74.45,.2);put0(shu(.7,300,1800),75.55,.25);put0(pat(170),75.95,.3);put0(pat(200),76.55,.25);put0(shu(.5,400,6000),76.75,.5);put0(thud(120,.18,.9),77.27,.55)
put0(click(),80.28,.8);put0(whoosh(.4,500,2600),81.7,.22);[put0(zv(f,1.8),82.75+.08*j,.03) for j,f in enumerate((523,622,784))]
put0(shu(.35,800,6000),87.35,.35);put0(whoosh(.7,300,2600),88.0,.3);put0(pat(260),88.65,.4)
for a in(91.33,93.08): u=T(.5);put0(np.sign(np.sin(2*np.pi*np.cumsum(120+50*np.sin(u*9))/SR))*np.sin(np.pi*u/.5)**.5,a-.35,.018);put0(thud(95,.2,.9),a,.35)
for a in(90.45,91.65,92.95): [put0(pat(230),a+.16+.31*q,.16) for q in range(4)];put0(yelp(500,760,.22),a+.3,.025)
put0(shelk_ if 0 else click(),94.75,.5);[put0(shu(.14,1500,7000),95.+rs.rand()*3.,.06,rs.rand()) for _ in range(24)];put0(lp(rs.randn(int(3.6*SR)),130)*np.hanning(int(3.6*SR)),95.,.12)
put0(whoosh(.3,900,4000),98.5,.28);put0(whoosh(.3,900,4000),105.3,.25)
hops([133.5+.24*q for q in range(6)],.22);hops([142.0+.27*q for q in range(7)],.2);put(thud(150,.14,.8),144.5,.35);[put(zv(f,2.6),144.5+.09*j,.05) for j,f in enumerate((523,659,784,1046))]
u=T(1.2);put(np.sign(np.sin(2*np.pi*np.cumsum(80+30*np.sin(u*6))/SR))*np.sin(np.pi*u/1.2)**.5,152.5,.02);put(thud(75,.5,1.),153.65,.9)
for k in range(46): put(shu(.10,900,5200),154.4+k*.115,.22,.6*math.sin(k*.4))                                              # царапает буквы
for a in(160.4,161.95): put(pat(190),a,.3)
hops([162.8+.22*q for q in range(5)],.22);put(shu(.6,400,6000),163.75,.45);put(thud(120,.15,.9),164.25,.4);boing=0
for k,a in enumerate((166.55,166.95)): put(whoosh(.5,2600,300),a+.3,.25);put(thud(75,.35,1.),a+.72,.6,.4*(-1)**k);put(yelp(420+60*k,260,.4),a+.25,.04)
for a in(170.,172.,175.,179.): put(pat(195),a,.25)
put(click(),177.9,.5);shelk(181.4,.9);ohi(181.9,0,.05)
for a in(183.45,184.85): put(thud(110,.2,.8),a,.4)
krik(186.0,2);[hops([186.2+.16*q+.04*j for q in range(14)],.18) for j in range(2)]
hb(196.8,.3);hb(197.7,.35);put(click(),198.18,.7)
mus('Racecar',30.,1.2,4.85,.05,.1,.02);mus('On The Eve',8.,10.6,17.9,.040,1.,.3);mus('Carousel Canoodle',30.,18.1,27.4,.036,.6,.4);mus('On The Eve',62.,28.0,32.1,.040,.3,.1);mus('On The Eve',30.,37.4,46.5,.040,.5,.05)
mus('On The Eve',6.,50.5,64.5,.034,1.5,.5);mus0('Carousel Canoodle',6.,65.2,80.2,.036,1.,.3);mus0('On The Eve',52.,80.5,112.4,.038,.6,.9);mus('Carousel Canoodle',30.,127.4,153.4,.042,1.,.8);mus('Carousel Canoodle',62.,154.4,181.3,.046,.4,.03);mus('Death Duel',14.,182.,189.3,.054,.2,.4);mus('Carousel Canoodle',2.,189.8,198.2,.044,.8,.1)
put,env,mus=put0,env0,mus0
end(.12)
