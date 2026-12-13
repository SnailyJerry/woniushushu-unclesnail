// Moon in the pond. Watercolour plus gold leaf, painted procedurally.
// A travelling curvature wave delays the thin fin rays behind each spine.
const {sin,cos,sqrt,pow,max,min,abs,atan2,PI,exp,floor}=Math,T=2*PI;
const cap=v=>min(1,max(0,v)),mix=(a,b,t)=>a+(b-a)*t;
function ramp(a,b,t){const q=cap((t-a)/(b-a));return q*q*(3-2*q)}
let c,water,moon,stock,trees,seed
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function hash(i,j){let k=Math.imul(i,1597334677)^Math.imul(j,3812015801);k=Math.imul(k^(k>>>16),2246822519);return ((k^(k>>>13))>>>0)/4294967296}
function noise(x,y){
 let i=floor(x),j=floor(y),a=ramp(i,i+1,x),b=ramp(j,j+1,y)
 return mix(mix(hash(i,j),hash(i+1,j),a),mix(hash(i,j+1),hash(i+1,j+1),a),b)
}
function ink(x,y){
 let z=0,q=.52;for(let k=0;k<6;k++){
  z+=q*noise(x,y);let u=x;x=1.62*x-1.27*y+4.61;y=1.27*u+1.62*y-56.11;q*=.52
 }return z
}
function shape(v,fill,outline,w=1,closed=true){
 c.beginPath();c.moveTo(...v[0]);for(let j=1;j<v.length;j++)c.lineTo(...v[j]);if(closed)c.closePath();
 if(fill){c.fillStyle=fill;c.fill()}if(outline){c.strokeStyle=outline;c.lineWidth=w;c.stroke()}
}
function line(pts,col,w=1){shape(pts,null,col,w,false)}
function dot(x,y,rx,ry,col,angle=0){c.beginPath();c.ellipse(x,y,max(.01,rx),max(.01,ry),angle,0,T);c.fillStyle=col;c.fill()}
function haze(x,y,r,col,alpha=.5){
 c.save();let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col+'00')
 c.globalAlpha*=alpha;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()
}
function grad(a,b,colors){let v=c.createLinearGradient(...a,...b);colors.forEach((k,i)=>v.addColorStop(i/(colors.length-1),k));return v}
const seq=(n,f)=>Array.from({length:n+1},(_,i)=>f(i/n,i))
function leaf(x,y,s,a,col,dark){
 c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
 let pts=[]
 for(let d=-3;d<=3;d++){
  let q=d*.647,L=48-abs(d)*5.3
  for(let j=0;j<7;j++){
   let u=j/6,v=sin(PI*u),r=5+v*v*L
   pts.push([sin(q+(u-.5)*.616)*r,-cos(q+(u-.5)*.616)*r])
  }
 }
 shape(pts,col)
 if(!dark)for(let j=-3;j<=3;j++){let l=44-abs(j)*5.4;line([[0,0],[sin(j*.647)*l,-cos(j*.647)*l]],'#fac57683',.79)}
 line([[0,1],[-3,18]],dark?col:'#a3411c',1.52)
 c.restore()
}
function branch(x,y,angle,len,width,depth){
 let bend=(rand()-.5)*.49,q=angle+bend
 let endX=x+len*cos(q),endY=y+len*sin(q)
 let nx=sin(q),ny=-cos(q)
 let nodes=seq(8,a=>{
   let k=sin(PI*a)*bend*len*.44+(rand()-.5)*.43*width
   return [mix(x,endX,a)+k*nx,mix(y,endY,a)+k*ny]
 })
 let edge=(a,i)=>[a[0]+nx*width*(1-i*.059),a[1]+ny*width*(1-i*.059)]
 let rim=nodes.map(edge)
 shape([...rim,...nodes.reverse()],'#081b23')
 line(rim,'#e5b76280',max(.58,width*.087))
 if(depth>0){
  branch(endX,endY,q+rand()*.31-.04,len*.78,width*.677,depth-1)
  branch(endX,endY,q-.37-rand()*.863,len*(.45+rand()*.21),width*.52,depth-1)
 }else for(let j=0;j<4;j++){
  let t=T*rand(),r=rand()*48
  leaf(endX+r*cos(t),endY+r*sin(t),.45+rand()*.79,t,['#dc4624','#7d2527','#fa6b2a','#b93524','#661926','#bd2d17'][floor(rand()*6)],false)
 }
}
function prepare(){
 seed=7687
 water=createCanvas(1350,850);c=water.getContext('2d')
 let im=c.createImageData(1350,850)
 for(let y=0,k=0;y<850;y++)for(let x=0;x<1350;x++,k+=4){
   let d=(x-675)**2/540**2+(y-425)**2/335**2;
   let n=ink(x*.0071,y*.0064),q=ink(x*.0126+1.56*n,y*.013+2.69*n)
   let a=.3+max(0,1-d)*.27+.51*n+.54*q;
   let b=(.33+.65*ramp(.51,.83,n))*ramp(.27,.82,q),f=(rand()-.5)*9;
   im.data[k]=2+5*a+12*b+f;im.data[k+1]=9+16*a+69*b+f;im.data[k+2]=19+23*a+62*b+f;im.data[k+3]=255
 }
 c.putImageData(im,0,0)
 stock=createCanvas(1920,1080);c=stock.getContext('2d')
 let g=c.createImageData(1920,1080)
 for(let j=0;j<g.data.length;j+=4){let a=rand()>.5?252:16;g.data[j]=a;g.data[j+1]=a;g.data[j+2]=a;g.data[j+3]=rand()*14}
 c.putImageData(g,0,0)
 moon=createCanvas(888,888);c=moon.getContext('2d')
 im=c.createImageData(888,888)
 for(let y=0,k=0;y<888;y++)for(let x=0;x<888;x++,k+=4){
   let r=sqrt((x-444)**2+(y-444)**2)
   if(r>440)continue;
   let na=ink(x*.012,y*.013),nb=ink(.031*x+na*2.9,.047*y+na*3.4),fleck=rand(),s=.53*na+.3*nb+.29*y/888
   let stamp=sin(.007*x+.011*y)+1.74*na-1.21*nb,F=stamp+fleck*.55
   let shine=ramp(.44,.798,nb)*ramp(.34,.75,na),grain=28*(fleck-.5),u=.75-.53*y/888+.21*sin(stamp*4)
   im.data[k]=218+u*36+28*shine+grain
   im.data[k+1]=145+u*69+55*shine+grain+16*nb
   im.data[k+2]=49+u*91+67*shine+grain+9*na
   im.data[k+3]=255*ramp(0,2,427-r+5.4*sin(.193*y)*sin(.024*y)+14*(nb-.5))*(F<-.66?.4:1)
 }
 c.putImageData(im,0,0)
 c.globalCompositeOperation='source-atop'
 for(let j=0;j<13619;j++){
   const x=rand()*888,y=rand()*888,l=rand()
   dot(x,y,2+l**5*23,.4+rand()*1.21,j%3?'#ffe3a835':'#672a0433',-.022)
 }
 for(let j=0;j<57;j++)dot(rand()*888,rand()*888,rand()*200,.36+rand()**3*3.7,'#1b383c91')
 trees=createCanvas(2280,1340);c=trees.getContext('2d');c.lineJoin='round'
 branch(9,82,.454,252,31,5)
 branch(64,0,1.04,183,18,4)
 c.save();c.translate(2280,1340);c.rotate(PI);branch(24,121,.479,239,27,5);branch(18,59,1.02,177,28,4);c.restore()
}
// Curve-following coordinates. Sample equal arc lengths to keep the body from stretching.
function spine(t,id,opt){
 const phase=(opt.orbit??.508)*t+.827+id*PI+.084*sin(t*1.77+id*.54)
 const L=id?361:383,arr=[]
 const R=390+46*cos(2*phase-.6)+27*sin(1.48*t+id)
 let xx=R*1.17*cos(phase),yy=R*.895*sin(phase)
 const dr=-92*sin(2*phase-.6)+27*cos(1.48*t+id)
 let heading=atan2(-.895*(R*cos(phase)+dr*sin(phase)),1.17*(R*sin(phase)-dr*cos(phase)))
 for(let j=0;j<=225;j++){
   let u=j/120
   // Integrate a tangent rather than displacing independent points. Arc length is fixed.
   let a=heading-u*(.814+.126*cos(2*phase))+
     (.092+.347*ramp(.035,1.404,u))*sin(5.497*u-3.51*t+id*1.29)
   arr.push([xx,yy]);xx+=L/120*cos(a);yy+=L/120*sin(a)
 }
 function mid(u){
  let a=max(0,min(223.99,u*120)),j=floor(a),v=a-j
  return [mix(arr[j][0],arr[j+1][0],v),mix(arr[j][1],arr[j+1][1],v)]
 }
 function P(u,v=0){
   let a=mid(u-.009),b=mid(u+.009),d=mid(u),dx=b[0]-a[0],dy=b[1]-a[1],l=max(.001,sqrt(dx*dx+dy*dy))
   return [d[0]-dy*v/l,d[1]+dx*v/l]
 }
 const thick=u=>L*(.186*pow(max(0,sin(PI*pow(max(0,u),.577))),.58)*(.996-.477*u)+.021*ramp(.68,.98,u))
 return {P,thick,L,head:arr[0]}
}
function fish(t,id,opt){
 const {P,thick,L,head}=spine(t,id,opt)
 let body=[...seq(126,u=>P(u,thick(u))),...seq(126,u=>P(1-u,-thick(1-u)))]
 const ivory=id===0,metal='#e7bd71',lineColor=ivory?'#674430':'#641e14'
 const fin=(point,count=41,tail=false)=>{
   let edge=[...seq(30,u=>point(u,0)),...seq(44,v=>point(1,v)),...seq(30,u=>point(1-u,1))]
   shape(edge,grad(point(0,.4),point(.96,.6),ivory?['#e5945ad1','#eed7abcb','#f1ecd78c','#ded8b528']:['#861408dc','#ec3511d9','#ff732dbd','#ffc66815']),'#feda967a',1)
   for(let i=0;i<=count;i++){
    let v=i/count,pts=seq(25,u=>point(u,v))
    line(pts,i%6===0?'#ffe6aadb':ivory?'#ffe9c397':'#ffc470a1',i%6===0?1.28:.645)
    if(i%5===0)line(seq(11,u=>point(.53+u*.465,v+.011*u)),'#ffe2a3a0',.6)
   }
 }
 // Bifurcated tail and the two paired fans. Each ray has a distinct length and phase.
 for(let side of [-1,1]){
   fin((u,v)=>{
     const k=1.01-.291*v**1.5+.031*sin(v*66+1)
     const w=u*k
     return P(.885+w*.737,side*((v+.024)*thick(.916)*(1-u)+w**1.28*(19+98*v)+sin(4.447*t-5.339*w+id)*w*15)+24*u*sin(3*u+v*1.49-t*3.81))
   },40,true)
   for(let j of [0,1]){
     const p=j?.639:.284,f=j?.517:1,swim=1+.26*sin(t*4.45+j*1.033+id+.38*side)
     fin((u,v)=>P(p+(.035+v*.084)*f+(.190-.103*cos(PI*v))*u*f+.021*sin(4*t+u*2)*u,
       side*(thick(p)*.566+f*u*(51+55*sin(PI*(.088+.856*v))+.29*sin(v*30))*swim*(1-.244*v))),j?15:33)
   }
 }
 shape(body,grad(P(.24,-66),P(.24,66),ivory?['#ba8b69','#ebdfc8','#fff8e6','#efe8dc','#c5ab87']:['#7b110f','#d22a0c','#ff5a12','#ec300b','#861710']),metal,1.6)
 c.save();c.clip()
 // Marbled, irregular islands of pigment. Seeded in skin space.
 seed=16304+id*13
 const marks=ivory?[[.139,.14,.113,.74,'#e22809'],[.359,-.8,.124,.854,'#ef300c'],[.455,-.17,.092,.67,'#f03e09'],[.573,.819,.109,.805,'#de2308'],[.749,-.19,.115,.769,'#db2909'],[.72,-.963,.065,.641,'#192124'],[.543,-.551,.059,.31,'#151f27'],[.302,.65,.046,.196,'#201e16']]:
 [[.186,-.964,.22,.517,'#ffdeb0'],[.391,.661,.15,.83,'#fef1d0'],[.474,-.001,.075,.651,'#fcebc4'],[.78,-.793,.096,.948,'#ffeece'],[.278,-.404,.04,.271,'#551508'],[.677,.378,.028,.37,'#501507']]
 for(let [u,v,ru,rv,h] of marks){
   let pts=seq(86,a=>{
    let r=1+.133*sin(a*28+u*16)+.09*sin(a*48+v*7)+.11*rand()
    const p=cap(u+r*ru*cos(T*a));return P(p,(v+rv*r*sin(T*a))*thick(p))
   })
   shape(pts,h)
 }
 // Overlapping crescent scales catch a moving highlight along the back.
 for(let j=0;j<27;j++){
   let u=.284+.026*j
   for(let h=-6;h<=6;h++){
    let v=(h+(j%2)*.5)*.157,w=thick(u)
    let pts=seq(9,a=>P(u+.018*cos((a-.5)*PI),(v+.097*(a*2-1))*w))
    let light=.18+.32*rand()+.34*exp(-((v-.464*sin(2.3*t+u*4))**2)*15)
    c.globalAlpha=light
    shape(pts,'#ffe9bf2b','#7b350c8f',1.37,false);line(pts,'#ffd782',.75)
    if(rand()>.91)dot(...pts[4],2.2,1.1,'#fffbd0')
   }
 }
 c.globalAlpha=1
 for(let k=0;k<1343;k++){
   let u=rand(),v=rand()*2-1
   dot(...P(u,v*thick(u)),rand()*1.37,rand()*1.114,rand()>.52?'#ffe1a369':'#6423043e')
 }
 line(seq(55,u=>P(.171+.721*u,-thick(.171+.721*u)*(.133+.086*sin(7*u)))),'#fff7b23f',6.7)
 c.restore()
 for(let side of [-1,1]){
   line(seq(18,u=>P(.242+.037*sin(u*PI),side*thick(.253)*(.249+u*.73))),lineColor+'bf',2.2)
   line(seq(19,u=>P(.235+.036*sin(u*PI),side*thick(.25)*(.249+u*.709))),'#ffdda8e6',1.59)
   let eye=P(.118,.932*side*thick(.118))
   dot(...eye,12,12,lineColor);dot(...eye,10.1,10.1,'#eda73b');dot(...eye,7.7,8.2,'#171017')
   dot(eye[0]-2.7,eye[1]-2.9,2.4,2.4,'#fffddd')
   dot(...P(.041,side*thick(.041)*.462),2.754,2.71,'#6f3917')
   line(seq(25,u=>P(.019+.134*u**1.69,side*(12+u*(47+14*sin(t*3.12))+11*sin(PI*u)))),'#ffc782d9',2.04)
 }
 fin((u,v)=>P(.35+.419*v+.113*u*(.497+sin(PI*v)),(7+19*sin(PI*v))*u*sin(v*5.189+t*4.41)),26)
 line(seq(15,u=>P(.018+.014*sin(u*PI),(u-.5)*34)),'#53280cad',1.8)
}
function ripples(x,y,r,a,ratio=1){
 c.save();c.translate(x,y);c.scale(1,ratio);c.globalAlpha=cap(a)
 for(let j=0;j<3;j++){
  const R=r+j*(7+j)
  for(let i=0;i<5;i++){
   let s=i*1.26+.32*sin(R*.02+i),d=.46+.78*hash(j,i)
   let pts=seq(37,t=>{let p=s+d*t,k=R+.943*cos(7*p+j)+.637*sin(18*p);return [cos(p)*k,sin(p)*k]})
   line(pts,j%2?'#6bcec270':'#ffdb93b8',j===0?1.88:.91)
  }
 }
 c.restore()
}
function draw(ctx,t,W,H,opt={}){
 if(!stock)prepare();c=ctx;c.lineJoin='round';c.lineCap='round'
 let intro=1-ramp(.23,3.77,t),middle=ramp(4.47,6.69,t)*(1-ramp(6.87,9.71,t))
 let zoom=(opt.zoom??1)*(1+.108*intro+.141*middle+.032*sin(t*.713))
 let [hx,hy]=spine(t,0,opt).head
 c.save();c.scale(W/1920,H/1080)
 c.translate(960,540);c.scale(zoom,zoom);c.translate(-hx*(.176*intro+.241*middle),-hy*(.398*intro+.366*middle));c.rotate(-.146+.186*t/10)
 c.drawImage(water,-1530,-952,3060,1904)
 haze(6,6,590,'#bda14b',.162)
 // Tattered edges of metallic pigment and independently moving reflected strips.
 for(let i=0;i<888;i+=3){
   let q=i/888,y=(q-.5)*569
   let w=570+sin(61*q+t*3.718)*sin(q*PI)*9+sin(i*1.931+t*2)*4
   c.drawImage(moon,0,i,888,3,-w/2+2.14*sin(q*68+t*3.1)+.66*sin(i*.34+t*4),y,w,2.77)
 }
 for(let i=0;i<4;i++)ripples(0,0,287+i*83+16*sin(t*1.743-i*.55),.52-i*.086,.983)
 seed=73
 for(let j=0;j<1262;j++){
   const r=241+764*rand()**1.394,a=rand()*T+t*(.026+.024*rand()),x=r*cos(a),y=r*sin(a),s=rand()
   dot(x+7*cos(t*1.542+j),y,s**6*15+1.2,s**6*2.02+.61,['#fac46a9c','#fae2aa59','#b4a35d79'][j%3],-.118+.101*sin(j))
 }
 // Small three-dimensional wakes offset from the head. Shadows precede the fins.
 for(let id=0;id<2;id++){
  const {P,thick,head}=spine(t,id,opt)
  c.save();c.translate(18,31)
  for(let i=0;i<13;i++)line(seq(29,u=>P(u*1.247,0)),'#01101912',59+i*7)
  c.restore()
  for(let side of [-1,1])for(let j=0;j<3;j++){
   let pts=seq(68,u=>P(.018+u*.877,side*(thick(.018+u*.877)+(32+j*17+71*u)*sqrt(u)+5*sin(8*u-2*t))))
   line(pts,j?'#e1c58a52':'#e7edc781',j?.87:1.33)
  }
 }
 fish(t,1,opt);fish(t,0,opt)
 for(let i=0;i<6;i++){
   let dt=t-[.252,1.94,3.709,5.347,6.427,7.871][i]
   if(dt>0&&dt<2.43){
    let p=spine(t-dt,i%2,opt).head
    ripples(...p,10+dt*106,(1-ramp(0,2.423,dt))*.78)
   }
 }
 seed=778
 for(let i=0;i<27;i++){
   let a=T*rand()+t*.071,r=557+rand()*593,x=r*cos(a),y=r*sin(a),s=.199+rand()*.54
   leaf(x,y,s,rand()*6+t*.291,['#be2d10','#da5c14','#ef5222'][i%3])
 }
 // A single maple leaf reaches the ivory fish at 6.427 s and is pushed out of the bow wave.
 let meet=spine(6.427,0,opt).head,dt=t-6.427,s=ramp(0,.679,dt)
 let p=[meet[0]+12*dt+134*s,meet[1]-14*dt-53*s]
 leaf(p[0],p[1],.688,.77*sin(t*.647)+s*2.74,'#e2330b')
 if(dt>0&&dt<1.2){for(let j=0;j<21;j++){let a=j*2.399,r=(58+17*(j%4))*dt**.68;dot(meet[0]+cos(a)*r,meet[1]+sin(a)*r,2.85*(1-dt/1.2),1.9,'#ffeabb')}}
 c.restore()
 c.save();c.scale(W/1920,H/1080)
 c.drawImage(trees,-416+16*cos(.573*t),-273+13*sin(.944*t),2750,1622)
 c.drawImage(stock,0,0)
 let vg=c.createRadialGradient(960,540,442,960,540,1118)
 vg.addColorStop(0,'#07101b00');vg.addColorStop(.76,'#030e1951');vg.addColorStop(1,'#020919b1')
 c.fillStyle=vg;c.fillRect(0,0,1920,1080);c.restore()
}
