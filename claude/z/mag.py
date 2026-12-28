# etaj.py <место> <масштаб> <проб> <файл> — этажи «Закулисья», чистовые места. Запуск: /home/claude/bl/bin/python etaj.py …
# места: komnaty (этаж 0, все лампы), komnaty_t (гаснут), magazin (этаж 1)
import sys,os; WHAT=sys.argv[1]; _a=sys.argv[:]; sys.argv=['sc.py','нет']+_a[2:]
Z='/home/claude/zak/'; exec(open(Z+'sc.py').read()); WHAT=_a[1]; random.seed(8)
TX=Z+'tex/'
def img(n): return bpy.data.images.load(TX+n+'.png',check_existing=True)
def pic(n,f,r=.35,coat=.3,box=0,scale=1.,em=0):                   # материал с картинкой: UV или коробочная проекция по месту
    M=mat(n,(1,1,1),r,coat=coat);T=M.node_tree;K=T.links;b=T.nodes['Principled BSDF'];i=nd(M,'ShaderNodeTexImage');i.image=img(f)
    if box: i.projection='BOX';i.projection_blend=.05;g=nd(M,'ShaderNodeNewGeometry');mp=nd(M,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3;K.new(g.outputs['Position'],mp.inputs[0]);K.new(mp.outputs[0],i.inputs[0])
    K.new(i.outputs[0],b.inputs['Base Color'])
    if em: K.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
    return M
def col(n,c,r=.4,coat=.25,**k): return mat(n,c,r,coat=coat,**k)
def mesh(v,f,M,uv=None,mi=None,sm=False):
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],f)
    for q in (M if isinstance(M,(list,tuple)) else [M]): me.materials.append(q)
    if mi: 
        for p,k in zip(me.polygons,mi): p.material_index=k
    if uv:
        u=me.uv_layers.new(name='u')
        for p in me.polygons:
            for li,q in zip(p.loop_indices,uv[p.index]): u.data[li].uv=q
    if sm:
        for p in me.polygons: p.use_smooth=True
    return me
