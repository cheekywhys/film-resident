# flags2.py — флаги uy ar es fr en той же кистью
_s=open('flags.py').read();exec(_s[:_s.index('# Бразилия')])
from multiprocessing import Pool
def sun(L,x,y,r,col='#f7b21c',n=16):
    fillp(L,star(x,y,r,n,.62),col,w=.013,n=30);fillp(L,circ(x,y,r*.56,26),'#ffc933',w=.013,n=20)
def uy():
    sheet('uy',[-1+2*i/9 for i in range(10)],['#f8f4ea' if i%2==0 else '#1f62b8' for i in range(9)],False)
    L=Layer();lon_rect(L,-1.5,A(-1+2*5/9),-2.25,-.06,'#f8f4ea',140);sun(L,-.56,-.40,.27);merge('uy',L)
def ar():
    sheet('ar',[-1,-.335,.335,1],['#5db4ea','#f8f4ea','#5db4ea'],False);L=Layer();sun(L,0,.0,.24);merge('ar',L)
def es():
    sheet('es',[-1,-.5,.5,1],['#d01f2b','#fcc418','#d01f2b'],False);L=Layer();x,y=-.60,.16
    fillp(L,[(x-.12,y-.12),(x+.12,y-.12),(x+.12,y+.06),(x,y+.17),(x-.12,y+.06)],'#c3202c',w=.012,n=20)
    fillp(L,[(x,y-.11),(x+.11,y-.11),(x+.11,y+.02),(x,y+.02)],'#f6efe0',w=.011,n=6);fillp(L,[(x-.11,y+.02),(x,y+.02),(x,y+.14),(x-.11,y+.05)],'#f2a81c',w=.011,n=6)
    fillp(L,[(x-.12,y-.14),(x-.14,y-.24),(x-.06,y-.18),(x,y-.27),(x+.06,y-.18),(x+.14,y-.24),(x+.12,y-.14)],'#e08e12',w=.011,n=10)
    for s in(-1,1): fillp(L,[(x+s*.17-.022,y-.13),(x+s*.17+.022,y-.13),(x+s*.17+.022,y+.14),(x+s*.17-.022,y+.14)],'#f3eee2',w=.011,n=6)
    merge('es',L)
def fr(): sheet('fr',[-1.02,-.35,.35,1.02],['#2148a8','#f8f4ea','#d6242f'],True)
def en():
    sheet('en',[-1,-.17,.17,1],['#f8f4ea','#d21f2c','#f8f4ea'],False);L=Layer()
    fillp(L,[(-.17,-.95)]+[(-.17,-.95+1.90*i/20) for i in range(1,21)]+[(.17,.95-1.90*i/20) for i in range(21)],'#d21f2c',n=330,ang=1.5708);merge('en',L)
def go(f):
    rnd.seed(len(f)*7+ord(f[0]));globals()[f]()
if __name__=='__main__':
    with Pool(2) as p:p.map(go,sys.argv[1:] or ['uy','ar','es','fr','en'],chunksize=1)
