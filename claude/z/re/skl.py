import cv2,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46)
def lab(t):
    w=int(F.getlength(t))+60;i=Image.new('RGB',(w,84),(255,214,20));ImageDraw.Draw(i).text((30,14),t,font=F,fill=(20,14,8));return np.array(i)[...,::-1]
LA,LG=lab('1. КИСТЬ'),lab('2. С GEMINI')
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 30 -i - -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -g 30 -bf 0 -movflags +faststart /home/claude/pes_sravnenie.mp4'.split(),stdin=subprocess.PIPE)
def put(f,l,x,y): f[y:y+l.shape[0],x:x+l.shape[1]]=l;return f
for d,l in(('fA',LA),('fG',LG)):
    for i in range(156): p.stdin.write(put(cv2.imread(f'{d}/{i:04d}.jpg'),l,40,36).tobytes())
for i in range(156):
    o=np.zeros((1080,1920,3),np.uint8)
    for k,(d,l) in enumerate((('fA',LA),('fG',LG))):
        f=cv2.imread(f'{d}/{i:04d}.jpg');y=300 if i<70 else 230 if 105<=i<126 else 250;t=i/30;y0=400;o[k*540:k*540+537]=f[y0:y0+537] if 0 else f[330:867]
        put(o,l,30,k*540+20)
    p.stdin.write(o.tobytes())
p.stdin.close();p.wait()
