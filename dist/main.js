// Support the exact share fragments supplied with the manuscript.
if(location.pathname==='/' && location.hash){
 const fragment=document.getElementById(location.hash.slice(1));
 if(fragment?.matches('a.index-item')) location.replace(fragment.href);
}
'use strict';
const nav=document.querySelector('.site-nav'),navToggle=document.querySelector('#menu'),menu=document.querySelector('#menu-panel');
const reduce=matchMedia('(prefers-reduced-motion: reduce)'),narrow=matchMedia('(max-width: 700px)');
const cinematic=()=>!reduce.matches;
function closeMenu(restore=false){
 menu.hidden=true;navToggle.setAttribute('aria-expanded','false');navToggle.setAttribute('aria-label','Open navigation');
 document.documentElement.classList.remove('menu-open');
 if(restore)navToggle.focus({preventScroll:true});
}
function openMenu(){
 menu.hidden=false;navToggle.setAttribute('aria-expanded','true');navToggle.setAttribute('aria-label','Close navigation');
 document.documentElement.classList.add('menu-open');
}
navToggle.addEventListener('click',()=>menu.hidden?openMenu():closeMenu());
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!menu.hidden)closeMenu(true)});
document.addEventListener('click',e=>{if(!menu.hidden&&!nav.contains(e.target)&&!menu.contains(e.target))closeMenu()});
menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>closeMenu()));

