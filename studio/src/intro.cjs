// Kinetic typography and synchronised A/B wipe. Each scene uses its real rendered footage.
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');
const fs=require('node:fs'),path=require('node:path');
const [work,lo='0',hi='576']=process.argv.slice(2),sample=!!process.env.STILLS;
let folder=path.join(work,sample?'promo-proof':'frames/intro');fs.mkdirSync(folder,{recursive:true});
const W=1920,H=1080,red='#f0372d',white='#f9f6ef',black='#101114',mono='Menlo';
let font=process.env.FILM_FONT_FAMILY||'Hiragino Sans GB';
if(process.env.FILM_FONT_FILE){GlobalFonts.registerFromPath(process.env.FILM_FONT_FILE,'Title');font='Title'}
let logo;
const cut=(a,b,t)=>Math.max(0,Math.min(1,(t-a)/(b-a)));
const ease=(a,b,t)=>1-Math.pow(1-cut(a,b,t),3);
const smooth=(a,b,t)=>{let x=cut(a,b,t);return x*x*(3-2*x)};
const still=(movie,index)=>loadImage(path.join(work,'shots',movie,String(Math.max(0,Math.min(239,index))).padStart(4,'0')+'.jpg'));
const C=createCanvas(W,H),c=C.getContext('2d');c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';
function rect(x,y,w,h,color,r=0){c.fillStyle=color;if(r){c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}else c.fillRect(x,y,w,h)}
function dot(x,y,r,color){c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fillStyle=color;c.fill()}
function text(s,x,y,size,color=white,face=font,align='left',bold=true){
 c.save();c.fillStyle=color;c.textAlign=align;c.textBaseline='middle';c.font=(bold?'bold ':'')+size+'px "'+face+'"';
 if(face===font&&bold){c.strokeStyle=color;c.lineWidth=size*.033;c.lineJoin='round';c.strokeText(s,x,y)}
 c.fillText(s,x,y);c.restore()
}
function fade(x1,y1,x2,y2,amount=.74,cl='4,6,12'){
 let g=c.createLinearGradient(x1,y1,x2,y2);g.addColorStop(0,'rgba('+cl+','+amount+')');g.addColorStop(1,'rgba('+cl+',0)');rect(0,0,W,H,g)
}
function brand(t0){
 let v=ease(0,.42,t0);c.save();c.globalAlpha=v;
 dot(129,106,51,white);c.drawImage(logo,66,43,126,126);text('UncleSnail',202,107,43,white,'Arial');text('视频创作 Skill',461,107,34,white,font,'left',false);c.restore()
}
function title(t,x,y,s,size,color=white,align='left'){
 let u=ease(0,.5,t);if(u<=0)return;c.save();c.globalAlpha=u;c.beginPath();c.rect(0,y-size*.86,W,size*1.56);c.clip();text(s,x,y+(1-u)*size*1.33,size,color,font,align);c.restore()
}
function caption(t,k,line,light=false){
 if(!light)fade(0,H,0,525,.84)
 let ink=light?black:white;let u=ease(0,.44,t)
 rect(104,805,55*u,7,red);text(k,182,810,27,ink,mono,'left',false);
 title(t-.05,100,918,line,83,ink)
}
function wipe(n,end){
 let x=cut(end-4,end+4,n);if(x>0&&x<1){
  c.save();c.transform(1,0,-.16,1,0,0);rect(-730+2860*x,0,586,1080,red);rect(-747+2860*x,0,22,1080,white);c.restore()
 }
}
async function render(n){
 const t=n/24;rect(0,0,W,H,black);c.save();
 if(n<72){
  let k=90+n
  c.drawImage(await still('rush',k),148,-48,2090,1176)
  fade(150,0,1268,0,.99,'16,17,20');fade(0,0,0,700,.38)
  brand(t);title(t,108,473,'让 AI 用代码',126);title(t-.18,102,651,'拍电影',165)
  dot(654,697,20*ease(.59,.83,t),red)
  let w=ease(.55,1.16,t);c.save();c.beginPath();c.rect(110,797,850*w,76);c.clip()
  text('全程不用视频生成模型',114,837,49,white,font,'left',false);c.restore()
 }else if(n<144){
  let a=(n-72)/24, f=n-72;
  const idx=f<19?38+f:f<37?78+f-19:132+f-37;
  c.drawImage(await still('apple',idx),0,0);
  caption(a,'01    /    STORY','咬一口，钻过去。')
 }else if(n<216){
  let a=(n-144)/24,f=n-144;
  const idx=f<18?12+f:f<48?92+f-18:190+f-48;
  c.drawImage(await still('hour',idx),0,0);fade(0,0,855,0,.62)
  caption(a,'02    /    MECHANICS','拆开一秒钟。')
 }else if(n<288){
  const a=(n-216)/24,k=162+(n-216),u=smooth(.73,1.82,a);
  const [im,green]=await Promise.all([still('camera',k),still('mint',k)]);
  const bg='#efe9df';rect(0,0,W,H,bg);
  c.save();c.beginPath();c.roundRect(701,77,1157,926,34);c.clip();
  c.drawImage(im,456,77,1646,926);
  c.save();c.beginPath();c.rect(701,77,1157*u,926);c.clip();c.drawImage(green,456,77,1646,926);c.restore();
  if(u>0&&u<1)rect(699+1157*u,77,5,926,white);c.restore();
  text('03   /   SAME SHOT',93,151,25,black,mono,'left',false)
  title(a,84,351,'运镜不变，',96,black);title(a-.13,84,488,'只改颜色。',96,black)
  rect(93,666,482,127,black,28);dot(161,729,35,u<.5?'#F55012':'#27AAAA');
  text(u<.5?'#F55012':'#27AAAA',225,730,60,white,mono);
  text('body_color',99,858,34,'#5a5753',mono,'left',false)
 }else if(n<360){
  const a=(n-288)/24;c.drawImage(await still('koi',n-288+104),0,0)
  caption(a,'04    /    INK','鱼尾拨动月光。')
 }else if(n<432){
  const a=(n-360)/24
  let cuts=await Promise.all(['tide','glow','train','knot'].map((key,j)=>still(key,[92,10,71,34][j]+n-360)))
  for(let j=0;j<4;j++){
   let x=966*(j%2),y=546*Math.floor(j/2);c.drawImage(cuts[j],x,y,954,536)
  }
  let u=ease(0,.44,a);rect(960-435*u,471,870*u,138,black,69)
  if(u>.94)title(a-.32,960,540,'一套代码工具，九种拍法。',54,white,'center')
 }else if(n<504){
  const a=(n-432)/24,which=['apple','camera','koi','hour','rush','train','tide','knot','glow']
  const cuts=await Promise.all(which.map((key,j)=>still(key,[128,158,57,160,92,71,89,39,15][j]+n-432)))
  for(let j=0;j<9;j++){
   const row=j<5?0:1, col=j<5?j:j-5, width=row?462:367;
   let u=ease(.037*j,.429+.037*j,a),x=24+col*(width+10),y=455+row*299+(1-u)*611
   c.save();c.beginPath();c.roundRect(x,y,width,286,13);c.clip()
   c.drawImage(cuts[j],x+(width-509)/2,y,509,286);c.restore()
  }
  title(a,960,154,'交付成片，也交付源码。',106,white,'center')
  title(a-.21,960,311,'下一版，接着改。',70,'#f95745','center')
 }else{
  const a=(n-504)/24;rect(0,0,W,H,white)
  let u=ease(0,.403,a);
  c.save();c.translate(960,309+(1-u)*91);c.rotate(-.084*Math.sin(a*11)*Math.exp(-a*2));let w=488*(.5+.5*u+.12*Math.sin(a*10)*Math.exp(-2*a));c.drawImage(logo,-w/2,-w/2,w,w);c.restore();
  title(a-.09,960,541,'蜗牛叔叔  UncleSnail',46,black,'center');title(a-.17,960,691,'码上开拍',129,black,'center')
  let ww=ease(.42,.87,a);rect(960-446*ww,820,892*ww,110,red,55);if(ww>.9)text('$woniushushu-unclesnail',960,874,51,white,mono,'center');title(a-.63,960,979,'安装后，在 Codex 输入上方指令',32,'#555252','center')
 }
 for(let b of [72,216,288,432,504])wipe(n,b)
 c.restore();fs.writeFileSync(path.join(folder,String(n).padStart(4,'0')+'.jpg'),C.toBuffer('image/jpeg',97))
}
(async()=>{logo=await loadImage(path.join(__dirname,'../assets/woniushushu.svg'));
if(sample){for(let n of [35,83,108,135,158,175,208,246,276,329,411,479,548])await render(n)}
else for(let n=+lo;n<+hi;n++){await render(n);if(n%48===0)console.log('Title frame',n)}
})().catch(e=>{console.error(e);process.exitCode=1});
