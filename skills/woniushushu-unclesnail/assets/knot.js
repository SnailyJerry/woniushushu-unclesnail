// 3D ribbon study. Each strand is sampled at its own depth before projection.
function draw(ctx,t,width,height,opt={}){
 const tau=2*Math.PI, {cos:C,sin:S}=Math, loops=opt.loops??5,hue=opt.hue??15, u=t*tau/10;
 ctx.save();ctx.scale(width/1920,height/1080);ctx.fillStyle='#050919';ctx.fillRect(0,0,1920,1080)
 let h=ctx.createRadialGradient(1080,505,40,960,540,984)
 h.addColorStop(0,'#12233f');h.addColorStop(.62,'#080d21');h.addColorStop(1,'#030614');ctx.fillStyle=h;ctx.fillRect(0,0,1920,1080)
 const stars=(n)=>Math.abs(S(n*2341.28)*341)%1;
 for(let i=0;i<690;i++){let v=stars(i+1);ctx.fillStyle='rgba(190,228,255,'+(.08+v*.38)+')';ctx.fillRect(1920*stars(327+i)+9*S(u+i),1080*stars(1478+i)+6*C(u+i),v*2,v*2)}
 let pnts=[],a=u+.29,b=.32+S(u)*.73, sa=S(a),ca=C(a),sb=S(b),cb=C(b);
 const count=330, rows=80, w=width/1920;
 for(let j=0;j<rows;j++){
  let r=tau*j/rows, row=[];
  for(let i=0;i<=count;i++){
   let l=i/count*tau,m=l*loops+u, phi=r+2*l+u*2, h=43+22*C(3*l-u+r*.0)+17*S(m+u);
   let R=299+105*C(m)+h*C(phi),x=R*C(2*l),y=R*S(2*l),z=118*S(m)+h*S(phi);
   let tx=x*ca-y*sa, ty=x*sa+y*ca, Z=ty*sb+z*cb, Y=ty*cb-z*sb;
   let zoom=1.013*1790/(1820-Z);row.push([960+tx*zoom*1.14,542+Y*zoom,Z])
  }
  pnts.push(row)
 }
 // Strand segments are depth sorted. Short curved strokes share endpoints.
 let chunks=[];for(let j=0;j<rows;j++)for(let k=0;k<count;k+=11)chunks.push([pnts[j][k+5][2],j,k]);
 chunks.sort((a,b)=>a[0]-b[0]);ctx.globalCompositeOperation='lighter';
 for(let [z,j,k] of chunks){
  let row=pnts[j], f=j/rows, l=tau*(k+5)/count, wt=Math.pow((1+C(tau*f*2+l*4-u*2))*.5,4);
  let c=hue+24*S(l+u+f*.42)+9*C(3*l-f*.62)-1,dep=Math.max(.068, .48+z*.0011);
  let lum=(41+wt*26), color='hsla('+c+',95%,'+lum+'%,';
  ctx.beginPath();ctx.moveTo(row[k][0],row[k][1]);for(let m=k+1;m<=k+11;m++)ctx.lineTo(row[m][0],row[m][1]);
  let stop=(n)=>'hsla('+(hue+24*S(tau*n/count+u+f*.42)+32*C(3*tau*n/count-f*.62)-10)+',95%,'+lum+'%,'+Math.min(1,dep*(.61+.57*wt))+')';
  let grad=ctx.createLinearGradient(row[k][0],row[k][1],row[k+11][0],row[k+11][1]);grad.addColorStop(0,stop(k));grad.addColorStop(1,stop(k+11));
  ctx.lineWidth=1.26+wt*.96;ctx.strokeStyle=grad;ctx.stroke();
  if(j%4==0){ctx.lineWidth=11;ctx.strokeStyle=color+dep*.067+')';ctx.stroke()}
  if(j%5==0){let p=row[k+Math.floor((20*t+j)%10)];ctx.fillStyle=color+(dep+.1)+')';ctx.beginPath();ctx.arc(p[0],p[1],2+dep*.87,0,tau);ctx.fill()}
 }
 ctx.restore();
}
if(typeof module!=="undefined")module.exports=draw;
