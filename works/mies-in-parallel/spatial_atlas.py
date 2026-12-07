"""Mies Spatial Atlas. Blender 4.5+: blender -b -P spatial_atlas.py -- OUTPUT.
Only Farnsworth's listed slab dimensions are calibrated to HABS. The rest
are explanatory reconstructions. Coordinates: metres; X east, Y plan up, Z up.
"""
from pathlib import Path
import sys, math, bpy
out=Path(sys.argv[sys.argv.index('--')+1]); out.mkdir(parents=True,exist_ok=True)
palette={'stone':'ded7c5','travertine':'d9c9ab','concrete':'c1baad','joint':'b3a894','grass':'5b6b50','water':'689398','green':'3e574d','onyx':'b18557','white':'f2ebd8','chrome':'89918e','glass':'a0d0c2','wood':'ae794e','leather':'655045','linen':'ded5bf','bronze':'4f3e34','bronze_dark':'302925','metal':'8f7258','floor':'bfb5a4','car':'71685a','light':'f7e6c1','asphalt':'46484a'}
mats={}
boxes=[]
def mat(key):
    if key in mats:return mats[key]
    h=palette[key]; c=[(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]
    m=bpy.data.materials.new(key);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1)
    p.inputs['Roughness'].default_value=.76
    if key in ('chrome','metal','bronze'):p.inputs['Metallic'].default_value=.36;p.inputs['Roughness'].default_value=.37
    if key=='glass':p.inputs['Alpha'].default_value=.22;p.inputs['Roughness'].default_value=.19
    if key=='water':p.inputs['Roughness'].default_value=.25
    if key=='light':p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=.7
    mats[key]=m
    return m
def box(name,x,y,z,w,d,h,key,kind='FORM',cad=False):
    boxes.append((name,x,y,z,w,d,h,key,kind,cad))
def slab(n,x,y,top,w,d,h,key='travertine',kind='FORM',cad=True):box(n,x,y,top-h/2,w,d,h,key,kind,cad)
def wall(n,x,y,w,d,b,h,k='stone',kind='FORM'):box(n,x,y,b+h/2,w,d,h,k,kind,True)
def grid(x,y,z,w,d,step,kind='FORM'):
    for i in range(1,math.ceil(w/step)):box('Paving joint',x-w/2+i*step,y,z,.012,d,.003,'joint',kind)
    for i in range(1,math.ceil(d/step)):box('Paving joint',x,y-d/2+i*step,z,w,.012,.003,'joint',kind)
def seat(x,y,z,angle=0,key='leather',w=.75):
    if angle==0:
        box('Seat frame',x,y,z+.24,w,.61,.042,'chrome');box('Seat cushion',x,y,z+.39,w,.66,.18,key);box('Seat back',x,y+.27,z+.69,w,.13,.54,key)
    else:
        box('Seat frame',x,y,z+.24,.61,w,.042,'chrome');box('Seat cushion',x,y,z+.39,.66,w,.18,key);box('Seat back',x+.27,y,z+.69,.13,w,.54,key)
def table(x,y,z,w,d,h=.7,top='wood'):
    box('Table top',x,y,z+h,w,d,.064,top)
    for a in (-1,1):
        for b in (-1,1):box('Table leg',x+a*(w*.41),y+b*(d*.4),z+h*.48,.04,.04,h*.92,'chrome')
def pane(n,x,y,w,d,b,h,segments=6):
    box(n,x,y,b+h/2,w,d,h,'glass','GLAZE',True)
    for i in range(segments+1):
        q=i/segments-.5
        box(n+' mullion',x+q*w if w>d else x,y if w>d else y+q*d,b+h/2,.045,.045,h,'chrome')
def steps(n,x,y,w,count,run,rise,b=0,direction=1):
    for i in range(count):
        top=b+rise*(i+1);slab(n,x,y+i*run*direction,top,w,run+.003,top-b,'travertine')
