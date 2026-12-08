import * as THREE from 'three';

const sceneInfo={
 farnsworth:{title:'판스워스 하우스 · 거실',label:'The living room · 1951',note:'목재 코어 옆에서 햇빛이 유리벽을 넘어 오는 방향을 살펴보세요.',photo:'field/farnsworth-interior.jpg',photoText:'Carol M. Highsmith의 판스워스 거실 사진',source:'https://www.loc.gov/item/2010630501/'},
 barcelona:{title:'바르셀로나 파빌리온 · 오닉스 홀',label:'The onyx room · 1929',note:'금빛 오닉스 벽, 석재 바닥, 얇은 기둥이 들어오는 빛에 어떻게 반응하는지 보세요.',photo:'field/barcelona-interior.jpg',photoText:'Mcginnly의 복원 파빌리온 내부 사진',source:'https://commons.wikimedia.org/wiki/File:Barcelona_Pavilion_interior.jpg'},
 seagram:{title:'시그램 빌딩 · 1층 로비',label:'Ground-floor lobby · 1958',note:'엘리베이터 문, 돌 벽과 천장의 빛이 광장과 이어지는 로비를 재구성했습니다.',photo:'field/seagram-photo.jpg',photoText:'Epicgenius의 시그램 빌딩 현장 사진',source:'https://s-media.nyc.gov/agencies/lpc/lp/1665.pdf'}
};
const $=q=>document.querySelector(q);
const stage=$('#pano-stage'), msg=$('#pano-status'), fallback=$('#pano-fallback');
const buttons=[...document.querySelectorAll('[data-panorama]')];
const panel=$('#interior-lens'), full=$('#pano-fullscreen');
const loader=new THREE.TextureLoader(), images=new Map();
const mobilePano=matchMedia('(max-width: 720px)').matches || Boolean(navigator.connection?.saveData);
let lastWidth=0,lastHeight=0;
let key='farnsworth', active='', revision=0, renderer, mesh, scene, camera, uniforms, starting=false, frame=0;
let yaw=0,pitch=0,fov=.553, drag=null, expanded=false, fallbackOpen=false;
const vert='varying vec2 frameUV; void main(){ frameUV=uv; gl_Position=vec4(position.xy,0.,1.); }';
const frag=`
uniform sampler2D panorama;
uniform float yaw,pitch,fov,aspect;
varying vec2 frameUV;
const float PI=3.141592653589793;
void main(){
 vec2 uv=(2.*frameUV-1.)*fov;
 vec3 v=normalize(vec3(uv.x*aspect,uv.y,1.));
 float cp=cos(pitch),sp=sin(pitch),cy=cos(yaw),sy=sin(yaw);
 vec3 q=vec3(v.x,v.y*cp+v.z*sp,v.z*cp-v.y*sp);
 vec3 d=vec3(q.x*cy+q.z*sy,q.y,q.z*cy-q.x*sy);
 vec2 sampleUV=vec2(.5+atan(d.x,d.z)/(2.*PI),.5+asin(clamp(d.y,-1.,1.))/PI);
 gl_FragColor=texture2D(panorama,sampleUV);
 #include <colorspace_fragment>
}
`;
function request(){
  if(frame||!renderer||!active)return;
  frame=requestAnimationFrame(()=>{
    frame=0;
    const w=Math.max(1,stage.clientWidth),h=Math.max(1,stage.clientHeight);
    if(lastWidth!==w||lastHeight!==h){renderer.setSize(w,h,false);lastWidth=w;lastHeight=h;}
    uniforms.aspect.value=w/h;uniforms.yaw.value=yaw;uniforms.pitch.value=pitch;uniforms.fov.value=fov;
    renderer.render(scene,camera);stage.dataset.frame=String(renderer.info.render.frame);
    stage.dataset.yaw=yaw.toFixed(3);
    stage.dataset.pitch=pitch.toFixed(3);
  });
}
function fail(text){
 active='';stage.removeAttribute('data-ready');fallback.hidden=false;msg.textContent=text;
 if(renderer)renderer.domElement.hidden=true;
}
function start(){
 if(renderer)return true;
 if(starting)return false;
 starting=true;
 try {
  renderer=new THREE.WebGLRenderer({antialias:false,powerPreference:'low-power'});
  renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.65));renderer.outputColorSpace=THREE.SRGBColorSpace;
  scene=new THREE.Scene();camera=new THREE.Camera();
  uniforms={panorama:{value:null},yaw:{value:0},pitch:{value:0},fov:{value:fov},aspect:{value:1}};
  mesh=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms,vertexShader:vert,fragmentShader:frag,depthTest:false,depthWrite:false,toneMapped:false}));mesh.frustumCulled=false;scene.add(mesh);
  const canvas=renderer.domElement;canvas.hidden=true;canvas.setAttribute('aria-hidden','true');stage.prepend(canvas);
  new ResizeObserver(request).observe(stage);
  canvas.addEventListener('webglcontextlost',event=>{event.preventDefault();fail('360° 뷰어 연결이 끊겼습니다. 사진은 계속 볼 수 있어요.');});
  canvas.addEventListener('webglcontextrestored',()=>{select(key);});
  return true;
 }catch(error){renderer=null;fail('360° 뷰어를 열 수 없어 참고 사진을 보여드립니다.');return false;}
}
function reset(){yaw=0;pitch=0;fov=.553;request();}
function turn(x,y){yaw+=x;pitch=THREE.MathUtils.clamp(pitch+y,-1.459,1.459);request();}
function zoom(delta){fov=THREE.MathUtils.clamp(fov+delta,.25,.89);request();}
async function select(next,go=true){
 if(!sceneInfo[next])return;
 const info=sceneInfo[next]; key=next;
 $('#pano-name').textContent=info.title;$('#pano-kicker').textContent=info.label;$('#pano-note').textContent=info.note;
 fallback.src=info.photo;fallback.alt=info.photoText;
 $('#pano-ref').href=info.source;
 $('#pano-original').href='panoramas/'+key+'.jpg';
 buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.panorama===key)));
 if(!go)return;
 const version=++revision;
 if(!start())return;
 fail('렌더링된 360° 장면을 여는 중입니다.');
 try {
   if(!images.has(key))images.set(key,loader.loadAsync('panoramas/'+key+(mobilePano?'-mobile.webp':'.jpg')).catch(error=>{if(!mobilePano)throw error;return loader.loadAsync('panoramas/'+key+'.jpg');}).then(tex=>{
     tex.colorSpace=THREE.SRGBColorSpace;tex.wrapS=THREE.RepeatWrapping;tex.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),4);
     return tex;
   }));
   const result=await images.get(key);
   if(version!==revision)return;
   uniforms.panorama.value=result;active=next;stage.dataset.ready=next;
   renderer.domElement.hidden=false;fallback.hidden=true;msg.textContent='';reset();
 } catch(error) {images.delete(next);if(version===revision)fail('이 장면을 불러오지 못했습니다. 다시 시도하거나 참고 사진을 확인하세요.');}
}
function expand(open){
 if(open===expanded)return;
 expanded=open;panel.classList.toggle('pano-expanded',open);
 document.body.classList.toggle('pano-lock',open);full.setAttribute('aria-pressed',String(open));
 full.textContent=open?'전체화면 닫기':'전체화면';
 if(open){
  panel.setAttribute('role','dialog');panel.setAttribute('aria-modal','true');
  $('#pano-expand-note').hidden=false;stage.focus();
 }else{
  panel.removeAttribute('role');panel.removeAttribute('aria-modal');
  $('#pano-expand-note').hidden=true;full.focus();
 }
 request();
}
stage.addEventListener('pointerdown',e=>{
 if(!active||(e.pointerType==='mouse'&&e.button!==0))return;
 drag=[e.pointerId,e.clientX,e.clientY];stage.setPointerCapture(e.pointerId);
});
stage.addEventListener('pointermove',e=>{
 if(!drag||e.pointerId!==drag[0])return;
 turn((drag[1]-e.clientX)*.005,(e.clientY-drag[2])*.005);drag=[e.pointerId,e.clientX,e.clientY];
});
for(const n of ['pointerup','pointercancel','lostpointercapture'])stage.addEventListener(n,()=>{drag=null;});
stage.addEventListener('keydown',e=>{
 const direction={ArrowLeft:[-.19,0],ArrowRight:[.19,0],ArrowUp:[0,.16],ArrowDown:[0,-.16]}[e.key];
 if(direction){e.preventDefault();turn(...direction);}
});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&expanded){e.preventDefault();expand(false);return;}
 if(e.key==='Tab'&&expanded){
  const focusables=[...panel.querySelectorAll('button:not([disabled]), a[href], [tabindex="0"]')].filter(a=>!a.hidden&&a.getClientRects().length);
  const end=e.shiftKey?focusables[0]:focusables.at(-1);
  if(document.activeElement===end){e.preventDefault();(e.shiftKey?focusables.at(-1):focusables[0]).focus();}
 }
});
buttons.forEach(b=>b.addEventListener('click',()=>select(b.dataset.panorama)));
document.querySelectorAll('[data-pano-open]').forEach(a=>a.addEventListener('click',()=>select(a.dataset.panoOpen)));
full.addEventListener('click',()=>expand(!expanded));
$('#pano-home').addEventListener('click',reset);
$('#pano-minus').addEventListener('click',()=>zoom(.09));
$('#pano-plus').addEventListener('click',()=>zoom(-.09));
select(key,false);
if('IntersectionObserver'in window){
 const obs=new IntersectionObserver(eq=>{
  if(eq.some(e=>e.isIntersecting)){obs.disconnect();if(!revision)select(key);}
 },{rootMargin:'240px'});
 obs.observe(panel);
}else select(key);
