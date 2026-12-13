"""Build the launch film from the ten finished cuts. Decode source frames once per cut."""
from pathlib import Path
import sys,subprocess as sp
source,work=map(Path,sys.argv[1:3])
lo,hi=sys.argv[3:5]
home=Path(__file__).resolve().parent
pool=work/'shots'
for key in ('glow','camera','mint','tide','knot','train','rush','apple','hour','koi'):
 dest=pool/key
 dest.mkdir(exist_ok=True,parents=True)
 v=source/(key+'.mp4')
 if not v.is_file():raise SystemExit('请先渲染 '+str(v))
 if all((dest/f'{j:04}.jpg').exists() for j in range(240)) and (dest/'0239.jpg').stat().st_mtime>=v.stat().st_mtime:continue
 sp.run(['ffmpeg','-y','-nostdin','-v','error','-threads','3','-i',str(v),'-map','0:v:0','-fps_mode','passthrough','-pix_fmt','yuvj444p','-q:v','1','-threads','3','-start_number','0',str(dest/'%04d.jpg')],check=True)
sp.run(['node',str(home/'intro.cjs'),str(work),lo,hi],check=True)
