// The last train to the sea. Layers are drawn from scratch at each shutter time.
const {PI,cos,sin,pow,sqrt}=Math;
let paper;
function draw(c,t,W,H,opt={}){
 let seed=763;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const s=(f,a,b)=>f*(b-a)+a,r=(a,b)=>s(rnd(),a,b)
 c.save();c.scale(W/1920,H/1080);let zoom=1.008+.156*(1-cos(t*PI/10))*.5;c.translate(-860*(zoom-1),-490*(zoom-1));c.scale(zoom,zoom)
 function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function oval(x,y,w,h,col,a=0){c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,a,0,2*PI);c.fill()}
 function poly(arr,fill){c.fillStyle=fill;c.beginPath();c.moveTo(arr[0],arr[1]);for(let i=2;i<arr.length;i+=2)c.lineTo(arr[i],arr[i+1]);c.closePath();c.fill()}
 function line(x,y,X,Y,color,sw=1){c.lineWidth=sw;c.strokeStyle=color;c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke()}
 const grad=(y,max,...cols)=>{let g=c.createLinearGradient(0,y,0,max);cols.forEach((col,i)=>g.addColorStop(i/(cols.length-1),col));return g}
 box(0,0,1920,609,grad(0,609,'#206aa1','#49afc5','#89d4d1','#ffdf9b','#ffb767'))
 let sx=1335-t*6
 let gl=c.createRadialGradient(sx,370,80,sx,370,460);gl.addColorStop(0,'#ffffb877');gl.addColorStop(1,'#ffd17a00');box(0,0,1920,604,gl)
 oval(sx,380,126,126,'#fff9c5')
 // Banks of warm cumulus, tinted underbellies and narrow bands of cloud.
 for(let j=0;j<21;j++){
  let x=r(-100,2130)-t*r(4,8),y=r(84,477),h=r(9,31);
  if(j<3){x=[32,366,1946][j]-t*5;y=[346,373,298][j];h=[215,113,169][j]}
  const col=grad(y-h*1.23,y+h*.18,'#fffbeb','#fff3d9','#ffdeb2','#f3b490')
  for(let k=0;k<32;k++){
   let d=r(-1.6,1.6),f=h*(1.22-Math.abs(d)*.58)*r(.39,.92)
   oval(x+d*h*1.41,y-f*.51,f*1.42,f*.71,col)
  }
  oval(x,y,h*3.09,h*.076,col)
  for(let k=0;k<5;k++)oval(x+r(-3*h,3*h),y+r(0,.11*h),r(.25,1.4)*h,h*.02,'#ffe6c8')
 }
 function hill(x,H,peak,base,C,C2){
  let arr=[x-H,base],pts=[]
  for(let j=-100;j<=100;j++){
   let d=j/100,xx=x+H*d,yy=peak+(base-peak)*pow(Math.abs(d),.93)+sin(j*.16)*6+sin(j*.46)*3+r(-2,2);
   arr.push(xx,yy);pts.push([xx,yy])
  }
  arr.push(x+H,base+4);poly(arr,C)
  for(let i=100;i<193;i+=3){let [X,Y]=pts[i];poly([X,Y,X+5,Y,X+r(9,118),base,X-r(4,26),base],C2)}
  if(peak<300){
   let pa=[];for(let j=75;j<=126;j++)pa.push(...pts[j]);
   for(let j=126;j>=75;j--)pa.push(pts[j][0],Math.max(pts[j][1],peak+r(44,75)+Math.abs(j-100)*.85))
   poly(pa,'#ffebd1')
   for(let j=86;j<118;j+=3){let [X,Y]=pts[j];poly([X,Y+4,X+11,Y+7,X+(j-100)*4,peak+r(51,82)],'#ffcdac')}
  }
 }
 hill(612-t*8,667,271,598,'#65749a','#fda48344')
 hill(999-t*11,410,459,606,'#90809b','#ffc38930')
 hill(1920-t*11,460,381,600,'#677593','#ffd5a022')
 box(0,593,1920,487,grad(593,983,'#6bbbc2','#54b8c0','#00829e','#0c556c'))
 for(let j=0;j<1200;j++){
  let y=r(593,1080),x=r(-60,1960),k=(y-580)/400,ph=r(0,9),len=r(8,60)*(.28+k)
  let a=Math.abs(x-sx)<r(4,244)*(k+.55),tone=rnd();
  box(x+13*k*sin(ph+t),y,len*(.87+.18*cos(t*3+ph)),.96+2*k,a?'#ffe8a5bb':tone>.54?'#acede17e':'#03658c59')
 }
 for(let i=0;i<4;i++){
  let x=[540,1652,1080,845][i]-t*(18+i*4), y=[659,649,629,605][i]+sin(t+i*3)*2.1,u=[1,.73,.5,.31][i]
  poly([x,y,x,y-90*u,x-42*u,y-6*u],'#fff6da')
  poly([x+4,y-68*u,x+4,y-6*u,x+25*u,y-6*u],'#ffc17c')
  poly([x-44*u,y,x+32*u,y,x+22*u,y+8*u,x-35*u,y+8*u],'#293c5a')
 }
 for(let a of [[427,225,1],[319,190,.7],[392,279,.69],[1269,172,1.12],[1314,126,.63],[1428,185,.7]]){
  let x=a[0]+102*t,y=a[1]+19*sin(t*1.25+a[1]),k=a[2]
  c.strokeStyle='#233d52';c.lineWidth=4*k;c.lineCap='round';c.beginPath();c.moveTo(x-28*k,y+sin(t*6+x*.001+a[0])*15*k);c.quadraticCurveTo(x-5,y-5,x,y+6*k);c.quadraticCurveTo(x+9,y-8,x+30*k,y+10*sin(6*t+a[0])*k);c.stroke()
 }
 // An arched sea bridge with inset shadows and a riveted handrail.
 let deck=822,cx=t*118
 for(let j=0;j<10;j++){
  let x=j*410-cx-204
  c.beginPath();c.moveTo(x,1130);c.lineTo(x,deck);c.lineTo(x+411,deck);c.lineTo(x+411,1130);c.lineTo(x+375,1130);
  c.bezierCurveTo(x+376,774,x+49,774,x+49,1130);c.closePath();c.fillStyle='#122e44';c.fill()
  c.beginPath();c.moveTo(x,1130);c.lineTo(x,deck+11);c.lineTo(x+411,deck+11);c.lineTo(x+411,1130);c.lineTo(x+391,1130);c.bezierCurveTo(x+392,749,x+19,749,x+19,1130);c.closePath();c.fillStyle='#345267';c.fill()
  box(x+6,868,9,230,'#f3be8355');box(x-39,860,76,14,'#21475a');box(x-35,859,71,4,'#c18b68')
 }
 box(0,804,1920,33,'#172d42');box(0,823,1920,5,'#edaa5c');box(0,835,1920,6,'#102a40')
 for(let x=-cx%23;x<1940;x+=23)box(x,801,15,6,'#925841')
 for(let j=0;j<5;j++){
  let x=768*j-cx-12
  box(x,369,11,452,'#2c4857');box(x-36,373,80,6,'#2b4156');box(x-74,473,126,6,'#2b4156')
  line(x-71,475,x,530,'#273c4d',4)
  for(let offset of [0,63]){
   c.strokeStyle='#244554';c.lineWidth=2;c.beginPath();c.moveTo(x,385+offset);c.quadraticCurveTo(x+384,492+offset,x+768,385+offset);c.stroke()
  }
  line(x,482,x+768,482,'#273d50',3)
 }
 // Three cars, separate wheels, doors, windows, overhead shoes and silhouettes.
 let speed=opt.speed||278,front=38+speed*t+58*sin(t*.46),red=opt.paint||'#db3925'
 for(let k=0;k<3;k++){
  c.save();c.translate(front-704*k,1.48*sin(11*t+k));let x=-685
  box(x-23,660,79,78,'#17283a')
  for(let p of [-582,-97]){
   box(p-56,738,112,42,'#1b3040')
   for(let l of [-31,31]){
    oval(p+l,781,21,21,'#192734');oval(p+l,781,12,12,'#4b4e58')
    line(p+l,781,p+l+11*cos(10*t),781+11*sin(10*t),'#9fa5a4',3)
   }
  }
  box(-658,741,620,20,'#273c50');box(-422,755,156,36,'#304657')
  if(k!=1){
   let z=-519
   line(z,562,z+75,524,'#1b3349',7);line(z+75,524,z+6,483,'#1b3349',6);line(z-43,484,z+60,484,'#16293e',7)
   line(z+14,562,z+87,524,'#132934',2);box(z-36,551,78,15,'#223344')
  }
  for(let x of [-275,-156,-421]){box(x,544,92,21,'#456274');box(x+3,542,88,7,'#f8cf9f');for(let h=0;h<10;h++)box(x+6+h*8,551,4,8,'#192733')}
  c.fillStyle=red;c.beginPath();c.roundRect(x,565,685,182,20);c.fill()
  c.fillStyle='#fff6d9';c.beginPath();c.roundRect(x,557,685,52,[21,21,0,0]);c.fill()
  box(x,603,685,88,'#ffdfae');box(x,703,685,6,'#fff0bd');box(x,728,685,11,'#983234')
  box(x+12,566,650,6,'#fff5d5');box(x+8,575,662,6,'#e9ad83')
  for(let j=0;j<9;j++){
   let p=-664+74*j,door=(j==1||j==7)
   if(door){box(p-5,586,70,144,red);box(p-2,589,64,140,'#ef6234');box(p+29,587,2,142,'#aa3f31')}
   for(let n=0;n<(door?2:1);n++){
    let l=p+32*n, width=door?25:58
    c.fillStyle='#602d2a';c.beginPath();c.roundRect(l-2,602,width+4,74,6);c.fill()
    c.fillStyle=grad(606,675,'#1f425c','#477289','#faad72');c.beginPath();c.roundRect(l,605,width,67,4);c.fill()
    if(!door){
     let a=l+r(16,43)
     if(j%3!==1){oval(a,644,8,10,'#203451');oval(a,665,13,14,'#203451');box(a-14,665,28,6,'#203451')}
     poly([l+6,607,l+23,607,l+10,664,l+1,664],'#ffffff28');box(l+23,605,2,68,'#1a3849')
    }
    box(l,614,width,2,'#fff1c593')
   }
  }
  box(-60,686,60,17,red);box(-28,587,28,77,'#28455b')
  oval(-17,714,10,9,'#77283a');oval(-16,713,7,7,'#fff3a6')
  box(-110,716,30,5,'#ffe6cd')
  if(k==0){let light=c.createRadialGradient(-16,714,1,-16,714,72);light.addColorStop(0,'#ffeca78d');light.addColorStop(1,'#ffdfa400');box(-92,635,160,160,light)}
  c.restore()
 }
 for(let x=-cx%65;x<1940;x+=65) box(x,752,5,63,'#112c43')
 box(0,751,1920,5,'#12374d');box(0,750,1920,2,'#ffb35d')
 // Near bank at a much faster parallax rate.
 for(let i=0;i<148;i++){
  let x=(i*61-t*395)%2912;if(x<0)x+=2912;x-=520
  let h=r(45,152)+64*Math.sin(i*61*Math.PI/1456),y=1094-h
  oval(x,y+54,86,75,['#112e3d','#19545d','#23756d','#0a3845'][i%4],.3*sin(i))
  for(let j=0;j<5;j++){
   let t0=r(-1,1),w=r(6,19),p=x+r(-68,68),q=y+r(-16,135);
   oval(p,q,6,w,j%2?'#338266':'#093444',t0)
   if(i%2==0){let l=p+sin(t*2+i)*7;line(p,q,l,q-w*2,'#56955e',2);oval(l,q-w*2,w*.68,w*.45,j%2?'#f08035':'#ffcf50',t0)}
  }
 }
 if(!paper){
  paper=createCanvas(960,540);let p=paper.getContext('2d'),pa=p.createImageData(960,540)
  for(let i=0;i<pa.data.length;i+=4){let v=r(0,255);pa.data.set([v,v,v,18],i)}p.putImageData(pa,0,0)
 }
 c.globalCompositeOperation='overlay';c.drawImage(paper,0,0,1920,1080);c.restore()
}
