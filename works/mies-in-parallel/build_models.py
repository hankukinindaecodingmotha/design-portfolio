"""Concept massing, not survey geometry. Run blender -b -t 6 -P build_models.py."""
import bpy, math, html
from pathlib import Path
from mathutils import Vector

ROOT=Path(__file__).resolve().parent
COLORS={'base':'#69755f','pool':'#72a9aa','roof':'#e0d9b8','wall':'#afb697','onyx':'#b8894f','marble':'#536b50','steel':'#eeeacc','glass':'#7f9b96','bronze':'#50392c','trim':'#b19067','paving':'#a89a7e','edge':'#d5e0c1','trees':'#61794f','core':'#97835d','black':'#302922'}
clean=lambda c:[int(COLORS[c][i:i+2],16)/255 for i in (1,3,5)]
parts=[]
def p(x,y,z,w,d,h,c,plan=None): parts.append((x,y,z,w,d,h,c,plan))
def building(key):
    parts.clear()
    if key=='barcelona':
        p(0,0,-.34,15,8.4,.55,'base','plinth')
        p(-4,1.57,-.037,5.85,4.5,.055,'pool','pool')
        p(5.7,2.6,-.037,2.68,2.15,.055,'pool','pool')
        p(1.7,-.3,2.63,8.95,5.8,.24,'roof')
        p(3.15,2.6,1.2,6.95,.23,2.48,'marble','wall')
        p(6.95,1.98,1.2,.28,4.43,2.48,'marble','wall')
        p(-2.5,-2.75,1.22,7.4,.28,2.48,'wall','wall')
        p(.6,.54,1.23,3.72,.21,2.48,'onyx','wall')
        p(3.94,-.12,1.13,.11,2.6,2.25,'glass','glass')
        p(-.63,1.48,.28,3,.32,.25,'wall','bench')
        for x in [-2.1,.42,2.94,5.46]:
            for y in [-1.97,1.79]:
                p(x,y,1.24,.11,.11,2.5,'steel','column')
        for i in range(4):
            p(-3.3,-3.95-i*.22,-.1-i*.13,4.4,.29,.14,'roof','step')
    elif key=='farnsworth':
        p(0,0,-.28,16.6,8.2,.32,'base','ground')
        p(1.55,.46,.96,11.65,4.56,.22,'roof','upper')
        p(-4.6,-.52,.42,5.4,4.25,.2,'roof','terrace')
        p(1.55,.46,3.34,11.65,4.56,.2,'roof')
        p(2.83,.46,1.13,8.2,4.18,.08,'glass','glass floor')
        p(2.86,.55,2.12,2.14,1.83,1.95,'core','core')
        for x in [-4.01,-.26,3.46,7.19]:
            for y in [-1.88,2.79]:
                p(x,y,1.64,.12,.12,3.38,'steel','column')
        for x in [-1.27,6.9]:
            p(x,.46,2.19,.065,4.18,2.18,'glass','glass')
        for y in [-1.62,2.53]:
            p(2.82,y,2.19,8.17,.065,2.18,'glass','glass')
            for x in [-1.27,.64,2.75,4.95,6.9]:
                p(x,y,2.18,.06,.1,2.2,'steel')
        for i in range(4):
            p(-6.38+i*.32,-2.96,.05+i*.11,.33,1.5,.1,'roof','step')
            p(-2.9+i*.32,-.17,.54+i*.11,.33,1.86,.1,'roof','step')
    else:
        p(0,0,-.23,12.2,14,.42,'paving','plaza')
        p(0,-6.55,.015,11.55,.47,.075,'edge','avenue')
        p(0,2.35,7.3,7.15,7.04,13.9,'bronze','tower')
        p(0,2.35,.29,7.36,7.27,.42,'black')
        p(0,2.35,14.35,7.22,7.1,.23,'bronze')
        for i in range(1,12):
            x=-3.57+i*7.14/12
            p(x,-1.19,7.24,.055,.13,13.84,'trim')
        for i in range(1,11):
            y=-1.14+i*7.01/11
            p(3.595,y,7.24,.125,.06,13.84,'trim')
        for i in range(1,36):
            z=.44+i*.37
            p(0,-1.18,z,7.18,.045,.04,'black')
            p(3.585,2.35,z,.048,7.01,.04,'black')
        p(-4.34,-2.84,.035,1.66,2.58,.085,'pool','pool')
        p(4.34,-2.84,.035,1.66,2.58,.085,'pool','pool')
        for i in range(3):p(0,-4.75-i*.22,.007-i*.021,8.1,.235,.025,'edge','step')
