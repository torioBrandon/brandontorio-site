/* The people: sculpted meshes on a small skeleton, moved entirely by code. */
import * as T from 'three';import{fogU}from'./world.js';
const un=(s,A)=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new A(u.buffer)};
export const unpack=d=>{const g=new T.BufferGeometry(),q=un(d.p,Uint16Array),n=d.n,P=new Float32Array(n*3);for(let i=0;i<n*3;i++)P[i]=d.lo[i%3]+q[i]/65535*d.sc[i%3];
 g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('rest',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(un(d.nr,Int8Array),3,true));g.setIndex(new T.BufferAttribute(d.b?un(d.i,Uint32Array):un(d.i,Uint16Array),1));
 if(d.ao)g.setAttribute('ao',new T.BufferAttribute(un(d.ao,Uint8Array),1,true));if(d.si){g.setAttribute('skinIndex',new T.BufferAttribute(un(d.si,Uint8Array),4));g.setAttribute('skinWeight',new T.BufferAttribute(un(d.sw,Uint8Array),4,true))}return g};
const NOISE=`float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 bump(vec3 n,vec3 vp,float h,float k){vec3 a=dFdx(vp),b=dFdy(vp),r1=cross(b,n),r2=cross(n,a);float d=dot(a,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*n-k*g);}`;
/* one material with extras: baked shade in the creases, skin that lets light through, cloth fuzz, hair shine */
export const stuff=(kind,o={})=>{const m=new T.MeshPhysicalMaterial({color:0xffffff,roughness:.7,...o.mat});m.userData.u={face:{value:o.face||null},chest:{value:o.chest||null},cA:{value:new T.Color(o.a||'#888')},cB:{value:new T.Color(o.b||o.a||'#888')},cC:{value:new T.Color(o.c||o.a||'#888')},glow:{value:0},glowC:{value:new T.Color('#ffd27a')}};
 m.defines={...m.defines,['K_'+kind.toUpperCase()]:1};if(o.chest)m.defines.HAS_CHEST=1;m.customProgramCacheKey=()=>kind+(o.chest?'c':'')+(o.key||'');
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,m.userData.u);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest;attribute float ao;varying vec3 vR;varying float vAo;varying vec3 vRN;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR=rest;vAo=ao;vRN=normal;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vR;varying float vAo;varying vec3 vRN;uniform sampler2D face,chest;uniform vec3 cA,cB,cC,glowC;uniform float glow;float gH=0.,gK=0.,gR=0.,gWet=0.;
${NOISE}`)
  .replace('#include <color_fragment>',`vec3 A=cA;float fz=n3(vR*42.);
#ifdef K_SKIN_HEAD
 {vec2 q=vec2(vR.x,vR.y-1.245)/.36+.5;float fr=smoothstep(.15,.45,vRN.z)*step(0.,vR.z);vec4 f=texture2D(face,q);
 float ch=exp(-dot(vec2(abs(vR.x)-.092,vR.y-1.188)/vec2(.036,.026),vec2(abs(vR.x)-.092,vR.y-1.188)/vec2(.036,.026)))*fr;A=mix(A,cB,ch*.5);
 float er=smoothstep(.135,.165,abs(vR.x));A=mix(A,cB,er*.35);float ns=exp(-dot(vec2(vR.x,vR.y-1.215)/.022,vec2(vR.x,vR.y-1.215)/.022))*fr;A=mix(A,cB,ns*.28);
 A*=.97+.06*fz;A=mix(A,f.rgb,f.a*fr);gWet=f.a*fr*step(f.r+f.g+f.b,3.1);gH=n3(vR*900.)*.6+n3(vR*380.);gK=.00016*(1.-f.a);}
#elif defined(K_SKIN)
 A*=.97+.06*fz;{float kn=smoothstep(.05,.0,abs(vR.y-.345))*step(0.,vR.z);A=mix(A,cB,kn*.25);float el=smoothstep(.66,.60,vR.y)*step(.3,abs(vR.x));A=mix(A,cB,el*.22);}gH=n3(vR*700.);gK=.0002;
#elif defined(K_HAIR)
 {float az=atan(vR.x,vR.z+.014)+(n3(vR*vec3(14.,9.,14.))-.5)*.5;float s1=n3(vec3(az*22.,vR.y*6.,2.)),s2=n3(vec3(az*75.,vR.y*10.,7.)),dk=smoothstep(.2,.9,vAo);A=mix(cA*.7,cB,dk*(.35+.55*s1));A=mix(A,cC,smoothstep(.6,.95,s2)*.3*dk);gH=s2*.6+s1*.5;gK=.0007;gR=s2*.14;}