const track=document.querySelector('.hero-track'),hero=document.querySelector('.hero');
const introTrack=document.querySelector('.intro-track'),intro=document.querySelector('.black-scene');
const progress=document.querySelector('.scroll-progress span');
const journey=document.querySelector('.photo-journey'),rail=journey?.querySelector('.journey-rail'),railWindow=journey?.querySelector('.journey-window');
const journeyCards=journey?Array.from(journey.querySelectorAll('[data-journey-item]')):[];
const journeyControls=journey?.querySelector('.journey-controls'),meter=journey?.querySelector('.journey-meter span'),position=journey?.querySelector('.journey-position'),prev=journey?.querySelector('[data-journey-prev]'),next=journey?.querySelector('[data-journey-next]');
const editorial=Array.from(document.querySelectorAll('[data-editorial] .image-frame,.photo-journey .image-frame,.poem-interlude .image-frame,.poem-drawing,.index-item,.next[data-editorial] .video-wrap'));
const chapters=Array.from(document.querySelectorAll('.poem-jump [data-chapter]')).map(link=>({link,section:document.getElementById(link.dataset.chapter)})).filter(x=>x.section);
const activeEditorial=new Set();
let queued=false,needsMeasure=true,currentPhoto=0,railDistance=0,journeyTravel=0,journeyStops=[],journeyTop=0,activeChapter='';
const clamp=(n,a=0,b=1)=>Math.min(b,Math.max(a,n));
const ease=n=>{n=clamp(n);return n*n*(3-2*n)};
const px=n=>n+'px';
const phase=(el,sticky)=>clamp(-el.getBoundingClientRect().top/Math.max(1,el.offsetHeight-sticky.offsetHeight));
function measure(){
 needsMeasure=false;
 if(journey&&cinematic()){
  const sticky=journey.querySelector('.journey-sticky');
  if(narrow.matches){journey.style.height='';rail.style.transform='';journeyTravel=0}
  railDistance=Math.max(0,railWindow.scrollWidth-railWindow.clientWidth);
  // Desktop rail is translated; use its untransformed layout width.
  if(!narrow.matches)railDistance=Math.max(0,rail.scrollWidth-railWindow.clientWidth);
  const inset=journeyCards[0]?.offsetLeft||0;
  const lastStart=Math.max(1,(journeyCards.at(-1)?.offsetLeft||0)-inset);
  journeyStops=journeyCards.map(c=>narrow.matches?clamp(c.offsetLeft-inset,0,railDistance):clamp((c.offsetLeft-inset)/lastStart)*railDistance);
  if(!narrow.matches){
   journeyTravel=Math.max(sticky.clientHeight*.65,railDistance*.72);
   journey.style.height=px(sticky.clientHeight+journeyTravel);
   journeyTop=journey.getBoundingClientRect().top+window.scrollY;
  }
  journeyControls.hidden=railDistance<1;
 }else if(journey){
  journey.style.height='';rail.style.transform='';journeyControls.hidden=true;
 }
}
function goToPhoto(index,behavior='smooth'){
 if(!journey||!cinematic()||!railDistance)return;
 index=clamp(index,0,journeyCards.length-1);
 if(narrow.matches){railWindow.scrollTo({left:journeyStops[index],behavior});return;}
 window.scrollTo({top:journeyTop+journeyStops[index]/railDistance*journeyTravel,behavior});
}
if(journey){
 prev.addEventListener('click',()=>goToPhoto(currentPhoto-1));
 next.addEventListener('click',()=>goToPhoto(currentPhoto+1));
 railWindow.addEventListener('scroll',schedule,{passive:true});
 railWindow.addEventListener('keydown',e=>{
  if(e.target!==railWindow||!cinematic())return;
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();goToPhoto(currentPhoto+(e.key==='ArrowRight'?1:-1))}
 });
 rail.addEventListener('focusin',e=>{
  const card=e.target.closest('[data-journey-item]');
  if(card&&cinematic()){
   const index=journeyCards.indexOf(card);
   if(index!==currentPhoto)goToPhoto(index,'instant');
  }
 });
}
const observer='IntersectionObserver' in window?new IntersectionObserver(entries=>{
 entries.forEach(e=>{if(e.isIntersecting)activeEditorial.add(e.target);else{activeEditorial.delete(e.target);if(e.boundingClientRect.top<0){e.target.style.setProperty('--row-shift','0px');e.target.style.setProperty('--row-opacity','1');e.target.style.setProperty('--photo-inset','0%');e.target.style.setProperty('--photo-scale','1');e.target.style.setProperty('--next-scale','1');e.target.style.setProperty('--photo-shift','0px');e.target.style.setProperty('--photo-opacity','1')}}});schedule();
},{rootMargin:'15% 0px 15% 0px'}):null;
editorial.forEach(el=>{if(observer)observer.observe(el);else activeEditorial.add(el)});
function schedule(){if(!queued){queued=true;requestAnimationFrame(draw)}}
function draw(){
 queued=false;if(needsMeasure)measure();
 const h=window.innerHeight,max=Math.max(1,document.documentElement.scrollHeight-h);
 const poem=document.querySelector('.poem-text');
 const fraction=poem?clamp((Math.min(poem.getBoundingClientRect().height, h*.65-poem.getBoundingClientRect().top))/Math.max(1,poem.getBoundingClientRect().height)):clamp(window.scrollY/max);
 if(progress)progress.style.transform='scaleX('+fraction+')';
 if(hero){
  const p=narrow.matches&&innerHeight<=460?0:phase(track,hero),a=hero.querySelector('.mother'),b=hero.querySelector('.tongue'),title=hero.querySelector('h1'),down=hero.querySelector('.down');
  nav.classList.toggle('is-hidden',!narrow.matches&&window.scrollY<hero.offsetHeight*.43&&menu.hidden);
  if(cinematic()){
   const divergence=ease(p/.72),out=ease((p-.63)/.37);
   // Shorter travel on narrow screens: the giant type reads before becoming abstract.
   const spread=narrow.matches?18:35,spread2=narrow.matches?17:32;
   a.style.transform='translate3d('+(-divergence*spread)+'vw,'+(-out*6)+'vh,0) scale('+(1+out*.1)+')';
   b.style.transform='translate3d('+(divergence*spread2)+'vw,'+(out*5)+'vh,0) scale('+(1+out*.1)+')';
   a.style.opacity=b.style.opacity=String(1-out*.8);
   for(const part of [a,b]){part.style.setProperty('--title-motion',part.style.transform);part.style.setProperty('--title-opacity',part.style.opacity)}
   title.style.transform='translateY(-5%) scale('+(1-.1*ease(p))+')';
   hero.classList.toggle('dark-stage',p>.56);
   hero.style.background=p>.56?'#080808':'#fff';hero.style.color=p>.56?'#fff':'#000';
   down.style.opacity=String(narrow.matches?1:1-ease(p/.8));
  }else{hero.classList.remove('dark-stage');hero.style.background='';hero.style.color='';title.style.transform='';a.style.transform='';b.style.transform='';a.style.opacity='';b.style.opacity='';down.style.opacity='';for(const part of [a,b]){part.style.removeProperty('--title-motion');part.style.removeProperty('--title-opacity')}}
 }
 if(intro&&cinematic()){
  const p=narrow.matches&&innerHeight<=460?1:phase(introTrack,intro),entrance=ease(p/.52);
  const count=intro.querySelector('.count'),copy=intro.querySelector('.scene-copy h2'),words=intro.querySelectorAll('.scene-copy p span'),rule=intro.querySelector('.rule'),cut=intro.querySelector('.scene-cut');
  count.style.transform='translate3d('+(-12*(1-entrance))+'vw,0,0) scale('+(.83+.17*entrance)+')';
  copy.style.transform='translate3d('+(9*(1-entrance))+'vw,0,0)';
  words.forEach((w,i)=>{const t=ease((p-.12-i*.13)/.34);w.style.transform='translateY('+((1-t)*20)+'px)';w.style.opacity=String(.55+.45*t)});
  rule.style.transform='scaleX('+(.12+.88*ease((p-.2)/.65))+')';
  cut.style.transform='translate('+(100-165*ease(p))+'%,'+(-100+70*ease(p))+'%) rotate(45deg)';
 }
 if(journey&&cinematic()&&railDistance>0){
  const p=narrow.matches?clamp(railWindow.scrollLeft/railDistance):clamp((window.scrollY-journeyTop)/Math.max(1,journeyTravel)),x=p*railDistance;
  if(!narrow.matches)rail.style.transform='translate3d('+(-x)+'px,0,0)';
  meter.style.transform='scaleX('+p+')';
  let i=0;while(i+1<journeyStops.length&&x>=(journeyStops[i]+journeyStops[i+1])/2-1)i++;
  if(i!==currentPhoto||!position.textContent){currentPhoto=i;position.textContent=String(i+2).padStart(2,'0')+' / '+String(journeyCards.length+1)}
  prev.disabled=currentPhoto===0;next.disabled=currentPhoto===journeyCards.length-1;
 }
 if(chapters.length){
  let selected=chapters[0];
  const chapterThreshold=(document.querySelector('.poem-jump')?.offsetHeight||52)+8;
  for(const chapter of chapters)if(chapter.section.getBoundingClientRect().top<=chapterThreshold)selected=chapter;
  if(activeChapter!==selected.link.dataset.chapter){activeChapter=selected.link.dataset.chapter;chapters.forEach(ch=>ch===selected?ch.link.setAttribute('aria-current','location'):ch.link.removeAttribute('aria-current'))}
 }
 if(cinematic())for(const el of activeEditorial){
  const r=el.getBoundingClientRect(),t=ease((h-r.top)/(h*.52));
  if(el.classList.contains('index-item')){el.style.setProperty('--row-shift',px((narrow.matches?12:22)*(1-t)));el.style.setProperty('--row-opacity',String(narrow.matches?.85+.15*t:.6+.4*t))}
  else if(el.classList.contains('image-frame')||el.classList.contains('poem-drawing')){el.style.setProperty('--photo-inset',(12*(1-t))+'%');el.style.setProperty('--photo-scale',String(1.07-.07*t));el.style.setProperty('--photo-shift',px(24*(1-t)));el.style.setProperty('--photo-opacity',String(.72+.28*t))}
  else{el.style.setProperty('--next-scale',String(.93+.07*t))}
 }
}
function reset(){
 document.documentElement.classList.toggle('motion-ready',cinematic());
 if(narrow.matches)closeMenu();
 if(!cinematic()){
  for(const el of editorial)for(const key of ['--row-shift','--row-opacity','--photo-inset','--photo-scale','--next-scale','--photo-shift','--photo-opacity'])el.style.removeProperty(key);
  if(intro)for(const el of intro.querySelectorAll('.count,.scene-copy h2,.scene-copy p span,.rule,.scene-cut')){el.style.removeProperty('transform');el.style.removeProperty('opacity')}
 }
 needsMeasure=true;schedule();
}
addEventListener('scroll',schedule,{passive:true});
addEventListener('resize',()=>{needsMeasure=true;schedule()});
reduce.addEventListener('change',reset);narrow.addEventListener('change',reset);reset();
addEventListener('load',()=>{needsMeasure=true;schedule()},{once:true});

