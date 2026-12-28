_s=open('flags.py').read();exec(_s[:_s.index('# Бразилия')])
R4=lambda x0,x1,y0,y1,n=16:[(x0,y0)]+[(x0,y0+(y1-y0)*i/n) for i in range(1,n+1)]+[(x1,y1-(y1-y0)*i/n) for i in range(n+1)]
rnd.seed(11);sheet('ch',[-1,-.35,.35,1],['#d8202e']*3,False);a=.60;b=.19;L=Layer();fillp(L,[(-a,-b),(-b,-b),(-b,-a),(b,-a),(b,-b),(a,-b),(a,b),(b,b),(b,a),(-b,a),(-b,b),(-a,b)],'#f8f4ea',n=260);merge('ch',L)