#elif defined(K_CLOTH)
 {vec3 w=abs(vRN);vec2 c=w.x>w.z&&w.x>w.y?vR.zy:(w.y>w.z?vR.xz:vR.xy);float ff=1.-smoothstep(.0004,.0014,fwidth(c.x)+fwidth(c.y));float wv=sin(c.x*1500.)*sin(c.y*1500.)*ff;A*=.93+.10*n3(vR*vec3(60.,24.,60.))+.03*wv;gH=wv*.35+n3(vR*120.)*1.2;gK=.0006;
 #ifdef HAS_CHEST
 {vec2 q=vec2(vR.x,vR.y-.845)/.26+.5;vec4 f=texture2D(chest,q);float fr=smoothstep(.1,.4,vRN.z)*step(0.,vR.z)*step(0.,q.x)*step(q.x,1.)*step(0.,q.y)*step(q.y,1.);A=mix(A,f.rgb,f.a*fr);gH+=f.a*fr*1.5;}
 #endif
 #ifdef DENIM
 float tw=sin((c.x+c.y)*1300.)*ff;A=mix(A,cB,smoothstep(.25,.8,n3(vR*vec3(9.,5.,9.))*.7+exp(-pow((vR.y-.40)/.12,2.))*.35*step(0.,vR.z)));A*=.92+.1*tw;float sm=smoothstep(.004,.0015,abs(abs(vR.x)-.128+.02*(.6-vR.y)))*.0;A=mix(A,cC,sm);
 #endif
 #ifdef TRIMY
 A=mix(A,cB,smoothstep(.395,.390,vR.y));
 #endif
 }
#elif defined(K_SHOE)
 A=mix(cA,cB,smoothstep(.045,.05,vR.z-.02+.25*(vR.y-.06)));{float l=smoothstep(.004,.002,abs(fract(vR.z*38.)-.5)/38.)*step(abs(abs(vR.x)-.093),.022)*step(.0,vR.z)*step(vR.z,.075);A=mix(A,cC,l);gH=l*2.;}gH+=n3(vR*300.)*.5;gK=.0008;
#else
 A*=.95+.08*fz;gH=n3(vR*400.);gK=.0003;
#endif
 float shd=mix(1.,vAo,.85);diffuseColor.rgb=A;`)
  .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nif(length(vViewPosition)<9.)normal=bump(normal,-vViewPosition,gH,gK*smoothstep(9.,3.,length(vViewPosition)));')
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(roughness+gR-gWet*.45,.08,1.);')
  .replace('#include <aomap_fragment>',`reflectedLight.indirectDiffuse*=shd;reflectedLight.indirectSpecular*=shd*shd;reflectedLight.directDiffuse*=mix(1.,shd,.45);
#if defined(K_SKIN)||defined(K_SKIN_HEAD)
 {float w=1.-saturate(dot(normal,normalize(vViewPosition)));reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.9,.28,.16)*w*w*.28*(reflectedLight.indirectDiffuse+reflectedLight.directDiffuse+.02);}
