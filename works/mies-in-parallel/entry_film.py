"""Render the Farnsworth eye-level entry film using the exhibition's Cycles materials."""
from pathlib import Path
from mathutils import Vector
import bpy, math, os, sys

root=Path(__file__).resolve().parent
base=root/'interior_panoramas.py'
output=Path(sys.argv[sys.argv.index('--')+1]).resolve()
raw=base.read_text().rsplit("\nfor name in os.environ",1)[0]
m={'__file__':str(base),'__name__':'film_materials'}
exec(compile(raw,str(base),'exec'),m)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.object.empty_add();m['a']=bpy.context.object
m['geo']['farnsworth']()
for n,x,y,z,w,d,h,k,kind,cad in m['geo']['boxes']:
    # The open leaf is left out to show an unobstructed arrival through the west doorway.
    if n=='West door leaf' or n=='West door leaf mullion':continue
    if n=='Fireplace opening':continue
    if n=='Fireplace surround':z=1.54;h=.47
    bevel=.024 if k in ('wood','leather','stone','travertine','metal','bronze') and 'Paving' not in n else 0
    m['box'](n,x,y,z,w,d,h,k,bevel)
m['box']('Surrounding landscape',0,0,-.24,190,150,.25,'grass')
m['decor_farnsworth']()
s=bpy.context.scene
m['world'](s,.55);m['sun']((math.radians(27),math.radians(-28),math.radians(-27)))
s.render.engine='CYCLES';m['set_device'](s)
s.cycles.samples=int(os.environ.get('MIES_FILM_SAMPLES','15'));s.cycles.adaptive_threshold=.08;s.cycles.use_denoising=True
s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=5;s.cycles.transparent_max_bounces=10;s.cycles.sample_clamp_indirect=5
s.render.resolution_x=1152;s.render.resolution_y=648;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.18
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='PERSP';cam.data.lens=24;cam.data.clip_start=.027;cam.data.clip_end=280
# (proportion, position (X,Y,Z), look at); distances are in metres.
keys=[
 (0,(-16.45,-14.23,1.62),(-10.0,-4.7,2.32)),
 (.095,(-16.12,-11.52,2.02),(-9.0,-5.0,2.48)),
 (.24,(-12.75,-8.78,2.235),(-4.45,-3.92,2.68)),
 (.36,(-7.14,-6.24,2.235),(-6.0,-.10,2.85)),
 (.455,(-6.31,-4.76,2.817),(-5.29,-.22,2.83)),
 (.555,(-6.46,-2.11,2.875),(-4.9,.03,2.67)),
 (.65,(-6.35,-.09,2.87),(.9,-.16,2.58)),
 (.745,(-3.90,-.10,2.87),(4.52,-.65,2.53)),
 (.84,(-.05,-.89,2.87),(6.82,-.58,2.60)),
 (.94,(1.01,-2.08,2.87),(7.21,-.17,2.48)),
 (1,(1.31,-2.27,2.87),(7.51,-.10,2.46)),
]
def interp(t,i):
    j=next((j for j in range(len(keys)-1) if t<=keys[j+1][0]),len(keys)-2)
    v0=Vector(keys[max(0,j-1)][i]);v1=Vector(keys[j][i]);v2=Vector(keys[j+1][i]);v3=Vector(keys[min(len(keys)-1,j+2)][i])
    u=(t-keys[j][0])/(keys[j+1][0]-keys[j][0]);u2=u*u;u3=u2*u
    return .5*((2*v1)+(-v0+v2)*u+(2*v0-5*v1+4*v2-v3)*u2+(-v0+3*v1-3*v2+v3)*u3)
s.frame_start=1;s.frame_end=156;s.render.fps=20
cam.rotation_mode='QUATERNION'
for frame in range(s.frame_start,s.frame_end+1):
    t=(frame-1)/(s.frame_end-1)
    o=interp(t,1);a=interp(t,2)
    o.z+=.016*math.sin(t*math.tau*13)*(math.sin(math.pi*t)**.62)
    cam.location=o;cam.rotation_quaternion=(a-o).to_track_quat('-Z','Y')
    cam.keyframe_insert(data_path='location',frame=frame);cam.keyframe_insert(data_path='rotation_quaternion',frame=frame)
try:
    for curve in cam.animation_data.action.fcurves:
        for k in curve.keyframe_points:k.interpolation='LINEAR'
except AttributeError:
    pass
s.frame_set(1)
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=89
s.render.filepath=str(output/'farnsworth-walk-poster.jpg')
bpy.ops.render.render(write_still=True)
s.render.image_settings.file_format='FFMPEG'
ff=s.render.ffmpeg;ff.format='MPEG4';ff.codec='H264';ff.constant_rate_factor='MEDIUM'
ff.audio_codec='NONE';ff.gopsize=4;ff.use_max_b_frames=False
s.render.filepath=str(output/'farnsworth-')
print("Film animation starting",flush=True)
bpy.ops.render.render(animation=True)
