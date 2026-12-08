import * as T from 'three';
import {GLTFLoader} from './vendor/GLTFLoader.js';
import {OrbitControls} from './vendor/OrbitControls.js';

const data = {
  barcelona: {
    title:'1929 · 바르셀로나 파빌리온', en:'BARCELONA PAVILION',
    grade:'복원 파빌리온의 평면 자료에서 벽·수반·기둥 위치를 읽어 만든 모델입니다. 치수와 재료 표현은 전시용으로 단순화했습니다.',
    center:[-1,1,0], radius:55, out:[33,27,40], plan:60,
    stops:[
      ['계단 앞','계단을 올라가면 지붕과 두 개의 수반이 한 번에 보이지 않아요.',[11.4,1.68,13],[10.1,2.3,4]],
      ['오닉스 벽 앞','실내의 벽은 방을 닫기보다 걷는 방향과 다음 시야를 바꿉니다.',[7.55,2.52,1.44],[13.7,2.4,-.18]],
      ['작은 수반','벽을 돌아오면 별도의 수반과 낮은 벽으로 둘러싸인 정원이 나타납니다.',[19.2,2.51,2.2],[22.5,1.9,-2.4]],
    ],
    docs:[
      ['공개 평면','barcelona-archival-plan.png','TomAlt · 복원 파빌리온을 그린 공개 참조 도면','https://commons.wikimedia.org/wiki/File:Plan_Barcelona_Pavillon.png','CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0/'],
      ['실내 사진','barcelona-interior.jpg','Mcginnly · 파빌리온 내부 파노라마, 수집본 해상도','https://commons.wikimedia.org/wiki/File:Barcelona_Pavilion_interior.jpg','CC BY-SA 3.0','https://creativecommons.org/licenses/by-sa/3.0/'],
    ]
  },
  farnsworth: {
    title:'1951 · 에디스 판스워스 하우스', en:'EDITH FARNSWORTH HOUSE',
    grade:'HABS IL-1105 실측 평면과 입·단면을 대조했습니다. 상판은 약 23.55 × 8.74 m, 하부 테라스는 약 16.84 × 6.91 m를 반영했습니다. 코어와 가구는 이해를 돕기 위한 재구성입니다.',
    center:[-3,1.6,2], radius:45, out:[24,22,35], plan:48,
    stops:[
      ['낮은 테라스','마당에서 바로 실내로 들어가지 않고 두 높이의 테라스를 거칩니다.',[-13.8,2.23,8.7],[-5.22,2.2,3.66]],
      ['유리 출입구','서쪽 문으로 들어서면 외벽보다 가운데 목재 코어가 방의 성격을 나눕니다.',[-4.0,2.89,.32],[4.28,2.56,1.15]],
      ['거실과 벽난로','유리 바깥 풍경과 목재 코어 사이에 거실이 놓입니다. 실제 사진과 비교해 보세요.',[1.22,2.87,3.72],[6.55,2.46,0]],
      ['주방 쪽','같은 코어를 반대편에서 보면 붙박이장과 조리대가 나타납니다.',[9.8,2.88,-3.88],[4.65,2.27,-3.43]],
    ],
    docs:[
      ['실측 평면','habs-sheet-03.png','HABS IL-1105 · Sheet 3 / 8 · 평면','https://www.loc.gov/resource/hhh.il0323.sheet/?sp=3','측량 기록','https://www.loc.gov/rr/print/res/114_habs.html'],
      ['남·북 입면','habs-sheet-04.png','HABS IL-1105 · Sheet 4 / 8 · 남·북 입면','https://www.loc.gov/resource/hhh.il0323.sheet/?sp=4','측량 기록','https://www.loc.gov/rr/print/res/114_habs.html'],
      ['코어 도면','habs-sheet-06.png','HABS IL-1105 · Sheet 6 / 8 · 코어 평면·입면·단면','https://www.loc.gov/resource/hhh.il0323.sheet/?sp=6','측량 기록','https://www.loc.gov/rr/print/res/114_habs.html'],
      ['거실 사진','farnsworth-interior.jpg','Carol M. Highsmith · 2009, 미국 의회도서관 · 수집본 해상도','https://www.loc.gov/item/2010630501/','알려진 출판 제한 없음','https://www.loc.gov/pictures/collection/highsm/res.html'],
      ['부지 기록','habs-sheet-02.png','HABS IL-1105 · Sheet 2 / 8 · 시기별 부지 변화','https://www.loc.gov/resource/hhh.il0323.sheet/?sp=2','측량 기록','https://www.loc.gov/rr/print/res/114_habs.html'],
    ]
  },
  seagram: {
    title:'1958 · 시그램 빌딩', en:'SEAGRAM BUILDING',
    grade:'뉴욕시 랜드마크 보존위원회의 기록을 참고해 광장과 1층 로비를 재구성했습니다. 상부 오피스 내부는 포함하지 않았습니다.',
    center:[0,57,0], radius:220, out:[98,104,168], plan:76, planTarget:[0,0,8],
    stops:[
      ['파크 애비뉴','건물이 도로에서 물러난 만큼 광장과 수반을 지나게 됩니다.',[0,1.7,29],[.5,5,2.5]],
      ['유리 로비','광장의 바닥 재료가 로비까지 이어지고 유리벽 덕분에 경계가 얇게 보입니다.',[3,2.16,.52],[-2,3.25,-9.3]],
      ['엘리베이터 홀','밝은 천장과 돌 표면, 청동 문이 같은 낮은 눈높이에서 읽힙니다.',[-3.72,2.15,-7.2],[3.8,1.98,-10.75]],
    ],
    docs:[
      ['현장 사진','seagram-photo.jpg','Epicgenius · 2025년 촬영, Wikimedia Commons 수집본 해상도','https://commons.wikimedia.org/wiki/File:Seagram_Building_Nov_2025_14.jpg','CC BY-SA 4.0','https://creativecommons.org/licenses/by-sa/4.0/'],
      ['로비 지정 보고서',null,'NYC Landmarks Preservation Commission · 1층 실내 지정 문서. 원본은 아래 링크에서 열립니다.','https://s-media.nyc.gov/agencies/lpc/lp/1665.pdf','뉴욕시 자료',null],
    ]
  },
};
const $ = (s, e=document)=>e.querySelector(s);
const $$ = (s, e=document)=>Array.from(e.querySelectorAll(s));
const ui=$('#spatial-atlas');
const mount=$('#atlas-model');
const status=$('#atlas-status');
const layerButtons=$$('.atlas-mode button');
const workButtons=$$('.atlas-work button');
const placeholder=$('#atlas-fallback');
const pins=$('#atlas-pins');
const scene=new T.Scene();
scene.background=new T.Color(0x292825);
const perspective=new T.PerspectiveCamera(58,1,.035,750);
const overhead=new T.OrthographicCamera(-20,20,12,-12,.035,900);
overhead.up.set(0,0,-1);
scene.add(new T.HemisphereLight(0xfaf2e1,0x988b6e,2.0));
const sun=new T.DirectionalLight(0xfff3e2,2.35);sun.position.set(-25,45,35);scene.add(sun);
const soft=new T.DirectionalLight(0xb6cdde,1.05);soft.position.set(40,12,-22);scene.add(soft);
let selected='farnsworth', mode='orbit', stop=0, docIndex=0, docScale=100;
let renderer, controls, loaded=null, activeObject=null, loading=null, loadFailed=false, initFailed=false, triggered=false;
let frame=0, width=1,height=1, azimuth=0, pitch=0, drag=null, planScale=1;
const cache=new Map();
const loader=new GLTFLoader();
const vec=p=>new T.Vector3(...p);
function message(text){status.textContent=text;}
function request(){if(!frame)frame=requestAnimationFrame(render);}
function setPlanCamera(){
  const span = data[selected].plan * planScale;
  const aspect=width/height;
  const h=Math.max(span*.54,span/aspect);
  overhead.left=-h*aspect/2;overhead.right=h*aspect/2;overhead.top=h/2;overhead.bottom=-h/2;
  const [x,,z]=data[selected].planTarget||data[selected].center;
  overhead.position.set(x,310,z);
  overhead.lookAt(x,0,z);
  overhead.updateProjectionMatrix();
}
function render(){
  frame=0;
  if(!renderer || !activeObject)return;
  if(mode==='plan')setPlanCamera();
  const camera=mode==='plan'?overhead:perspective;
  renderer.render(scene,camera);
  updatePins(camera);
  renderer.domElement.hidden=false;
  mount.dataset.geometry=String(renderer.info.render.triangles);
  mount.dataset.camera=mode;
}
function updatePins(camera){
  const show=mode!=='walk'&&!!activeObject;
  pins.hidden=!show;
  if(!show)return;
  for(const [i,step] of data[selected].stops.entries()){
    const [x,y,z]=step[2];const point=new T.Vector3(x,y+.15,z).project(camera);
    const pin=pins.children[i];
    if(!pin)continue;
    pin.hidden=point.z>1||point.z< -1||Math.abs(point.x)>.94||Math.abs(point.y)>.94;
    pin.style.left=(point.x*.5+.5)*100+'%';
    pin.style.top=(.5-point.y*.5)*100+'%';
  }
}
function addSurfaceDetail(model){
  const grains={wood:1,onyx:2,green:2,stone:3,travertine:3,concrete:3,floor:3,leather:4,linen:4,metal:5,bronze:5};
  const done=new Set();
  model.traverse(o=>{
    const m=o.material;if(!m||!grains[m.name]||done.has(m))return;
    done.add(m);
    const style=grains[m.name];
    const fragment=style===1?'0.90+0.09*sin(p.x*69.0+sin(p.z*4.0)*.85)+0.03*sin(p.x*203.0+p.y*7.0)'
      :style===2?'0.89+0.10*sin((p.x+p.z*.54)*27.0+sin(p.y*3.7+p.x*1.9)*3.6)+0.036*sin((p.x-p.z)*69.0)'
      :style===3?'0.95+0.043*sin(p.x*93.0+p.z*57.0)*sin(p.y*83.0-p.z*61.0)+0.026*sin(p.x*21.0+p.z*17.0)'
      :style===4?'0.94+0.057*sin(p.x*172.0)*sin(p.z*187.0+p.y*163.0)'
      :'0.95+0.04*sin(p.y*95.0+p.z*35.0)';
    m.customProgramCacheKey=()=> 'atlas-material-'+style;
    m.onBeforeCompile=shader=>{
      shader.vertexShader='varying vec3 atlasPosition;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n atlasPosition=(modelMatrix*vec4(transformed,1.0)).xyz;');
      shader.fragmentShader='varying vec3 atlasPosition;\n'+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n vec3 p=atlasPosition; diffuseColor.rgb*=('+fragment+');');
    };
    m.needsUpdate=true;
  });
}
function start(){
  if(renderer||initFailed)return !!renderer;
  try {
    renderer=new T.WebGLRenderer({antialias:true,powerPreference:'low-power'});
    renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.23;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5));
    const canvas=renderer.domElement;
    canvas.setAttribute('aria-hidden','true');
    canvas.hidden=true;
    mount.prepend(canvas);
    controls=new OrbitControls(perspective,canvas);
    controls.enableDamping=false;
    controls.addEventListener('change',request);
    canvas.addEventListener('webglcontextlost',event=>{event.preventDefault();showFallback('3D 화면을 잠시 불러올 수 없습니다. 도면과 사진은 계속 볼 수 있어요.');});
    canvas.addEventListener('webglcontextrestored',()=>{if(activeObject){placeholder.hidden=true;message('3D 화면이 다시 연결됐습니다.');request();}});
    canvas.addEventListener('pointerdown',event=>{
      if(mode!=='walk'||(event.pointerType==='mouse'&&event.button!==0))return;
      drag=[event.pointerId,event.clientX,event.clientY];
      canvas.setPointerCapture(event.pointerId);
    });
    canvas.addEventListener('pointermove',event=>{
      if(!drag||drag[0]!==event.pointerId||mode!=='walk')return;
      look((drag[1]-event.clientX)*.006,(event.clientY-drag[2])*.006);
      drag=[event.pointerId,event.clientX,event.clientY];
    });
    for(const n of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(n,()=>{drag=null;});
    new ResizeObserver(()=>{
      width=Math.max(1,mount.clientWidth);height=Math.max(1,mount.clientHeight);
      renderer.setSize(width,height,false);
      perspective.aspect=width/height;perspective.updateProjectionMatrix();request();
    }).observe(mount);
    return true;
  } catch(error) {
    initFailed=true;renderer=null;
    showFallback('이 브라우저에서는 3D를 열 수 없습니다. 아래에서 도면과 사진을 확인할 수 있어요.');
    return false;
  }
}
function showFallback(note){
  if(renderer)renderer.domElement.hidden=true;
  pins.hidden=true;
  placeholder.src=selected+'.webp';placeholder.hidden=false;
  message(note);
}
function look(yawDelta,pitchDelta){
  azimuth+=yawDelta;
  pitch=T.MathUtils.clamp(pitch+pitchDelta,-1.39,1.39);
  const dir=new T.Vector3(Math.sin(azimuth)*Math.cos(pitch),Math.sin(pitch),Math.cos(azimuth)*Math.cos(pitch));
  perspective.lookAt(perspective.position.clone().add(dir));request();
}
function roof(){
  const cut=$('#atlas-cut').checked||mode==='plan';
  const showUpper=mode!=='plan'&&!$('#atlas-cut').checked;
  const glass=$('#atlas-glass').checked;
  activeObject?.traverse(node=>{
    if(node.name.startsWith('CUT_'))node.visible=!cut;
    if(node.name.startsWith('TOWER_'))node.visible=showUpper;
    if(node.name.startsWith('GLAZE_'))node.visible=mode==='plan'?false:glass;
  });
  mount.dataset.cut=String(cut);
  request();
}
function position(){
  const v=data[selected];
  if(controls)controls.enabled=mode==='orbit';
  mount.dataset.view=mode;
  if(renderer)renderer.domElement.style.cursor=mode==='plan'?'default':'grab';
  if(mode==='walk'){
    const s=v.stops[stop];
    const d=vec(s[3]).sub(vec(s[2])).normalize();
    azimuth=Math.atan2(d.x,d.z);pitch=Math.asin(d.y);
    perspective.position.copy(vec(s[2]));perspective.fov=66;perspective.updateProjectionMatrix();look(0,0);
    $('#atlas-view-note').textContent=s[1]+' 드래그하거나 방향키를 눌러 주변을 둘러볼 수 있어요.';
  } else if(mode==='orbit'){
    perspective.position.copy(vec(v.out));perspective.fov=46;perspective.updateProjectionMatrix();
    if(controls){controls.target.copy(vec(v.center));controls.minDistance=1.9;controls.maxDistance=v.radius*2.1;controls.update();}
    $('#atlas-view-note').textContent='드래그해서 회전하고, 휠이나 두 손가락으로 확대합니다.';
  } else {
    $('#atlas-view-note').textContent=selected==='seagram'?'타워를 걷어 내고 광장과 1층을 위에서 봅니다.':'지붕을 걷어 낸 실제 3D 모델의 위쪽 시점입니다.';
    setPlanCamera();
  }
  roof();
}
function sync(){
  const v=data[selected];
  $('#atlas-work-name').textContent=v.title;
  $('#atlas-work-en').textContent=v.en;
  $('#atlas-grade').textContent=v.grade;
  $('#atlas-cut-label').textContent=selected==='seagram'?'상부·천장 숨기기':'지붕 숨기기';
  workButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.building===selected)));
  layerButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===mode)));
  $('#atlas-previous').disabled=stop===0||mode!=='walk';
  $('#atlas-next').disabled=stop===v.stops.length-1||mode!=='walk';
  $$('#atlas-stops button').forEach((b,i)=>b.setAttribute('aria-pressed',String(mode==='walk'&&stop===i)));
  $('#atlas-glb').href='models/'+selected+'.glb';
  $('#atlas-dxf').href='models/'+selected+'-study.dxf';
  $('#atlas-blend').hidden=selected!=='farnsworth';
}
async function load(key){
  if(!start())return;
  triggered=true;
  if(key===loaded&&activeObject){position();return;}
  if(key===loading)return;
  loading=key;loadFailed=false;
  if(activeObject)scene.remove(activeObject);
  activeObject=null;loaded=null;
  showFallback('조작 가능한 3D 모델을 불러오는 중입니다.');
  const canvas=renderer.domElement;
  canvas.hidden=true;
  try{
    if(!cache.has(key))cache.set(key,loader.loadAsync('models/'+key+(key==='farnsworth'?'-lite':'')+'.glb').then(g=>{addSurfaceDetail(g.scene);return g.scene;}));
    const next=await cache.get(key);
    if(key!==selected||loading!==key)return;
    loading=null;activeObject=next;loaded=key;scene.add(next);
    placeholder.hidden=true;
    mount.dataset.model=key;
    message('');
    position();
  }catch(error){
    cache.delete(key);
    if(key!==selected||loading!==key)return;
    loading=null;loadFailed=true;showFallback('3D 모델을 불러오지 못했습니다. 바깥 또는 3D 평면 버튼을 눌러 다시 시도할 수 있어요.');
  }
}
function makeButtons(spec,el,choose){
  el.replaceChildren();
  spec.forEach(([label],i)=>{
    const b=document.createElement('button');b.type='button';b.textContent=label;
    b.setAttribute('aria-pressed','false');b.addEventListener('click',()=>choose(i));el.append(b);
  });
}
function displayDocument(){
  const docs=data[selected].docs;
  const [title,img,credit,url,license,licenseUrl]=docs[docIndex];
  const doc=$('#atlas-doc-image');const sheet=$('#atlas-sheet');const accompanying=$('#atlas-live-doc');
  $$('#atlas-docs button').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===docIndex)));
  $('#atlas-doc-name').textContent=title;
  $('#atlas-credit').textContent=credit;
  $('#atlas-doc-link').href=url;
  $('#atlas-license').textContent=license;
  $('#atlas-license').href=licenseUrl||url;
  sheet.hidden=!img;accompanying.hidden=!!img;$('#atlas-paper-tools').hidden=!img;
  if(img){doc.src='field/'+img;doc.alt=data[selected].title+' '+title;}
  else{doc.removeAttribute('src');doc.alt='';}
  setDocumentSize(100);
}
function setDocumentSize(size){
  docScale=T.MathUtils.clamp(size,100,320);
  $('#atlas-doc-image').style.width=docScale+'%';
  $('#atlas-scale').textContent=docScale+'%';
  $('#atlas-doc-in').disabled=docScale===320;
  $('#atlas-doc-out').disabled=docScale===100;
  if(docScale===100){const sheet=$('#atlas-sheet');sheet.scrollLeft=0;sheet.scrollTop=0;}
}
function select(key,force=true){
  if(!data[key])return;
  selected=key;mode='orbit';stop=0;planScale=1;docIndex=0;
  $('#atlas-cut').checked=false;$('#atlas-glass').checked=true;
  makeButtons(data[selected].stops,$('#atlas-stops'),chooseStop);
  pins.replaceChildren();
  data[selected].stops.forEach(([name],i)=>{
    const pin=document.createElement('button');pin.type='button';
    pin.textContent=String(i+1);pin.setAttribute('aria-label',name+' 시점으로 이동');
    pin.title=name;pin.addEventListener('click',()=>chooseStop(i));pins.append(pin);
  });
  pins.hidden=true;
  makeButtons(data[selected].docs,$('#atlas-docs'),i=>{docIndex=i;displayDocument();});
  displayDocument();sync();position();
  if(force||triggered)load(key);
}
function chooseStop(i){
  if(i<0||i>=data[selected].stops.length)return;
  stop=i;mode='walk';sync();position();if(!activeObject)load(selected);
}
function setMode(next){
  mode=next;planScale=1;sync();position();if(!activeObject||loadFailed)load(selected);
}
function zoom(step){
  if(mode==='plan'){planScale=T.MathUtils.clamp(planScale*(1+step*.15),.29,2);request();}
  else if(mode==='walk'){perspective.fov=T.MathUtils.clamp(perspective.fov+step*7,33,88);perspective.updateProjectionMatrix();request();}
  else if(controls){
    const offset=perspective.position.clone().sub(controls.target);
    const length=T.MathUtils.clamp(offset.length()*(1+step*.17),controls.minDistance,controls.maxDistance);
    perspective.position.copy(controls.target).add(offset.setLength(length));controls.update();request();
  }
}
workButtons.forEach(b=>b.addEventListener('click',()=>select(b.dataset.building)));
layerButtons.forEach(b=>b.addEventListener('click',()=>setMode(b.dataset.view)));
$$('[data-explore]').forEach(b=>b.addEventListener('click',()=>select(b.dataset.explore)));
$('#atlas-cut').addEventListener('change',roof);$('#atlas-glass').addEventListener('change',roof);
$('#atlas-previous').addEventListener('click',()=>chooseStop(stop-1));
$('#atlas-next').addEventListener('click',()=>chooseStop(stop+1));
$('#atlas-reset').addEventListener('click',()=>{planScale=1;position();});
$('#atlas-zoom-in').addEventListener('click',()=>zoom(-1));
$('#atlas-zoom-out').addEventListener('click',()=>zoom(1));
$('#atlas-doc-in').addEventListener('click',()=>setDocumentSize(docScale+55));
$('#atlas-doc-out').addEventListener('click',()=>setDocumentSize(docScale-55));
$('#atlas-doc-reset').addEventListener('click',()=>setDocumentSize(100));
mount.addEventListener('keydown',event=>{
  if(event.target!==mount)return;
  const move={ArrowLeft:[.13,0],ArrowRight:[-.13,0],ArrowUp:[0,.11],ArrowDown:[0,-.11]}[event.key];
  if(!move)return;
  if(mode==='walk'){event.preventDefault();look(...move);}
  else if(mode==='orbit'&&controls){
    event.preventDefault();
    const q=new T.Spherical().setFromVector3(perspective.position.clone().sub(controls.target));
    q.theta+=move[0];q.phi=T.MathUtils.clamp(q.phi+move[1],.08,Math.PI*.91);
    perspective.position.copy(controls.target).add(new T.Vector3().setFromSpherical(q));controls.update();request();
  }
});
select(selected,false);
if('IntersectionObserver'in window){
  const startWhenVisible=new IntersectionObserver(entries=>{
    if(entries.some(e=>e.isIntersecting)){startWhenVisible.disconnect();if(!triggered)load(selected);}
  },{rootMargin:'180px'});
  startWhenVisible.observe(ui);
} else load(selected);
