# od_film.py — проба одежды, 14 с: python3.12 od_film.py s лист.jpg t… | r от до
from shariki import *
import odet as Q; size(1920,1080)
D2=14.;A1,A2_=5.,9.
pul=lambda t,a,d:math.sin(math.pi*cl((t-a)/d)) if a<t<a+d else 0.
def jump(t,a,v,g=9.): u=t-a;return max(0,v*u-.5*g*u*u) if u>0 else 0
def sq_(t,*L):                                                    # присел перед прыжком, сплющился после
    s=0
    for a,v in L:
        T=2*v/9.;s+=.20*pul(t,a-.22,.24)-.07*pul(t,a,.25)
        if t>a+T:s+=.26*math.exp(-(t-a-T)*8)*math.cos((t-a-T)*16)
    return s
# --- А: на месте. возвращают x,h (радиусы), roll, yaw
def aus(t): return (0.,jump(t,.35,2.2)+jump(t,1.75,4.2),.05*math.sin(t*2)+.10*pul(t,1.7,1.),key(t,(0,-.1),(.5,.55),(1.1,.55),(1.5,0),(3.4,0),(3.7,.5),(4.6,.5),(5,.2)))
def abr(t): w=ease((t-2.75)/.2)*(1-ease((t-4.0)/.3));return (.30*math.sin((t-2.75)*15)*w,jump(t,.6,2.)+.10*abs(math.sin((t-2.75)*15))*w,.22*math.sin((t-2.75)*15+.6)*w,key(t,(0,.1),(.7,-.5),(1.6,-.45),(1.9,0),(5,0)))
def ajp(t): return (0.,jump(t,.9,1.9)+jump(t,3.75,2.8),.04*math.sin(t*2.4+1),key(t,(0,0),(.4,-.5),(1.3,-.6),(1.8,-.2),(3.6,-.2))+(6.2832*ease((t-3.7)/.75) if t>3.7 else 0))
# --- Б: бег
def run(ph,f): return lambda t:((t-A1)*3.4/.62,.62*abs(math.sin(math.pi*(t*f+ph))),.13*math.sin((t*f+ph)*math.pi),.60)
# --- В: ветер
WD=lambda t:ease((t-10.3)/.35)*(1-ease((t-12.7)/.25))
def cpos(ph): return lambda t:(.75*ease((t-10.4)/1.4)*(1-.0)+.03*math.sin(t*31+ph)*WD(t),0.,-.16*WD(t)+.05*math.sin(t*2+ph)*(1-WD(t)),key(t,(9,.1*ph),(9.7,-.4),(12.9,-.4),(13.3,.1)))
SM={}
def get(n,part):
    if (n,part) not in SM:
        if part=='a':f=dict(us=aus,br=abr,jp=ajp)[n];SM[n,part]=(f,sim(f,n,A1+.1))
        if part=='b':f=run(dict(us=0,br=.36,jp=.7)[n],dict(us=2.1,br=2.3,jp=2.5)[n]);g=lambda t:f(t+A1-1);SM[n,part]=(f,(lambda s:lambda t:s(t-A1+1))(sim(g,n,5.1,cap=.20,gh=22.)))
        if part=='c':f=cpos(dict(us=0,br=1.4,jp=2.8)[n]);g=lambda t:f(t+8.5);SM[n,part]=(f,(lambda s:lambda t:s(t-8.5))(sim(g,n,5.6,cap=.5,wind=lambda t:4.6*WD(t+8.5),off=(lambda t:9.5*WD(t+8.5)*(1 if t+8.5<11.05 else .45)) if n=='us' else None)))
    return SM[n,part]