// Lightbox works for placeholders during review and actual images after intake.
const dialog=document.querySelector('#photo-dialog');
const photoTriggers=Array.from(document.querySelectorAll('[data-photo-id]'));
const photoItems=Array.from(new Map(photoTriggers.map(el=>[el.dataset.photoId,{id:el.dataset.photoId,src:el.dataset.photoSrc,alt:el.dataset.photoAlt,caption:el.dataset.photoCaption}])).values());
let viewerIndex=0,viewerOrigin=null,swipeStart=null;
if(dialog&&photoItems.length&&typeof dialog.showModal==='function'){
 const stage=dialog.querySelector('.viewer-stage'),image=dialog.querySelector('.viewer-image'),placeholder=dialog.querySelector('.viewer-placeholder'),caption=dialog.querySelector('.viewer-caption'),viewerPosition=dialog.querySelector('.viewer-position'),viewerPrev=dialog.querySelector('.viewer-prev'),viewerNext=dialog.querySelector('.viewer-next'),close=dialog.querySelector('.viewer-close');
 function renderViewer(index,direction=0){
  viewerIndex=clamp(index,0,photoItems.length-1);
  const item=photoItems[viewerIndex];
  image.hidden=!item.src;placeholder.hidden=!!item.src;
  if(item.src){image.src=item.src;image.alt=item.alt||'Photograph '+item.id}else{image.removeAttribute('src');image.alt='';placeholder.querySelector('span').textContent='Photograph '+item.id+' · pending'}
  caption.textContent=item.caption||'';
  viewerPosition.textContent=String(viewerIndex+1).padStart(2,'0')+' / '+String(photoItems.length).padStart(2,'0');
  viewerPrev.disabled=viewerIndex===0;viewerNext.disabled=viewerIndex===photoItems.length-1;
  if(direction&&!reduce.matches){stage.style.setProperty('--viewer-direction',direction>0?'20px':'-20px');stage.classList.remove('is-turning');requestAnimationFrame(()=>stage.classList.add('is-turning'))}
 }
 function turn(delta){const n=viewerIndex+delta;if(n>=0&&n<photoItems.length)renderViewer(n,delta)}
 for(const el of photoTriggers){
  if(el.tagName==='BUTTON')el.disabled=false;
  el.addEventListener('click',e=>{
   if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
   e.preventDefault();viewerOrigin=el;renderViewer(photoItems.findIndex(x=>x.id===el.dataset.photoId));
   if(!dialog.open){dialog.showModal();document.documentElement.classList.add('viewer-open');close.focus({preventScroll:true})}
  });
 }
 close.addEventListener('click',()=>dialog.close());
 dialog.addEventListener('close',()=>{document.documentElement.classList.remove('viewer-open');stage.classList.remove('is-turning');if(viewerOrigin?.isConnected)viewerOrigin.focus({preventScroll:true});viewerOrigin=null});
 dialog.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();turn(e.key==='ArrowRight'?1:-1)}});
 viewerPrev.addEventListener('click',()=>turn(-1));viewerNext.addEventListener('click',()=>turn(1));
 stage.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'||e.pointerType==='pen')swipeStart={x:e.clientX,y:e.clientY,id:e.pointerId}});
 stage.addEventListener('pointercancel',()=>{swipeStart=null});
 stage.addEventListener('pointerup',e=>{if(!swipeStart||swipeStart.id!==e.pointerId)return;const dx=e.clientX-swipeStart.x,dy=e.clientY-swipeStart.y;swipeStart=null;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.4)turn(dx<0?1:-1)});
}
const play=document.querySelector('.load-video');
if(play)play.addEventListener('click',()=>{
 const id=play.dataset.videoId;if(!/^[A-Za-z0-9_-]{11}$/.test(id))return;
 const frame=document.createElement('iframe');frame.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';frame.title=play.dataset.title||'Poem reading';frame.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';frame.allowFullscreen=true;frame.referrerPolicy='strict-origin-when-cross-origin';play.closest('.video-wrap').replaceChildren(frame);frame.focus();
});


 // Search the real titles and sequence numbers; keep the full list available without JS.