def barcelona():
    slab('Base terrain',0,0,-.07,57,31,.22,'grass',cad=False)
    slab('Travertine platform main',-6.25,-2,.86,37.55,16.56,.84)
    slab('Travertine platform gallery',12.25,-.34,.86,24.28,12.56,.84)
    slab('Pavilion service block floor',-20.3,8.37,.86,8.15,5.17,.84)
    slab('Main pool',-14.6,-5.14,.888,19.15,8.60,.038,'water')
    slab('Sculpture court pool',22.3,-.24,.889,3.92,10.4,.034,'water')
    grid(-4,3.0,.864,29,4.1,1.04);grid(9,-1,.864,16,6.4,1.04)
    wall('Green marble west screen',-8.85,4.09,18.25,.22,.86,3.05,'green')
    wall('Green marble court north',17.73,5.17,13.04,.23,.86,3.05,'green')
    wall('Green marble court east',24.13,-.22,.23,10.9,.86,3.05,'green')
    wall('Green marble court south',19.72,-5.72,9.23,.23,.86,3.05,'green')
    wall('Golden onyx partition',13.5,.25,5.1,.22,.86,3.06,'onyx')
    wall('Stone entry screen',3.22,-3.32,8.15,.23,.86,3.05)
    pane('Gallery long glass',8.67,2.82,9.25,.045,.86,2.98,6)
    pane('Gallery court glass',18.07,-.37,.045,6.55,.86,2.98,5)
    pane('Gallery entry glass',5.30,-.07,.045,6.13,.86,2.98,4)
    pane('Gallery south glass',9.14,-5.53,11.12,.045,.86,2.98,6)
    for x in (0,6.12,12.22,18.27):
        for y in (-3.58,3.08):
            wall('Cruciform column flange',x,y,.23,.055,.86,3.02,'chrome')
            wall('Cruciform column web',x,y,.055,.23,.86,3.02,'chrome')
    for x in (-24.34,-16.35):wall('Service block cheek',x,8.35,.23,5.28,.86,2.38)
    wall('Service block back',-20.35,11.02,8.08,.23,.86,2.38)
    slab('Low service roof',-20.34,8.52,3.42,8.52,5.66,.19,'stone','CUT',False)
    slab('Pavilion roof',8.55,-.82,4.13,21.9,10.4,.25,'white','CUT',False)
    steps('Entrance stair',11.1,-10.02,2.96,6,.33,.143)
    box('Water court pedestal',23.12,4.15,1.04,.68,.52,.34,'stone')
    box('Travertine bench',-10.1,3.67,1.09,7.6,.48,.34,'stone')
    seat(10.65,-1.83,.86);seat(12.47,-1.83,.86);table(11.55,-2.83,.86,.81,.52,.42,'stone')
def farnsworth():
    slab('Meadow',-3,-3,-.05,43,30,.19,'grass',cad=False)
    slab('Main floor — HABS 77 ft 3 in x 28 ft 8 in',0,0,1.219,23.546,8.738,.381)
    slab('Lower terrace — HABS 55 ft 3 in x 22 ft 8 in',-9.93,-7.73,.575,16.84,6.909,.35)
    slab('Roof plane — HABS',0,0,4.9,23.546,8.738,.381,'white','CUT',False)
    grid(0,0,1.222,23.52,8.72,.838);grid(-9.93,-7.73,.578,16.8,6.87,.838)
    for x in (-10.056,-3.352,3.352,10.056):
        for y in (-4.467,4.467):
            wall('Steel H column web',x,y,.18,.065,-.06,4.82,'white')
            for dx in (-.075,.075):wall('Steel H column flange',x+dx,y,.046,.21,-.06,4.82,'white')
    for y in (-4.31,4.31):pane('Enclosed glass facade',3.36,y,16.72,.035,1.219,3.28,10)
    pane('East end glazing',11.72,0,.035,8.56,1.219,3.28,5)
    pane('West glazed entry side A',-5.025,-2.57,.035,3.43,1.219,3.28,2)
    pane('West glazed entry side B',-5.025,2.35,.035,3.82,1.219,3.28,2)
    pane('West door leaf',-5.025,-.02,.035,1.48,1.219,3.28,1)
    wall('Core north service wall',4.42,3.02,7.44,.11,1.219,2.29,'wood')
    wall('Core east service wall',8.13,1.27,.11,3.5,1.219,2.29,'wood')
    wall('Core west service wall',.71,1.94,.11,2.16,1.219,2.29,'wood')
    wall('Fireplace core front left',2.0,-.52,2.66,.13,1.219,2.29,'wood')
    wall('Fireplace core front right',6.84,-.52,2.57,.13,1.219,2.29,'wood')
    box('Fireplace surround',4.43,-.57,1.97,2.25,.28,1.5,'stone')
    box('Fireplace opening',4.43,-.727,1.73,1.17,.04,.58,'bronze_dark')
    slab('Core cap',4.41,1.24,3.58,7.50,3.62,.14,'wood')
    box('Kitchen storage',4.43,3.47,1.70,6.17,.72,.95,'wood')
    box('Kitchen counter',4.43,3.46,2.182,6.36,.76,.06,'metal')
    for x in (1.6,2.7,3.8,4.9,6,7.1):box('Cabinet reveal',x,3.84,1.71,.016,.016,.9,'bronze')
    box('Living rug',5.33,-2.58,1.23,6.06,3.2,.013,'linen')
    seat(5.62,-1.94,1.23);seat(7.26,-1.94,1.23);table(6.42,-2.95,1.23,1.25,.55,.38,'glass')
    box('Daybed platform',2.69,-2.37,1.47,2.0,.87,.24,'leather')
    for x in (1.85,3.52):
        for y in (-2.73,-2.03):box('Daybed leg',x,y,1.38,.035,.035,.29,'chrome')
    box('Bedroom bed platform',9.48,1.08,1.53,1.97,1.44,.3,'wood')
    box('Bedroom mattress',9.48,1.08,1.76,1.95,1.42,.19,'linen')
    table(-1.28,-2.0,1.22,1.56,.82,.74,'wood')
    seat(-1.84,-2.72,1.22,key='linen');seat(-.78,-2.72,1.22,key='linen')
    steps('Ground to terrace stair',-16.13,-12.25,2.72,4,.38,.14375)
    steps('Terrace to main floor stair',-6.28,-5.81,2.72,4,.36,.161,.575)
