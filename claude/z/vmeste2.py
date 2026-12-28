import sys
from vmeste import *
UP=lambda u,r=.0:dict({k:0. for k in('hat','hatb','p0','p1','p2','p3','p4','p5','p6','puch','k0','k1','ur','wy')},up=u,ur=r)
P={
'ochered':('etazh_2_ochered',(('de',dict(WORRY,yaw=.35,px=.5),20,985,722,60,{}),('au',A(yaw=-.2,mc=-.04),50,1160,770,72,{}),('eg',A(yaw=-.3,px=-.4,mc=-.05),30,1400,800,78,{}),('it',dict(WORRY,yaw=-.25),60,868,850,84,{}),('in',dict(CALM,yaw=-.2,mc=-.03),40,1700,935,98,{}),('jp',A(yaw=-.35,px=-.4,mw=.13),80,1290,950,100,{}),('br',dict(ARC,yaw=-.35,px=-.5),40,1045,1040,116,{}),('gb',dict(LAUGH,yaw=.2),20,690,1000,116,{'h':34}),('us',dict(WORRY,yaw=-.4,px=-.6),0,1510,1055,128,{}))),
'pustynya':('etazh_3_pustynya',(('it',dict(WORRY,yaw=.3,px=.4),60,450,845,92,{}),('de',A(yaw=.35,px=.5,mc=-.07,bt=.05),20,630,860,92,{}),('in',dict(WORRY,yaw=-.1),40,905,835,86,{}),('eg',dict(SMIRK,yaw=.25,px=.4),30,1075,905,106,{}),('jp',A(yaw=.35,px=.5,mw=.13,mc=-.05),80,1270,860,88,{}),('br',dict(SCARE,yaw=.3,px=.4),40,240,1010,112,{}),('us',dict(GRIN,yaw=.2),0,765,1035,126,{'h':40}),('au',A(yaw=.3,px=.5,mc=.05,mw=.2,lid=.6),50,1390,1040,118,{}))),
'kontora':('etazh_4_kontora',(('au',dict(WORRY,yaw=.1),50,760,800,80,{}),('it',dict(WORRY,yaw=-.2),60,1140,800,80,{}),('eg',A(yaw=.3,mc=-.05),30,600,890,96,{}),('in',A(yaw=-.3,mc=-.03),40,1310,890,96,{}),('jp',A(yaw=.3,px=.4,mw=.13),80,740,990,104,{}),('de',dict(LAUGH,yaw=.0),20,975,1000,124,{'h':50}),('br',dict(CALM,yaw=-.3,px=-.5,mc=-.04),40,1215,1005,106,{}),('us',dict(ARC,yaw=-.35,px=-.5),0,1450,1050,120,{}))),
'kuhnya':('etazh_5_kuhnya',(('NONNA',None,30,960,770,118,{}),('eg',A(yaw=.3,mc=.05,mw=.2),30,470,850,84,{}),('jp',A(yaw=-.3,mw=.13,mc=-.04),80,1475,840,82,{}),('in',dict(LAUGH,yaw=.2),40,620,945,100,{}),('au',dict(CALM,yaw=-.2,lid=.7,mc=.05,mw=.2),50,1310,950,102,{}),('br',dict(WORRY,yaw=-.25,px=-.4),40,1620,1045,112,{}),('us',dict(WIDE,yaw=.15),0,800,1050,122,{}),('it',dict(SCARE,yaw=-.2,px=-.4),60,1090,1050,118,{'h':20}))),
'podyezd':('etazh_6_podyezd',(('jp',A(yaw=-.35,px=-.5,mw=.13,mc=-.05),80,740,850,86,{}),('eg',A(yaw=.4,px=.5,mc=-.03),30,1290,840,88,{}),('in',dict(WORRY,yaw=.2),40,905,835,86,{'h':30}),('au',A(yaw=-.2,mc=-.05,lid=.5),50,1450,965,102,{}),('br',dict(WORRY,yaw=-.35,px=-.5),40,560,990,108,{}),('us',dict(ARC,yaw=.1),0,1090,1045,124,{}))),
'vokzal':('etazh_7_vokzal',(('in',dict(WORRY,yaw=.35,px=.5),40,700,825,80,{}),('au',dict(WORRY,yaw=.3,px=.4),50,1050,835,82,{}),('br',dict(ARC,yaw=.2),40,540,1010,108,{}),('jp',A(mw=.15,mc=.05,yaw=.1),80,880,1000,112,{}),('us',dict(WIDE,yaw=-.2),0,1235,1045,124,{'h':34}))),
'svadba':('etazh_8_svadba',(('au',dict(CALM,yaw=.3,px=.6,mc=-.05),50,1420,880,94,{}),('br',dict(GRIN,yaw=.25),40,690,900,100,{'h':44,'rot':.12}),('in',dict(LAUGH,yaw=-.05),40,965,960,114,{'h':64,'rot':-.08}),('us',dict(GRIN,yaw=-.3,px=-.4),0,1240,1045,122,{'h':20,'rot':-.10}))),
'naoborot':('etazh_9_naoborot',(('br',dict(SCARE,yaw=.3,px=.4),40,300,960,108,{'h':52}),('us',dict(WORRY,yaw=.1,by=-.44),0,610,1015,122,{'S':UP(1.05,.25)}),('au',dict(LAUGH,yaw=-.1),50,1330,1000,118,{}))),
'vorota':('etazh_10_vorota',(('br',dict(WORRY,yaw=-.1,px=-.2),40,680,1000,116,{}),('us',dict(WIDE,yaw=-.25,px=-.4),0,1190,900,104,{'h':52}))),
'dver':('final_dver',(('us',dict(CALM,yaw=.35,px=.5,U=.23,by=-.40,mc=.05,mw=.17),0,680,975,124,{}),('nz',dict(CALM,yaw=-.35,px=-.4,mc=.05,mw=.17),40,1290,985,112,{'rev':.55})))}
import vmeste
def sc_(f,name,row):
    F._F.clear();bg=L(f+'.jpg')
    for n,g,fr,x,y,r,kw in row:
        bg=babushka(bg,fr,x,y,r) if n=='NONNA' else ten(bg,n,g,fr,x,y,r,**kw) if 'rev' in kw else sharik(bg,n,g,fr,x,y,r,**kw)
        F._F.clear()
    cv2.imwrite('/tmp/v_'+name+'.jpg',bg[...,::-1],[1,93])
for k in (sys.argv[1:] or P): sc_(k,*P[k])