def fr_(i):
    t=i/30
    if t<A1:
        C=HC().view(key(t,(0,1.30),(1.5,1.22),(2.6,1.16),(5,1.24)),960,key(t,(0,735),(2.2,640),(5,700)));bg=C.bg(img('hall3.jpg'))
        for n,x,y,r in(('br',.02,.35,.70),('us',-1.55,.15,.70),('jp',1.55,.1,.62)):
            f,s=get(n,'a');px,h,ro,yw=f(t);X,Y,m=C.P(x+px*r,y,0)
            g={'us':fseq(t,(0,0,CALM),(1.8,.15,dict(CALM,U=.25,by=-.40,cu=-.05,cl=.14,mw=.16,te=.0)),(2.95,.15,SCARE),(3.4,.3,dict(CALM,mc=.07,mw=.24))),'br':fseq(t,(0,0,dict(CALM,mc=.05,mw=.22)),(2.6,.2,GRIN)),'jp':fseq(t,(0,0,dict(CALM,mw=.13)),(3.5,.15,dict(GRIN,mw=.28,cl=.22,to=.3)))}[n]
            if n=='us': g['py']=.1-.9*ease((t-1.9)/.15)*(1-ease((t-2.85)/.15))
            g=dict(g,yaw=yw,roll=ro,px=.5*math.sin(yw if abs(yw)<1.6 else 0));g=blinks(g,t,1.35+(n=='br')*.3,3.3+(n=='jp')*1.4);J_={'us':((.35,2.2),(1.75,4.2)),'br':((.6,2.),),'jp':((.9,1.9),(3.75,2.8))}[n];bg=odet(bg,n,g,i,X,Y,r*m,h*r*m,sq_(t,*J_)+.012*math.sin(t*3),0,s(t))
        return vign(bg,.4)
    if t<A2_:
        u=t-A1;I=wall();z=1.42;V=lambda x,y,zz:(2880+192*x,540-192*((zz-1.42)*.969+y*.248));xl=-9.3+3.4*u;cx=cl(2880+192*(xl+.1+.25*math.sin(u)),960/z,5760-960/z);cy=cl(655,540/z,1080-540/z);T=lambda X,Y:((X-cx)*z+960,(Y-cy)*z+540);x0=int(cx-960/z)-2;x1=int(cx+960/z)+3;a,b=T(x0,0);bg=cv2.warpAffine(I[:,x0:x1],np.float32([[z,0,a],[0,z,b]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for n,dx,yy_,r in(('br',-2.25,-.75,.68),('jp',2.2,-1.1,.60),('us',0.,-1.6,.70)):
            f,s=get(n,'b');px,h,ro,yw=f(t);q=.17*max(0,1-h/.62*3.2);X,Y=T(*V(xl+dx+.12*math.sin(u*2+dx),yy_,0));m=192*z;g=dict(dict(us=WIDE,br=dict(GRIN,cl=.26),jp=dict(WORRY,cu=-.05,cl=.16,mw=.15,te=0))[n],yaw=yw,roll=ro*.5,px=.7,py=.1,kn=-1);g=blinks(g,u,1.+dx*.2+.5,3.1);bg=odet(bg,n,g,i,X,Y,r*m,h*r*m,q,.10+ro*.5,s(t))
        return vign(bg,.4)
    u=t;w=WD(t);a=7*w;C=HC().view(key(t,(9,1.12),(10.4,1.20),(12.6,1.26),(14,1.20)),key(t,(9,830),(10.4,880),(14,930)),640,a*math.sin(t*41),a*math.cos(t*37)*.6);bg=C.bg(img('hall2.jpg'))
    s,c=surf();ex=C.T(462,0)[0];c.rectangle(ex,0,W,H);c.clip();o=ease((t-9.35)/.45)*(1-ease((t-12.95)/.35));X,Y,m=C.P(-4.6+1.35*o,5.5,1.75);wv=ease((t-10.1)/.25)*(1-ease((t-12.7)/.2))
    if o>.02:
        shadow(c,X,Y,m*.80,t,0,1-max(0,1-abs(t-9.95)/.08),1-wv,(.8,.2))
        if wv>.02: R_=m*.34*wv;MX,MY=X+m*.35,Y+m*.50;c.set_source_rgb(.97,.95,.87);c.arc(MX,MY,R_*1.12,0,7);c.fill();c.set_source_rgb(.22,.015,.03);c.arc(MX,MY,R_,0,7);c.fill()
        c.reset_clip()
        if wv>.02:                                                # струи воздуха
            rn=random.Random(7);c.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(26):
                p=(t*(1.1+rn.random()*.7)+rn.random())%1;a_=rn.uniform(-.30,.52);x=X+m*.7+p*1750;y=Y+m*.5+math.tan(a_)*p*1100+14*math.sin(p*14+k);l=rn.uniform(90,240)*(.4+p);c.set_line_width(rn.uniform(2,6)*(.4+p));c.set_source_rgba(1,.98,.9,.55*wv*math.sin(math.pi*p));c.move_to(x,y);c.curve_to(x+l*.3,y+math.tan(a_)*l*.3-9,x+l*.6,y+math.tan(a_)*l*.6+9,x+l,y+math.tan(a_)*l);c.stroke()
    bg=lay(bg,s)
    for n,x,y,r in(('br',1.38,.35,.70),('jp',-1.62,.25,.62),('us',-.12,.0,.70)):
        f,sm_=get(n,'c');px,h,ro,yw=f(t);X,Y,mm=C.P(x+px*r,y,0);g={'us':fseq(t,(9,0,WORRY),(10.35,.15,SCARE),(13.05,.3,dict(CALM,mc=.04,mw=.2))),'br':fseq(t,(9,0,WORRY),(10.45,.15,WIDE),(13.2,.3,DIZZY)),'jp':fseq(t,(9,0,WORRY),(10.3,.15,ARC),(13.1,.3,WORRY))}[n];g=dict(g,yaw=yw,roll=ro,px=-.8*ease((t-9.6)/.2)*(1-ease((t-13)/.3)));g=blinks(g,t,9.3+len(n)*.0+x*.05,13.4+x*.1)
        bg=odet(bg,n,g,i,X,Y,r*mm,h,.03*w*math.sin(t*33+x)+.012*math.sin(t*3+x),0,sm_(t),dark=.06,hand=ease((t-10.62)/.18)*(1-ease((t-13.35)/.25)) if n=='us' else 0)
    return vign(bg,.6)
if __name__=='__main__':
    if sys.argv[1]=='s':
        import time;T0=time.time();R_=[cv2.resize(fr_(int(float(x)*30)),(640,360),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T0)/len(R_),2));cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R_[k:k+3]) for k in range(0,len(R_)//3*3,3)])[...,::-1])
    else:
        os.makedirs(Z+'fo',exist_ok=True)
        for i in range(int(sys.argv[2]),min(420,int(sys.argv[3]))):
            f=f'{Z}fo/{i:05d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f,fr_(i)[...,::-1],[1,95])
