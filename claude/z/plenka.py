# plenka.py <этаж> лист.jpg от до шаг — лента кадров для проверки движения
import sys;m,out,a,b,st=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]);par=int(sys.argv[6]) if len(sys.argv)>6 else 2
import subprocess,os,numpy as np,cv2
if len(sys.argv)<=7:
    P=[subprocess.Popen([sys.executable,'plenka.py',m,out,str(a),str(b),str(st),str(par),str(o)]) for o in range(par)];[p.wait() for p in P]
    T=np.arange(a,b+1e-6,st);R=[cv2.imread(f'{out}.{k}.png') for k in range(len(T))];R=[np.zeros((225,400,3),np.uint8) if r is None else r for r in R];[os.remove(f'{out}.{k}.png') for k in range(len(T)) if os.path.exists(f'{out}.{k}.png')]
    c=5
    while len(R)%c:R.append(np.zeros_like(R[0]))
    cv2.imwrite(out,np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]),[1,88])
else:
    o=int(sys.argv[7]);sys.argv=['et'+m+'.py'];M=__import__('et'+m)
    for k,t in enumerate(np.arange(a,b+1e-6,st)):
        if k%par==o: f=cv2.resize(M.frame(int(round(t*30))),(400,225),interpolation=cv2.INTER_AREA)[...,::-1].copy();cv2.putText(f,f'{t:.2f}',(5,218),0,.6,(0,255,255),2);cv2.imwrite(f'{out}.{k}.png',f)
