# zvuk10.py — звук этажа 10 (ворота). python3 zvuk10.py → zvuk10.wav
ET,D0='10',35.0;DK=lambda n:(.30,1.5) if n!=226 else (0,.4)
exec(open('/home/claude/zak/zv.py').read())
hops([.3+.12*k+.3*q for k in range(2) for q in range(3)],.2)
for a in(1.2,2.5,3.8,5.3): put(pat(200),a,.24)
def skrip(a,d,g=.03):                                                  # тяжёлые петли
    u=T(d);put((np.sign(np.sin(2*np.pi*np.cumsum(62+26*np.sin(u*5)+14*np.sin(u*13))/SR))*.5+lp(rs.randn(len(u)),300)*2)*np.sin(np.pi*u/d)**.4,a,g)
skrip(2.9,3.4);skrip(12.,3.);skrip(16.,3.4,.04);skrip(20.8,5.7,.045)
wh=np.zeros(N);put(lp(rs.randn(N),700)*env(t,(0,0),(.5,1),(26.6,.7),(26.7,0),(D,0)),0,.020)
hops([5.6+.16*q for q in range(5)],.3)
for q in range(21): put(pat(205),6.55+q*.158,.32,.3*(-1)**q);put(pat(175),6.62+q*.158,.28,-.3*(-1)**q)
[shelk(a,.55+.08*k) for k,a in enumerate((6.6,7.4,8.2,9.0))];put(growl(2.6,44),6.9,.45)
for k in range(9): put(shu(.10,400,2600),9.78+k*.09,.4);put(zv(300+40*(k%3),.12),9.8+k*.1,.04)
put(thud(120,.25,1.),9.82,.7)
for k in range(12): put(shu(.14,300,1800),10.7+k*.36,.16)
dron((9.8,0),(11,.8),(16,1.2),(20.6,1.6),(25.3,2.2),(26.6,2.4),(26.8,.5),(30.8,.9),(31.2,.1),(32.,.5),(34.8,.1))
a=11.
while a<26: hb(a,.26+.012*(a-11));a+=1.15-.03*(a-11)
hops([25.4+.29*q for q in range(4)],.3);put(thud(40,2.2,.6),26.62,1.4);metal(26.63,.5);put(thud(75,.8,1.),26.62,1.);put(sting((294,311,370),2.4,1800),26.64,.05)
for k,f in enumerate((440,392,330,294)): put(zv(f,2.2),28.0+k*.7,.03)                                  # тихо и грустно
cl_(31.25,.7);put(thud(46,1.,.2),31.27,.4)
mus('Carousel Canoodle',10.,.4,3.3,.05,.3,.1);mus('Racecar',30.,3.4,9.8,.088,.1,.05);mus('Death Duel',14.,10.4,15.9,.056,.4,.1);mus('On The Eve',52.,16.,26.6,.056,.3,.02);mus('On The Eve',8.,27.6,34.8,.044,.6,.4)
end(.30)
