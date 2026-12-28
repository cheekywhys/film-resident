# pus_extra.py — этаж 3: PART = A (будто улица), B (потолок и лампа), T (темно), nebo (стена вблизи), lift, dal, pesok, kevin
PART=os.environ['PART']
def rend(f,W,H,k,spp,png,ex,wc,ws,look='AgX - Punchy'):
    world(wc,ws);r=s.render;r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=int(k*100);c=s.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.sample_clamp_direct=20
    v=s.view_settings;v.view_transform='AgX';v.look=look;v.exposure=ex;r.film_transparent=png;r.image_settings.file_format='PNG' if png else 'JPEG';r.image_settings.color_mode='RGBA' if png else 'RGB'
    if not png: r.image_settings.quality=95
    r.filepath=f;bpy.ops.render.render(write_still=True)
hid=lambda L:[setattr(o,'hide_render',True) for o in L]
CM=((0,-5.2,1.75),(.2,12,2.85),23)
if PART in('A','B','T','nebo'):
    hid(LIFTD);hole=mat('hole',(.004,.003,.002),1);box(PX,ys-.06,1.25,2.1,.10,2.45,hole,0);[box(PX+q*1.16,ys-.12,1.27,.22,.18,2.6,stn,.04) for q in(-1,1)];box(PX,ys-.12,2.62,2.6,.18,.26,stn,.04)
    SS=[o for o in s.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==SK]
    if PART=='A':
        hid(TEAR);hid(CEIL);hid([o for o in s.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('seam')]);hid([o for o in LAMP if o.data.materials and o.data.materials[0]!=sun_m]);S2=pic('sky2','sky2',1.,0,em=.75)
        for o in SS: o.data.materials[0]=S2
    if PART in('B','nebo'): hid(LAMP) if PART=='nebo' else None
    if PART=='T':
        for o in bpy.data.objects:
            if o.type=='LIGHT': o.hide_render=True
        for m,k in((sun_m,.0),(SK,.012)): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=k
        sun_m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.10,.10,1)
        gl=mat('glw3',(1,.8,.5),1,em=(1,.70,.34),es=2.2);box(PX,ys-.13,1.22,2.0,.02,2.35,gl,0);area(PX,ys-.5,1.3,1.8,2.2,150,(1,.72,.38),(1.5708,0,0))
        cam(*CM);rend(Z+'e/pustynya_T.jpg',2560,1440,.75,28,False,.25,(.10,.16,.34),.055)
    elif PART=='nebo':
        zc=hz(5,17.5)+1.55;print('CAM',zc,[round(hz(x,y),3) for x,y in((5,17.5),(5,20),(5,22),(5,24),(5,25.8),(3,25.8),(7,25.8))]);[[setattr(l,'uv',(l.uv[0],.42+.75*l.uv[1])) for l in o.data.uv_layers[0].data] for o in SS];cam((5,17.5,zc),(5,26,zc-.10),24);rend(Z+'e/nebo.jpg',2560,1440,.75,28,False,-.05,(.55,.72,.95),.5)
    else: cam(*CM);rend(Z+f'e/pustynya_{PART}.jpg',2560,1440,.75,28,False,{'A':.05,'B':-.10}[PART],(.55,.72,.95),{'A':.62,'B':.5}[PART])
