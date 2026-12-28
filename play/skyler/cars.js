/* The cars Skyler drops. One paint shader draws the glass, lights, seams and trim from where a point sits on the body. */
import*as T from'three';import{unpack}from'./actor.js';import{mergeGeometries}from'three/addons/utils/BufferGeometryUtils.js';import{fogU}from'./world.js';
let D=null,G={};export const loadCars=async()=>{D=await(await fetch('cars.json')).json();for(const k in D)G[k]=unpack(D[k].body)};
const wheel=(()=>{let g=null;return()=>{if(g)return g;const tire=new T.LatheGeometry([[.20,-.1],[.285,-.105],[.322,-.085],[.33,-.04],[.33,.04],[.322,.085],[.285,.105],[.20,.1]].map(p=>new T.Vector2(...p)),36).rotateZ(Math.PI/2),rim=new T.LatheGeometry([[0,.055],[.05,.06],[.06,.035],[.15,.03],[.185,.07],[.205,.095],[.205,-.09]].map(p=>new T.Vector2(...p)),32).rotateZ(-Math.PI/2);return g={tire,rim}}})();
const TM=new T.MeshStandardMaterial({color:'#111114',roughness:.86}),RM=new T.MeshStandardMaterial({color:'#b9bcc4',metalness:1,roughness:.3});
RM.onBeforeCompile=TM.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 vL;varying vec3 wL;').replace('#include <begin_vertex>','#include <begin_vertex>\nwL=vL;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wL;').replace('#include <color_fragment>','vec3 vL=wL;float rr=length(vL.yz),aa=atan(vL.y,vL.z);if(rr<.2&&rr>.055){float h=smoothstep(.32,.40,abs(fract(aa*5./6.2832)-.5)+.12*smoothstep(.12,.06,rr));diffuseColor.rgb*=mix(1.,.05,h);}if(rr>.31){float t=step(.5,fract(aa*22.+sign(vL.x)*.25+abs(vL.x)*4.))*step(abs(abs(vL.x)-.05),.03);diffuseColor.rgb*=1.-.5*t;}')};
const WC={};const wheels=(k,d)=>{if(WC[k])return WC[k];const w=wheel(),t=[],r=[],s=d.wr/.33,M=new T.Matrix4();for(const zz of d.wz)for(const e of[-1,1]){const p=new T.Vector3(e*(d.W-.10),d.wr,zz);const a=w.tire.clone();a.setAttribute('vL',a.attributes.position.clone());t.push(a.applyMatrix4(M.makeScale(s,s,s).setPosition(p)));const b=w.rim.clone().toNonIndexed();b.setAttribute('vL',b.attributes.position.clone());if(e<0){b.applyMatrix4(new T.Matrix4().makeRotationY(Math.PI))}r.push(b.applyMatrix4(M.makeScale(s,s,s).setPosition(p)))}const bx=new T.BoxGeometry(d.W*1.5,.25,d.L*1.55).translate(0,.4,0);bx.setAttribute('vL',new T.BufferAttribute(new Float32Array(72),3));t.push(bx);return WC[k]={t:mergeGeometries(t),r:mergeGeometries(r)}};
fogU(TM);fogU(RM);
export const PAINT=['#8c1f1a','#1d4f7c','#d8a21c','#2f6b4a','#c9c4b4','#5a2f6a','#c2571f','#26282e'];
export const mkCar=(kind,color)=>{const d=D[kind],g=new T.Group(),u={glow:{value:0},lamp:{value:1},dent:{value:0},cP:{value:new T.Color(color)},pr:{value:new T.Vector4(d.W,d.L,d.belt,d.top)},wz:{value:new T.Vector2(...d.wz)},vn:{value:kind==='van'?1:0},wd:{value:kind==='wagon'?1:0},hit:{value:new T.Vector3(.4,1,1.6)}};
 const m=new T.MeshPhysicalMaterial({color:0xffffff,roughness:.38,metalness:.0,clearcoat:1,clearcoatRoughness:.06});m.customProgramCacheKey=()=>'car';
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
attribute float ao;varying vec3 vR;varying vec3 vRN;varying float vAo;varying float vD;uniform float dent;uniform vec3 hit;
float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float nn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
  .replace('#include <begin_vertex>','#include <begin_vertex>\nvR=position;vRN=normal;vAo=ao;{float k=dent*(.35+.65*smoothstep(1.9,.2,distance(position,hit)));float q=nn(position*3.1)*.65+nn(position*7.3)*.35;transformed-=normal*k*(.05+q*.24);transformed.y-=k*.10*smoothstep(.8,1.6,position.y)*(.5+q);vD=k*q;}');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vR;varying vec3 vRN;varying float vAo;varying float vD;uniform float glow,lamp,dent,vn,wd;uniform vec3 cP;uniform vec4 pr;uniform vec2 wz;float gGlass=0.,gRough=.0,gMetal=0.;vec3 gEm=vec3(0.);
float rb(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}float h1(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5);}
float nz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}`)
  .replace('#include <color_fragment>',`vec3 A=cP;float ax=abs(vR.x),z=vR.z,y=vR.y;float side=smoothstep(.55,.7,abs(vRN.x)),fr=smoothstep(.25,.4,vRN.z),bk=smoothstep(.25,.4,-vRN.z);float aa=fwidth(y)+fwidth(z)+.001;
 float yt=pr.w-.10,hb=(yt-pr.z)*.5,yc=(yt+pr.z)*.5+.01;float seam=0.;
 /* side glass, split by the pillars */
 {float g=1e3;float sk=(y-pr.z)*(vn>.5?.55:.95);if(vn>.5){g=min(g,rb(vec2(z-.93+sk*.35,y-yc),vec2(.43,hb),.06));}else{float zf=pr.y*.5-.62;g=min(g,rb(vec2(z-(zf-.42)+sk*.45,y-yc),vec2(.46,hb-.01),.05));g=min(g,rb(vec2(z-(zf-1.38)-sk*(wd>.5?.0:.35),y-yc),vec2(wd>.5?.44:.36,hb-.01),.05));if(wd>.5)g=min(g,rb(vec2(z-(zf-2.33)-sk*.2,y-yc),vec2(.44,hb-.01),.05));}
  gGlass=max(gGlass,side*smoothstep(aa,-aa,g));float tr=side*smoothstep(aa,-aa,abs(g-.012)-.012);A=mix(A,vec3(.02),tr);gRough=max(gRough,tr*.3);
  float zs[4];zs[0]=pr.y*.5-.58;zs[1]=zs[0]-.96;zs[2]=zs[0]-1.90;zs[3]=-9.;for(int i=0;i<4;i++){float q=abs(z-zs[i])-.004;seam=max(seam,side*smoothstep(aa,0.,q)*step(.36,y)*step(y,pr.z)*(vn>.5&&i==1?1.:1.));}seam=max(seam,side*smoothstep(aa,0.,abs(y-.36)-.004)*step(zs[2],z)*step(z,zs[0]));
  for(int i=0;i<2;i++){float q=rb(vec2(z-zs[i+1]-.16,y-pr.z+.10),vec2(.075,.018),.015);float h_=side*smoothstep(aa,-aa,q);gMetal=max(gMetal,h_);A=mix(A,vec3(.75),h_);}}
 float wx=pr.x-.2-(vn>.5?.02:.1)*(y-pr.z);
 {float g=rb(vec2(vR.x,y-yc-.0),vec2(wx,hb+.01),.09);gGlass=max(gGlass,fr*smoothstep(aa,-aa,g)*step(pr.z-.05,y));gGlass=max(gGlass,bk*smoothstep(aa,-aa,rb(vec2(vR.x,y-yc),vec2(wx-.05,hb-.03),.08)));}
 /* hood, grille, lights, plate */
 {float f2=step(pr.y-.35,z)*step(.2,vRN.z);float hl=rb(vec2(ax-(pr.x-.27),y-.645),vec2(.13,.075),.05);float L=f2*smoothstep(aa,-aa,hl);float ring=length(vec2(ax-(pr.x-.27),y-.645));A=mix(A,vec3(.85,.9,1.)*(.35+.4*step(.5,fract(ring*36.))),L);gRough=max(gRough,0.);gEm+=L*vec3(1.,.9,.72)*lamp*(2.+7.*smoothstep(.08,.0,ring));A=mix(A,vec3(.03),f2*smoothstep(aa,-aa,abs(hl-.012)-.010));
  float gr=rb(vec2(vR.x,y-.64),vec2(pr.x-.47,.06),.02);float K=f2*smoothstep(aa,-aa,gr);A=mix(A,mix(vec3(.02),vec3(.6),step(.62,fract(y*34.))),K);gMetal=max(gMetal,K*step(.62,fract(y*34.)));
  float b2=step(z,-pr.y+.35)*step(.2,-vRN.z);float tl=rb(vec2(ax-(pr.x-.19),y-(vn>.5?.95:.70)),vec2(.075,vn>.5?.2:.085),.03);float M=b2*smoothstep(aa,-aa,tl);A=mix(A,vec3(.5,.01,.01),M);gEm+=M*vec3(1.,.06,.03)*lamp*2.4;
  float bp=smoothstep(.07,.05,abs(y-.44))*step(pr.y-.12,abs(z));A=mix(A,vec3(.55),bp);gMetal=max(gMetal,bp);gRough=max(gRough,bp*.05);
  float pl=rb(vec2(vR.x,y-.45),vec2(.15,.05),.01);float P=step(pr.y-.05,abs(z))*smoothstep(aa,-aa,pl);A=mix(A,vec3(.8,.78,.7),P);gMetal*=1.-P;
  float up=step(.55,vRN.y);seam=max(seam,up*step(z,pr.y-.2)*step(pr.z-.35,y)*step(y,pr.z+.06)*step(.6,z)*smoothstep(aa,0.,abs(ax-(pr.x-.17))-.005));}
 if(wd>.5){float w=side*smoothstep(aa,-aa,rb(vec2(z+.15,y-.63),vec2(1.85,.17),.03));float gr=nz(vec2(z*3.,y*60.))*.6+nz(vec2(z*9.,y*140.))*.4;A=mix(A,mix(vec3(.20,.09,.035),vec3(.42,.22,.09),gr),w);gRough=max(gRough,w*.3);}
 A=mix(A,A*.12,seam);
 float dirt=smoothstep(.75,.25,y+.25*nz(vR.zy*4.))*.55;A=mix(A,vec3(.13,.10,.075),dirt*(1.-gGlass)*.7);gRough=max(gRough,dirt*.5);
 float scr=smoothstep(.10,.2,vD)*dent;A=mix(A,mix(vec3(.28),vec3(.05),nz(vR.zy*20.+vR.x*9.)),scr*.7*(1.-gGlass));gRough=max(gRough,scr*.5);
 float cr=0.;if(dent>.05){vec2 cq=vec2(z*.9+vR.x*.7,y*1.3);float cd=1e3;for(int i=0;i<3;i++){vec2 o=vec2(float(i)*.8-.7,1.45+float(i)*.2);vec2 v=cq-o;float r=length(v),an=atan(v.y,v.x);float sp=abs(sin(an*(5.+float(i))+nz(vec2(r*6.,float(i)))*1.6));cd=min(cd,sp*r*.9+.004*r);cd=min(cd,abs(fract(r*3.2+nz(v*5.)*.35)-.5)*.5+step(.55,r));}cr=smoothstep(.02,.004,cd)*gGlass*dent;}
 A=mix(A,vec3(.012,.016,.02)+cr*.6,gGlass);A=mix(A,vec3(.015),step(y,.27));
 float shd=vAo;diffuseColor.rgb=A;`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.42,.8,clamp(gRough*1.6,0.,1.)),.06,gGlass);')
  .replace('#include <metalnessmap_fragment>','float metalnessFactor=gMetal*(1.-gGlass);if(gMetal>.5)roughnessFactor=min(roughnessFactor,.25);')
  .replace('#include <clearcoat_normal_fragment_begin>','#include <clearcoat_normal_fragment_begin>')
  .replace('#include <aomap_fragment>',`reflectedLight.indirectDiffuse*=shd;reflectedLight.indirectSpecular*=shd;totalEmissiveRadiance+=gEm;
 {float w=1.-saturate(dot(normal,normalize(vViewPosition)));totalEmissiveRadiance+=glow*vec3(1.,.62,.18)*(.35+w*w*3.2+.6*smoothstep(.65,.8,nz(vR.zy*6.+vec2(0.,-glow*4.))));}`)};
 fogU(m);const b=new T.Mesh(G[kind],m);b.castShadow=b.receiveShadow=true;g.add(b);const W=wheels(kind,d);const t=new T.Mesh(W.t,TM),r=new T.Mesh(W.r,RM);t.castShadow=true;g.add(t,r);
 return{r:g,u,d,kind,mat:m}};
