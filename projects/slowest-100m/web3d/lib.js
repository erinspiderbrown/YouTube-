import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
export {THREE};
export const W=1920,H=1080;
export const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;document.body.appendChild(R.domElement);
export const S=new THREE.Scene();
const sky=document.createElement('canvas');sky.width=16;sky.height=512;{const c=sky.getContext('2d'),g=c.createLinearGradient(0,0,0,512);g.addColorStop(0,'#3f6f9f');g.addColorStop(.42,'#9dbdd6');g.addColorStop(.5,'#dfe6e6');g.addColorStop(1,'#c9d0cf');c.fillStyle=g;c.fillRect(0,0,16,512);}
const st=new THREE.CanvasTexture(sky);st.colorSpace=THREE.SRGBColorSpace;S.add(new THREE.Mesh(new THREE.SphereGeometry(600,24,16),new THREE.MeshBasicMaterial({map:st,side:THREE.BackSide,fog:false})));
S.fog=new THREE.Fog('#cfd9dd',90,420);
S.add(new THREE.HemisphereLight('#dfeeff','#a8644c',1.5));
export const sun=new THREE.DirectionalLight('#fff3dc',3.1);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;S.add(sun,sun.target);
export function sunAt(x,z,r=16){sun.position.set(x-22,34,z+24);sun.target.position.set(x,0,z);const c=sun.shadow.camera;c.left=c.bottom=-r;c.right=c.top=r;c.near=1;c.far=110;c.updateProjectionMatrix();}
// ---- track: home straight runs along x from 0 (100 m start) to 100 (finish); bend behind x<0. lanes stack in +z outwards
export const LW=1.22,R0=36.5;
function noise(w,h,base,amp){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),d=x.createImageData(w,h);let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<w*h;i++){const n=(r()-.5)*amp;for(let k=0;k<3;k++)d.data[i*4+k]=base[k]+n;d.data[i*4+3]=255;}x.putImageData(d,0,0);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;}
const red=noise(256,256,[176,66,50],34),grass=noise(256,256,[74,122,56],44);red.repeat.set(.6,.6);grass.repeat.set(.35,.35);
const mr=new THREE.MeshStandardMaterial({map:red,roughness:.95}),mg=new THREE.MeshStandardMaterial({map:grass,roughness:1}),mroof=new THREE.MeshBasicMaterial({color:'#dfe4e7'}),mw=new THREE.MeshStandardMaterial({color:'#f4f2ec',roughness:.8,polygonOffset:true,polygonOffsetFactor:-2});
const flat=(g,m,y=0)=>{const o=new THREE.Mesh(g,m);o.rotation.x=-Math.PI/2;o.position.y=y;o.receiveShadow=true;S.add(o);return o;};
// oval path: inner edge of lane 1. straight z=0 for x in [A0,A1]; bend centre (A0,-R0)
export const A0=0,A1=84.39+15.61;
function ring(rad,x0,x1){const s=new THREE.Shape();const c=-R0;s.moveTo(x0,-(c+rad));s.lineTo(x1,-(c+rad));s.absarc(x1,-c,rad,-Math.PI/2,Math.PI/2,false);s.lineTo(x0,-(c-rad));s.absarc(x0,-c,rad,Math.PI/2,Math.PI*1.5,false);return s;}
{const s=ring(R0+8*LW+1,A0,A1);s.holes.push(new THREE.Path(ring(R0-.05,A0,A1).getPoints(90)));flat(new THREE.ShapeGeometry(s,90),mr,0);
 const g=new THREE.Shape();g.moveTo(-400,-400);g.lineTo(500,-400);g.lineTo(500,400);g.lineTo(-400,400);flat(new THREE.ShapeGeometry(g),mg,-.03);
 for(let i=0;i<=8;i++){const r=R0+i*LW,a=ring(r+.025,A0,A1);a.holes.push(new THREE.Path(ring(r-.025,A0,A1).getPoints(120)));flat(new THREE.ShapeGeometry(a,120),mw,.006);}
 for(const x of [0,100]){const l=flat(new THREE.PlaneGeometry(.09,8*LW),mw,.008);l.position.set(x,.008,4*LW);}
 const ch=flat(new THREE.PlaneGeometry(.05,8*LW),mw,.008);ch.position.set(50,.008,4*LW);ch.visible=false;
 const ex=flat(new THREE.PlaneGeometry(40,8*LW+1),mr,-.001);ex.position.set(118,-.001,4*LW);ex.visible=false;}
