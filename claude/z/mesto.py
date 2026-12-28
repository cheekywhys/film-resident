# mesto.py — съёмка мест этажей 4–10: PART=… python -W ignore mesto.py <место> .75 24 x.jpg ; A — как задумано, T — темно, остальное — m_<место>.py
import os,sys
_t=open('/home/claude/zak/etaj2.py').read().replace('def shoot'+'2(','def _sh2(')
PART=os.environ['PART']
_t=_t.replace("K10=.42 if WHAT=='vorota' else 0.",'K10=%s'%(int(PART[1:])/100 if PART[0]=='G' and PART[1:].isdigit() else .42))
def shoot2(ex=.3,wc=(.5,.55,.7),ws=.3,look='AgX - Punchy',b=6):
    if PART=='A': return rend(Z+'e/%s_A.jpg'%WHAT,2560,1440,.75,SPP,False,ex,wc,ws,look)
    if PART[0]=='G': return rend(Z+'e/%s_%s.jpg'%(WHAT,PART),2560,1440,.75,12,False,ex,wc,ws,look)
    if PART=='T': lights_off(0.);return rend(Z+'e/%s_T.jpg'%WHAT,2560,1440,.75,14,False,.55,(.12,.17,.32),.075,look)
    exec(open('/home/claude/zak/m_%s.py'%WHAT).read(),globals())
def doorwall(YD,X0,DW,DH,wm,tm,HH=6.6,XW=5.2):                      # стена с проёмом, за ним знакомый жёлтый коридор
    for a,b,z0,z1 in((-XW,X0-DW/2,0,HH),(X0+DW/2,XW,0,HH),(X0-DW/2,X0+DW/2,DH,HH)): box((a+b)/2,YD+.15,(z0+z1)/2,b-a,.3,z1-z0,wm,0)
    for q in(-1,1): box(X0+q*(DW/2+.12),YD-.06,DH/2+.06,.26,.26,DH+.12,tm,.02)
    box(X0,YD-.06,DH+.14,DW+.70,.30,.30,tm,.02)
    wp6=pic('wp6','wall',.8,0);[quad([(X0+q*2.2,YD+.3 if q<0 else YD+9,0),(X0+q*2.2,YD+9 if q<0 else YD+.3,0),(X0+q*2.2,YD+9 if q<0 else YD+.3,3.2),(X0+q*2.2,YD+.3 if q<0 else YD+9,3.2)],wp6,((0,0),(4,0),(4,1.4),(0,1.4))) for q in(-1,1)];quad([(X0-2.2,YD+9,0),(X0+2.2,YD+9,0),(X0+2.2,YD+9,3.2),(X0-2.2,YD+9,3.2)],wp6,((0,0),(2,0),(2,1.4),(0,1.4)))
    box(X0,YD+4.7,-.05,4.6,9,.1,noise(mat('cp6',(.5,.4,.2),1),(1,1,1),60,3,(.36,.27,.10),(.52,.42,.20)),0);box(X0,YD+4.7,3.25,4.6,9,.1,mat('cl6',(.72,.62,.38),.9),0);lp6=mat('lp6',(1,1,1),.4,em=(1,.93,.66),es=7)
    for q in(1.6,4.4,7.2): box(X0,YD+q,3.19,1.1,1.1,.04,lp6,.01);area(X0,YD+q,3.1,1.1,1.1,170,(1,.90,.60))
def ymin(o): return min((o.matrix_world@Vector(q)).y for q in o.bound_box) if o.type=='MESH' else o.location.y
def rend(f,W,H,k,spp,png,ex,wc,ws,look='AgX - Punchy'):
    world(wc,ws);r=s.render;r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=int(k*100);c=s.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.sample_clamp_direct=20
    v=s.view_settings;v.view_transform='AgX';v.look=look;v.exposure=ex;r.film_transparent=png;r.image_settings.file_format='PNG' if png else 'JPEG';r.image_settings.color_mode='RGBA' if png else 'RGB'
    if not png: r.image_settings.quality=95
    r.filepath=f;bpy.ops.render.render(write_still=True)
hid=lambda L:[setattr(o,'hide_render',True) for o in L]
def lights_off(k=0.):                                               # погасить весь свет, светящееся — притушить
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=True
    for m in bpy.data.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: q=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];q.default_value*=k
exec(_t)
