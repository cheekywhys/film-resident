# flags3.py — флаги id tw ca pl той же кистью
_s=open('flags.py').read();exec(_s[:_s.index('# Бразилия')])
from multiprocessing import Pool
LEAF=[(0,-1),(.17,-.68),(.36,-.78),(.29,-.33),(.52,-.56),(.60,-.42),(.88,-.47),(.77,-.18),(.92,-.08),(.50,.24),(.54,.42),(.09,.36),(.11,.86)]
def id(): sheet('id',[-1,0,1],['#d81f2c','#f8f4ea'],False)
def pl(): sheet('pl',[-1,0,1],['#f8f4ea','#d6213c'],False)
def ca():
    sheet('ca',[-1.02,-.50,.50,1.02],['#d6202c','#f8f4ea','#d6202c'],True);L=Layer();p=LEAF+[(-a,b) for a,b in LEAF[::-1]];fillp(L,[(a*.46,b*.50+.02) for a,b in p],'#d6202c',w=.013,n=140,ang=1.2);merge('ca',L)
def tw():
    sheet('tw',[-1,1],['#d8202e'],False);L=Layer();lon_rect(L,-1.5,A(.02),-2.25,.06,'#1f3f9c',150);x,y=-.52,-.30
    for i in range(12):
        a=i*.5236;fillp(L,[(x+.27*math.cos(a),y+.27*math.sin(a)),(x+.13*math.cos(a+.24),y+.13*math.sin(a+.24)),(x+.13*math.cos(a-.24),y+.13*math.sin(a-.24))],'#fbf8ee',w=.011,n=2)
    fillp(L,circ(x,y,.115,24),'#fbf8ee',w=.012,n=10);merge('tw',L)
def go(f): rnd.seed(len(f)*7+ord(f[0]));globals()[f]()
if __name__=='__main__':
    with Pool(2) as p:p.map(go,sys.argv[1:] or ['id','pl','ca','tw'],chunksize=1)
