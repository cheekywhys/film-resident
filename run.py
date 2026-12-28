# run.py — кусок съёмки: python3 run.py <часть> <всего частей> <план s1:1353,s2:1620,…> [кадры для сверки s5:300,…]
import sys,os,subprocess,shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2]);plan=[(m,int(c)) for m,c in (x.split(':') for x in sys.argv[3].split(','))];still=[x.split(':') for x in (sys.argv[4] if len(sys.argv)>4 else '').split(',') if x]
H='/home/claude/';FR=H+'kadry/';OUT=os.environ.get('OUT','out');os.makedirs(OUT,exist_ok=True);CPU=os.cpu_count() or 2;env=dict(os.environ,OMP_NUM_THREADS='1');T=sum(c for _,c in plan);a0,b0=T*k//n,T*(k+1)//n;g=0;t0=time.time()
def cmd(m,a,b): return (['/usr/bin/python3.12','-W','ignore','sc1.py' if m=='s1' else f'sc{m[1:]}.py','r',str(a),str(b),FR+m],H+('nb' if m=='s1' else 'z'))
def shoot(m,a,b):
    if m=='s1':                                                         # в сцене 1 вырезаны кадры 1206–1238
        A=[i if i<1206 else i+33 for i in range(a,b)];R=[]
        for i in A:
            if R and R[-1][1]==i: R[-1][1]=i+1
            else: R.append([i,i+1])
    else: R=[[a,b]]
    J=[]
    for x,y in R: w=min(CPU,y-x);J+=[(m,x+(y-x)*o//w,x+(y-x)*(o+1)//w) for o in range(w)]
    P=[];L=[j for j in J if j[1]<j[2]];act=[]
    while L or act:
        while L and len(act)<CPU: j=L.pop(0);c,d=cmd(*j);act.append([subprocess.Popen(c,cwd=d,env=env),j,0]);time.sleep(1)
        for q in act[:]:
            r=q[0].poll()
            if r is None: continue
            act.remove(q)
            if r:
                if q[2]>=4: sys.exit(f'ошибка съёмки {q[1]}')
                print('повтор',q[1],r,flush=True);c,d=cmd(*q[1]);act.append([subprocess.Popen(c,cwd=d,env=env),q[1],q[2]+1])
        time.sleep(.5)
    o=FR+m+'_g/';os.makedirs(o,exist_ok=True)
    for i in range(a,b): f=FR+f'{m}/{(i if m!="s1" or i<1206 else i+33):04d}.jpg';os.path.exists(f) and not os.path.exists(o+f'{i:05d}.jpg') and os.link(f,o+f'{i:05d}.jpg')
if k==0:
    for m,i in still: shoot(m,int(i),int(i)+1);shutil.copy(FR+f'{m}_g/{int(i):05d}.jpg',f'{OUT}/still_{m}_{int(i):05d}.jpg')
for m,c in plan:
    a,b=max(a0,g)-g,min(b0,g+c)-g
    if a<b:
        shoot(m,a,b);F=[FR+f'{m}_g/{i:05d}.jpg' for i in range(a,b)];miss=[f for f in F if not os.path.exists(f)]
        if miss: sys.exit(f'нет кадров: {miss[:3]}')
        f=f'{OUT}/seg_{g+a:06d}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-start_number',str(a),'-i',FR+f'{m}_g/%05d.jpg','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','18','-g','60','-bf','0','-video_track_timescale','30000',f],check=True);print(f,b-a,'кадров',round(time.time()-t0),'с',flush=True)
    g+=c
