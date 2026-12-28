from PIL import Image
import json
A='/home/claude/z/anim2/od_d_%s.png'
S1=dict(golova=(30,20,1.12),chelust=(1000,-330,1.0),uhob=(1240,0,1.0),uhod=(930,30,1.0),yazyk=(1330,870,1.0));S2=dict(tors=(30,20,1.22),nogap=(1370,40,.95),nogaz=(1370,330,.92),hvost=(1370,640,1.1))
P={}
for k,S in((1,S1),(2,S2)):
    c=Image.new('RGB',(1920,1080),(255,255,255))
    for n,(x,y,s) in S.items():
        i=Image.open(A%n);b=i.getbbox();i=i.crop(b);i=i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS)
        if k==1: x,y={'golova':(40,40),'chelust':(1330,330),'uhob':(1130,60),'uhod':(1400,40),'yazyk':(1180,960)}[n]
        else: x,y={'tors':(40,60),'nogap':(1430,60) if 0 else (60,640),'nogaz':(700,640),'hvost':(1360,700)}[n]
        c.paste(i,(x,y),i);P[n]=dict(l=k,x=x,y=y,w=i.width,h=i.height,s=s,b=b)
    c.save(f'/home/claude/pes_list{k}.png')
json.dump(P,open('/home/claude/z/re/listy.json','w'));print(P)
