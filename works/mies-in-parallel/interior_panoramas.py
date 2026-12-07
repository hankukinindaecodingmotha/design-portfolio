"""Photographic-style 360 studies for Mies in Parallel. Blender 4.5 / Cycles."""
import bpy, math, os, sys, random
from pathlib import Path
from mathutils import Vector
sys.argv=sys.argv[:sys.argv.index('--')+2]
out=Path(sys.argv[-1]);out.mkdir(parents=True,exist_ok=True)
base=Path(__file__).with_name('spatial_atlas.py')
geo={'__file__':str(base),'__name__':'source_geometry'}
exec(compile(base.read_text().split('for key,build in',1)[0],str(base),'exec'),geo)
rng=random.Random(2019)
a=None; materials={}
def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
style={
 'stone':('bcb5a8','f5ede1',4.6,.47,.10,.016, (1,1,1)),
 'travertine':('ada08a','e0d5bb',3.8,.40,.18,.011,(1.15,1.15,1)),
 'concrete':('a3a09a','ded9d1',2.6,.66,.02,.012,(1,1,1)),
 'joint':('8f8374','b2a595',10,.68,.01,.002,(1,1,1)),
 'grass':('21331c','819952',.56,.94,.01,.035,(1,1,1)),
 'water':('3c6770','81a39c',3.8,.13,.17,.014,(1,1,1)),
 'green':('213b32','96a895',1.22,.24,.22,.006,(2.8,.6,1.3)),
 'onyx':('795c41','ecd8aa',1.5,.27,.18,.009,(.8,2.8,1.8)),
 'white':('e5ded2','f7f1e7',4,.54,.03,.004,(1,1,1)),
 'chrome':('7f827c','c8cac1',2,.20,.82,.003,(1,1,1)),
 'wood':('9b683d','cb9a5f',3.7,.38,.12,.007,(27,26,.45)),
 'leather':('34231b','644332',16,.54,.09,.003,(1,1,1)),
 'linen':('b0a088','efe6d7',24,.78,.03,.004,(1,1,1)),
 'bronze':('322625','6f5142',6,.30,.63,.004,(1,1,.65)),
 'bronze_dark':('242323','403733',7,.39,.43,.003,(1,1,1)),
 'metal':('614530','b39772',5.5,.29,.64,.004,(1,1,.65)),
 'floor':('aa9f89','d7c6a9',5.4,.55,.02,.009,(1,1,1)),
 'light':('dfc58d','f6ecd0',3,.4,0,0,(1,1,1)),
 'asphalt':('303134','61616a',6.4,.85,.02,.015,(1,1,1)),
 'leaf':('3c4a21','798a39',4,.85,.02,.012,(1,1,1)),
 'leaf-warm':('535128','a1a15a',3,.86,.02,.012,(1,1,1)),
 'bark':('4a3526','7a654a',4,.88,.01,.014,(7,7,.6))
}
def material(key):
 if key in materials:return materials[key]
 m=bpy.data.materials.new(key);m.use_nodes=True;materials[key]=m
 n=m.node_tree.nodes;link=m.node_tree.links.new;p=n.get('Principled BSDF')
 if key=='glass':
  n.remove(p);glass=n.new('ShaderNodeBsdfGlossy');glass.inputs['Color'].default_value=(*rgb('e4ebe9'),1);glass.inputs['Roughness'].default_value=.10
  trans=n.new('ShaderNodeBsdfTransparent');trans.inputs[0].default_value=(*rgb('f2f8f3'),1)
  fres=n.new('ShaderNodeFresnel');fres.inputs['IOR'].default_value=1.31
  mix=n.new('ShaderNodeMixShader');reflect=n.new('ShaderNodeMath');reflect.operation='MULTIPLY_ADD';reflect.inputs[1].default_value=.31;reflect.inputs[2].default_value=.033;link(fres.outputs[0],reflect.inputs[0]);link(reflect.outputs[0],mix.inputs[0]);link(trans.outputs[0],mix.inputs[1]);link(glass.outputs[0],mix.inputs[2]);link(mix.outputs[0],n.get('Material Output').inputs['Surface']);return m
 lo,hi,nscale,rough,metal,bump,stretch=style.get(key,style['stone'])
 co=n.new('ShaderNodeTexCoord');co.object=a
 vec=n.new('ShaderNodeVectorMath');vec.operation='MULTIPLY';vec.inputs[1].default_value=stretch;link(co.outputs['Object'],vec.inputs[0])
 noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=nscale;noise.inputs['Detail'].default_value=3.5;noise.inputs['Roughness'].default_value=.68;link(vec.outputs[0],noise.inputs['Vector'])
 ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.17;ramp.color_ramp.elements[0].color=(*rgb(lo),1);ramp.color_ramp.elements[1].position=.87;ramp.color_ramp.elements[1].color=(*rgb(hi),1)
 if key in ('onyx','green'):
  veins=n.new('ShaderNodeTexWave');veins.wave_type='BANDS';veins.bands_direction='DIAGONAL';veins.inputs['Scale'].default_value=.8;veins.inputs['Distortion'].default_value=7;veins.inputs['Detail'].default_value=5;veins.inputs['Detail Scale'].default_value=.75;link(vec.outputs[0],veins.inputs['Vector']);link(veins.outputs['Color'],ramp.inputs['Fac'])
 else:link(noise.outputs['Fac'],ramp.inputs['Fac'])
 link(ramp.outputs['Color'],p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if key in ('leather','linen'):p.inputs['Sheen Weight'].default_value=.13
 if key=='wood':p.inputs['Coat Weight'].default_value=.17
 if key=='water':p.inputs['Coat Weight'].default_value=.7
 if bump:
  fine=n.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=42 if key not in ('leather','linen') else 113;fine.inputs['Detail'].default_value=2;link(vec.outputs[0],fine.inputs['Vector'])
  b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.24 if key!='grass' else .39;b.inputs['Distance'].default_value=bump;link(fine.outputs['Fac'],b.inputs['Height']);link(b.outputs['Normal'],p.inputs['Normal'])
 if key=='light':p.inputs['Emission Color'].default_value=(*rgb('fff4d6'),1);p.inputs['Emission Strength'].default_value=2.8
 return m
def box(n,x,y,z,w,d,h,k,bev=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.name=n;o.dimensions=(w,d,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(material(k))
 if bev and min(w,d,h)>.035:
  b=o.modifiers.new('Light-catching edges','BEVEL');b.width=min(bev,min(w,d,h)*.23);b.segments=3
  o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def stone_tile(x,y,z,w,d,key='travertine'):return box('Honed paving',x,y,z,w,d,.031,key,.004)
def cylinder(n,p,q,r1,r2,k):
 d=Vector(q)-Vector(p);m=(Vector(p)+Vector(q))*.5
 bpy.ops.mesh.primitive_cone_add(vertices=9,radius1=r1,radius2=r2,depth=d.length,location=m)
 o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(material(k))
 return o
def bush(x,y,z,w,h,key='leaf'):
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,w*rng.uniform(.73,1.08),h);o.rotation_euler.z=rng.random()*6.28;o.data.materials.append(material(key))
 for poly in o.data.polygons:poly.use_smooth=True
 return o
def tree(x,y,h):
 cylinder('Tree trunk',(x,y,-.06),(x+.18,y+.05,h*.84),h*.038,h*.011,'bark')
 for i in range(6):
  ph=i*math.pi/3+rng.random()*.33
  r=h*rng.uniform(.13,.32);a1=x+math.cos(ph)*r;a2=y+math.sin(ph)*r;z=h*rng.uniform(.64,1.02)
  cylinder('Branch',(x+.11,y,h*.39+i*.05),(a1,a2,z),h*.014,h*.005,'bark')
  bush(a1,a2,z,h*rng.uniform(.11,.18),h*rng.uniform(.08,.14),'leaf' if i%2 else 'leaf-warm')
  for _ in range(4):
   bush(a1+h*rng.uniform(-.096,.096),a2+h*rng.uniform(-.096,.096),z+h*rng.uniform(-.05,.11),h*rng.uniform(.07,.12),h*rng.uniform(.045,.088),'leaf' if rng.random()<.7 else 'leaf-warm')
def area(n,pos,aim,power,size,ratio=1,col=(1,.93,.79)):
 data=bpy.data.lights.new(n,'AREA');data.energy=power;data.shape='RECTANGLE';data.size=size;data.size_y=size*ratio;data.color=col
 o=bpy.data.objects.new(n,data);bpy.context.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
def sun(light_angle):
 bpy.ops.object.light_add(type='SUN',location=(-8,-7,15));o=bpy.context.object;o.rotation_euler=light_angle;o.data.energy=2.5;o.data.angle=.12;o.data.color=(1,.88,.71)
def world(scene,strength=.35):
 w=bpy.data.worlds.new('Physical afternoon sky');scene.world=w;w.use_nodes=True;n=w.node_tree.nodes
 sky=n.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(36);sky.sun_rotation=math.radians(225);sky.sun_disc=False;sky.air_density=1.0
 bg=n.get('Background');bg.inputs[1].default_value=strength;w.node_tree.links.new(sky.outputs['Color'],bg.inputs[0])
def set_device(scene):
 if os.environ.get('MIES_DEVICE','METAL')=='CPU':return
 try:
  p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.refresh_devices()
  g=[d for d in p.devices if d.type=='METAL']
  if g:
   for d in p.devices:d.use=d in g
   scene.cycles.device='GPU';print('Metal rendering:',[d.name for d in g],flush=True)
 except Exception as e:print('CPU fallback:',e,flush=True)
def decor_farnsworth():
 # Warm timber cabinet rhythms and polished hardware are read from the Highsmith photo.
 for j in range(12):
  x=1.1+j*.575
  box('Bookmatched veneer cabinet door',x,-.611,2.88,.556,.067,1.15,'wood',.009)
 for j in range(10):
  x=2.0+j*.54
  box('Kitchen panel',x,3.844,1.8,.52,.041,.76,'wood',.007)
  box('Recessed brass pull',x,3.874,2.069,.13,.019,.014,'metal')
 box('Fireplace low horizontal opening',4.42,-.758,1.49,1.55,.03,.27,'bronze_dark',.005)
 for i in range(4):
  cylinder('Hearth firewood',(3.92+i*.13,-.96,1.275),(4.34+i*.12,-.82,1.32),.054,.048,'bark')
 for k in range(2):
  cx=5.62+k*1.64
  for x in (cx-.24,cx,cx+.24):
   for y in (-2.15,-1.95,-1.75):
    box('Tufted leather square',x,y,1.718,.217,.19,.045,'leather',.019)
  for x in (cx-.24,cx,cx+.24):
   for z in (1.82,2.015,2.19):box('Tufted back panel',x,-1.742,z,.218,.046,.16,'leather',.015)
 for i in range(7):
  for j in range(3):box('Daybed stitched cushion',1.88+i*.27,-2.63+j*.27,1.606,.252,.251,.048,'leather',.018)
 cylinder('Daybed bolster',(1.76,-2.78,1.71),(1.76,-1.95,1.71),.107,.107,'leather')
 for y in (-4.18,4.19):
  for i in range(48):
   x=10.74+i*.019
   box('Sheer curtain fold',x,y,2.818,.018,.045,3.15,'linen',.006)
 for i in range(16):
  tx=rng.uniform(-31,31);ty=rng.choice((-1,1))*rng.uniform(11,29);tree(tx,ty,rng.uniform(5.4,11.2))
 for x in range(-42,49,5):
  for lado in (-1,1):bush(x+rng.uniform(-1,1),lado*rng.uniform(33,40),1.9,rng.uniform(2.1,4.5),rng.uniform(2.0,4.3),'leaf-warm' if x%3 else 'leaf')
 for cx in (5.62,7.26,-1.84,-.78):
  cy=-1.94 if cx>0 else -2.72
  for dx in (-.29,.29):
   for dy in (-.25,.25):cylinder('Chromed furniture leg',(cx+dx,cy+dy,1.23),(cx+dx*.93,cy+dy*.94,1.478),.021,.021,'chrome')
 area('Sunlit floodplain',(-2,-12,7),(-1,0,1.5),1750,16,.7,(1,.92,.76))
 area('Soft light through west door',(-9,0,4),(3,0,1.8),260,5,.62,(.86,.92,1))
def decor_barcelona():
 for i in range(12):
  for j in range(7):stone_tile(-2.5+i*1.63,-5.21+j*1.58,.869,1.619,1.567)
 for x in (-26,25):
  for i in range(4):tree(x+rng.uniform(-6,6),rng.uniform(-10,13),rng.uniform(4.5,8))
 for i in range(7):bush(-13+i*4,12.8,.6,2.9,.92)
 for cx in (10.65,12.47):
  for dx in (-.2,0,.2):
   for dy in (-.21,-.02,.17):box('Leather seat quilting',cx+dx,-1.83+dy,1.367,.183,.17,.047,'leather',.016)
  for dx in (-.2,0,.2):
   for iz in range(3):box('Leather back quilting',cx+dx,-1.615,1.23+iz*.158,.181,.045,.136,'leather',.015)
 area('Warm stone reflected light',(8.3,-9,4.8),(11,-2,1.7),1300,9,.8)
 area('Cool light from sculpture court',(18.5,1,4.3),(13,0,1.75),770,6,.75,(.83,.93,1))
def decor_seagram():
 for i in range(13):
  for j in range(6):stone_tile(-14.42+i*2.4,-.985+j*2.28,.54,2.384,2.263)
 for x in (-6.5,-3.25,0,3.25,6.5):
  box('Elevator call panel',x+.98,10.688,1.54,.23,.075,.52,'bronze',.015)
  box('Indicator panel',x,10.688,3.56,.62,.075,.22,'metal',.009)
  box('Amber elevator indicator',x,10.638,3.56,.22,.022,.049,'light',.004)
 for px in (-31,31):
  for j in range(3):
   foundation=(-1+j)*27
   box('Adjacent streetscape',px,foundation,11,12,21,23,'stone',.15)
   box('Darker sidewalk floor',px-11 if px>0 else px+11,foundation,.1,10,21,.16,'asphalt',.05)
 for x in (-10,0,10):
  area('Bronze lobby luminous grid', (x,4.8,5.97),(x,4.8,.55),820,8,.78,(1,.87,.68))
 area('Park Avenue fill',(0,-17,9),(0,3,2),1600,19,.6,(.85,.92,1))
angles={'farnsworth':((1.16,-3.44,2.88),(7.25,.10,2.88)), 'barcelona':((7.15,-3.12,2.48),(13.4,-.02,2.48)), 'seagram':((2.3,.50,2.14),(-.3,10.2,2.14))}
def render(key):
 global a
 bpy.ops.wm.read_factory_settings(use_empty=True);materials.clear();geo['boxes'].clear()
 bpy.ops.object.empty_add();a=bpy.context.object;a.name='Triplanar material coordinates'
 geo[key]();s=bpy.context.scene
 for n,x,y,z,w,d,h,k,kind,cad in geo['boxes']:
  if key=='farnsworth' and (n=='Fireplace opening' or n=='Fireplace surround'):
   if n=='Fireplace opening':continue
   z=1.54;h=.47
  bevel=.024 if (k in ('wood','leather','stone','travertine','metal','bronze') and not ('Paving' in n or 'spandrel' in n)) else .004 if 'wall' in n else 0
  box(n,x,y,z,w,d,h,k,bevel)
 # Extend the ground beyond the model before surrounding vegetation is built.
 if key!='seagram': box('Surrounding landscape',0,0,-.24,190,150,.25,'grass')
 else:box('City ground',0,0,-.33,200,180,.3,'asphalt')
 {'barcelona':decor_barcelona,'farnsworth':decor_farnsworth,'seagram':decor_seagram}[key]()
 world(s,.55 if key!='seagram' else .29)
 sun((math.radians(27),math.radians(-28),math.radians(-27)))
 s.render.engine='CYCLES';set_device(s)
 s.cycles.samples=int(os.environ.get('MIES_SAMPLES','44'));s.cycles.adaptive_threshold=.045;s.cycles.use_denoising=True
 s.cycles.max_bounces=7;s.cycles.diffuse_bounces=4;s.cycles.glossy_bounces=4;s.cycles.transmission_bounces=6;s.cycles.transparent_max_bounces=12
 s.cycles.sample_clamp_indirect=5.0
 s.render.resolution_x=int(os.environ.get('MIES_PANO_WIDTH','3840'));s.render.resolution_y=s.render.resolution_x//2;s.render.resolution_percentage=100
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=91;s.render.image_settings.color_mode='RGB'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.18
 bpy.ops.object.camera_add(location=angles[key][0]);cam=bpy.context.object;s.camera=cam
 cam.rotation_euler=(Vector(angles[key][1])-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.type='PANO';cam.data.panorama_type='EQUIRECTANGULAR';cam.data.clip_end=320
 s.render.filepath=str(out/(key+'.jpg'))
 print('MIES rendering:',key,flush=True);bpy.ops.render.render(write_still=True)
for name in os.environ.get('MIES_VIEWS','farnsworth,barcelona,seagram').split(','):render(name)
