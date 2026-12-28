# mag_extra.py — этаж 1: тёмные варианты магазина и предметы на прозрачном фоне. Вызывается из mag.py после постройки магазина
PART=os.environ['PART']
def rend(f,W,H,k=1.,spp=SPP,png=False,ex=.95):
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=int(k*100);c=s.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=5;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Punchy';s.view_settings.exposure=ex;s.render.film_transparent=png;s.render.image_settings.file_format='PNG' if png else 'JPEG';s.render.image_settings.color_mode='RGBA' if png else 'RGB'
    if not png: s.render.image_settings.quality=95
    s.render.filepath=f;bpy.ops.render.render(write_still=True)
if PART in('t1','t2','t3'):
    cut,wk={'t1':(16,.12),'t2':(5.4,.03),'t3':(3.,.012)}[PART];loff=mat('loff',(.10,.10,.11),.5)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' and o.location.y>cut-(0 if PART!='t3' else 0): o.hide_render=True
        if o.type=='LIGHT' and PART!='t1' and abs(o.location.x)>2: o.hide_render=True
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==lx:
            y=o.matrix_world.translation.y if o.location.length else 0
            if y>cut or (PART!='t1' and abs(o.location.x)>2): o.data=o.data.copy();o.data.materials[0]=loff
    world((.10,.14,.30),wk);rend(Z+f'e/magazin_{PART}.jpg',2560,1440,.75,28)