const finder=document.querySelector('.poem-finder'),search=document.querySelector('#poem-search'),clearSearch=document.querySelector('#clear-search');
if(finder&&search&&clearSearch){
 finder.hidden=false;
 const entries=Array.from(document.querySelectorAll('.page-index .index-item'));
 const count=finder.querySelector('.search-count');
 const normalize=value=>value.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
 function filter(){
  const raw=normalize(search.value),numeric=/^\d+$/.test(raw);let visible=0;
  for(const item of entries){
   const title=normalize(item.querySelector('strong').textContent);
   const match=!raw||(numeric?Number(item.dataset.poemIndex)===Number(raw):title.includes(raw));
   item.hidden=!match;if(match)visible++;
  }
  count.textContent=visible===0?'No matching poems':visible===1?'1 poem':visible+' poems';
  count.hidden=!raw;
  clearSearch.hidden=!raw;
 }
 search.addEventListener('input',filter);
 clearSearch.addEventListener('click',()=>{search.value='';filter();search.focus()});
 addEventListener('pageshow',filter);filter();
}

 // Third-party readings are activated only by the reader, not on page load.
for(const button of document.querySelectorAll('[data-reel-src]')){
 button.hidden=false;
 button.addEventListener('click',()=>{
  const url=button.dataset.reelSrc;
  if(!/^https:\/\/www\.instagram\.com\/reel\/[A-Za-z0-9_-]+\/embed\/$/.test(url))return;
  const frame=document.createElement('iframe');
  frame.src=url;frame.title='Zach reading a poem on Instagram';frame.allowFullscreen=true;frame.loading='eager';
  button.closest('.reel-stage').replaceChildren(frame);frame.focus();
 });
}

const shareStatus=document.querySelector('.share-status');
let shareTimer;
function announceShare(message){
 if(!shareStatus)return;shareStatus.textContent=message;shareStatus.hidden=false;
 clearTimeout(shareTimer);shareTimer=setTimeout(()=>shareStatus.hidden=true,3200);
}
for(const button of document.querySelectorAll('[data-share]')){
 button.addEventListener('click',async()=>{
  const url=new URL(location.href);url.hash='';url.search='';
  const title=document.querySelector('h1')?.textContent.trim()||document.title;
  try{
   if(typeof navigator.share==='function'){await navigator.share({title,url:url.href});return}
  }catch(e){if(e.name==='AbortError')return}
  try{await navigator.clipboard.writeText(url.href);announceShare('Poem link copied.')}
  catch(e){window.prompt('Copy this poem link:',url.href)}
 });
}
