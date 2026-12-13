"""Blender -b -P src/shoot.py -- camera 0 240 1 <frames> 1920 10"""
import os,sys
from pathlib import Path
base=Path(__file__).resolve().parent
kind,lo,hi,step,out,width,ns=sys.argv[sys.argv.index('--')+1:]
def source(mod):
 p=base/(mod+'.py');exec(compile(p.read_text(),str(p),'exec'),globals())
source('stage');setup(int(width),int(ns))
source('camera' if kind in ('camera','mint') else kind)
draw=scene(kind)
folder=Path(out).resolve()/kind;folder.mkdir(parents=True,exist_ok=True)
for frame in range(int(lo),int(hi),int(step)):
 p=folder/f'{frame:04}.jpg'
 if p.exists():continue
 draw(frame/24.)
 s.render.filepath=str(p)
 time0=time.monotonic();bpy.ops.render.render(write_still=True)
 print('FRAME',kind,frame,round(time.monotonic()-time0,3),flush=True)