else:
    for o in bpy.data.objects: o.hide_render=True
    def soft(o,b=.03,seg=5):
        m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=seg;m.limit_method='ANGLE'
        for p in o.data.polygons: p.use_smooth=True
        return o
    def bx(x,y,z,a,b,c,M,r=.03,rot=(0,0,0)):
        v=[(q*a/2,w*b/2,e*c/2) for q in(-1,1) for w in(-1,1) for e in(-1,1)];o=link('q',mesh(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],M));o.location=(x,y,z);o.rotation_euler=rot;return soft(o,r)
    world((.75,.80,.95),.55);area(-2.5,-3,4,2.5,2.5,190,(1,.97,.9),(.75,-.55,0));area(3,-2.5,2.5,1.5,1.5,60,(.8,.88,1),(.9,.8,0));area(0,2.5,4,2,2,90,(1,1,1),(-.6,0,0))
    def toast(M):
        bx(0,0,.215,.60,.34,.34,M,.10);bx(0,0,.04,.54,.29,.07,dk,.02)
        for q in(-.07,.07): bx(0,q,.386,.42,.055,.010,dk,.003);bx(0,q,.455,.35,.042,.24,cr,.05);bx(0,q-.004,.458,.30,.046,.19,br,.04)
        bx(.315,0,.27,.05,.09,.04,dk,.012);bx(0,-.172,.13,.50,.006,.012,chr_,.002)
        lathe(.17,-.172,.17,[(.045,0),(.045,.018),(.034,.026)],chr_,28,rot=(1.5708,0,0))
        [ball(-.18+q*.07,-.172,.17,.016,(red,wh,blu)[q],(1,.5,1),14) for q in range(3)]
    if PART[:2]=='to':
        toast({'to_r':tred,'to_m':tmi,'to_y':tye,'to_s':body}[PART]);cam((.62,-2.6,1.15),(0,0,.27),85);W_h=(800,700)
    if PART=='utka': duck(0,0,0,1,.28);cam((0,-2.6,.62),(0,0,.28),85);W_h=(700,760)
    if PART in('dver0','dver1'):
        fr_=mat('frm',(.72,.74,.78),.28,.75);gd=noise(mat('gd',(.03,.32,.16),.35,coat=.5),(1,1,1),5,4,(.02,.26,.13),(.04,.38,.19),.05,.003);ds=mat('ds',(.02,.02,.025),.6)
        for q in(-1,1): bx(q*.80,0,1.22,.16,.26,2.44,fr_,.02)
        bx(0,0,2.42,1.76,.26,.16,fr_,.02);bx(0,0,.03,1.9,.5,.06,gry,.02)
        # табло EXIT
        gx=mat('gx',(.01,.30,.10),.4,em=(.02,.85,.30),es=1.1);bx(0,-.02,2.76,1.30,.20,.46,fr_,.03);bx(0,-.125,2.76,1.20,.02,.37,gx,.01)
        cu=bpy.data.curves.new('t','FONT');cu.body='EXIT';cu.size=.40;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.006;cu.offset=.012;cu.space_character=1.12
        ft='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
        if os.path.exists(ft): cu.font=bpy.data.fonts.load(ft)
        cu.materials.append(mat('wx',(1,1,1),.4,em=(1,1,1),es=3.2));o=bpy.data.objects.new('t',cu);s.collection.objects.link(o);o.location=(0,-.142,2.755);o.rotation_euler=(1.5708,0,0)
        E=bpy.data.objects.new('e',None);s.collection.objects.link(E);E.location=(-.71,-.02,0);n0=set(bpy.data.objects)
        bx(.71,0,1.20,1.40,.075,2.28,gd,.012);bx(.71,-.04,1.72,.42,.03,.62,fr_,.02);bx(.71,-.055,1.72,.34,.02,.54,mat('gls',(.05,.09,.12),.08,.3,coat=1),.01)
        bx(.71,-.10,1.02,1.12,.07,.10,chr_,.02);[bx(.71+q*.52,-.06,1.02,.08,.10,.16,fr_,.02) for q in(-1,1)];bx(.71,-.045,.24,1.30,.015,.34,chr_,.005)
        for o in set(bpy.data.objects)-n0: o.parent=E
        if PART=='dver1': E.rotation_euler=(0,0,-1.95);bx(0,.10,1.20,1.44,.02,2.34,mat('lit',(1,1,1),1,em=(1,.93,.72),es=5.),.001)
        else: bx(0,.10,1.20,1.44,.02,2.34,ds,.001)
        cam((-.35 if PART=='dver0' else -.35,-9,1.75),(-.0,0,1.5),80);W_h=(1000,1000)
    if PART=='korz':                                               # тележка: сетка-корзина, ручка, колёса; вид спереди-сбоку
        def T_(P,r,M): return tube(P,r,M)
        z0,z1=.52,1.12;a0,a1=.62,.86;b0,b1=.36,.47
        c4=lambda z:(lambda k:(a0+(a1-a0)*k,b0+(b1-b0)*k))((z-z0)/(z1-z0))
        for k in range(6):
            z=z0+(z1-z0)*k/5;a,b=c4(z);r=.020 if k in(0,5) else .010;P=[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z),(-a,-b,z)]
            [T_([P[i],P[i+1]],r,chr_) for i in range(4)]
        for i in range(17): u=-1+2*i/16;[T_([(u*a0,q*b0,z0),(u*a1,q*b1,z1)],.008,chr_) for q in(-1,1)];T_([(u*a0,-b0,z0),(u*a0,b0,z0)],.008,chr_)
        for i in range(9): u=-1+2*i/8;[T_([(q*a0,u*b0,z0),(q*a1,u*b1,z1)],.008,chr_) for q in(-1,1)]
        for q in(-1,1): T_([(a1,q*b1,z1),(a1+.16,q*b1,z1+.13)],.02,chr_);T_([(-.55,q*.36,.20),(.62,q*.36,.20),(.70,q*.36,z0)],.022,chr_);T_([(-.55,q*.36,.20),(-.60,q*.36,z0)],.022,chr_)
        T_([(a1+.16,-b1-.02,z1+.13),(a1+.16,b1+.02,z1+.13)],.036,red)
        for x in(-.52,.58):
            for q in(-1,1): bx(x,q*.36,.155,.05,.06,.10,gry,.01);lathe(x,q*.36+.03,.085,[(0,0),(.075,.0),(.085,.015),(.085,.045),(.075,.06),(0,.06)],dk,28,rot=(1.5708,0,0));lathe(x,q*.36-.032,.085,[(.03,0),(.03,.008),(0,.01)],chr_,20,rot=(1.5708,0,0))
        bx(0,-b1-.02,.98,.62,.02,.22,red,.02);pl=link('s',mesh([(a*.29,-b1-.036,.98+b*.09) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],SG[0],[[(0.12,.1),(.88,.1),(.88,.9),(.12,.9)]]))
        cam((.55,-6.,1.75),(.05,0,.66),95);W_h=(1100,860)
    rend(Z+f'sp/{PART}.png',*W_h,1.,40,True,.75)
