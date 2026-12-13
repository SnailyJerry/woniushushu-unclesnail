#!/usr/bin/env python3
"""UncleSnail local production driver. Python 3.9+. Run with --help for options."""
import argparse, subprocess as sp, shutil, sys, os
from pathlib import Path
src=Path(__file__).resolve().parent/'src'
p=argparse.ArgumentParser(description='UncleSnail 逐帧渲染器')
p.add_argument('scene',choices=['camera','mint','tide','train','glow','knot','intro','apple','hour','rush','koi'])
p.add_argument('--work',type=Path,default=Path('build'),help='缓存目录。换参数后换目录')
p.add_argument('--output',type=Path,default=Path('films'))
p.add_argument('--stage',choices=['all','frames','audio','encode'],default='all')
p.add_argument('--start',type=int,default=0)
p.add_argument('--end',type=int)
p.add_argument('--samples',type=int,default=8)
p.add_argument('--options',default='{}',help='Canvas 场景的 JSON 设置')
p.add_argument('--media',type=Path,help='宣传片输入素材目录')
a=p.parse_args();k=a.scene;n=576 if k=='intro' else 240
work=a.work.resolve();frames=work/'frames';fd=frames/k;sound=work/'sound';audiofile=sound/(('camera' if k=='mint' else k)+'.wav')
for q in (fd,sound,a.output):q.mkdir(parents=True,exist_ok=True)
def run(*args):sp.run([str(m) for m in args],check=True)
lo,hi=a.start,a.end or n
if not 0<=lo<hi<=n:sys.exit('帧范围错误')
if a.stage in ('frames','all'):
 if k in ('glow','camera','mint','apple','hour'):
  blender=os.environ.get('BLENDER') or shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender'
  run(blender,'-b','--factory-startup','--disable-autoexec','--python-exit-code',1,'-P',src/'shoot.py','--',k,lo,hi,1,frames,1920,a.samples)
 elif k=='tide':
  run(os.environ.get('CXX','c++'),'-std=c++17','-O3','-pthread','-ffast-math',src/'tide.cpp','-o',work/'tide')
  if any((fd/f'{i:04}.jpg').exists() for i in range(lo,hi)):sys.exit('请选择新的输出目录')
  with sp.Popen([str(work/'tide'),'1920',str(lo),str(hi),'1'],stdout=sp.PIPE) as raw:
   sp.run(['ffmpeg','-n','-nostdin','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','24','-i','-','-pix_fmt','yuvj444p','-q:v','1','-start_number',str(lo),str(fd/'%04d.jpg')],stdin=raw.stdout,check=True)
   if raw.wait()!=0:raise SystemExit('未生成完整画面')
 elif k=='intro':run(sys.executable,src/'intro.py',a.media or a.output,work,lo,hi)
 else:run('node',src/'draw.cjs',k,frames,lo,hi,1,1920,a.options)
if a.stage in ('audio','all'):
 run(sys.executable,src/'score.py',k,audiofile)
if a.stage in ('encode','all'):
 for i in range(n):
  f=fd/f'{i:04}.jpg'
  if not f.exists() or f.stat().st_size<512:sys.exit('缺少有效帧 '+str(i))
 vf={'hour':'eq=saturation=1.075:contrast=1.034','apple':'eq=saturation=1.135:contrast=1.038','camera':'eq=saturation=1.18:contrast=1.024','mint':'eq=saturation=1.18:contrast=1.024','glow':"format=gbrp,split=2[main][fl];[fl]lutrgb=r='max(0,val-185)*2.0':g='max(0,val-185)*2.0':b='max(0,val-185)*2.0',gblur=sigma=26[blur];[main][blur]blend=all_mode=screen:all_opacity=0.34,format=yuv444p,eq=saturation=1.10:contrast=1.025"}.get(k,'null')
 vf='scale=in_range=full:out_range=full:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv444p,'+vf+',scale=in_range=full:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p'
 target=a.output/(k+'.mp4')
 run('ffmpeg','-v','error','-n','-nostdin','-threads',3,'-framerate',24,'-start_number',0,'-i',fd/'%04d.jpg','-i',audiofile,'-filter_threads',3,'-vf',vf,'-t',n/24,'-c:v','libx264','-preset','fast','-threads',4,'-crf',16 if k in ('knot','intro','rush','apple','hour','koi') else 17,'-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar',48000,'-movflags','+faststart',target)
 poster={'apple':160,'hour':213,'rush':48,'koi':212,'glow':60,'camera':200,'mint':200,'tide':143,'knot':49,'train':102,'intro':50}[k]
 run('ffmpeg','-v','error','-nostdin','-n','-ss',poster/24,'-i',target,'-frames:v',1,'-vf','scale=1280:720','-q:v',2,a.output/(k+'.jpg'))
 print('Ready',target)