def seagram():
    slab('Street context',0,-9,-.1,65,76,.3,'asphalt',cad=False)
    slab('Plaza and lobby shared paving',0,-5,.52,43,56,.57,'travertine')
    grid(0,-10,.525,42,39,1.54)
    for x in (-15.9,15.9):
        slab('Reflecting pool rim',x,-18,.65,7.5,9.75,.23,'stone')
        slab('Reflecting pool',x,-18,.669,7.17,9.42,.026,'water')
    steps('Park Avenue steps',0,-34.7,28.5,3,.48,.173)
    for x in (-15.6,-7.8,0,7.8,15.6):
        for y in (-4.1,11.2):wall('Bronze clad plaza column',x,y,.66,.66,.52,6.03,'bronze')
    for y in (-2.15,11.4):pane('Ground-floor glass',0,y,29.8,.075,.52,5.65,10)
    for x in (-14.95,14.95):pane('Lobby side glass',x,4.55,.075,13.55,.52,5.65,6)
    slab('Lobby ceiling cutaway',0,4.58,6.58,32.4,15.63,.42,'stone','CUT',False)
    for i in range(12):
        for j in range(5):
            box('Luminous ceiling panel',-13.75+i*2.5,-.48+j*2.45,6.137,1.8,1.78,.037,'light','CUT')
    for x in (-9.0,9.0):
        wall('Travertine elevator bay side',x,8.98,.36,5.0,.52,5.55,'stone')
    wall('Rear lobby stone',0,11.04,18,.40,.52,5.55,'stone')
    for x in (-6.5,-3.25,0,3.25,6.5):
        wall('Bronze elevator door',x,10.78,1.49,.07,.52,2.68,'metal')
        box('Elevator seam',x,10.735,1.86,.02,.018,2.65,'bronze_dark')
    slab('Tower body',0,4.63,157,32.52,28,150.45,'bronze_dark','TOWER',False)
    for i in range(24):
        x=-16+i*32/23
        box('Bronze tower mullion',x,-9.44,81.3,.096,.24,149.35,'metal','TOWER')
        box('Bronze tower mullion',x,18.69,81.3,.096,.24,149.35,'metal','TOWER')
    for i in range(19):
        y=-9.26+i*27.8/18
        for x in (-16.33,16.33):box('Bronze side mullion',x,y,81.3,.24,.096,149.35,'metal','TOWER')
    for i in range(1,38):
        z=6.7+i*3.92
        for y in (-9.49,18.74):box('Horizontal spandrel',0,y,z,32.8,.16,.35,'bronze','TOWER')
        for x in (-16.34,16.34):box('Side spandrel',x,4.63,z,.16,28.32,.35,'bronze','TOWER')
def dxf(key):
    tags=[]
    def add(a,b):tags.extend((str(a),str(b)))
    add(0,'SECTION');add(2,'HEADER');add(9,'$ACADVER');add(1,'AC1015');add(9,'$INSUNITS');add(70,6);add(0,'ENDSEC');add(0,'SECTION');add(2,'ENTITIES')
    for n,x,y,z,w,d,h,k,kind,cad in boxes:
        if not cad:continue
        corners=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)]
        for (a,b),(c,e) in zip(corners,corners[1:]+corners[:1]):
            for j,v in [(0,'LINE'),(8,k.upper()),(10,round(a,4)),(20,round(b,4)),(30,0),(11,round(c,4)),(21,round(e,4)),(31,0)]:add(j,v)
    add(0,'ENDSEC');add(0,'EOF')
    (out/f'{key}-study.dxf').write_text('\n'.join(tags)+'\n',encoding='ascii')
def export(key,build):
    bpy.ops.wm.read_factory_settings(use_empty=True); boxes.clear(); mats.clear()
    scene=bpy.context.scene; scene.unit_settings.system='METRIC'
    build(); dxf(key)
    groups={}
    for n,x,y,z,w,d,h,k,kind,_ in boxes:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
        o=bpy.context.object; o.name=n;o.dimensions=(w,d,h);o.data.materials.append(mat(k))
        groups.setdefault((kind,k),[]).append(o)
    # Keep the editable parts in the Blender file, then batch meshes for the web.
    if key=='farnsworth':
        scene.render.engine='BLENDER_EEVEE_NEXT'
        bpy.ops.wm.save_as_mainfile(filepath=str(out/'farnsworth-study.blend'))
    for (kind,k),items in groups.items():
        if kind=='GLAZE':
            for i,o in enumerate(items):o.name=f'GLAZE_{k}_{i}'
            continue
        bpy.ops.object.select_all(action='DESELECT')
        for o in items:o.select_set(True)
        bpy.context.view_layer.objects.active=items[0]
        if len(items)>1:bpy.ops.object.join()
        o=bpy.context.object;o.name=f'{kind}_{k}'
    bpy.ops.export_scene.gltf(filepath=str(out/f'{key}.glb'),export_format='GLB',export_animations=False,export_cameras=False,export_lights=False)
for key,build in [('barcelona',barcelona),('farnsworth',farnsworth),('seagram',seagram)]:export(key,build)