// stands: soft banks with crowd speckle
{const c=document.createElement('canvas');c.width=2048;c.height=256;const x=c.getContext('2d');x.fillStyle='#5d6f86';x.fillRect(0,0,2048,256);let s=3;const r=()=>(s=(s*48271)%2147483647)/2147483647;const pal=['#8a9bb0','#c9c3b8','#40506a','#a0574d','#d9dde0','#6f7f94','#2e3a4e','#b9a58a'];for(let j=0;j<22;j++)for(let i=0;i<340;i++){if(r()<.3)continue;x.fillStyle=pal[r()*8|0];x.fillRect(i*6+r()*2,j*11+4+r()*2,4,7);}
 const t=new THREE.CanvasTexture(c);t.wrapS=THREE.RepeatWrapping;t.repeat.x=3;t.colorSpace=THREE.SRGBColorSpace;const m=new THREE.MeshStandardMaterial({map:t,roughness:1,side:THREE.DoubleSide});
 const bank=(w,px,pz,ry)=>{const g=new THREE.Group(),p=new THREE.Mesh(new THREE.PlaneGeometry(w,24),m);p.rotation.x=-.95;p.position.y=8.2;g.add(p);const wl=new THREE.Mesh(new THREE.PlaneGeometry(w,1.5),new THREE.MeshStandardMaterial({color:'#23467c',roughness:.7}));wl.position.set(0,.75,9.9);g.add(wl);const rf=new THREE.Mesh(new THREE.BoxGeometry(w,.7,15),mroof);rf.position.set(0,21,-8);g.add(rf);g.position.set(px,0,pz);g.rotation.y=ry;S.add(g);};
 bank(210,50,-98,0);bank(210,50,34,Math.PI);bank(110,-66,-36,Math.PI/2);bank(110,166,-36,-Math.PI/2);}
