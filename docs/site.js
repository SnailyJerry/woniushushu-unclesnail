'use strict';
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
const movies=[
 ['rush','霓虹出逃','高速追逐','一辆跑车冲出隧道，冷色霓虹变成落日。用 Canvas 计算透视，每帧采样 8 次。'],
 ['apple','苹果隧道','绘本动画','第一口咬开果皮，第二口钻进去。留意它探出头时，脸颊上多了什么。'],
 ['hour','拆开一秒','微距机械','跟着游丝看进机械表。镜头退后，六层结构依次分开，再合拢。'],
 ['koi','锦鲤衔月','水墨金箔','两尾锦鲤绕过金色月影。鱼尾稍晚半拍转向，鳍条一根根舒展开。'],
 ['tide','远星潮汐','科幻风景','用 C++ 计算行星、星环和水面的倒影。一颗流星划过山谷。'],
 ['glow','借一点光','三维角色','用 Blender 编写小蜗牛的眼神和触角，让它追着萤火虫的光看。'],
 ['camera','口袋相机','产品广告','用 Blender Python 拆开一组镜片，再让它们沿同一条光轴归位。'],
 ['train','海风列车','二维插画','用 Canvas 逐帧画出海滨列车。近处的花草比远处的山峰掠过得快。'],
 ['knot','光的结','生成艺术','用三维曲线编织发光的结。到下方实验室里，试试看一根线能绕出多少种形状。']
];
const film=$('#show'),stage=$('.stage'),menu=$('#rail'),dialog=$('#viewer'),reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const source=key=>'media/'+key+'.mp4',cover=key=>'media/'+key+'.jpg';
let current=0,playWanted=!reduced,heroVisible=true,compareVisible=false,compareWanted=!reduced,timer;
const notify=text=>{let a=$('.toast');a.textContent=text;a.classList.add('show');clearTimeout(timer);timer=setTimeout(()=>a.classList.remove('show'),2800)};
function icon(button,sym,title){button.querySelector('use').setAttribute('href','#i-'+sym);button.setAttribute('aria-label',title);button.title=title}
function playback(video,yes){if(yes){if(video.paused)video.play().catch(()=>update())}else video.pause()}
function update(){
 const u=film.currentTime||0;
 $('#scrub').value=u;$('#scrub').style.setProperty('--done',u*10+'%');$('#time').textContent='00:'+String(Math.floor(u)).padStart(2,'0');
 icon($('#play'),film.paused?'play':'pause',film.paused?'播放':'暂停');
 icon($('#volume'),film.muted?'quiet':'sound',film.muted?'开启声音':'静音');
 menu.classList.toggle('paused',film.paused)
}
for(let type of ['timeupdate','play','pause','volumechange','loadedmetadata','seeking'])film.addEventListener(type,update);
$('#play').onclick=()=>{playWanted=film.paused;playback(film,playWanted)};
$('#volume').onclick=()=>{film.muted=!film.muted;if(!film.muted&&film.paused){playWanted=true;playback(film,true)}};
$('#scrub').oninput=e=>{if(film.readyState>0)film.currentTime=+e.target.value;update()};
movies.forEach(([key,title,genre],i)=>{
 let b=document.createElement('button');b.className='poster';b.setAttribute('aria-label','预览'+title+'，'+genre+'，10 秒');
 b.innerHTML='<img alt="" src="'+cover(key)+'"><small>'+genre+'</small><strong>'+title+'</strong><span class="bars"><i></i><i></i><i></i><i></i></span>';
 b.onclick=()=>select(i,true);menu.appendChild(b);
});
function select(i,start){
 current=i;let [k,n,g,desc]=movies[i];
 if(stage.dataset.name!==k){film.poster=cover(k);film.src=source(k);stage.dataset.name=k;film.setAttribute('aria-label',n)}
 all('.poster').forEach((e,j)=>e.setAttribute('aria-pressed',j===i?'true':'false'));
 $('#filmname').textContent=n;$('#current').textContent=String(i+1).padStart(2,'0')+' / '+String(movies.length).padStart(2,'0');$('#note').textContent=desc;$('#getFilm').href=source(k);
 if(start){
  film.currentTime=0;playWanted=true;
  if(stage.getBoundingClientRect().top< -95)stage.scrollIntoView({behavior:reduced?'instant':'smooth'});
  if(menu.scrollWidth>menu.clientWidth)menu.scrollTo({left:menu.children[i].offsetLeft-menu.offsetLeft-20,behavior:reduced?'instant':'smooth'})
 }
 playback(film,playWanted&&heroVisible&&!dialog.open);update();
}
let focusFilm=new URLSearchParams(location.search).get('film');
select(Math.max(0,movies.findIndex(row=>row[0]===focusFilm)),false);
const versions=[$('#orange'),$('#mint')],orange=versions[0],mint=versions[1];
function applyPlayback(){
 const active=!dialog.open&&!document.hidden;
 playback(film,active&&heroVisible&&playWanted);
 for(let v of versions)playback(v,active&&compareVisible&&compareWanted);
}
new IntersectionObserver(([e])=>{heroVisible=e.isIntersecting;applyPlayback()},{threshold:.15}).observe(stage);
new IntersectionObserver(([e])=>{compareVisible=e.isIntersecting;if(compareVisible)versions.forEach(v=>{if(!v.readyState)v.preload='auto'});applyPlayback()},{rootMargin:'40px'}).observe($('.product'));
document.addEventListener('visibilitychange',applyPlayback);
function compareState(){icon($('#comparePlay'),orange.paused?'play':'pause',orange.paused?'播放对比':'暂停对比')}
orange.onplay=orange.onpause=compareState;
orange.ontimeupdate=()=>{
 $('#frameN').textContent='F '+String(Math.min(240,Math.floor(orange.currentTime*24)+1)).padStart(3,0)+' / 240';
 if(mint.readyState>=2&&Math.abs(orange.currentTime-mint.currentTime)>.085)mint.currentTime=orange.currentTime
};
$('#comparePlay').onclick=()=>{compareWanted=orange.paused;if(mint.readyState)mint.currentTime=orange.currentTime;applyPlayback()};
all('[data-color]').forEach(b=>b.onclick=()=>{
 const alt=b.dataset.color==='mint';
 if(mint.readyState>0&&Math.abs(orange.currentTime-mint.currentTime)>.012)mint.currentTime=orange.currentTime;
 all('[data-color]').forEach(other=>other.setAttribute('aria-pressed',b===other?'true':'false'));
 $('.product').classList.toggle('minty',alt);$('#hex').textContent=alt?'"#27AAAA"':'"#F55012"';$('#variant').href=source(b.dataset.color);applyPlayback();
});
let nextTake=null;
function popup(k,title){
 $('#advance').hidden=true;nextTake=null;
 const lab=k==='lab',screen=$('#screen');$('#dlgTitle').textContent=title;dialog.classList.toggle('lab',lab);dialog.setAttribute('aria-label',title);$('#dlgDown').href=lab?'first-film.html':source(k);
 dialog.showModal();document.body.classList.add('modal');applyPlayback();
 if(lab){let v=document.createElement('iframe');v.src='first-film.html';v.title=title;screen.replaceChildren(v)}
 else{let v=document.createElement('video');v.src=source(k);v.controls=true;v.playsInline=true;v.poster=cover(k);v.onended=()=>{v.controls=true};v.onerror=()=>notify('播放失败，请下载 MP4 查看');screen.replaceChildren(v);v.play().catch(()=>{})}
}
$('#marathon').onclick=()=>{
 let index=current,seen=0;
 popup(movies[index][0],movies[index][1]);
 const player=$('#screen video'),advance=$('#advance');
 function updateLabel(){
   const label=movies[index][1]+' · '+(seen+1)+' / '+movies.length;
   $('#dlgTitle').textContent=label;dialog.setAttribute('aria-label',label);
   $('#dlgDown').href=source(movies[index][0]);
   advance.hidden=seen===movies.length-1
 }
 function next(){
   if(!dialog.open||seen>=movies.length-1)return;
   seen++;index=(index+1)%movies.length;updateLabel();
   player.poster=cover(movies[index][0]);player.src=source(movies[index][0]);
   player.play().catch(()=>{player.controls=true})
 }
 nextTake=next;updateLabel();player.onended=next
};
$('#advance').onclick=()=>{if(nextTake)nextTake()};
$('#trailer').onclick=()=>popup('intro','码上开拍 · 24 秒宣传片');
all('.openFilm').forEach(b=>b.onclick=()=>popup(movies[current][0],movies[current][1]+' · 10 秒样片'));
$('#playLab').onclick=()=>popup('lab','光的结 · 动画实验室');
$('#close').onclick=()=>dialog.close();dialog.onclose=()=>{nextTake=null;$('#advance').hidden=true;document.body.classList.remove('modal');const v=$('#screen video');if(v){v.pause();v.onerror=null;v.removeAttribute('src');v.load()}$('#screen').replaceChildren();applyPlayback()};
dialog.onclick=e=>{if(e.target===dialog&&(!dialog.contains(document.elementFromPoint(e.clientX,e.clientY))||e.clientX<dialog.getBoundingClientRect().left||e.clientX>dialog.getBoundingClientRect().right||e.clientY>dialog.getBoundingClientRect().bottom||e.clientY<dialog.getBoundingClientRect().top))dialog.close()};
all('.copy').forEach(btn=>btn.onclick=async()=>{
 const node=document.getElementById(btn.dataset.copy),text=node.textContent.trim();
 let done=false;
 try{await navigator.clipboard.writeText(text);done=true}catch{
  const ta=document.createElement('textarea');ta.value=text;ta.style.position='fixed';ta.style.left='-500px';document.body.appendChild(ta);ta.select();try{done=document.execCommand('copy')}catch{}ta.remove()
 }
 if(done){notify('已复制，可以粘贴到 Codex 了');return}
 const d=node.closest('details');if(d)d.open=true;
 const range=document.createRange();range.selectNodeContents(node);const s=getSelection();s.removeAllRanges();s.addRange(range);notify('已选中文本，请手动复制')
});
