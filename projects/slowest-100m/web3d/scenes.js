import * as L from './lib.js';const {THREE,S,cam,at,person,quad,key,ez,mix,label,text,head,sunAt}=L;
const NAS={top:'#86b9e2',sleeve:'#f1f3f5',shorts:'#86b9e2',leg:'#15151a',shoe:'#1f9a63',hijab:'#101014',h:.93,man:{f:.1,b:.075}};
const look=(a,b)=>{cam.position.set(a[0],a[1],a[2]);cam.lookAt(b[0],b[1],b[2]);};const fov=f=>{cam.fov=f;cam.updateProjectionMatrix();};
const clk=s=>s.toFixed(2);
const run=(p,pos,t,v)=>{p.pose('run',t*(.75+v*.07));p.put(pos);};
// stand with one arm reaching; side -1 right / 1 left
const arm=(p,side,ry,f,u,w=1)=>{const n=side>0?'Left':'Right';L.aim(p.B[n+'Arm'],L.fwd(ry,f,u,side*.12),w);L.aim(p.B[n+'ForeArm'],L.fwd(ry,f,u+.12,0),w);L.aim(p.B[n+'Hand'],L.fwd(ry,f,u+.1,0),w);};
const baton=()=>{const g=new THREE.Mesh(new THREE.CylinderGeometry(.019,.019,.29,24),new THREE.MeshStandardMaterial({color:'#e9ecef',metalness:.55,roughness:.28}));g.castShadow=true;S.add(g);return g;};
export const SC={
 two(){const n=person(NAS),f=person({skin:'#5a3826',top:'#2f4fae',shorts:'#2f4fae',hair:'#15100d',shoe:'#f2f2f2',man:{f:.1,b:.075}});return{dur:10,fr(t){t*=1.33;
  const T=Math.min(23.2,key(t,[[0,0],[1.2,1.2],[7.5,17.3],[11.2,21.34],[13,22.3]])[0]);const gf=Math.max(-9,200-200*T/21.34),gn=Math.max(-9,100-100*T/21.81);
  const a=at(gf,5),b=at(gn,4);run(f,a,T,9.4);run(n,b,T,4.6);
  const c=key(t,[[0,-44,30,40,-12,0,-22],[4.2,12,36,48,18,0,-10],[6.2,54,20,44,52,0,1],[8.2,80,9,27,79,0,4],[10,100.5,1.7,14.2,95,1.15,5.2],[13,102.5,1.6,13.4,99.3,1.15,5.2]]);look(c.slice(0,3),c.slice(3));fov(key(t,[[0,40],[7,36],[9.6,33],[13,31]])[0]);sunAt(t<8?(a.x+b.x)/2:96,t<8?(a.z+b.z)/2:5,t<8?60:14);
  return()=>{label(head(f),'Flo-Jo','200 meters, 1988',1);label(head(n),'Nasra','100 meters',1);text(clk(Math.min(T,21.81)),110,985,62,1,'left');if(T>=21.34)text('Flo-Jo 21.34',110,900,34,0,'left',ez((t-11.2)/.4));}}}},
 half(){const n=person(NAS),w=person({skin:'#4d3122',top:'#1fae62',shorts:'#2a47b8',hair:'#120d0b',shoe:'#e9683a',man:{f:.1,b:.075}});return{dur:5.5,fr(t){t*=1.5;const T=Math.min(11.58,9.9+t*.95);const e=t>1.77?0:1;
  const gw=100-100*T/11.58,gn=100-100*T/21.81;const a=at(gw,3),b=at(gn,4);run(w,a,T,8.6);run(n,b,T,4.6);
  const c=key(t,[[0,108,2.2,11,96,1.1,3.4],[1.8,109,2.2,10,98,1.1,3.4],[4.4,60.5,2.0,11.5,53.5,1.15,4.4],[7,59.5,1.8,10.2,53.2,1.15,4.3]]);look(c.slice(0,3),c.slice(3));fov(33);sunAt(c[3],4);
  return()=>{label(head(w),'Winner','100 meters',1-ez((t-2.2)/.5));label(head(n),'Nasra','about 53 meters',ez((t-3.2)/.5));text(clk(T),110,985,62,1,'left');}}}},
 quad1(){const m=person({skin:'#d7a684',top:'#23262c',shorts:'#23262c',hair:'#15110f',shoe:'#e7e7e7',man:{f:.075,b:.06}});return{dur:6.5,fr(t){const T=14.55-4.3+t;const g=100-100*T/14.55;const a=at(Math.max(g,-12),4);quad(m,a,T*2.7);const x=Math.min(a.x,103);look([x+5.2-t*.25,1.0+t*.06,9.4],[x+.2,.62,4.3]);fov(27);sunAt(x,4);return()=>{label(head(m),'100m on hands and feet',"Men's record",1,-6);text(clk(Math.min(T,14.55)),110,985,62,1,'left');}}}},
 quad2(){const n=person(NAS),m=person({skin:'#d9ab8a',top:'#a83a55',shorts:'#23262c',hair:'#3a2418',shoe:'#e7e7e7',h:.95,man:{f:.09,b:.07}});return{dur:7.5,fr(t){const T=21.81-4.6+t*.95;const a=at(100-100*T/22,5),b=at(100-100*T/21.81,4);quad(m,a,T*2.1);run(n,b,T,4.6);const c=key(t,[[0,90,1.3,11.5,82,.9,4.8],[4.8,106.6,1.05,9.6,100,.9,4.8],[7.5,109,1.05,9.2,103,.9,4.8]]);look(c.slice(0,3),c.slice(3));fov(28);sunAt(c[3],5);return()=>{label(head(n),'Nasra','21.81',1);label(head(m),"Women's record, hands and feet",'22.00',1,330);text(clk(Math.min(T,22)),110,985,62,1,'left');}}}},
 kathy(){const k=person({skin:'#dcae90',top:'#24344f',shorts:'#24344f',hair:'#e6e6e6',shoe:'#d9d9d9',h:.9,man:{f:.09,b:.07}});return{dur:6.5,fr(t){const T=17.97-3.9+t;const g=100-100*T/17.97;const a=at(Math.max(g,-15),4);run(k,a,T,5.5);const x=Math.min(a.x,104);look([x+6.4,1.35,7.6-t*.12],[x,1.0,4.3]);fov(28);sunAt(x,4);return()=>{label(head(k),'Kathy Bergen','Age 85, July 2025',1);text(clk(Math.min(T,17.97)),110,985,62,1,'left');}}}},
};
// the relay of blame: carrier i runs up and hands the baton to i+1
const SUIT={skin:'#5b3a29',top:'#20242c',sleeve:'#20242c',shorts:'#20242c',leg:'#20242c',shoe:'#0e0e10',hair:'#120e0c',man:{f:.075,b:.06}};
const CAST=[NAS,{...SUIT,man:{f:.09,b:.07},top:'#b8375f',sleeve:'#b8375f',shorts:'#7d2544',leg:'#7d2544',hijab:'#d0517a',h:.93},{...SUIT,top:'#e9ecef',sleeve:'#e9ecef',shorts:'#3a4150',leg:'#3a4150'},{...SUIT}];
const NM=[['Nasra',''],['The federation',''],['The universities',''],['The minister','']];
function leg(i,close){return()=>{const a=person(CAST[i]),b=person(CAST[i+1]),s=baton();const X=18+i*24;return{dur:close?5.7:5.2,fr(t){
  if(close)t=1.5+t*.42;const v=5.2,hx=X,T0=2.35;let xa=hx-1.18+(t-T0)*v;if(t>T0+.15)xa=hx-1.18+.15*v+(1-Math.exp(-(t-T0-.15)*1.9))*v/1.9;const ub=Math.max(0,t-(T0-1.0));const xb=t<T0-1?hx-1.9:(hx-1.9+ (ub<1?ub*ub*.5*3.8:1.9+(ub-1)*v*.98));
  const pa={x:xa,z:4.25,ry:Math.PI/2},pb={x:xb,z:4.75,ry:Math.PI/2};
  a.pose('run',t*1.05*(1));if(t>T0+1.1)a.pose('walk',t);a.put(pa);if(t<T0-1){b.pose('idle',t);}else b.pose('run',(t)*1.05+.3);b.put(pb);
  const ra=ez((t-(T0-.8))/.45)*(1-ez((t-T0-.15)/.4)),rb=ez((t-(T0-1.1))/.45)*(1-ez((t-T0-.15)/.35));
  arm(a,1,Math.PI/2,.86,-.18,ra);arm(b,-1,Math.PI/2,-.9,-.28,rb);
  const ha=a.B.LeftHand.getWorldPosition(new THREE.Vector3()),hb=b.B.RightHand.getWorldPosition(new THREE.Vector3());const u=ez((t-T0+.12)/.24);const q=(p,n)=>{const v=new THREE.Vector3(0,1,0).transformDirection(p.B[n+'Hand'].matrixWorld);return v;};
  const da=q(a,'Left'),db=q(b,'Right').negate();const d=da.lerp(db,u).normalize();s.position.copy(ha.lerp(hb,u)).addScaledVector(d,.07);s.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d);
  const m=(Math.min(xa,hx+2)+xb)/2;const cx=t<T0?mix(hx-3.2,hx,ez(t/T0)):mix(hx,xb-.2,ez((t-T0)/1.3));const d_=key(t,[[0,8.2],[2.1,4.9],[2.9,4.7],[4.2,6.6],[6,6.9]])[0];if(close){const bx=mix(hx-.55+(t-T0)*(t<T0?4.6:1.2),xb-.4,ez((t-T0+.2)/.5));look([bx+.7,1.5,4.5+(t<T0?2.1:2.1+(t-T0)*.7)],[bx,1.3,4.5]);}else look([cx+1.6,1.45,4.5+d_],[cx,1.08,4.5]);fov(33);sunAt(cx,4.5,12);
  return()=>{if(close)return;label(head(a),NM[i][0],'',1-ez((t-T0-.5)/.5));label(head(b),NM[i+1][0],'',ez((t-T0-.1)/.4));}}}}}
