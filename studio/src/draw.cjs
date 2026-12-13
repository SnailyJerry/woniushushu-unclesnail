// Usage: node draw.cjs knot|train|koi|rush ...; t is frame/24, independent of render speed.
const {createCanvas}=require('@napi-rs/canvas'),fs=require('node:fs'),path=require('node:path');
const [name,dir='frames',lo='0',hi='240',step='1',w='1920',props='{}']=process.argv.slice(2);
if(!['knot','train','koi','rush'].includes(name))throw Error('unknown scene');
const c=createCanvas(+w,w*9/16),ctx=c.getContext('2d');
const draw=Function('createCanvas',fs.readFileSync(path.join(__dirname,name+'.js'),'utf8')+'\nreturn draw')(createCanvas);
const dest=path.join(dir,name);fs.mkdirSync(dest,{recursive:true});
for(let n=+lo;n<+hi;n+=+step){
 const file=path.join(dest,String(n).padStart(4,'0')+'.jpg');if(fs.existsSync(file))continue;
 draw(ctx,n/24,c.width,c.height,JSON.parse(props));fs.writeFileSync(file,c.toBuffer('image/jpeg',98));if(n%40===0) console.log(name,n);
}
