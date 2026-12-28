src=open('/home/claude/zak/snd.py').read().replace('D=45.','D=14.');i=src.index("S2,S3,S4,S5,S6");exec(src[:i]);t=T(D)
h=sum(np.sin(2*np.pi*f*t+f)*g for f,g in((100,1),(200,.7),(300,.45),(400,.25)));put(h*env(t,(0,.7),(9,.7),(9.1,.35),(14,.35)),0,.03)
def box(f,d=1.4): u=T(d);return (np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*6))*np.exp(-u*3.4)
b=60/126.;mel=[587,698,880,0,784,698,587,0,523,659,784,0,698,659,587,0]
for k in range(int(9/b)):
    c=(73.4,73.4,65.4,58.3)[(k//4)%4];u=T(.3);put(np.sin(2*np.pi*c*2*u)*np.exp(-u*9),k*b,.30);put(pat(420)*.5,(k+.5)*b,.10,.3)
    for j in(0,1):
        f=mel[(k*2+j)%16]
        if f:put(box(f),(k+j*.5)*b,.085,(-.35,.35)[j])
for a,v,f,p in((.35,2.2,62,-.5),(.6,2.,58,0),(.9,1.9,80,.5),(1.75,4.2,56,-.5),(3.75,2.8,78,.5)): put(whoosh(.3,300,1500),a-.05,.12,p);put(thud(f,.4,.4),a+2*v/9.,.45,p)
put(whoosh(.5,500,2600),2.0,.16,-.4);put(thud(150,.2,.8),3.12,.30,-.5);put(yelp(420,640,.3),2.15,.08,-.4)
for k in range(9): put(bp(rs.randn(int(.12*SR)),1800,6500)*np.hanning(int(.12*SR)),2.8+k*.15,.35,0)
put(whoosh(.75,400,3000),3.72,.28,.5)
for ph,q,f,p in((0,2.1,150,0),(.36,2.3,170,-.5),(.7,2.5,215,.5)):
    for k in range(-20,40):
        a=(k-ph)/q
        if 5.<a<9.: put(pat(f),a,.24,p)
put(growl(1.3,40),9.3,.30,-.6);n=T(2.9);w=bp(rs.randn(len(n)),250,1500)*(1+.4*np.sin(2*np.pi*3.1*n))*np.interp(n,[0,.3,2.4,2.9],[0,1,1,0]);put(w,10.1,.75);w=bp(rs.randn(len(n)),1800,4200)*(1+.6*np.sin(2*np.pi*19*n))*np.interp(n,[0,.4,2.4,2.9],[0,1,1,0]);put(w,10.1,.22,.4)
for f,a,p in((520,10.4,0),(640,10.5,.5),(880,10.35,-.5)): put(yelp(f,f*1.3,1.2,vib=12,sh=.06),a,.11,p)
put(thud(110,.25,.8),13.0,.35);put(box(587),13.4,.12);put(box(880),13.6,.1)
O=np.tanh(O*1.1);O*=.85/abs(O).max();O[-2400:]*=np.linspace(1,0,2400)[:,None];wv=wave.open('/home/claude/zak/od_snd.wav','wb');wv.setnchannels(2);wv.setsampwidth(2);wv.setframerate(SR);wv.writeframes((O*32767).astype('<i2').tobytes());wv.close()
