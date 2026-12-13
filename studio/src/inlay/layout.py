"""Generate position and depth data for the engraved foreground plates."""
from pathlib import Path
import sys,os,struct
src=Path(__file__).resolve().parents[1]
base=Path(sys.argv[sys.argv.index('--')+1]).resolve()
base.mkdir(parents=True,exist_ok=True)
if any((base/(kind+'.mesh')).exists() for kind in ['camera','hour']):
    raise SystemExit('请使用新的几何输出目录')
def mod(n):
    p=src/(n+'.py');exec(compile(p.read_text(),str(p),'exec'),globals())
mod('stage')
for k in ['camera','hour']:
    setup(1920,8)
    mod(k)
    draw=scene(k)
    draw(0)
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    mesh=[]
    for o in s.objects:
        if o.type not in {'MESH','FONT','CURVE'}:continue
        pigment=o.get('stamp',0)
        p=o.parent
        while p and p.parent and p.name not in ('Hands','Chapter','Bezel'):p=p.parent
        if not pigment:
            if k=='camera':
                if not o.parent or not o.parent.name.startswith('Optic'):continue
            elif not p or p.name not in ('Hands','Chapter','Bezel'):continue
        mesh.append(o)
    with (base/(k+'.mesh')).open('wb') as f:
        def ints(*q):f.write(struct.pack('i'*len(q),*q))
        ints(len(mesh))
        for o in mesh:
            obj=o.evaluated_get(deps);m=obj.to_mesh()
            nv=len(m.vertices);nt=len(m.loop_triangles)
            points=np.empty(nv*3,dtype='f');m.vertices.foreach_get('co',points)
            index=np.empty(nt*3,dtype='i');m.loop_triangles.foreach_get('vertices',index)
            ints(nv,nt,o.get('stamp',0))
            f.write(points.tobytes());f.write(index.tobytes())
            obj.to_mesh_clear()
        for j in range(240):
            draw(j/24)
            bpy.context.view_layer.update()
            matcam=cam.calc_matrix_camera(deps,x=1920,y=1080)@cam.matrix_world.inverted()
            mats=np.array([matcam@o.matrix_world for o in mesh],dtype='f')
            assert mats.shape==(len(mesh),4,4)
            f.write(mats.tobytes())
        print(k,len(mesh),f.tell())