// path for a runner: s metres before the finish (0..200) in lane L
export function at(toGo,L){const z=(L-.5)*LW;if(toGo<=100)return{x:100-toGo,z,ry:Math.PI/2};const r=R0+z,a=(toGo-100)/(R0+.3);/* lane 1 measure, drawn in any lane */return{x:-Math.sin(a)*r,z:-R0+Math.cos(a)*r,ry:Math.PI/2+a};}
// ---- people
let G;export async function load(){G=await new GLTFLoader().loadAsync('Xbot.glb');}
export function person({skin='#6b4430',top='#7fb2dc',sleeve=null,shorts='#7fb2dc',leg=null,shoe='#1f9a63',hair='#17110e',hijab=null,long=false,man=false,h=1}){
 const o=clone(G.scene);o.scale.setScalar(h);const col=new THREE.Color();
 const C=c=>new THREE.Color(c);const cs=C(skin),ct=C(top),cl=C(sleeve||skin),ch=C(shorts),cg=C(leg||skin),co=C(shoe),cr=C(hijab||hair);
 o.traverse(m=>{if(!m.isMesh)return;m.castShadow=true;m.frustumCulled=false;const g=m.geometry=m.geometry.clone(),p=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,b=m.skeleton.bones,a=new Float32Array(p.count*3);
  for(let i=0;i<p.count;i++){let k=0;for(let j=1;j<4;j++)if(sw.getComponent(i,j)>sw.getComponent(i,k))k=j;const n=b[si.getComponent(i,k)].name.replace('mixamorig','');
   let c=cs;if(/Head/.test(n))c=cs;else if(/Neck/.test(n))c=hijab?cr:cs;else if(/Spine|Shoulder/.test(n))c=ct;else if(/ForeArm/.test(n))c=cl;else if(/Arm/.test(n))c=(sleeve||long)?(sleeve?cl:ct):ct;else if(/Hips/.test(n))c=ch;else if(/UpLeg/.test(n))c=ch;else if(/Leg/.test(n))c=cg;else if(/Foot|Toe/.test(n))c=co;
   c.toArray(a,i*3);}
  if(man){const zs=[];for(let i=0;i<p.count;i++)zs.push(p.getZ(i));let n1=Math.max(...zs),n0=Math.min(...zs);window.bb=[n0,n1];
   for(let i=0;i<p.count;i++){let k=0;for(let j=1;j<4;j++)if(sw.getComponent(i,j)>sw.getComponent(i,k))k=j;const n=b[si.getComponent(i,k)].name.replace('mixamorig','');const u=man;if(/Spine/.test(n)){const z=p.getZ(i);if(z>u.f)p.setZ(i,u.f+(z-u.f)*.25);p.setX(i,p.getX(i)*1.12);}else if(/Hips|UpLeg/.test(n)){const z=p.getZ(i);if(z<-u.b)p.setZ(i,-u.b+(z+u.b)*.35);p.setX(i,p.getX(i)*.93);}}g.computeVertexNormals();}
  g.setAttribute('color',new THREE.BufferAttribute(a,3));m.material=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.78,metalness:0});});
 const B={};o.traverse(b=>{if(b.isBone)B[b.name.replace('mixamorig','')]=b;});
 const hd=B.Head;{const g=new THREE.Mesh(new THREE.SphereGeometry(1,28,20,0,7,0,hijab?2.05:1.45),new THREE.MeshStandardMaterial({color:hijab||hair,roughness:.9,side:THREE.DoubleSide}));
  const u=1/hd.getWorldScale(new THREE.Vector3()).x*h;g.scale.set(.112*u,.135*u,.128*u);g.position.set(0,.085*u,hijab?-.012*u:-.014*u);g.rotation.x=-.42;g.castShadow=true;hd.add(g);}
 S.add(o);const mx=new THREE.AnimationMixer(o),act={};for(const n of ['run','walk','idle']){const a=mx.clipAction(THREE.AnimationClip.findByName(G.animations,n));act[n]=a;a.play();a.setEffectiveWeight(0);}
 const RB=Object.values(B).map(b=>[b,b.quaternion.clone(),b.position.clone()]);return{o,B,mx,act,pose(n,t){mx.stopAllAction();for(const [b,q,p] of RB){b.quaternion.copy(q);b.position.copy(p);}for(const k in act)act[k].reset().play();for(const k in act)act[k].setEffectiveWeight(k==n?1:0);mx.setTime(t);o.updateMatrixWorld(true);},put(p){o.position.set(p.x,p.y||0,p.z);o.rotation.set(0,p.ry,0);}};
}
// rotate a bone so its +y axis (towards its child) points along world dir
const q1=new THREE.Quaternion(),q2=new THREE.Quaternion(),v1=new THREE.Vector3(),v2=new THREE.Vector3();
const pA=new THREE.Vector3(),pB=new THREE.Vector3();
export function aim(b,dir,w=1){const c=b.children.filter(x=>x.isBone),k=c.find(x=>/Middle|ToeBase|Head$/.test(x.name))||c[0];b.updateWorldMatrix(true,true);b.getWorldPosition(pA);k.getWorldPosition(pB);v1.subVectors(pB,pA).normalize();v2.copy(dir).normalize();q1.setFromUnitVectors(v1,v2);b.getWorldQuaternion(q2);q1.multiply(q2);b.parent.getWorldQuaternion(q2).invert();q1.premultiply(q2);b.quaternion.slerp(q1,w);b.updateWorldMatrix(false,true);}
export function fwd(ry,f,u,s=0){return new THREE.Vector3(Math.sin(ry)*f+Math.cos(ry)*s,u,Math.cos(ry)*f-Math.sin(ry)*s);}
// running on hands and feet: gallop
export function quad(p,pos,ph){p.pose('idle',0);p.put(pos);const ry=pos.ry,B=p.B,a=ph*Math.PI*2,s=Math.sin(a),c=Math.cos(a);
 p.o.position.y=-.41+.05*Math.abs(s);p.o.updateMatrixWorld(true);
 aim(B.Spine,fwd(ry,1,.10+.16*s));aim(B.Spine1,fwd(ry,1,.02+.06*s));aim(B.Spine2,fwd(ry,1,-.04));aim(B.Neck,fwd(ry,1,.35));aim(B.Head,fwd(ry,1,.9));
 for(const [n,d] of [['Left',.5],['Right',0]]){const sd=n=='Left'?.12:-.12;const x=Math.sin(a+d),l=Math.max(0,Math.cos(a+d));aim(B[n+'Shoulder'],fwd(ry,.2,-.2,sd*5));aim(B[n+'Arm'],fwd(ry,.62*x+.08,-1+.1*l,sd));aim(B[n+'ForeArm'],fwd(ry,.55*x-.1+.25*l,-1+.35*l,0));aim(B[n+'Hand'],fwd(ry,.9,-.5));
  const y=Math.sin(a+Math.PI*.95+d),k=Math.max(0,Math.cos(a+Math.PI*.95+d));aim(B[n+'UpLeg'],fwd(ry,.75*y+.42,-1,sd*.7));aim(B[n+'Leg'],fwd(ry,.55*y-.62-.6*k,-1+.5*k));aim(B[n+'Foot'],fwd(ry,.8,-.55-.5*k));}
}
export const cam=new THREE.PerspectiveCamera(35,W/H,.1,900);
export const ez=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};export const mix=(a,b,t)=>a+(b-a)*t;
export const key=(t,K)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<=K[i][0]){const u=ez((t-K[i-1][0])/(K[i][0]-K[i-1][0]));return K[i].slice(1).map((v,j)=>mix(K[i-1][j+1],v,u));}return K[K.length-1].slice(1);};
// plain white labels drawn in screen space over the picture
const ov=document.createElement('canvas');ov.width=W;ov.height=H;ov.style.cssText='position:absolute;left:0;top:0';document.body.appendChild(ov);const ctx=ov.getContext('2d');
export function clear(){ctx.clearRect(0,0,W,H);}
export function text(s,x,y,sz,b=1,al='center',a=1){ctx.globalAlpha=a;ctx.font=`${b?'700':'400'} ${sz}px "Liberation Sans"`;ctx.textAlign=al;ctx.shadowColor='rgba(0,0,0,.75)';ctx.shadowBlur=sz*.4;ctx.fillStyle='#fff';ctx.fillText(s,x,y);ctx.fillText(s,x,y);ctx.globalAlpha=1;}
export function label(v,l1,l2,a=1,dy=0){const p=v.clone().project(cam);if(p.z>1||a<=0)return;const x=(p.x+1)/2*W,y=(1-p.y)/2*H+dy;text(l1,x,y-(l2?34:0),38,1,'center',a);if(l2)text(l2,x,y,29,0,'center',a*.95);}
export function corner(){text('Animation',W-60,1048,21,0,'right',.8);}
export const head=p=>p.B.Head.getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(0,.42,0));
export function draw(){R.render(S,cam);corner();}
