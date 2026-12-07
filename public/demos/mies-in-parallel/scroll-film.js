const section=document.querySelector('#scroll-film');
const panel=section.querySelector('.film-pin');
const video=document.querySelector('#entry-video');
const status=document.querySelector('#film-state');
const stage=document.querySelector('#film-stop');
const substage=document.querySelector('#film-place');
const step=document.querySelector('#film-index');
const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
const stops=[
 [0,'잔디에서','집 전체를 처음 마주하는 자리'],
 [.16,'테라스를 올라','땅에서 떠 있는 두 바닥을 건너는 순간'],
 [.53,'유리문을 지나','바깥의 조건이 실내로 이어지는 경계'],
 [.777,'거실로','목재 코어와 유리벽 사이, 눈높이의 공간']
];
let requested=0,paint=0,repair=0,last=-1,active=false,near=false,failed=false;
const bound=x=>Math.min(1,Math.max(0,x));
function say(text){status.hidden=!text;status.textContent=text;}
function updateCaption(p){
 let i=0; for(let j=1;j<stops.length;j++)if(p>=stops[j][0])i=j;
 if(i===last)return;
 last=i;step.textContent=String(i+1).padStart(2,'0')+' / '+String(stops.length).padStart(2,'0');stage.textContent=stops[i][1];substage.textContent=stops[i][2];
}
function seek(){
 if(!active||!near||failed||!Number.isFinite(video.duration)||video.readyState<1)return;
 if(video.seeking)return;
 const target=requested*Math.max(0,video.duration-.055);
 if(Math.abs(video.currentTime-target)<.027)return;
 try{video.currentTime=target;}catch{say('이 브라우저에서는 아래의 영상 링크로 볼 수 있어요.');}
}
function readScroll(){
 paint=0;
 if(!active||!near)return;
 const top=Number.parseFloat(getComputedStyle(panel).top)||0;
 const rect=section.getBoundingClientRect();
 requested=bound((top-rect.top)/Math.max(1,rect.height-panel.offsetHeight));
 section.style.setProperty('--film-position',requested.toFixed(4));
 section.dataset.position=requested.toFixed(4);
 updateCaption(requested);seek();
}
function refresh(){if(!paint)paint=requestAnimationFrame(readScroll);}
function configure(){
 active=!reduced.matches&&!failed;
 section.classList.toggle('is-scrub',active);
 video.controls=!active;
 if(active){video.pause();refresh();}
 else say('');
}
video.addEventListener('loadedmetadata',()=>{say('');refresh();seek();});
video.addEventListener('seeked',()=>{
 section.dataset.videoTime=video.currentTime.toFixed(3);
 if(repair)cancelAnimationFrame(repair);
 repair=requestAnimationFrame(()=>{repair=0;seek();});
});
video.addEventListener('loadeddata',()=>{section.dataset.ready='true';say('');refresh();});
video.addEventListener('error',()=>{failed=true;configure();say('영상이 열리지 않으면 아래 링크를 이용해 주세요.');});
window.addEventListener('scroll',refresh,{passive:true});
window.addEventListener('resize',refresh);
reduced.addEventListener('change',configure);
if('IntersectionObserver' in window){
 const watch=new IntersectionObserver(e=>{
  const within=e.some(q=>q.isIntersecting);
  if(within&&!near){
   near=true;video.preload='auto';
   refresh();
  } else if(!within)near=false;
 },{rootMargin:'240px'});
 watch.observe(section);
}else near=true;
configure();
