import bpy, os, sys, math, random, time, warnings
from mathutils import Vector, Euler, Matrix
from math import sin,cos,pi,sqrt,exp,atan2,radians,acos,tau
import numpy as np
warnings.filterwarnings("ignore",category=DeprecationWarning)
V=Vector
def sat(x):return min(1,max(0,x))
def sm(a,b,t):
 x=sat((t-a)/(b-a));return x*x*(3-2*x)
def mix(a,b,t):return a+(b-a)*t
def vec(a,b,t):return V(a).lerp(V(b),t)
def rgb(s):
 if type(s)!=str:return tuple(s)[:3]
 return tuple(((int(s[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])
def C(s):return (*rgb(s),1)
def blend(a,b,t):return tuple(vec(rgb(a),rgb(b),t))
def ob(name,data=None,parent=None):
 o=bpy.data.objects.new(name,data); s.collection.objects.link(o)
 if parent:o.parent=parent
 return o
def geom(n,verts,faces,m=None,parent=None,colors=None,smooth=True):
 g=bpy.data.meshes.new(n);g.from_pydata(verts,[],faces);g.update()
 if m:g.materials.append(m)
 if smooth:g.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
 if colors is not None:
  a=g.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT')
  ar=np.ones((len(verts),4),dtype='f');ar[:,:3]=np.asarray(colors)[:,:3];a.data.foreach_set('color',ar.ravel())
 return ob(n,g,parent)
def grid(n,rows,m,parent=None,colors=None,closed=False):
 a=len(rows);b=len(rows[0]);v=[p for row in rows for p in row]
 f=[(i*b+j,i*b+(j+1)%b,(i+1)*b+(j+1)%b,(i+1)*b+j) for i in range(a-1) for j in range(b if closed else b-1)]
 return geom(n,v,f,m,parent,colors)
def mat(n,c,rough=.42,bump=0,scale=90,c2=None,freq=5,metal=0,trans=0,coat=0,sss=0,emit=0):
 m=bpy.data.materials.new(n);m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new
 p=nodes.get('Principled BSDF');I=p.inputs
 I['Roughness'].default_value=rough;I['Metallic'].default_value=metal
 I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.2
 I['Transmission Weight'].default_value=trans
 if trans:I['IOR'].default_value=1.335
 if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Scale'].default_value=.035
 if c=='v':
  a=nodes.new('ShaderNodeVertexColor');a.layer_name='Pigment';color=a.outputs['Color']
 else:
  color=None;I['Base Color'].default_value=C(c)
 if c2 is not None:
  tx=nodes.new('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=freq;tx.inputs['Detail'].default_value=4.3
  ra=nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.26;ra.color_ramp.elements[1].position=.73
  ra.color_ramp.elements[0].color=C(c if c!='v' else '849064');ra.color_ramp.elements[1].color=C(c2)
  link(tx.outputs[0],ra.inputs[0])
  if c=='v':
   mul=nodes.new('ShaderNodeMixRGB');mul.blend_type='MULTIPLY';mul.inputs[0].default_value=.58
   link(color,mul.inputs[1]);link(ra.outputs[0],mul.inputs[2]);color=mul.outputs[0]
  else:color=ra.outputs[0]
 if color:link(color,I['Base Color'])
 if bump:
  tx=nodes.new('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=scale;tx.inputs['Detail'].default_value=2.5
  b=nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.014
  link(tx.outputs[0],b.inputs['Height']);link(b.outputs[0],I['Normal'])
 if emit:
  I['Emission Color'].default_value=C(c) if c!='v' else C('FFFFFF')
  if color:link(color,I['Emission Color'])
  I['Emission Strength'].default_value=emit
 return m
def ball(n,loc,r,m,parent=None,N=24):
 if (N,m) not in spheres:
  a=N//2+1
  v=[(sin(pi*i/a)*cos(tau*j/N),sin(pi*i/a)*sin(tau*j/N),-cos(pi*i/a)) for i in range(a+1) for j in range(N)]
  f=[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j)for i in range(a)for j in range(N)]
  o=geom(n,v,f,m,parent);spheres[N,m]=o.data
 else:o=ob(n,spheres[N,m],parent)
 o.location=loc;o.scale=(r,r,r) if isinstance(r,(int,float)) else r
 return o
def tube(n,paths,m,parent=None,k=2):
 cv=bpy.data.curves.new(n,'CURVE');cv.dimensions='3D';cv.resolution_u=2;cv.bevel_depth=1;cv.bevel_resolution=k;cv.use_fill_caps=True
 cv.materials.append(m)
 for ps in paths:
  spline=cv.splines.new('POLY');spline.points.add(len(ps)-1)
  for p,q in zip(spline.points,ps):p.co=(*q[:3],1);p.radius=q[3]
 return ob(n,cv,parent)
def rod(n,a,b,r,m,parent=None):
 o=ball(n,vec(a,b,.5),(r,r,(V(b)-V(a)).length*.55),m,parent,16)
 o.rotation_euler=(V(b)-V(a)).to_track_quat('Z','Y').to_euler();return o
def light(n,p,col,power,size):
 data=bpy.data.lights.new(n,'AREA');data.shape='DISK';data.size=size;data.energy=power;data.color=rgb(col)
 o=ob(n,data);o.location=p;o.rotation_euler=(V((0,0,.45))-V(p)).to_track_quat('-Z','Y').to_euler();return o
def box(n,loc,dim,m,parent=None,edge=.02,steps=4):
 a,b,c=(x/2 for x in dim)
 v=[(a*i,b*j,c*k) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
 o=geom(n,v,f,m,parent);o.location=loc
 if edge:
  be=o.modifiers.new('Chamfer','BEVEL');be.width=edge;be.segments=steps;be.harden_normals=True
  o.modifiers.new('Weighted','WEIGHTED_NORMAL')
 return o
def dial(n,loc,r,depth,m,parent=None,bevel=.01,front=True,N=96,inner=0):
 v=[];f=[]
 for z in [-depth/2,depth/2]:
  for rad in [r,inner]:
   v.extend([(cos(tau*i/N)*rad,sin(tau*i/N)*rad,z) for i in range(N)])
 for j in range(N):
  k=(j+1)%N
  f.extend([(j,k,k+N*2,j+N*2),(j,j+N,k+N,k),(j+N*2,k+N*2,k+N*3,j+N*3)])
  if inner:f.append((j+N,j+N*3,k+N*3,k+N))
 if not inner:
  f=f[::3]+[tuple(reversed(range(N))),tuple(range(N*2,N*3))]
 o=geom(n,v,f,m,parent);o.location=loc
 if front:o.rotation_euler.x=pi/2
 if bevel:
  be=o.modifiers.new('Bevel','BEVEL');be.width=bevel;be.segments=3;be.harden_normals=True
  o.modifiers.new('Weighted','WEIGHTED_NORMAL')
 return o
def label(n,loc,sz,m,parent,angle=0,front=True):
 c=bpy.data.curves.new(n,'FONT');c.body=n;c.size=sz;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.0006;c.resolution_u=5;c.materials.append(m)
 o=ob(n,c,parent);o.location=loc;o.rotation_euler=(pi/2 if front else 0,-angle if front else 0,0 if front else angle)
 return o
def orient(cam,pt,tar,lens,roll=0,depth=0):
 cam.location=pt;r=(V(tar)-V(pt)).to_track_quat('-Z','Y')
 cam.rotation_mode='QUATERNION';cam.rotation_quaternion=r@Euler((0,0,roll)).to_quaternion()
 cam.data.lens=lens;cam.data.dof.use_dof=bool(depth)
 if depth:cam.data.dof.focus_distance=(V(tar)-V(pt)).length;cam.data.dof.aperture_fstop=depth
def setup(width,samples):
 global s,cam,spheres
 bpy.ops.wm.read_factory_settings(use_empty=True)
 s=bpy.context.scene;s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True
 s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.62,.64,.71,1)
 s.render.engine='CYCLES';s.cycles.device='CPU'
 pref=bpy.context.preferences.addons['cycles'].preferences
 if sys.platform=='darwin' and os.environ.get('CPU')!='1':
  try:
   pref.compute_device_type='METAL';devices=pref.get_devices_for_type('METAL')
   for d in devices:d.use=d.type=='METAL'
   if any(d.use for d in devices):s.cycles.device='GPU'
  except Exception as e:print('CPU fallback',e)
 s.cycles.samples=samples;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=False
 if s.cycles.device=='GPU':s.cycles.denoising_use_gpu=True
 s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=3
 s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=3
 s.render.use_persistent_data=True;s.render.resolution_x=width;s.render.resolution_y=round(width*9/16);s.render.resolution_percentage=100
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97;s.render.fps=24
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 spheres={};cam=ob('Camera',bpy.data.cameras.new('Camera'));s.camera=cam
 cam.data.clip_start=.02;cam.data.clip_end=500;cam.data.dof.aperture_blades=9
