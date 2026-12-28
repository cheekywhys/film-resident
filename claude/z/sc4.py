# sc4.py — сцена 4 «Лазерный туннель»: проба + часы, счётчик, обожжённый срез
from rez import *
rech(4,{1:.70,2:5.35,3:8.10,4:13.05,5:15.80,6:20.95,7:22.75,8:24.42,9:25.80,10:30.45,11:33.05});P_.AT=AT
P_.dolki=lambda f,b,x,y,r,u,al:UD.dolki2(f,b,x,y,r,u,al,19.9+u)
P_.BG0=utka(P_.BG0,470,905,.30);T4_=38.1;L0=840-(100.3-S2.T0)
def scene(t0):
    return hudL(np.asarray(P_.scene(t0),np.float32)*VG_,L0-t0,11 if t0<20.6 else 10)*(1. if t0>.2 else t0/.2)
if __name__=='__main__': glav(scene,T4_,0.)
