// Node.js 18+, @napi-rs/canvas and FFmpeg. All drawing is local.
const {createCanvas}=require('@napi-rs/canvas');
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),{once}=require('node:events');
const [out='film.mp4',l='5',h='15',s='1']=process.argv.slice(2);
const loops=Number(l),hue=Number(h),speed=Number(s);
if(!Number.isInteger(loops)||loops<2||loops>9||!Number.isFinite(hue)||hue<0||hue>360||!(speed>=.25&&speed<=2))throw Error('绕行数 2–9、色相 0–360、速度 0.25–2');
if(fs.existsSync(out)||path.extname(out).toLowerCase()!=='.mp4')throw Error('请指定一个新的 .mp4 文件名');
const draw=require('../assets/knot.js');
const canvas=createCanvas(1920,1080),ctx=canvas.getContext('2d');
async function render(){
 const proc=cp.spawn('ffmpeg',['-v','error','-n','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','pipe:0','-pix_fmt','yuv420p','-c:v','libx264','-threads','4','-crf','16','-movflags','+faststart',path.resolve(out)],{stdio:['pipe','ignore','inherit']});
 const end=once(proc,'close');proc.stdin.on('error',e=>{console.error(e.message);process.exitCode=1});
 for(let frame=0;frame<240;frame++){
  if(proc.exitCode!=null||proc.stdin.destroyed)break;
  draw(ctx,frame/24*speed,1920,1080,{loops,hue});
  if(!proc.stdin.write(canvas.toBuffer('image/jpeg',98)))await once(proc.stdin,'drain')
 }
 proc.stdin.end();const [code]=await end;if(code!==0)throw Error('FFmpeg 编码失败');console.log(out)
}
render().catch(e=>{console.error(e.message);process.exitCode=1})
