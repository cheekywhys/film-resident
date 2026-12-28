# och_extra.py — этаж 2: улица без людей, слои (верёвки, будка), тёмные варианты, незнакомцы и зонт. PART=…
PART=os.environ['PART'];LAY=PART in('ver','budka')
def rend(f,W,H,k,spp,png,ex=.42):
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=int(k*100);c=s.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=5;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.sample_clamp_direct=20
    v=s.view_settings;v.view_transform='AgX';v.look='AgX - Punchy';v.exposure=ex;s.render.film_transparent=png;s.render.image_settings.file_format='PNG' if png else 'JPEG';s.render.image_settings.color_mode='RGBA' if png else 'RGB'
    if not png: s.render.image_settings.quality=95
    s.render.filepath=f;bpy.ops.render.render(write_still=True)
def cy(o): 
    b=[o.matrix_world@Vector(q) for q in o.bound_box];return sum(q.y for q in b)/8
bpy.context.view_layer.update()
if PART in('0','t1','t2','t3'):
    for o in FG: o.hide_render=True
    if PART!='0':
        cut={'t1':13,'t2':5.6,'t3':-9}[PART];off=mat('offm',(.05,.055,.065),.35);on=set([glw,curt,gdk])|set(_L.values())|{bpy.data.materials[n] for n in ('lg2',)}
        EM=[m for m in bpy.data.materials if m.use_nodes and m.node_tree.nodes.get('Principled BSDF') and m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value>.5 and m.name not in('f',) and not m.name.startswith('tel') and m.name!='bw']
        for o in list(bpy.data.objects):
            if o.type=='LIGHT' and cy(o)>cut and not(PART=='t3' and abs(o.location.x-5.35)<.1): o.hide_render=True
            if o.type=='MESH' and o.data.materials and o.data.materials[0] in EM and cy(o)>cut: o.data=o.data.copy();o.data.materials[0]=off
        b=fogm.node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value={'t1':.10,'t2':.03,'t3':.02}[PART]
    world((.20,.28,.48),{'0':.42,'t1':.20,'t2':.075,'t3':.045}[PART]);cam(*CAMQ);rend(Z+('e/ochered.jpg' if PART=='0' else f'e/ochered_{PART}.jpg'),2560,1440,.75,24,False)
elif LAY:
    keep=set(FG if PART=='ver' else [o for o in BOOTH if not(o.type=='MESH' and o.data.materials and (o.data.materials[0].name=='bw' or (o.data.materials[0]==IRN and cy(o)>4.4)))])
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE') and o not in keep: o.visible_camera=False
    world((.20,.28,.48),.42);cam(*CAMQ);rend(Z+f'sp/{PART}.png',2560,1440,.75,24,True)
elif PART=='krug':                                                 # площадь сверху: очередь замкнута в кольцо
    for o in bpy.data.objects: 
        if o.type!='LIGHT' and o.data and not(o.data.materials and o.data.materials[0] in(cob,wat)): o.hide_render=True
        if o.type=='LIGHT': o.hide_render=True
    n0=set(bpy.data.objects);lampp(0,18);[lampp(q*8.6,18+w*5.2) for q in(-1,1) for w in(-1,1)];lathe(0,18,.0,[(1.5,0),(1.5,.16),(1.35,.20),(1.3,.32),(.3,.34)],mat('kr',(.24,.24,.25),.5),48)
    area(0,18,13,8,8,900,(.62,.74,1));plight((0,17.2,3.4),700,(1,.66,.32),.3);world((.20,.28,.48),.30);cam((0,1.5,11.6),(0,17.0,0),30);rend(Z+'e/krug.jpg',2560,1440,.75,24,False)
else:
    for o in bpy.data.objects: o.hide_render=True
    world((.62,.72,.95),.42);area(-2.2,-3,4.2,2.2,2.2,210,(1,.95,.86),(.75,-.5,0));area(3,-2,2.4,1.5,1.5,70,(.6,.75,1),(.9,.8,0));area(0,2.6,3.6,2,2,110,(.8,.88,1),(-.6,0,0))
    if PART[:4]=='chel':
        _n=set(bpy.data.objects);i={'0':0,'1':1,'2':3,'3':7,'4':2}[PART[4]];waiter(0,0,0,i);r=.44+.07*math.sin(i*2.7)
        for o in bpy.data.objects:
            if o not in _n and o.type=='MESH':
                for p in o.data.polygons: p.use_smooth=True
        tie=mat('tie',(.25,.01,.02) if i%2 else (.02,.05,.16),.5);wc=mat('wcl',(.80,.80,.78),.6)            # воротничок и галстук вместо лица
        for q in(-1,1): o=box(q*.075,-r*.93,r*.86,.15,.03,.07,wc,.01,(-.15,0,q*.0));o.rotation_euler=(-.2,q*.45,0)
        o=box(0,-r*.985,r*.80,.075,.05,.07,tie,.02);o=box(0,-r*.985,r*.56,.085,.035,.36,tie,.025);o.rotation_euler=(-.12,0,0)
        cam((0,-6,1.25),(0,0,1.02),72);rend(Z+f'sp/{PART}.png',900,1100,1,40,True,.55)
    if PART=='zont':
        waiter(0,0,0,0)
        for o in list(bpy.data.objects):
            if o.hide_render or o.type!='MESH' or not o.data.materials: continue
            if o.data.materials[0] in(gb,bh): o.hide_render=True
        cam((0,-6,1.25),(0,0,1.02),72);rend(Z+'sp/zont.png',900,1100,1,40,True,.55)
