// Keep renderers and model/video bytes off the landing-page request path.
const experiences = [
 {id:'scroll-film', anchor:'#entry-video', load:()=>import('./scroll-film.js?v=edition1'), external:'a[href="#scroll-film"]', margin:72},
 {id:'interior-lens', anchor:'#pano-stage', load:()=>import('./panorama.js'), external:'[data-pano-open]', margin:180},
 {id:'spatial-atlas', anchor:'#atlas-model', load:()=>import('./atlas.js'), external:'[data-explore]', margin:180},
];
for (const spec of experiences) {
 const section = document.getElementById(spec.id);
 if (!section) continue;
 const anchor = section.querySelector(spec.anchor) || section;
 let promise, ready = false, observer;
 function load() {
  if (promise) return promise;
  observer?.disconnect();
  promise = spec.load().then(()=>{ready=true;}).catch(()=>{
   promise=undefined;
   // Link to the existing standalone media remains reachable during a network failure.
   if (spec.id !== 'scroll-film') {
    const status=section.querySelector('[role="status"]');
    if (status && !status.textContent) status.textContent='미리보기를 불러오지 못했어요. 버튼을 눌러 다시 시도해 주세요.';
   }
  });
  return promise;
 }
 if ('IntersectionObserver' in window) {
  observer=new IntersectionObserver(entries=>{
   if(entries.some(entry=>entry.isIntersecting)) void load();
  },{rootMargin:spec.margin+'px'});
  observer.observe(anchor);
 } else {
  const start=()=>{
   const r=anchor.getBoundingClientRect();
   if (r.top>innerHeight+spec.margin || r.bottom<-spec.margin) return;
   window.removeEventListener('scroll',start);
   void load();
  };
  window.addEventListener('scroll',start,{passive:true});
  start();
 }
 const fromHash=()=>{if(location.hash==='#'+spec.id)void load();};
 window.addEventListener('hashchange',fromHash);
 fromHash();
 for(const event of ['focusin','pointerdown']) {
  section.addEventListener(event,()=>{if(event==='focusin'||spec.id!=='scroll-film')void load();},{once:true,passive:true});
 }
 document.addEventListener('click',event=>{
  if(ready || !(event.target instanceof Element))return;
  const explicit = event.target.closest(spec.external);
  const control = event.target.closest('button,input[type="checkbox"]');
  if (!explicit && !(control && section.contains(control))) return;
  if (control && section.contains(control)) {
   event.preventDefault();
   event.stopImmediatePropagation();
   void load().then(()=>{if(ready)control.click();});
  } else if (explicit && (explicit.dataset.panoOpen || explicit.dataset.explore)) {
   // Allow the archive anchor to navigate; replay the building choice once ready.
   const key=explicit.dataset.panoOpen || explicit.dataset.explore;
   const attr=explicit.dataset.panoOpen?'data-panorama':'data-building';
   void load().then(()=>{if(ready)section.querySelector('['+attr+'="'+CSS.escape(key)+'"]')?.click();});
  } else void load();
 },true);
}
