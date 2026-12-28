# vsp.py — вспышки-воспоминания для финала (e/vsp0…3.jpg); запуск: for k in 0 1 2 3; do python3.12 vsp.py $k; done
import sys;k=int(sys.argv[1]);sys.argv=['x']
import cv2
if k<2: import et6;b=et6.scP(*((24.2,726),(72.6,2178))[k])
else: import et7;b=(et7.scP7(81.2,2436),et7.scF7(56.2,1686))[k-2]
cv2.imwrite(f'/home/claude/zak/e/vsp{k}.jpg',b[...,::-1],[1,94])
