# flags4.py — флаги isl (Исландия), at (Австрия), zw (Зимбабве), ge (Грузия) той же кистью
_s=open('flags.py').read();exec(_s[:_s.index('# Бразилия')])
from multiprocessing import Pool
R4=lambda x0,x1,y0,y1,n=16:[(x0,y0)]+[(x0,y0+(y1-y0)*i/n) for i in range(1,n+1)]+[(x1,y1-(y1-y0)*i/n) for i in range(n+1)]
def at(): sheet('at',[-1,-.35,.35,1],['#d8202e','#f8f4ea','#d8202e'],False)
def isl():
    sheet('isl',[-1,-.27,-.13,.13,.27,1],['#1c56ae','#f8f4ea','#d8202e','#f8f4ea','#1c56ae'],False);L=Layer()
    fillp(L,R4(-.27,.27,-.94,.94),'#f8f4ea',n=300,ang=1.5708);merge('isl',L);L=Layer();fillp(L,R4(-.13,.13,-.97,.97),'#d8202e',n=220,ang=1.5708);merge('isl',L);L=Layer();fillp(L,[(-.80,-.13),(.80,-.13),(.80,.13),(-.80,.13)],'#d8202e',n=120);merge('isl',L)
def zw():
    sheet('zw',[-1+2*i/7 for i in range(8)],['#2f8f35','#fcd018','#d8202e','#26222c','#d8202e','#fcd018','#2f8f35'],False)
    L=Layer();fillp(L,[(-1.0,-.80),(-.12,0),(-1.0,.80)],'#26222c',w=.013,n=40);merge('zw',L);L=Layer();fillp(L,[(-1.0,-.68),(-.24,0),(-1.0,.68)],'#f8f4ea',w=.013,n=60);merge('zw',L);L=Layer();fillp(L,star(-.62,.0,.20),'#d8202e',w=.012,n=20);merge('zw',L)
def ge():
    sheet('ge',[-1,-.15,.15,1],['#f8f4ea','#d8202e','#f8f4ea'],False);L=Layer();fillp(L,R4(-.15,.15,-.95,.95),'#d8202e',n=300,ang=1.5708)
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*.52,sy*.50;a,b=.13,.034;p=[]
            for k in range(4):
                c,s=math.cos(k*1.5708),math.sin(k*1.5708);p+=[(x+u*c-v*s,y+u*s+v*c) for u,v in((b*.8,-b*.8),(a,-b*1.7),(a,b*1.7),(b*.8,b*.8))]
            fillp(L,p,'#d8202e',w=.011,n=14)
    merge('ge',L)
def go(f): rnd.seed(len(f)*7+ord(f[0]));globals()[f]()
if __name__=='__main__':
    with Pool(2) as p:p.map(go,sys.argv[1:] or ['isl','at','zw','ge'],chunksize=1)