SC.hand=leg(0,1);SC.leg1=leg(0);SC.leg2=leg(1);SC.leg3=leg(2);
SC.drop=()=>{const a=person(CAST[3]),s=baton();return{dur:7,fr(t){const X=62,v=1.35;const pa={x:X+t*v,z:4.3,ry:Math.PI/2};a.pose('walk',t);a.put(pa);const T=1.5;const h=a.B.LeftHand.getWorldPosition(new THREE.Vector3());
  if(t<T){const d=new THREE.Vector3(.35,1,0).normalize();s.position.copy(h).addScaledVector(d,.03);s.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d);s.userData.p=s.position.clone();}
  else{const x0=X+T*v+.05,z0=4.62,y0=.86,u=t-T,tf=Math.sqrt(2*(y0-.02)/9.8);let y=Math.max(.02,y0-4.9*u*u);if(u>tf){const w=u-tf,tb=.26;y=w<tb?.02+4.9*w*(tb-w)*.9:.02;}const x=x0+Math.min(u,.9)*.5+ (u>.9?(1-Math.exp(-(u-.9)*2))*.18:0);const an=Math.min(u/ (tf+.15),1);const d=new THREE.Vector3(Math.cos(1.1*(1-an)),Math.sin(1.1*(1-an)),.45*an).normalize();s.position.set(x,y,z0+.1*an);s.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d);}
  const c=key(t,[[0,X+3.6,1.3,9.2,X+1.2,.95,4.4],[1.5,X+4.2,1.1,8.2,X+2.2,.8,4.5],[2.6,X+3.9,.42,6.5,X+2.55,.16,4.66],[7,X+3.7,.36,6.1,X+2.55,.14,4.66]]);look(c.slice(0,3),c.slice(3));fov(33);sunAt(X+2.5,4.5,9);return()=>{label(head(a),'The minister','',1-ez((t-1.3)/.5));}}}};
SC.end=()=>{const s=baton();s.rotation.set(Math.PI/2,0,1.15);s.position.set(96.9,.02,4.27);return{dur:12,fr(t){const c=key(t,[[0,95.3,.20,5.6,97.6,.16,4.0],[12,94.6,.55,6.3,98.0,.12,3.85]]);look(c.slice(0,3),c.slice(3));fov(38);sunAt(97,4.3,8);return()=>{};}}};