# ============ комнаты
def stain(M,base,k=.5,sc=.55,c=(.30,.19,.04)):                    # потёки и грязь поверх картинки
    T=M.node_tree;K=T.links;b=T.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=nd(M,'ShaderNodeNewGeometry');mp=nd(M,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.35);n=nd(M,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62
    K.new(g.outputs['Position'],mp.inputs[0]);K.new(mp.outputs[0],n.inputs['Vector']);r=nd(M,'ShaderNodeMapRange');r.inputs['From Min'].default_value=.55;r.inputs['From Max'].default_value=.72;r.inputs['To Max'].default_value=k;K.new(n.outputs[0],r.inputs[0])
    sx=nd(M,'ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],sx.inputs[0]);z=nd(M,'ShaderNodeMapRange');z.inputs['From Min'].default_value=.05;z.inputs['From Max'].default_value=1.0;z.inputs['To Min'].default_value=.55;z.inputs['To Max'].default_value=0;K.new(sx.outputs['Z'],z.inputs[0])
    m=nd(M,'ShaderNodeMath',operation='MAXIMUM');K.new(r.outputs[0],m.inputs[0]);K.new(z.outputs[0],m.inputs[1]);x=nd(M,'ShaderNodeMixRGB');K.new(m.outputs[0],x.inputs[0]);K.new(src,x.inputs[1]);x.inputs[2].default_value=(*c,1);K.new(x.outputs[0],b.inputs['Base Color'])
if WHAT.startswith('komnaty'):
    wall=pic('wp','wall',.75,0,1,1/1.5);stain(wall,None,.55);wallx=wall
    skirt=mat('sk2',(.20,.095,.03),.35,coat=.4)
    carp=noise(mat('carp2',(.4,.3,.1),1.),(1,1,1),160,2,(.17,.115,.03),(.50,.37,.13),1.,.02,.36,.62);T=carp.node_tree;b=T.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;n=nd(carp,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.42;n.inputs['Detail'].default_value=7;g=nd(carp,'ShaderNodeNewGeometry');T.links.new(g.outputs['Position'],n.inputs['Vector']);r=nd(carp,'ShaderNodeMapRange');r.inputs['From Min'].default_value=.54;r.inputs['From Max'].default_value=.62;r.inputs['To Max'].default_value=.62;T.links.new(n.outputs[0],r.inputs[0]);x=nd(carp,'ShaderNodeMixRGB',blend_type='MULTIPLY');T.links.new(r.outputs[0],x.inputs[0]);T.links.new(src,x.inputs[1]);x.inputs[2].default_value=(.30,.23,.14,1);T.links.new(x.outputs[0],b.inputs['Base Color'])   # мокрые пятна
    ceil=noise(mat('ce2',(.7,.6,.36),.95),(1,1,1),70,3,(.44,.36,.17),(.86,.78,.52),.7,.01,.36,.52);rail=mat('ra2',(.80,.74,.56),.35,.2)
    off=mat('off',(.02,.016,.01),1);wh=col('pl',(.86,.80,.62),.35);met=mat('met',(.55,.55,.56),.3,.9);bl=mat('bl',(.03,.03,.035),.4)
    cx=0;box(0,19,-.05,40,50,.1,carp,0)
    HO={(-2,2),(-2,3),(2,6),(1,1)}                                 # выпавшие плитки потолка: чёрные дыры с проводами
    v=[];f=[]
    for i in range(-16,16):
        for j in range(-5,36):
            if (i,j) in HO: continue
            a=len(v);t=random.uniform(-.006,.010);v+=[(i*1.2+q*1.17+.015,j*1.2+w*1.17+.015,HH+.06+t*(1 if q==w else -1)) for q,w in((0,0),(1,0),(1,1),(0,1))];f.append((a,a+3,a+2,a+1))
    link('c',mesh(v,f,ceil));box(0,19,HH+1.0,40,50,.05,off,0)
    for i in range(-16,17): box(i*1.2,19,HH+.035,.045,50,.05,rail,.004)
    for j in range(-5,37): box(0,j*1.2,HH+.035,40,.045,.05,rail,.004)
    walls(((-1,((-5,4.4),(6.6,12),(14.4,19.4),(21.6,26.6),(28.8,43))),(1,((-5,1.2),(3.6,9.8),(12,17),(19.4,24.4),(26.4,43)))));box(0,43,HH/2,9,.4,HH,wall,0)
    [box(q*9.5,y,HH/2,6,.3,HH,wall,0) for q in(-1,1) for y in(4.0,8.4,14.6,20)];[box(q*6.6,20,HH/2,.3,46,HH,wall,0) for q in(-1,1)]
    P=(1.3,1,.95,.9,.9,.85,.8,.8) if WHAT=='komnaty' else (1.3,.95,.10,0,0,0,0,0) if WHAT=='komnaty_t' else (1.15,0,0,0,0,0,0,0)
    for i,p in enumerate(P):
        y=-1.8+4.8*i;lamp(0,y,p);[box(q*.56,y,HH+.01,.05,2.26,.05,rail,.004) for q in(-1,0,1)];[box(0,y+q*1.12,HH+.01,1.16,.05,.05,rail,.004) for q in(-1,1)]
    for sx,yy,e in((-5.2,5.4,60),(5.4,2.4,60),(5.4,11,45),(-5.2,13.2,45)): area(sx,yy,HH-.05,1.1,1.1,e*(1 if WHAT=='komnaty' else .1 if WHAT=='komnaty_t' else .0),(1,.93,.66))
    def wire(x,y,z,l,k=1):
        P_=[(x,y,z+.5)]+[(x+.10*math.sin(q*1.1*k)*q/6,y+.07*math.cos(q*1.3),z-l*q/8) for q in range(9)];tube(P_,.013,bl);e=P_[-1];[tube([e,(e[0]+d*.03,e[1],e[2]-.05),(e[0]+d*.07,e[1],e[2]-.08)],.006,mat('cu',(.9,.35,.1),.3,1)) for d in(-1,1)]
    wire(-1.9,3.0,HH,1.1);wire(-1.65,3.5,HH,.7,-1);wire(1.75,1.7,HH,.55);wire(2.9,7.8,HH,1.0)
    o=box(-1.95,2.45,HH-.28,1.1,.02,1.1,ceil,.004,(-.95,0,.05));o.rotation_euler=(1.15,.05,.03)            # плитка повисла на одном краю
    o=box(-2.35,3.3,.035,1.1,1.1,.03,ceil,.01,(.03,.02,.5));o=box(-1.75,2.7,.03,.5,.42,.03,ceil,.01,(.05,-.03,1.1));[box(-2.1+random.uniform(-.7,.7),3+random.uniform(-.7,.6),.02,random.uniform(.04,.13),random.uniform(.04,.13),.025,ceil,.005,(0,0,random.random()*3)) for _ in range(16)]
    def sock(s_,y,z=.42): box(s_*(W_-.012),y,z,.03,.17,.25,wh,.02);[box(s_*(W_-.03),y+q,z+w,.02,.018,.05,bl,.002) for q in(-.035,.035) for w in(-.05,.06)]
    [sock(a,b) for a,b in((-1,-.6),(-1,9),(1,5.2),(1,14),(-1,16.5))];box(W_-.015,4.2,1.35,.03,.14,.22,wh,.015);box(W_-.035,4.2,1.36,.03,.05,.09,wh,.01)
    v=[];f=[];N=18                                                 # обои отклеились углом
    def peel(s_,y,z,w,h,dirn=1):
        def g(u,t): a=t*2.0;R_=h/2.9;return (s_*(W_-.02-R_*(1-math.cos(a))*(.5+.5*u)),y+dirn*u*w,z-R_*math.sin(a)*1.0-(t*h*.35))
        v=[g(i/12,j/N) for j in range(N+1) for i in range(13)];f=[(j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i) for j in range(N) for i in range(12)];o=link('pe',mesh(v,f,mat('back',(.80,.70,.46),.9),sm=True));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.008
        gl=noise(mat('glue',(.5,.4,.2),.9),(1,1,1),6,8,(.42,.33,.16),(.66,.56,.34),.3,.01);b_=link('gl',mesh([(s_*(W_-.004),y+dirn*q*w,z-t*h*1.02) for q,t in((0,0),(1,0),(1,.62),(0,.95))],[(0,1,2,3)],gl))
    peel(-1,.9,3.0,.6,.8);peel(1,6.1,3.1,.9,1.2,-1)
    # вещи со съёмки, упавшие вместе со странами: фотоаппарат на треноге, стул, рамка
    X,Y=2.35,3.2;top=(X,Y,1.28)
    for a in(.4,2.5,4.6): tube([top,(X+.25*math.cos(a),Y+.25*math.sin(a),.65),(X+.5*math.cos(a),Y+.5*math.sin(a),.02)],.022,bl)
    r_=(0,0,.55);box(X,Y,1.46,.42,.26,.30,bl,.03,r_);box(X,Y,1.64,.18,.18,.09,met,.02,r_);d=(math.sin(-2.6),math.cos(-2.6));lathe(X-.10,Y-.17,1.45,[(.12,0),(.12,.10),(.14,.12),(.14,.24),(.115,.24),(.10,.18)],bl,40,rot=(1.5708,0,-.55));ball(X-.19,Y-.31,1.45,.085,mat('lens',(.05,.09,.25),.02,coat=1),(1,1,1),24);box(X+.12,Y-.08,1.56,.05,.02,.03,mat('rled',(1,.05,.03),.3,em=(1,.05,.03),es=5),.005,r_)
    wd=woodm('ch',(.13,.045,.015),(.40,.18,.07));cx,cy=-2.0,5.0                                             # опрокинутый стул
    E=bpy.data.objects.new('e',None);s.collection.objects.link(E);E.location=(cx,cy,.27);E.rotation_euler=(0,1.5708,-.55);pr=[box(0,0,.0,.5,.5,.05,wd,.015)]+[box(a*.21,b*.21,-.27,.05,.05,.52,wd,.01) for a in(-1,1) for b in(-1,1)]+[box(a*.21,.23,.32,.05,.05,.62,wd,.01) for a in(-1,1)]+[box(0,.23,z,.42,.03,.09,wd,.01) for z in(.22,.40,.57)]
    for o in pr:o.parent=E
    cam((0,-4.4,1.25),(0,12,1.75));_A=1
def out3():
    s.render.resolution_x=2560;s.render.resolution_y=1440;s.render.resolution_percentage=int(SC*100);c=s.cycles;c.samples=SPP;c.use_denoising=True;c.max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=.45 if WHAT=='komnaty' else -.05;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.filepath=OUT;bpy.ops.render.render(write_still=True)
if WHAT.startswith('komnaty'): out3()
# ============ магазин
def part(o): me=o.data;m=o.matrix_world.copy();loc=tuple(o.location);ro=tuple(o.rotation_euler);sc_=tuple(o.scale);mods=[(q.width,q.segments) for q in o.modifiers if q.type=='BEVEL'];bpy.data.objects.remove(o);return (me,loc,ro,sc_,mods)
def carton(w,h,d,front,side):                                      # пачка: лицо смотрит в -Y
    v=[(a*w/2,b*d/2,c*h) for a in(-1,1) for b in(-1,1) for c in(0,1)];f=[(0,4,5,1),(4,6,7,5),(6,2,3,7),(2,0,1,3),(1,5,7,3),(0,2,6,4)];U=[(0,0),(1,0),(1,1),(0,1)];return mesh(v,f,[front,side],[U]*6,[0,1,0,1,1,1])
def cyl(prof,M,uv=None,n=28,rep=1):
    v=[(r*math.cos(6.28318*i/n-1.5708),r*math.sin(6.28318*i/n-1.5708),h) for r,h in prof for i in range(n)];f=[];u=[]
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i));a,b=(i/n+.25),((i+1)/n+.25);u.append([(a*rep,j/(len(prof)-1)),(b*rep,j/(len(prof)-1)),(b*rep,(j+1)/(len(prof)-1)),(a*rep,(j+1)/(len(prof)-1))])
    f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))];u+=[[(0,0)]*n]*2;me=mesh(v,f,M,u)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return me
