# zv.py — общий звук этажей 4–10. Перед exec задать: ET (номер), D0, при желании DK(n)->(эхо,длина), DAL=(реплики из темноты,)
import re as _re
Z='/home/claude/zak/';_s=open(Z+'zvuk2.py').read()
exec(_s[:_s.index('VO=voices(')].replace('D0=85.5','D0=%g'%D0).replace("e2=open(Z+'et2.py')","e2=open(Z+'et%s.py')"%ET).replace('_LS2','_LS%s'%ET).replace('D1,D2,D3=45.6,46.35,73.0;GO,BIN=47.45,79.35',''))
VO=voices(LS,globals().get('DK') or (lambda n:(.08,.5)),globals().get('DAL',()))
exec(_s[_s.index("exec(z1[z1.index('def cl_("):_s.index('rain=')])
hb=lambda a,g:(put(thud(50,.3,.1),a,g),put(thud(44,.3,.1),a+.22,g*.7))
def shum(a,b,g,f0=300,f1=3000,fi=.2,fo=.3): put(bp(rs.randn(N),f0,f1)*env(t,(0,0),(max(.01,a),0),(a+fi,1),(b-fo,1),(b,0),(D,0)),0,g)
def dron(*K): put((sum(np.sin(2*np.pi*f*t*(1+.002*np.sin(t*q))+f) for f,q in((36.7,.3),(55,.21),(73.4,.17),(77.8,.13),(110,.4)))+lp(rs.randn(N),160)*6)*env(t,(0,0),*K,(D,0)),0,.026)
def hops(L,g=.26,f=190): [put(pat(f+rs.randint(-20,30)),a,g,rs.rand()-.5) for a in L]
def krik(t0,n=6): [put(yelp(420+45*k,560+50*k,.24),t0+.04*k,.045,.5*(-1)**k) for k in range(n)]
def ohi(a,hi=1,g=.10): put(sting((1480,1568,2093,2217) if hi else (554,587,622),1.4 if hi else 1.9,7000 if hi else 2400),a,g)
def shelk(a,g=.8): cl_(a,g);put(thud(46,1.,.3),a+.02,.75*g)
def shu(d=.13,a=900,b=6000): n=int(d*SR);return bp(rs.randn(n),a,b)*np.hanning(n)
MU=np.zeros((N,2));ML='/mnt/user-data/uploads/ClaudeAnimationBase/music_lib/';FL={f.split(' - ')[0]:ML+f for f in os.listdir(ML)};exec(z0[z0.index('def mus('):z0.index("mus('Carousel")])
exec(_s[_s.index('def final('):_s.index('c0=int(')])
def end(k=.10):
    ir=rs.randn(int(.8*SR),2)*np.exp(-np.arange(int(.8*SR))/SR*6)[:,None];ir=np.c_[lp(ir[:,0],3500),lp(ir[:,1],3500)];ir/=np.sqrt((ir**2).sum(0));final(VO,O+k*np.c_[fftconvolve(O[:,0],ir[:,0])[:N],fftconvolve(O[:,1],ir[:,1])[:N]],MU,'zvuk%s.wav'%ET)