else:
    hid([o for o in bpy.data.objects if not(o.type=='LIGHT' and o.data.type=='SUN' and PART in('dal','pesok','kevin'))])
    if PART in('dal','pesok'):
        P20=20./6.28318;sand=noise(mat('sand2',(.85,.6,.3),.95),(1,1,1),.9,6,(.80,.50,.20),(.92,.66,.32),.10,.02)
        T=sand.node_tree;b=T.nodes['Principled BSDF'];w=nd(sand,'ShaderNodeTexWave',bands_direction='DIAGONAL');w.inputs['Scale'].default_value=1.1;w.inputs['Distortion'].default_value=7;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=.6;g=nd(sand,'ShaderNodeNewGeometry');T.links.new(g.outputs['Position'],w.inputs['Vector']);bp=nd(sand,'ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.05;T.links.new(w.outputs[0],bp.inputs['Height']);T.links.new(bp.outputs[0],b.inputs['Normal'])
        def strip(y0,y1,fn,nx=520,ny=90):
            V_=[(-12+24*i/nx,y0+(y1-y0)*j/ny) for j in range(ny+1) for i in range(nx+1)];link('d',mesh([(x,y,fn(x,y)) for x,y in V_],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],sand,sm=True))
        S_=math.sin
        if PART=='dal':
            def crest(x,ph,A): u=((x+ph)%20)/20;return A*(S_(math.pi*(u/.62)) if u<.62 else .0+.35*S_(math.pi*(u-.62)/.38))        # пологий склон и крутой гребень
            sm=lambda x,ph,A:sum(crest(x+q*.12,ph,A) for q in(-3,-2,-1,0,1,2,3))/7
            strip(0,5,lambda x,y:-.6+sm(x+y*.5,2.,1.5)*min(1,y/3.2)+.12*S_(4*x/P20+y));strip(6,12,lambda x,y:.2+sm(x-y*.4,11.,2.6)*min(1,(y-6)/4.5)+.10*S_(3*x/P20))
            H_=900
        else:
            strip(-3.4,6.5,lambda x,y:.06*S_(3*x/P20+y)+.05*S_(5*x/P20-y*1.3)+.05*NZ.noise(Vector((x*.8,y*.8,0))),700,240);H_=620
        sun(4.2,(.95,-.75,.0),(1,.86,.62),.02);o=cam((0,-14,4.6 if PART=='pesok' else 2.2),(0,0,-.1 if PART=='pesok' else 1.55),25,24.);rend(Z+f'sp/{PART}.png',4608,H_,1.,32,True,-.05,(.50,.66,.95),.42)
    if PART=='kevin':
        _n=set(s.objects);hzz=hz;rock(0,0,.62,4)
        area(-2,-4,4,3,3,260,(1,.92,.78),(.8,-.4,0));cam((0,-6,1.1),(0,0,.42),70);rend(Z+'sp/kevin.png',1000,760,1,40,True,.1,(.6,.75,.95),.55)
    if PART=='lift':
        W3,D3_,H3=3.9,2.6,3.0;st1=mat('ls1',(.55,.56,.58),.32,1);st2=mat('ls2',(.78,.79,.80),.14,1);wd=noise(mat('lwd',(.3,.12,.05),.3,coat=.5),(1,1,9),6,6,(.15,.055,.02),(.34,.15,.06),.1,.004);br_=mat('lbr',(.85,.58,.20),.2,1);cpt=noise(mat('lcp',(.4,.02,.03),1),(1,1,1),90,3,(.22,.008,.014),(.42,.025,.035),.6,.01);mir=mat('mir',(.92,.94,.95),.02,1);blk=mat('lbk',(.012,.012,.014),.35,coat=.4)
        box(0,D3_/2,-.05,W3,D3_,.1,cpt,0);box(0,D3_/2,H3+.05,W3,D3_,.1,mat('lcw',(.75,.74,.70),.6),0);box(0,D3_+.05,H3/2,W3,.1,H3,st1,0);[box(q*(W3/2+.05),D3_/2,H3/2,.1,D3_,H3,st1,0) for q in(-1,1)]
        for i in range(4): box(-W3/2+W3*(i+.5)/4,D3_-.02,.62,W3/4-.06,.04,1.12,wd,.02)                # панели, зеркало, поручень
        for q in(-1,1):
            for i in range(3): box(q*(W3/2-.02),D3_*(i+.5)/3,.62,.04,D3_/3-.06,1.12,wd,.02);box(q*(W3/2-.02),D3_*(i+.5)/3,2.05,.03,D3_/3-.05,1.55,st2,.02)
        box(0,D3_-.02,2.06,W3-.30,.03,1.50,mir,.01);[box(0,D3_-.05,z,W3-.22,.06,.07,br_,.01) for z in(1.28,2.84)];[box(q*(W3/2-.12),D3_-.05,2.06,.07,.06,1.6,br_,.01) for q in(-1,1)]
        tube([(-W3/2+.12,.2,1.02),(-W3/2+.12,D3_-.14,1.02),(W3/2-.12,D3_-.14,1.02),(W3/2-.12,.2,1.02)],.035,br_)
        lp_=mat('llp',(1,1,1),.4,em=(1,.93,.78),es=6)
        for x in(-1.1,0,1.1): box(x,1.2,H3-.01,.70,1.5,.03,lp_,.02);box(x,1.2,H3-.005,.80,1.6,.03,br_,.01);area(x,1.2,H3-.05,.7,1.5,95,(1,.93,.80))
        [box(q*(W3/2+.42),-.10,H3/2+.1,.95,.22,H3+.8,stn,.03) for q in(-1,1)];box(0,-.10,H3+.42,W3+1.9,.24,.84,stn,.03);[box(q*(W3/2+.02),-.14,H3/2,.14,.26,H3,br_,.02) for q in(-1,1)];box(0,-.14,H3+.03,W3+.18,.26,.14,br_,.02)   # каменный проём пирамиды
        box(0,-.24,H3+.42,2.3,.08,.52,blk,.03);box(0,-.24,H3+.42,2.42,.05,.64,br_,.03);box(0,-3,-.06,12,6,.1,sand,0)
        box(W3/2-.05,.75,1.55,.05,.34,.95,st2,.02);[ball(W3/2-.09,.66+.18*(i%2),1.22+.15*(i//2),.052,lp_ if i==7 else br_,(.5,1,1),16) for i in range(10)]
        area(0,-3.2,3.6,3.5,2,130,(1,.86,.62),(.9,0,0));cam((0,-5.1,1.62),(0,3,1.72),26);rend(Z+'e/lift.jpg',2560,1440,.75,40,False,.35,(.20,.16,.10),.35,'AgX - Punchy')