def sack(w,h,d,M):                                                 # пухлый пакет
    nx,ny=14,18;v=[];f=[];u=[]
    for s_ in(-1,1):
        for j in range(ny+1):
            for i in range(nx+1):
                a,b=i/nx,j/ny;k=max(0,math.sin(math.pi*a))**.55*max(0,math.sin(math.pi*b))**.45;v.append(((a-.5)*w*(1-.05*math.sin(math.pi*b)),s_*d/2*k*(1+.08*math.sin(a*19+b*7)),b*h))
    for q in(0,1):
        o=q*(nx+1)*(ny+1)
        for j in range(ny):
            for i in range(nx): e=o+j*(nx+1)+i;g=(e,e+1,e+nx+2,e+nx+1);t=[(i/nx,j/ny),((i+1)/nx,j/ny),((i+1)/nx,(j+1)/ny),(i/nx,(j+1)/ny)];f.append(g if q==0 else g[::-1]);u.append(t if q==0 else t[::-1])
    return mesh(v,f,M,u,sm=True)
if WHAT.startswith('magazin'):
    red=col('rd',(.62,.012,.02),.3);ye=col('ye',(.95,.52,.02),.35);blu=col('bu',(.02,.07,.42),.3);wh=col('wh',(.80,.80,.78),.35);gry=mat('gy',(.22,.23,.26),.45,.3);chr_=mat('ch',(.80,.82,.85),.14,1);dk=mat('dk',(.03,.03,.04),.5)
    # пол — крупная шахматка, глянцевый
    fl=mat('fl',(1,1,1),.10,coat=.5);T=fl.node_tree;c=nd(fl,'ShaderNodeTexChecker');g=nd(fl,'ShaderNodeNewGeometry');c.inputs['Scale'].default_value=.8333;c.inputs[1].default_value=(.74,.73,.70,1);c.inputs[2].default_value=(.40,.045,.045,1);mp=nd(fl,'ShaderNodeMapping');mp.inputs['Location'].default_value=(.5,.5,.31);T.links.new(g.outputs['Position'],mp.inputs[0]);T.links.new(mp.outputs[0],c.inputs[0]);T.links.new(c.outputs[0],T.nodes['Principled BSDF'].inputs['Base Color'])
    box(0,60,-.05,80,150,.1,fl,0);box(0,60,7.0,80,150,.1,mat('cl',(.16,.20,.30),.9),0)
    for i in range(24): box(0,-2+i*3.4,6.55,60,.14,.36,gry,0)
    for x in(-6.4,6.4): tube([(x,-6,6.2),(x,30,6.2),(x,90,6.2)],.16,chr_)
    BX=[pic('B%d'%i,'b%d'%i,.4,.2) for i in range(7)];SCO=[(.50,.01,.02),(.75,.33,.01),(.01,.09,.45),(.01,.22,.07),(.15,.02,.27),(.01,.24,.30),(.65,.12,.01)];SD=[col('S%d'%i,c,.45,.1) for i,c in enumerate(SCO)];LB=[pic('L%d'%i,'l%d'%i,.35,.3) for i in range(7)];BG=[pic('G%d'%i,'g%d'%i,.22,.6) for i in range(4)]
    PR={}                                                          # товары: ширина, список сеток (сетка, z)
    for i in range(7): PR['b%d'%i]=(.40,[(carton(.37,.52,.14,BX[i],SD[i]),0)])
    met=mat('tin',(.75,.76,.78),.22,1)
    for i,k in((2,'can2'),(4,'can4')): a=[(cyl([(.125,0),(.13,.02),(.13,.03)],met),0),(cyl([(.128,0),(.128,.20)],LB[i]),.03),(cyl([(.13,0),(.13,.015),(.118,.02)],met),.23)];PR[k]=(.28,a+[(m,z+.25) for m,z in a])
    def bott(nm,liq,li,capm): PR[nm]=(.27,[(cyl([(.105,0),(.12,.02),(.12,.13)],liq),0),(cyl([(.123,0),(.123,.17)],LB[li]),.12),(cyl([(.12,0),(.115,.04),(.05,.15),(.042,.17)],liq),.28),(cyl([(.052,0),(.052,.055),(.045,.06)],capm),.45)])
    bott('fizz',col('cola',(.055,.012,.006),.08,1),0,red);bott('zap',col('lem',(.20,.62,.05),.08,1),1,blu);bott('glug',col('wat',(.25,.62,.88),.08,1),6,wh)
    PR['nut']=(.27,[(cyl([(.11,0),(.12,.02),(.12,.08)],col('pb',(.45,.18,.04),.25,.8)),0),(cyl([(.123,0),(.123,.17)],LB[3]),.07),(cyl([(.12,0),(.12,.04)],col('pb2',(.45,.18,.04),.25,.8)),.24),(cyl([(.125,0),(.125,.07),(.115,.08)],red),.27)])
    for i in range(4): PR['g%d'%i]=(.42,[(sack(.42,.54,.20,BG[i]),0)])
    PR['pop']=(.36,[(cyl([(.11,0),(.15,.34)],LB[5]),0)]);pk=mat('pop',(.93,.80,.50),.6)
    def strip(names):                                             # полка 5,9 м: группы одинаковых товаров в два ряда
        C=bpy.data.collections.new('st');x=.12
        for nm in names:
            w,L=PR[nm]
            for k in range(random.randint(3,5)):
                if x+w>5.85: break
                if random.random()>.045:
                    for dep in(0,.24):
                        for me,z in L: o=bpy.data.objects.new('p',me);C.objects.link(o);o.location=(x+w/2+random.uniform(-.008,.008),dep+random.uniform(-.012,.012),z);o.rotation_euler=(0,0,random.uniform(-.05,.05)) 
                    if nm=='pop':
                        for q in range(16): a=random.random()*6.28;r=.13*math.sqrt(random.random());oo=ball(x+w/2+r*math.cos(a),r*math.sin(a),.35+.07*random.random(),.045,pk,(1,1,.9),8);s.collection.objects.unlink(oo);C.objects.link(oo)
                x+=w
            x+=.02
        return C
    KS=list(PR);ST=[]
    for i in range(16): random.shuffle(KS);ST.append(strip(KS[:9]))
    pt=pic('tag','s3',.5,0);edge=[red,blu]
    def bay(sx,y,far=0):
        box(sx,y+3,1.95,.10,5.98,3.9,wh,.01);box(sx,y+3,.13,1.5,5.98,.26,gry,.02)
        for q in(0,1): box(sx,y+q*6,1.98,.16,.10,3.96,chr_,.01);box(sx,y+q*6,3.98,1.3,.10,.10,chr_,.01) if not far else 0
        for li,z in enumerate((.27,1.02,1.77,2.52,3.27)):
            box(sx,y+3,z,1.46,5.96,.05,wh,.008)
            for q in(-1,1):
                box(sx+q*.745,y+3,z-.01,.035,5.96,.12,edge[li%2],.01)
                if not far: [link('t',mesh([(sx+q*.768,y+a+q*b*.13,z-.01+c*.052) for b,c in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],pt,[[(0,0),(1,0),(1,1),(0,1)]])) for a in(.7,1.9,3.1,4.3,5.3)]
                if abs(sx)>9 and (q>0)==(sx>0): continue
                e=bpy.data.objects.new('i',None);e.instance_type='COLLECTION';e.instance_collection=random.choice(ST);s.collection.objects.link(e);e.location=(sx+q*.50,y+(0 if q>0 else 6),z+.03);e.rotation_euler=(0,0,1.5708 if q>0 else -1.5708)
    for sx in(-16.5,-10.5,-4.5,4.5,10.5,16.5):
        for r in range(12): bay(sx,2+r*7.6,abs(sx)>9 or r>3)
    for sx in(-4.5,4.5):                                           # дальше — бесконечность
        for r in range(12,17): box(sx,2+r*7.6+3,2,1.4,6,4,SD[r%7],0)
    # лампы
    lx=mat('lx',(1,1,1),.4,em=(1,.97,.90),es=9)
    for i in range(18):
        for x in(-7.5,0,7.5): box(x,1+i*4.6,6.1,.34,3,.05,lx,.01);box(x,1+i*4.6,6.16,.46,3.1,.07,gry,.01);area(x,1+i*4.6,6.05,.5,3,105 if i<8 else 60,(1,.96,.88)) if i<12 or x==0 else 0
    # таблички
    SG=[pic('sg%d'%i,'s%d'%i,.45,.2,em=.35) for i in range(3)]
    def sgn(x,y,z,i,w=2.7,rx=0):
        h=w*.4667;box(x,y+.05,z,w+.08,.09,h+.08,chr_,.03);link('s',mesh([(x+a*w/2,y-.005,z+b*h/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],SG[i],[[(0,0),(1,0),(1,1),(0,1)]]));[tube([(x+q*w*.4,y+.05,z+h/2),(x+q*w*.4,y+.05,6.5)],.014,chr_) for q in(-1,1)]
    for x,y,i in((-2.45,8,0),(2.45,8,0),(0,17,1),(-2.3,27,0),(2.3,27,0),(0,40,1),(0,60,0)): sgn(x,y,4.95,i)
    # флажки поперёк прохода
    for yy,zz in((5.2,5.55),(12.5,5.7),(21,5.7)):
        v=[(-6+12*i/40,yy,zz-.55*(1-(2*i/40-1)**2)) for i in range(41)];tube(v[::4]+[v[-1]],.012,wh)
        for i in range(20): a=v[i*2+1] if i*2+1<41 else v[-1];link('fg',mesh([(a[0]-.19,yy,a[2]),(a[0]+.19,yy,a[2]),(a[0],yy-.03,a[2]-.42)],[(0,1,2)],(red,wh,blu)[i%3]))
    # гора тостеров слева, корзина уток справа, тележка
    body=mat('tb',(.72,.74,.78),.16,.9);tred=col('tr',(.60,.02,.03),.2,.9);tmi=col('tm',(.16,.55,.48),.2,.9);tye=col('tye',(.90,.50,.05),.2,.9);br=noise(mat('br',(.7,.4,.15),.9),(1,1,1),40,3,(.58,.30,.09),(.85,.58,.28),.3,.004);cr=mat('cr',(.30,.12,.03),.9)
    def toaster(x,y,z,a,M,t=0):
        E=bpy.data.objects.new('e',None);s.collection.objects.link(E);E.location=(x,y,z);E.rotation_euler=(0,0,a);O=[box(0,0,.19,.56,.32,.32,M,.09),box(0,0,.03,.50,.27,.06,dk,.02),box(.30,0,.24,.06,.09,.04,dk,.012)]+[box(0,q,.352,.40,.055,.012,dk,.004) for q in(-.065,.065)]+[lathe(.285,-.09,.12,[(.035,0),(.035,.02),(.028,.026)],chr_,20,rot=(0,1.5708,0))]
        if t: O+=[box(0,q,.40+.05*(q>0),.33,.045,.22,cr,.05) for q in(-.065,.065)]+[box(0,q-.003,.405+.05*(q>0),.29,.05,.18,br,.04) for q in(-.065,.065)]
        for o in O:o.parent=E
    TB=pic('tbx','toaster',.45,.2);tb=carton(.62,.54,.44,TB,blu);X0,Y0=-2.75,2.0
    for j,(n_,dep) in enumerate(((3,2),(2,1))):                    # коробки снизу, тостеры сверху
        for i in range(n_):
            for k in range(dep): o=link('tb',tb);o.location=(X0+(i-(n_-1)/2)*.66,Y0+k*.48+j*.22,j*.55);o.rotation_euler=(0,0,random.uniform(-.05,.05))
    for q,M,t in((-.72,tred,1),(.72,tmi,0)): toaster(X0+q,Y0+.05,.545,random.uniform(-.2,.2),M,t)
    toaster(X0-.30,Y0+.25,1.10,.12,tye,0);toaster(X0+.33,Y0+.25,1.10,-.1,body,1);toaster(X0+.02,Y0+.3,1.455,.05,tred,1)
    toaster(X0+1.35,Y0-.65,0,-.45,tmi,1)
    dy=col('dy',(.95,.60,.03),.55,.1,sss=.1);do=col('do',(.92,.24,.02),.4)
    def duck(x,y,z,k=1,a=0,ry=0):                                   # плюшевая утка Джеральд
        E=bpy.data.objects.new('e',None);s.collection.objects.link(E);E.location=(x,y,z);E.rotation_euler=(ry,0,a);E.scale=(k,)*3
        O=[ball(0,0,.17,.20,dy,(1,1.05,.86),24),ball(0,-.07,.40,.145,dy,(1,1,1),24),ball(0,.20,.24,.07,dy,(.9,1.5,.8),16)]+[ball(q*.19,.02,.19,.10,dy,(.35,1.1,.75),16) for q in(-1,1)]+[ball(0,-.225,.375,.065,do,(1.15,1.0,.42),16)]+[ball(q*.055,-.185,.45,.026,dk,(1,1,1.2),12) for q in(-1,1)]+[ball(q*.055-.008,-.208,.459,.009,wh,(1,1,1),8) for q in(-1,1)]+[ball(q*.09,-.14,.02,.07,do,(1,1.3,.35),12) for q in(-1,1)]
        for o in O:o.parent=E
    BX_,BY=2.75,2.1                                                # корзина-сетка с утками
    for z in(.08,.36,.64,.90): [box(BX_,BY+q*.52,z,1.5,.025,.025,chr_,0) for q in(-1,1)];[box(BX_+q*.75,BY,z,.025,1.04,.025,chr_,0) for q in(-1,1)]
    for i in range(11): [box(BX_-.75+i*.15,BY+q*.52,.49,.016,.016,.84,chr_,0) for q in(-1,1)]
    for i in range(8): [box(BX_+q*.75,BY-.52+i*.149,.49,.016,.016,.84,chr_,0) for q in(-1,1)]
    for z,n_ in((.10,9),(.36,9),(.62,10),(.82,8)):
        for i in range(n_): duck(BX_-.56+1.12*((i*.618)%1),BY-.33+.66*((i*.37)%1),z,random.uniform(.8,.95),random.uniform(-.9,.9),random.uniform(-.35,.35))
    duck(BX_-1.05,BY-.75,0,1.12,.35);sgn(BX_,BY+.62,1.72,2,1.5);[box(BX_+q*.7,BY+.62,1.0,.04,.04,1.5,chr_,.005) for q in(-1,1)];sgn(X0,Y0+1.35,2.45,1,1.7);[box(X0+q*.78,Y0+1.4,1.2,.04,.04,2.4,chr_,.005) for q in(-1,1)]
    world((.55,.60,.75),.32);cam((0,-4.6,1.55),(0,14,2.15),22);s.view_settings.exposure=.0
    exec(open(Z+'mag_extra.py').read())