#endif
 totalEmissiveRadiance+=glowC*glow*(.25+pow(1.-saturate(dot(normal,normalize(vViewPosition))),2.)*2.);`);
 };return fogU(m)};
/* painted faces */
export const mkFace=o=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.generateMipmaps=true;let last='';
 const E=(cx,cy,rx,ry,f,r=0)=>{x.beginPath();x.ellipse(cx,cy,rx,ry,r,0,7);x.fillStyle=f;x.fill()};
 t.draw=(mood='ok',blink=0,talk=0,lx=0,ly=0)=>{const k=[mood,(blink*6|0),(talk*5|0),(lx*8|0),(ly*8|0)].join();if(k===last)return;last=k;x.clearRect(0,0,512,512);
  const ey=250,ex=o.ex||64,eh=(o.eh||39)*(1-blink*.93)*(mood==='wow'?1.18:mood==='mad'?.86:1),ew=o.ew||25;
  for(const s of[-1,1]){const X=256+s*ex;if(blink>.8||mood==='joy'){x.strokeStyle=o.lash||'#2a1a14';x.lineWidth=9;x.lineCap='round';x.beginPath();if(mood==='joy')x.arc(X,ey+14,21,Math.PI*1.12,Math.PI*1.88);else x.arc(X,ey-4,20,Math.PI*.14,Math.PI*.86);x.stroke();continue}
   x.save();x.beginPath();x.ellipse(X,ey,ew+7,eh+5,0,0,7);x.clip();x.fillStyle='#fffdf8';x.fillRect(X-60,ey-60,120,120);const ix=X+lx*7-s*2,iy=ey+ly*6+2;const g=x.createRadialGradient(ix,iy+9,3,ix,iy,ew+5);g.addColorStop(0,o.iris[0]);g.addColorStop(.62,o.iris[1]);g.addColorStop(1,o.iris[2]);x.fillStyle=g;x.beginPath();x.ellipse(ix,iy,ew,ew*1.38,0,0,7);x.fill();E(ix,iy+1,ew*.50,ew*.70,'#0d0706');E(ix-7,iy-13,6.5,8,'rgba(255,255,255,.96)');E(ix+8,iy+13,3.4,4.2,'rgba(255,255,255,.65)');
   const sh=x.createLinearGradient(0,ey-eh-6,0,ey-eh+16);sh.addColorStop(0,'rgba(40,20,20,.5)');sh.addColorStop(1,'rgba(40,20,20,0)');x.fillStyle=sh;x.fillRect(X-40,ey-eh-6,80,24);x.restore();
   x.strokeStyle=o.lash||'#2a1a14';x.lineCap='round';x.lineWidth=o.lw||6.5;x.beginPath();x.ellipse(X,ey,ew+7,eh+5,0,Math.PI*1.08,Math.PI*1.92);x.stroke();if(o.long){x.lineWidth=4.5;for(const a of[.02,.2]){const A=s>0?-a-.15:Math.PI+a+.15;x.beginPath();x.moveTo(X+Math.cos(A)*(ew+7),ey+Math.sin(A)*(eh+5));x.lineTo(X+Math.cos(A)*(ew+18),ey+Math.sin(A)*(eh+5)-7);x.stroke()}}}
  x.strokeStyle=o.brow;x.lineWidth=o.bw||10;x.lineCap='round';for(const s of[-1,1]){const X=256+s*(ex+2),by=ey-(o.by||62)-(mood==='wow'?14:0)+(mood==='mad'?10:0),t_=mood==='mad'?15:mood==='sad'?-13:-2;x.beginPath();x.moveTo(X-s*25,by+t_);x.quadraticCurveTo(X,by-9+(mood==='mad'?6:0),X+s*27,by+5-t_*.35);x.stroke()}
  const my=o.my||356,w=o.mw||30;x.strokeStyle=o.lip||'#7a3428';x.lineWidth=6;if(talk>.12||mood==='joy'||mood==='wow'){const hh=mood==='wow'?22:mood==='joy'?24:6+talk*20,ww=mood==='wow'?15:mood==='joy'?w+7:w*.72;x.save();x.beginPath();if(mood==='wow')x.ellipse(256,my,ww,hh,0,0,7);else{x.moveTo(256-ww,my-6);x.quadraticCurveTo(256,my-1,256+ww,my-6);x.quadraticCurveTo(256+ww*.7,my+hh*1.5-6,256,my+hh*1.5-6);x.quadraticCurveTo(256-ww*.7,my+hh*1.5-6,256-ww,my-6)}x.closePath();x.fillStyle='#5a1a1c';x.fill();x.clip();x.fillStyle='#fffaf0';x.fillRect(256-40,my-14,80,14+(mood==='joy'?2:-2));E(256,my+hh*1.5,ww*.8,hh*.6,'#d8606a');x.restore();x.beginPath();if(mood!=='wow'){x.moveTo(256-ww,my-6);x.quadraticCurveTo(256,my-1,256+ww,my-6)}x.stroke()}
  else{x.beginPath();const u=mood==='mad'?-9:mood==='sad'?-11:mood==='smirk'?6:9;x.moveTo(256-w,my-(mood==='smirk'?-4:u*.4));x.quadraticCurveTo(256,my+u*1.4,256+w,my-u*(mood==='smirk'?1.6:.4));x.stroke()}
  t.needsUpdate=true};t.draw();return t};
const V=()=>new T.Vector3();
export const mkActor=(data,S)=>{const root=new T.Group(),bones={},L=[],W={};for(const[n,p,x,y,z]of data.bones){const b=new T.Bone();b.name=n;W[n]=[x,y,z];b.position.set(x-(p?W[p][0]:0),y-(p?W[p][1]:0),z-(p?W[p][2]:0));p?bones[p].add(b):root.add(b);bones[n]=b;L.push(b)}
 root.updateMatrixWorld(true);const sk=new T.Skeleton(L),ms=[];for(const p of data.parts){const g=unpack(p),mt=S[p.m];if(!mt)continue;const m=new T.SkinnedMesh(g,mt);m.bind(sk,new T.Matrix4());m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.name=p.m;root.add(m);ms.push(m)}
 return{root,b:bones,ms,W,rest:data.bones}};
