import cv2,subprocess
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 30 -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -g 30 -bf 0 -movflags +faststart /home/claude/monstry.mp4'.split(),stdin=subprocess.PIPE)
for d,n in(('/home/claude/z/re/fD',156),('/home/claude/nb/anim2/fZ',178),('/home/claude/nb/anim2/fB',193)):
    for i in range(n): p.stdin.write(cv2.imread(f'{d}/{i:04d}.jpg').tobytes())
p.stdin.close();p.wait()