def plan(key):
    scale=42 if key!='seagram' else 30
    coords=lambda x,y:(450+x*scale,305-y*scale)
    title={'barcelona':'WALLS / WATER / PATH','farnsworth':'TERRACE / GLASS / STAIRS','seagram':'AVENUE / PLAZA / TOWER'}[key]
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 620">','<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#94a275" opacity=".22"/></pattern></defs>','<rect width="900" height="620" fill="#1d241c"/><rect x="24" y="24" width="852" height="572" fill="url(#grid)" stroke="#4e5c45"/>']
    for x,y,z,w,d,h,c,tag in parts:
        if tag is None:continue
        px,py=coords(x-w/2,y+d/2)
        out.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{w*scale:.2f}" height="{d*scale:.2f}" fill="{COLORS[c]}" stroke="#ebf4d4" stroke-opacity=".55" opacity="{.58 if tag in ("ground","plinth","plaza","glass floor") else 1}"/>')
    markers={'barcelona':[(-4,1.5,'WATER'),(.66,.99,'ONYX WALL'),(-3.4,-4.2,'ENTRY')],'farnsworth':[(-4.8,-.55,'TERRACE'),(3.18,.55,'CORE'),(-6.1,-3.36,'ENTRY')],'seagram':[(0,2.35,'TOWER'),(0,-3.24,'PLAZA'),(0,-6.53,'PARK AVENUE')]}[key]
    for x,y,t in markers:
        px,py=coords(x,y)
        out.append(f'<text x="{px}" y="{py+6}" text-anchor="middle" font-family="monospace" font-size="16" font-weight="bold" fill="#f8ffd5" stroke="#1a2118" stroke-width="4" paint-order="stroke">{html.escape(t)}</text>')
    out.append(f'<text x="43" y="566" fill="#d8f76b" font-family="monospace" font-size="18" letter-spacing="2">{title}</text></svg>')
    (ROOT/'dist'/f'{key}-plan.svg').write_text(''.join(out))
def render(key):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    building(key)
    plan(key)
    scene=bpy.context.scene
    scene.render.engine='CYCLES'
    scene.cycles.samples=32
    scene.cycles.use_denoising=False
    scene.render.resolution_x=1170
    scene.render.resolution_y=806
    scene.render.resolution_percentage=100
    scene.render.film_transparent=True
    scene.render.image_settings.color_mode='RGBA'
    scene.view_settings.view_transform='AgX'
    scene.world=bpy.data.worlds.new('Ambient sky')
    scene.world.use_nodes=True
    scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.39,.47,.56,1)
    scene.world.node_tree.nodes['Background'].inputs[1].default_value=.37
    bpy.ops.object.camera_add()
    cam=bpy.context.object
    scene.camera=cam
    target=Vector((0,0,6.3 if key=='seagram' else .65))
    cam.location=target+Vector((16,-23,15 if key=='seagram' else 17))
    cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO'
    cam.data.ortho_scale=33.5 if key=='seagram' else 20.2
    mats={}
    for x,y,z,w,d,h,c,tag in parts:
        if c not in mats:
            m=bpy.data.materials.new(c)
            m.use_nodes=True
            n=m.node_tree.nodes.get('Principled BSDF')
            rgb=[a**2.2 for a in clean(c)]
            n.inputs['Base Color'].default_value=(*rgb,1)
            n.inputs['Roughness'].default_value=.29 if c in ('pool','glass','steel') else .54
            if c=='glass': n.inputs['Transmission Weight'].default_value=.85
            if c in ('trim','steel','bronze'): n.inputs['Metallic'].default_value=.42
            mats[c]=m
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
        o=bpy.context.object
        o.name=c+(' / '+tag if tag else '')
        o.dimensions=(w,d,h)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        o.data.materials.append(mats[c])
        if min(w,d,h)>=.2:
            mod=o.modifiers.new('Edge light','BEVEL')
            mod.width=.035
            mod.segments=2
            o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    def light(loc,aim,energy,size,color):
        bpy.ops.object.light_add(type='AREA',location=loc)
        ob=bpy.context.object
        ob.rotation_euler=(Vector(aim)-ob.location).to_track_quat('-Z','Y').to_euler()
        ob.data.energy=energy
        ob.data.size=size
        ob.data.color=color
    light((-4,-9,16),(0,0,3),2450,9,(1,.87,.69))
    light((9,6,12),(0,0,4),2200,8,(.73,.87,1))
    scene.render.filepath=f'/tmp/mies-{key}.png'
    bpy.ops.render.render(write_still=True)
import os
for key in os.environ.get('MIES_MODELS','barcelona,farnsworth,seagram').split(','): render(key)
