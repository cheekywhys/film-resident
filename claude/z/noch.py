# noch.py — темнота не глухая: к тёмным снимкам мест подмешать чуть-чуть светлого, холодного
import cv2,numpy as np,os,sys
Z='/home/claude/zak/e/'
for w in sys.argv[1:]:
    a,t=[cv2.resize(cv2.imread(Z+f'{w}_{q}.jpg'),(1920,1080)).astype(np.float32) for q in 'AT'];m=(a*np.array((.150,.105,.085)));o=np.maximum(t,0)+m;cv2.imwrite(Z+f'{w}_T.jpg',o.clip(0,255).astype(np.uint8),[1,95])
