// Afterburn / procedural highway. Camera space +Z faces forward, +Y points up.
// The tunnel panels, markers, vehicle and rails all share the same perspective.
const {sin,cos,PI,abs,sqrt,pow,exp,min,max,floor}=Math,TAU=2*PI;
function seed(a){let n=Math.imul(a^183486711,123817481);n=Math.imul(n^(n>>>15),2246822507);return ((n^(n>>>11))>>>0)/4294967296}
const sat=a=>min(1,max(0,a)),ramp=(a,b,x)=>{let u=sat((x-a)/(b-a));return u*u*(3-2*u)};
const W=1920,H=1080;
let c,buf,scenery,glow,grain;
function poly(p,col,edge=0){
 c.fillStyle=col;c.beginPath();c.moveTo(...p[0]);for(let i=1;i<p.length;i++)c.lineTo(...p[i]);c.closePath();c.fill();
 if(edge){c.strokeStyle=col;c.lineWidth=edge;c.stroke()}
}
function line(p,col,w){c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(...p[0]);for(let i=1;i<p.length;i++)c.lineTo(...p[i]);c.stroke()}
function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function oval(x,y,w,h,col,ang=0){c.beginPath();c.ellipse(x,y,Math.max(.005,w),Math.max(.005,h),ang,0,TAU);c.fillStyle=col;c.fill()}
function grad(x,y,a,b,colors){let g=c.createLinearGradient(x,y,a,b);colors.forEach((co,i)=>g.addColorStop(i/(colors.length-1),co));return g}
function halo(x,y,w,h,col,v=1){
 c.save();c.translate(x,y);c.scale(w,h);c.globalAlpha*=v;let g=c.createRadialGradient(0,0,0,0,0,1);
 g.addColorStop(0,col);g.addColorStop(.32,col+'6a');g.addColorStop(1,col+'00');rect(-1,-1,2,2,g);c.restore()
}
function neon(p,col,inner,w,g=1){
 c.save();c.globalCompositeOperation='lighter';let a=c.globalAlpha;
 c.globalAlpha=a*.073*g;line(p,col,w*6);c.globalAlpha=a*.21*g;line(p,col,w*2.9);
 c.globalAlpha=a*.72;line(p,col,w*1.35);c.globalAlpha=a;line(p,inner,w*.57);c.restore()
}
function sky(){
 scenery=createCanvas(3000,1430);c=scenery.getContext('2d')
 rect(0,0,3000,1400,grad(0,0,0,957,['#040819','#141036','#4d2055','#d73764','#ff8e44','#ffd390']));
 for(let j=0;j<630;j++){let x=seed(j*73)*3000,y=seed(j*67)*715;rect(x,y,1+j%2,1+j%2,'#ade8ff99')}
 for(let i=0;i<310;i++){
  let x=seed(i+5300)*3000,y=615+seed(i+6027)*288;
  oval(x,y,seed(i+938)*112,seed(i+378)*4.3,'#44114021',-.016)
 }
 halo(1500,823,659,479,'#ff7d31',.8);halo(1500,780,342,332,'#ffd688',.62)
 c.save();c.beginPath();c.arc(1500,837,206,0,TAU);c.clip();
 rect(1260,608,490,427,grad(0,636,0,980,['#fffbe3','#ffeeac','#ffab61','#ff6739']));
 for(let j=0;j<10;j++)rect(1240,788+j*18.8,490,1.1+j*.95,'#d9394199');c.restore()
 for(let layer=0;layer<4;layer++){
  let last=0;
  for(let i=0;i<310;i++){
   let id=layer*8192+i*13,w=8+seed(id+8)*(33+layer*16),x=last;
   last+=w+seed(id+2)*4;if(x>3000)break;
   let h=(66+seed(id+3)**2*(519-layer*65))*(.07+.93*ramp(54,403,abs(x-1500)))+layer*3
   let y=965-h,B=['#cc5052','#963658','#482053','#160f36'][layer],D=['#bb4145','#6c2a54','#2e1845','#0c0d25'][layer]
   rect(x,y,w,h+200,B);rect(x+w*.58,y,w*.42,h+200,D);
   if(seed(id+55)>.55){rect(x+w*.13,y-18,w*.63,18,B);rect(x+w*.4,y-45,2,40,B);oval(x+w*.4+1,y-44,1.9,1.9,'#ff7f5a')}
   if(layer>0){
    if(seed(id-8)>.66)rect(x+w*.06,y+3,2,h*.72,seed(id+83)<.5?'#fa3957':'#53cbf4')
    for(let row=0;row<h/10;row++)for(let col=0;col<w/8-1;col++)
     if(seed(id*222+row*3867+col)>.67)rect(x+4+col*8,y+6+row*10,4,2,seed(id+row)>.44?'#ffb668aa':'#47bcf27d')
   }
   if(layer===3&&w>43&&h>121){rect(x+w*.66,y+16,w*.21,h*.58,'#0a172d');for(let q=0;q<7;q++)rect(x+w*.713,y+23+10*q,w*.09,6,'#ef3b85')}
  }
 }
 for(let side of [-1,1]){
  let x=1500+side*338,y=434;
  poly([[x-54,964],[x-38,y+64],[x+19,y],[x+44,964]],'#181337')
  poly([[x+19,y],[x+40,y+45],[x+62,962],[x+39,962]],'#461a42')
  for(let j=0;j<73;j++)rect(x-31-j*.028,y+92+j*6.3,49+j*.16,1.33,j%3?'#84456b':'#f37372')
  neon([[x-41,y+64],[x+19,y],[x+39,y+44]],'#ff276c','#ffaeb8',3)
  line([[x+9,y+12],[x+9,y-78]],'#2a1744',3);oval(x+9,y-78,4,4,'#ff283d')
  for(let k=0;k<3;k++)rect(x+24+k*5,y+55+k*37,1.87,335,'#ff4668')
 }
 for(let k=0;k<6;k++){
  let points=[]
  for(let j=0;j<=55;j++){let x=3000*j/55;points.push([x,880+k*4-261*((x-1500)/1420)**2])}
  line(points,k==4?'#ff5279':'#22133c',k===0?11:2)
 }
 halo(1500,923,487,124,'#ff5430',.61)
 grain=createCanvas(W,H);c=grain.getContext('2d')
 for(let j=1;j<33000;j++){
  let x=seed(j*7)*W,y=seed(j*13)*H
  rect(x,y,.54+seed(j*37)*5,.62+seed(j*19),j%2?'#9582d940':'#00022954')
 }
}
function render(t,opt){
 const shift=opt.lane??1;
 const surge=ramp(1.23,3.04,t),exit=ramp(4.531,5.941,t);
 const z0=24*t+19*max(0,t-1.55)**1.14,finish=24*5.6+19*4.05**1.14;
 const lane=shift*(.68*sin(t*1.37)+1.19*sin(t*2.13-.55)*(.14+.81*surge))*(1-.73*ramp(7.25,10,t))
 const camera=lane*.76+.42*sin(2.2*t)+.355*cos(t*3.8);
 let fx=963+121*sin(t*1.097)+39*sin(2*t),fy=468+29*sin(1.84*t)+36*surge-22*exit
 const h=1.052+.629*surge+.174*sin(t*2.42)+.416*exit,focus=998+82*sin(t*1.31)+111*(1-surge)
 const yaw=.019*sin(4.3*t)+.065*sin(2.185*t)*surge
 const distance=3.901+1.644*ramp(0,1.219,t)+2.136*surge-1.731*ramp(4.526,5.561,t)+2.34*exit+2.522*ramp(7.912,10,t)+.163*sin(t*3.9)
 const P=(x,y,z)=>[fx+focus*(x-camera)/max(.28,z),fy+(h-y)*focus/max(.28,z)];
 const cameraRoll=.028*sin(t*1.54)+.052*sin(t*2.041)*surge*(1-.7*exit)
 c.save();c.translate(W/2,H/2);c.rotate(cameraRoll);c.translate(-W/2,-H/2);
 rect(-180,-180,2300,1450,'#08091c');c.drawImage(scenery,fx-1500,fy-949)
 let d=finish-z0
 // Darken the portal when still deep inside the covered roadway.
 if(d>4){
   c.save();let w=min(2300,focus*7/d),Y=fy+h*focus/d;rect(-150,-130,2290,fy+150,'#090923')
   c.beginPath();c.rect(fx-w-camera*focus/d,Y-w*.944,2*w,w*.944);c.clip();c.drawImage(scenery,fx-1500,fy-949);c.restore()
 }
 rect(-180,fy-1,W+360,H,grad(0,fy,0,1165,['#402048','#191732','#0f1122','#080a1c']))
 // Track reflections grow and stretch toward the lens.
 c.save();c.beginPath();c.rect(-200,fy+1,2340,840);c.clip();c.translate(0,fy);c.scale(1,-.94);c.globalAlpha=.245*exit;c.drawImage(scenery,fx-1500,-949);c.restore()
 if(exit>0){c.save();c.globalAlpha=exit;rect(-150,fy,2280,802,grad(0,fy,0,fy+700,['#160b2100','#1b10263a','#14132988']));c.restore()}
 c.save();c.globalAlpha=.7;c.drawImage(grain,0,0);c.restore()
 let stop=max(.29,d)
 for(const side of [-1,1]){
  let cyan=side<0,base=cyan?'#00d6fb':'#ff135b',core=cyan?'#b9ffff':'#ffe0ea'
  const Q=(x,y,z)=>P(x*side,y,z)
  for(let R of [2,5.5,6.1]){
   let bias=R<3?.044:.069;
   poly([Q(R,0,1.27),Q(R,0,130),Q(R+bias,0,130),Q(R+bias,0,1.27)],R<=5?'#8883ae33':'#c9d1f7ae')
  }
  for(let j=0;j<5;j++){
   let R=1.61+j*.343
   poly([Q(R,0,1.3),Q(R,0,76),Q(R+.28,0,76),Q(R+.28,0,1.3)],j===2?'#0f142791':'#0908202b')
  }
  for(let j=-1;j<15;j++){
   let z=j*8+8-z0%8; if(z<-.3)continue
   poly([Q(1.93,.006,z),Q(1.93,.006,z+3.88),Q(2.052,.006,z+3.88),Q(2.052,.006,z)],'#c9d0f2a4')
  }
  // Elevated viaduct with alternating signal lights. The street continues behind the tunnel.
  for(let j=24;j>=-1;j--){
    let z=5.68*j+5.68-z0%5.68
    if(z+5.68<stop)continue;
    let l=max(stop,z),r=z+5.68
    poly([Q(6,0,l),Q(6,.97,l),Q(6,.97,r),Q(6,0,r)],'#110e29',1)
    poly([Q(6,.84,l),Q(6,.84,r),Q(6,.91,r),Q(6,.91,l)],'#f07970')
    poly([Q(6,.376,l),Q(6,.376,r),Q(6,.398,r),Q(6,.398,l)],'#564665')
    if((floor(z0/5.68)+j)%3==0&&l>stop){
     let v=focus/l
     line([Q(6,.84,l),Q(6,5.37,l),Q(5.61,6.15,l),Q(4.53,6.15,l)],'#110d26',v*.093)
     neon([Q(5.47,6.07,l),Q(4.52,6.07,l)],'#ff633e','#fff7cf',v*.071)
     let [x,y]=Q(4.84,6.07,l);halo(x,y,v*1.53,v*.66,'#ffbe73',.4)
    }
  }
  if(d>.3){
    // Emitters mirrored into rough tarmac. Reflections are intentionally broken by the wash.
    for(let j=0;j<46;j++){
     let a=2.41+seed(j+3)*4,b=a+.084+seed(j+58)*.59
     let z=1.2+seed(j+113)*4.62+sin(t*5.17+j)*.24
     if(z>d)continue;
     let v=min(z+(d-z)*.63,83)
     let G=grad(0,fy,0,1154,[base+'01',base+'38',base+'04'])
     c.save();c.globalAlpha=.27
     poly([Q(a,0,z),Q(b,0,z),Q(6.5,0,v),Q(6.01,0,v)],G);c.restore()
    }
    const section=[[6.5,0],[6.5,3.31],[4.65,5.65],[2.57,6.355],[-.007,6.355]]
    const Qp=(i,z)=>Q(...section[i],z)
    for(let j=0;j<4;j++){
     poly([Qp(j,.64),Qp(j+1,.64),Qp(j+1,d),Qp(j,d)],['#121326','#0e122a','#13152c','#09091d'][j],1)
     for(let f of [.05,.22,.25,.51,.93]){
      const a=section[j],b=section[j+1],x=a[0]+(b[0]-a[0])*f,y=a[1]+(b[1]-a[1])*f
      line([Q(x,y,1),Q(x,y,d)],f===.25?'#44587c':'#040916',f===.51?6:1.3)
     }
    }
    for(let k=0;k<2;k++){
     const x=k===0?6.37:1.72,y=k===0?.624:6.14
     neon([Q(x,y,.91),Q(x,y,d)],base,core,k===0?6:4)
    }
    for(let j=24;j>=0;j--){
     const z=7.18*j+7.18-z0%7.18;
     if(z>d||z<1.05)continue
     const id=floor(z0/7.18)+j,scale=focus/z
     const rib=[[6.42,0],[6.42,3.13],[4.62,5.49],[2.62,6.2],[-.006,6.2]]
     for(let k=0;k<4;k++)poly([Q(...rib[k],z),Q(...rib[k+1],z),Q(...section[k+1],z+.52),Q(...section[k],z+.52)],k%2?'#070a1d':'#0a0d21',1)
     line(rib.map(a=>Q(...a,z)),'#363452',scale*.045)
     if(id%4!==2){
      let p=[Q(6.275,.09,z),Q(6.275,3.115,z),Q(4.486,5.364,z)]
      neon(p,base,core,scale*(id%4===0?.135:.066))
      let [x,y]=p[1];halo(x,y,1.33*scale,2.4*scale,base,.43)
      neon([Q(4.049,5.47,z),Q(2.557,6.003,z),Q(.93,6.003,z)],id%4?base:'#e7d9ff',core,.0531*scale)
      line([Q(.63,6.006,z),Q(.352,6.006,z)],'#a3e4fb',.062*scale)
     }
     if(id%4===2&&z<64){
      const ad=Q(6.18,1.23,z)
      for(let f=0;f<4;f++){
       let a=z+.44+1.28*f;
       if(a>d)break
       neon([Q(6.24,2.73,a),Q(6.24,1.958,a+.889),Q(6.24,1.16,a)],'#ff6229','#ffe69d',scale*.058)
      }
     }
     let ref=Q(6.04,.106,z),bot=Q(5.84,-2.493,z)
     halo(ref[0],ref[1],scale*1.4,scale*.63,base,.51)
     line([ref,bot],base+'32',.231*scale)
    }
    const railPoints=[[6.128,0],[6.128,3.045],[4.407,5.219],[2.564,5.986],[.001,5.986]]
    neon(railPoints.map(p=>Q(...p,d)),'#ff7031','#fff1c4',focus*.121/d)
  }
 }
 if(d>0&&d<155){
  let w=focus*6.43/max(.96,d),u=ramp(172,8,d)
  halo(fx,fy-1,min(1684,w*1.863),min(752,w), '#ff7843',.629*u)
  halo(fx,fy,min(900,w*1.4),min(431,w*.446),'#fff7cc',.494*u)
 }
 if(exit>0){
   halo(fx,fy-39,747,343,'#ff6946',.32*exit);halo(fx,fy+91,466,247,'#ff4e36',.27*exit)
   for(let j=0;j<1364;j++){
    let y=fy+seed(j*350+7)*642,dx=(y-fy)*.87
    let x=fx+(seed(j*9)-.5)*3.612*dx
    rect(x,y,2+seed(j*63)*22,seed(j+3)*1.83,'#ff926428')
   }
 }
 // Stretched road flecks and tyre slip.
 for(let j=0;j<1110;j++){
   let x=seed(j*97)*12.1-6.05,z=.4+(seed(j*1061)*33+33-z0%33)%33;
   line([P(x,0,z),P(x,.002,z+.18+seed(j*46)*.414)],j%6?'#91bbfc17':'#030817aa',max(.33,5.28/z))
 }
 const rearOffset=lane+.343*sin(4.35*t)*surge
 const A=(x,y,z)=>P(rearOffset+x*cos(yaw)+z*sin(yaw),y+.015*sin(19.4*t),distance+z*cos(yaw)-x*sin(yaw))
 const U=focus/distance,[xx,yy]=A(0,0,0),power=1.21*ramp(1.022,1.412,t)*(1-ramp(2.832,4.491,t))+.85*ramp(4.537,5.157,t)*(1-ramp(5.723,6.828,t))+.91*ramp(7.83,8.313,t)
 // Grounding and red tail-light trails.
 halo(xx,yy,U*1.91,U*.36,'#00010f',.95)
 oval(xx,yy-.038*U,1.13*U,.14*U,'#030516d1')
 for(let side of [-1,1]){
   let a=.836*side
   halo(xx+a*U,yy+.24*U,U*.43,U*1.66,'#fc123d',.45)
   for(let j=0;j<164;j++){
    let z=seed(j*303)*3.64
    let x=side*(.789+(seed(j*91)-.5)*.45)
    line([A(x,0,-z),A(x,0,-z-.23+seed(j+6)*.061)],j%6?'#ff17582b':'#ff65413b',.4+seed(j+7)*2)
   }
 }
 // Section-built body mesh and canopy, painted from front to back.
 const body=opt.body||'#10305d'
 let flash=.6+.28*sin(z0*.88)+.11*sin(5*t)
 for(let side of [-1,1]){
  for(let z of [2.81,.323]){
    let x=side*1.01;let p=A(x,.349,z),sc=focus/(distance+z)
    oval(...p,.239*sc,.359*sc,'#060a13')
    for(let h of [-.091,.104])line([A(x+h,.017,z),A(x+h,.49,z)],'#161827',.029*sc)
  }
 }
 let sections=[[3.64,.947,.51,.693,.61],[3.03,1.083,.661,.732,.82],[2.124,1.098,.71,.657,1.212],[1.52,1.104,.746,.719,1.238],[.97,1.117,.778,.789,1.087],[.329,1.165,.796,.884,.886],[.015,1.155,.783,.824,.846]]
 let row=([z,w,h,k,H])=>[[-w,.28,z],[-w,h-.125,z],[-w*.917,h,z],[-k,h+.046,z],[-k*.853,H,z],[0,H+.026,z],[k*.853,H,z],[k,h+.046,z],[w*.917,h,z],[w,h-.125,z],[w,.28,z]]
 for(let j=0;j<sections.length-1;j++){
  let v=row(sections[j]),a=row(sections[j+1])
  let palette=['#111629',exit>.6?'#ad4550':'#007493','#2b8a9e','#222940','#25628d','#3a3969','#4f234f','#9e265d','#ed3963','#121024']
  if(j===3||j===4){palette[4]=palette[5]='#071a31';palette[3]='#11aac0';palette[6]='#a52554'}
  if(j===5){palette[4]=palette[5]=body;palette[2]='#66d1fd';palette[7]='#ec4873'}
  for(let i=0;i<10;i++)poly([v[i],v[i+1],a[i+1],a[i]].map(q=>A(...q)),palette[i],1.4)
 }
 for(let side of [-1,1]){
   line([A(.631*side,1.23,1.54),A(.74*side,.898,.37)],side<0?'#7cfdff':'#ff6095',.024*U)
   let p=A(1.107*side,.94,1.64);
   line([A(.924*side,.75,1.67),p],body,.055*U);oval(...p,.111*U,.044*U,body)
   line([A(1.028*side,.97,1.65),A(1.179*side,.968,1.67)],side<0?'#63f5ff':'#ff7095',U*.018)
 }
 for(let i=0;i<6;i++){
  let k=i/6,h=1.194-k*.312,z=1.393-k*1.008,L=.586+k*.115;
  line([A(-L,h,z),A(0,h+.018,z),A(L,h,z)],'#050a18',U*.033)
  line([A(-L,h+.016,z),A(0,h+.033,z),A(L,h+.016,z)],exit>.31?'#d98676':'#1e557d',U*.009)
 }
 function rear(points,col,z=0){poly(points.map(([x,y])=>A(x,y,z)),col,.66)}
 rear([[-1.158,.712],[-.959,.848],[0,.879],[.959,.848],[1.158,.712],[1.073,.186],[.83,.12],[-.83,.12],[-1.073,.186]],grad(xx-U,yy,xx+U,yy,['#198fae',body,'#0e122a','#301536','#9f285a']))
 rear([[-1.106,.666],[-.975,.777],[.975,.777],[1.106,.666],[.978,.494],[-.978,.494]],'#050615',-.012)
 rear([[-1.051,.329],[-.82,.404],[-.503,.388],[-.42,.309],[.42,.309],[.503,.388],[.82,.404],[1.051,.329],[.926,.116],[-.926,.116]],'#070819',-.042)
 for(let side of [-1,1]){
   let L=(a,b)=>A(side*a,b,-.082)
   neon([L(.104,.687),L(.884,.687),L(.998,.644),L(.923,.548),L(.487,.548)],'#fc0016','#ffe0ae',U*.041)
   line([L(.194,.638),L(.858,.638)],'#f62842',.011*U)
   for(let i=0;i<17;i++)line([L(.198+i*.038,.68),L(.212+i*.038,.616)],'#ff70565c',U*.013)
   line([L(.963,.42),L(1.07,.454),L(1.114,.627)],side<0?'#00dcff':'#f5177e',.009*U)
   for(let i=0;i<3;i++)line([L(.18+.113*i,.233),L(.212+.118*i,.096)],'#4c4361',U*.023)
   line([A(.697*side,.85,.14),A(.757*side,1.005,.126)],'#060818',U*.038)
   for(let q=0;q<8;q++){
    const d=.937+.014*q;line([L(d,.461),L(d+.013,.421)],'#080c22',.009*U)
   }
   for(let q=0;q<6;q++)line([L(.29+q*.033,.485),L(.31+q*.033,.409)],'#08091d',.016*U)
   let [x,y]=L(.689,.274)
   oval(x,y,U*.157,U*.096,'#4f5370');oval(x,y,U*.148,U*.078,'#030516')
   if(power>.045){
     halo(x,y,U*.58*power,U*.33,'#1b98ff',.88);oval(x,y,U*.117,U*.053,'#77efff')
     c.save();c.globalCompositeOperation='lighter';
     for(let j=0;j<29;j++){
       let len=power*(1.246+.223*sin(t*41)+.45*seed(j+6)),e=(seed(j+9)-.5),origin=[x+U*e*.231,y+U*e*.076*sin(j+56)],tail=A((.704+e*.18)*side,.253+e*.062,-len)
       line([origin,tail],grad(...origin,...tail,['#c2fbff6f','#404bfb46','#242beb00']),U*(.016+.022*seed(j*87)))
     }
     c.restore()
   }
   let [tx,ty]=L(.851,.675)
   halo(tx,ty,U*.492,U*.196,'#ff001e',.62)
   halo(tx,ty,U*1.019,U*.022,'#ff713f',.45)
 }
 rear([[-1.185,1.068],[1.185,1.068],[1.166,1.022],[.216,.975],[-.216,.975],[-1.166,1.022]],'#050615',.101)
 c.save();c.globalAlpha=flash;line([A(-1.17,1.067,.104),A(0,1.043,.104),A(1.17,1.067,.104)],grad(xx-U,yy,xx+U,yy,['#69efff','#2e416a','#f44988']),U*.012);c.restore()
 for(let k of [-1,1])line([A(1.175*k,.99,.07),A(1.165*k,1.12,.08)],'#171930',.041*U)
 rect(xx-.211*U,yy-.502*U,.422*U,.133*U,'#e4edff');rect(xx-.203*U,yy-.495*U,.407*U,.118*U,'#121228')
 c.save();c.font='bold '+(.093*U)+'px Menlo,monospace';c.textAlign='center';c.fillStyle='#ecf8ff';c.fillText('US  07',xx,yy-.404*U);c.restore()
 // Small glints and spray at the outside of each tyre.
 for(let i=1;i<=236;i++){
  let age=(t*3.6+seed(i*15))%1,s=i%2?1:-1,x=s*(.93+seed(i*71)*age*.58),z=age*2.26
  line([A(x,age*.43*(1-age)*seed(i*19),-z),A(x+.01*s,.066*age,-z-.14)],s<0?'#76dfff39':'#ff708f40',seed(i*83)*2+.3)
 }
 c.restore()
}
function draw(ctx,t,w,h,opt={}){
 if(!scenery)sky();
 if(!buf){buf=createCanvas(W,H);glow=createCanvas(480,270)}
 c=buf.getContext('2d');c.lineJoin='round';c.lineCap='round'
 ctx.save();ctx.scale(w/W,h/H)
 const samples=opt.samples||8
 for(let i=0;i<samples;i++){
  render(t+((i+.5)/samples-.5)*.36/24,opt)
  ctx.globalAlpha=1/(i+1);ctx.drawImage(buf,0,0)
 }
 ctx.globalAlpha=1
 let g=glow.getContext('2d');g.drawImage(buf,0,0,480,270)
 ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.24;ctx.filter='blur(13px)';ctx.drawImage(glow,0,0,W,H)
 ctx.filter='none';ctx.globalCompositeOperation='source-over';ctx.globalAlpha=1
 c=ctx;let vignette=c.createRadialGradient(963,547,290,963,547,1101)
 vignette.addColorStop(0,'#06052200');vignette.addColorStop(.68,'#06052218');vignette.addColorStop(1,'#02041a94')
 rect(0,0,W,H,vignette);ctx.restore()
}
