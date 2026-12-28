/* Lakewood, after the rain: ground, grass, blacktop, the gym, the playground and the clubhouse tree. Metres. */
import*as T from'three';import{mergeGeometries}from'three/addons/utils/BufferGeometryUtils.js';import{surface,SURF,GN}from'./bake.js';
export const BT={x:-7.4,z:-34,a:.42,hx:17.5,hz:12},TRI=[-10,-16],GYM={x:-38,z:-6,a:.42,hx:16,hz:19,h:7.2},PG={x:18,z:6,r:10.5},OAK=[27,34];
const rot=(b,x,z)=>{const dx=x-b.x,dz=z-b.z,c=Math.cos(b.a),s=Math.sin(b.a);return[dx*c-dz*s,dx*s+dz*c]};export const toW=(b,u,v)=>{const c=Math.cos(b.a),s=Math.sin(b.a);return[b.x+u*c+v*s,b.z-u*s+v*c]};
export const hgt=(x,z)=>{const n=Math.sin(x*.06+1.3)*Math.sin(z*.05)*.38+Math.sin(x*.021-z*.03)*.5,[a,b]=rot(BT,x,z),[c,d]=rot(GYM,x,z),q=(e,f,h,k)=>Math.min(1,Math.max(0,Math.max(Math.abs(e)-h,Math.abs(f)-k)/9)),p=Math.min(1,Math.max(0,(Math.hypot(x-PG.x,z-PG.z)-PG.r)/8)),t=Math.min(1,Math.max(0,(Math.hypot(x-TRI[0],z-TRI[1])-3)/6)),r=Math.min(1,Math.max(0,(52-x)/10));const k=q(a,b,BT.hx,BT.hz)*q(c,d,GYM.hx,GYM.hz)*p*t*r;return n*k*k*(3-2*k)};
/* where things are, for the shaders */
const MASK=`vec2 rr(vec2 p,vec2 c,float a){p-=c;float C=cos(a),S=sin(a);return vec2(p.x*C-p.y*S,p.x*S+p.y*C);}
float sb(vec2 p,vec2 b){vec2 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,q.y),0.);}
float mBT(vec2 p){return sb(rr(p,vec2(${BT.x.toFixed(2)},${BT.z.toFixed(2)}),${BT.a}),vec2(${BT.hx},${BT.hz.toFixed(1)}));}
float mGY(vec2 p){return sb(rr(p,vec2(${GYM.x.toFixed(2)},${GYM.z.toFixed(2)}),${GYM.a}),vec2(${GYM.hx.toFixed(1)},${GYM.hz.toFixed(1)}));}
float mPG(vec2 p){vec2 q=p-vec2(${PG.x.toFixed(1)},${PG.z.toFixed(1)});float a=atan(q.y,q.x);return length(q)*cos(mod(a+.3,1.0472)-.5236)-${(PG.r*.92).toFixed(2)};}
float mTR(vec2 p){vec2 q=p-vec2(${TRI[0].toFixed(1)},${TRI[1].toFixed(1)});float k=1.7320508;q=rr(q,vec2(0.),.5);q.x=abs(q.x)-2.6;q.y=q.y+2.6/k;if(q.x+k*q.y>0.)q=vec2(q.x-k*q.y,-k*q.x-q.y)*.5;q.x-=clamp(q.x,-5.2,0.);return -length(q)*sign(q.y);}
float mWK(vec2 p){float a=abs(p.x-52.5)-1.2;return a;}
float mRD(vec2 p){return abs(p.x-62.)-4.4;}
float mDT(vec2 p){return fb(p*.11+3.)*1.0+fb(p*.55)*.32-.86+.30*exp(-dot(p-vec2(27.,34.),p-vec2(27.,34.))/70.)+.14*exp(-dot(p-vec2(-3.,-8.),p-vec2(-3.,-8.))/90.);}
float land(vec2 p){return min(min(min(mBT(p),mGY(p)),min(mPG(p),mTR(p))),min(mWK(p),mRD(p)));}`;
export const FOG={fogD:{value:.0045},fogC:{value:new T.Color('#c9825a')},fogS:{value:new T.Color('#ffb070')},sunV:{value:new T.Vector3()},fogH:{value:16},flash:{value:0}};
/* haze that thickens near the ground and lights up toward the sun, used by every material */
export const patchFog=()=>{/* a glow light that is off or too far away costs a pixel nothing, and sides facing away from the sun skip its shadow */
 {const R_='RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );',a=T.ShaderChunk.lights_fragment_begin,i=a.indexOf('NUM_SPOT_LIGHTS');T.ShaderChunk.lights_fragment_begin=a.slice(0,i).replace(R_,'if(directLight.visible){'+R_+'}')+a.slice(i).replace('( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap','( directLight.visible && receiveShadow && dot( geometryNormal, directLight.direction ) > -.02 ) ? getShadow( directionalShadowMap')}
 T.ShaderChunk.fog_pars_vertex='varying vec3 vFW;';T.ShaderChunk.fog_vertex='{vec4 q=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nq=instanceMatrix*q;\n#endif\nvFW=(modelMatrix*q).xyz;}';T.ShaderChunk.fog_pars_fragment='varying vec3 vFW;uniform float fogD,fogH,flash;uniform vec3 fogC,fogS,sunV;';
 T.ShaderChunk.fog_fragment='{vec3 fv=vFW-cameraPosition;float fl=length(fv);fv/=max(fl,.001);float hy=max(vFW.y,0.)*.5+max(cameraPosition.y,0.)*.5;float f=1.-exp(-fogD*fl*exp(-hy/fogH)-pow(fl*fogD*.55,2.));float s=pow(max(dot(fv,sunV),0.),6.);gl_FragColor.rgb=mix(gl_FragColor.rgb,mix(fogC,fogS,s)+flash*vec3(.10,.11,.16),clamp(f,0.,1.));gl_FragColor.rgb=clamp(gl_FragColor.rgb,0.,80.);}'};
export const fogU=m=>{const o=m.onBeforeCompile;m.fog=false;m.onBeforeCompile=(s,r)=>{o&&o.call(m,s,r);Object.assign(s.uniforms,FOG);if(!s.vertexShader.includes('#include <fog_vertex>'))s.vertexShader=s.vertexShader.replace(/}\s*$/,'\n#include <fog_vertex>\n}');s.vertexShader=s.vertexShader.replace('#include <fog_pars_vertex>','').replace('#include <common>','#include <common>\n#include <fog_pars_vertex>');s.fragmentShader=s.fragmentShader.replace('#include <fog_pars_fragment>','').replace('#include <common>','#include <common>\n#include <fog_pars_fragment>');if(!s.fragmentShader.includes('#include <fog_fragment>'))s.fragmentShader=s.fragmentShader.replace(/}\s*$/,'\n#include <fog_fragment>\n}')};const k=m.customProgramCacheKey.bind(m);m.customProgramCacheKey=()=>'F'+k();return m};
export const mkWorld=(R,S,Q)=>{const X={cols:[],tick:[],U:{time:{value:0},refl:{value:null},reflM:{value:new T.Matrix4()},rk:{value:0},wind:{value:1},cam:{value:new T.Vector3()},wet:{value:1},rip:{value:[0,1,2,3].map(()=>new T.Vector4(0,0,-9,0))}}},U=X.U,add=o=>(S.add(o),o);
 const TX={};for(const k in SURF)TX[k]=surface(R,Q.tex,SURF[k],{grass:.5,dirt:.6,asphalt:.42,chips:1.1,bark:1.6}[k]);X.TX=TX;
 const std=o=>fogU(new T.MeshStandardMaterial(o));X.std=std;
 /* ---- the ground ---- */
 {const g=new T.PlaneGeometry(300,300,150,150).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hgt(p.getX(i),p.getZ(i)));g.computeVertexNormals();const m=new T.MeshStandardMaterial({color:0xffffff,roughness:1});m.customProgramCacheKey=()=>'ground';
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U,Object.fromEntries(['grass','dirt','asphalt','chips'].flatMap(k=>[[k+'C',{value:TX[k].c}],[k+'N',{value:TX[k].n}]])));s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vP;').replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vP;uniform sampler2D grassC,grassN,dirtC,dirtN,asphaltC,asphaltN,chipsC,chipsN,refl;uniform mat4 reflM;uniform float rk,time,wet;uniform vec4 rip[4];${GN}${MASK}
vec3 gN;float gRg,gPud=0.;`).replace('#include <color_fragment>',`vec2 p=vP.xz;float dist=length(vViewPosition);
 vec4 gc=texture2D(grassC,p*.42),g2=texture2D(grassC,p*.083);vec3 gn=texture2D(grassN,p*.42).xyz;vec3 A=mix(gc.rgb,g2.rgb*1.15,.35+.4*smoothstep(8.,40.,dist));A*=.8+.5*fb(p*.045);
 vec4 dc=texture2D(dirtC,p*.31);vec3 dn=texture2D(dirtN,p*.31).xyz;float dk=smoothstep(-.10,.16,mDT(p)+(dc.a-gc.a)*.22);A=mix(A,dc.rgb,dk);gn=mix(gn,dn,dk);gRg=mix(gn.z,mix(dn.z,.42,smoothstep(.45,.7,fb(p*.3))*.7*wet),dk);
 /* bark chips under the playground, inside a kerb */
 {float d=mPG(p);float k=smoothstep(.02,-.02,d);vec4 c=texture2D(chipsC,p*.55);vec3 n=texture2D(chipsN,p*.55).xyz;A=mix(A,c.rgb,k);gn=mix(gn,n,k);gRg=mix(gRg,n.z,k);}
 /* concrete: the shaman's triangle and the walk by the road */
 {float d=min(mTR(p)-.35,min(mWK(p),mGY(p)-1.6));float k=smoothstep(.02,-.02,d);float jt=smoothstep(.012,.004,abs(fract(p.y/1.8)-.5)*1.8)*step(mWK(p),0.);vec3 c=mix(vec3(.20,.19,.17),vec3(.34,.325,.29),fb(p*1.7))*(.75+.4*texture2D(dirtC,p*.9).a)*(1.-.7*jt);c*=.62+.38*smoothstep(-.02,-.5,d);A=mix(A,c,k);gn=mix(gn,mix(vec3(.5,.5,1.),dn,.35),k);gRg=mix(gRg,.62-.2*fb(p*.6)*wet,k);}
 /* the blacktop: old paint, cracks, and puddles in the low spots */
 {float d=min(mBT(p),mRD(p));float k=smoothstep(.03,-.03,d+(gc.a-.5)*.12);vec4 c=texture2D(asphaltC,p*.36),c2=texture2D(asphaltC,p*.071);vec3 n=texture2D(asphaltN,p*.36).xyz;vec3 a=c.rgb*(.55+.9*c2.a);vec2 q=rr(p,vec2(${BT.x.toFixed(2)},${BT.z.toFixed(2)}),${BT.a});
  float ln=9.;if(mBT(p)<0.){vec2 e=vec2(${BT.hx},${BT.hz.toFixed(1)});ln=min(ln,abs(sb(q,e-1.1)));ln=min(ln,abs(q.x)+step(e.y-1.1,abs(q.y))*9.);for(int i=0;i<2;i++){float s=i==0?1.:-1.;vec2 w=vec2(q.x*s-e.x*.5,q.y);ln=min(ln,abs(length(w)-1.8)+step(e.y-1.1,abs(q.y))*9.);for(int j=0;j<2;j++){float t=j==0?1.:-1.;vec2 b=vec2(w.x,w.y*t-e.y+1.1);ln=min(ln,abs(sb(b+vec2(0.,2.9),vec2(1.8,2.9))));ln=min(ln,abs(length(b+vec2(0.,5.8))-1.8)+step(-5.8,b.y)*9.);ln=min(ln,abs(length(b+vec2(0.,1.2))-6.1)+step(0.,b.y)*9.);}}ln=min(ln,abs(q.y)+step(e.x-1.1,abs(q.x))*9.);}
  else{ln=min(ln,abs(p.x-62.)+step(.45,fract(p.y/7.))*9.);}
  float wr=smoothstep(.25,.62,c.a*.7+fb(p*2.3)*.7);float pt=smoothstep(.065,.05,ln)*(.35+.65*wr);a=mix(a,mix(vec3(.55,.40,.08),vec3(.62,.60,.55),step(50.,p.x)*.0)*(.6+.5*c.a),pt*.8);
  float lo=fb(p*.16+11.)*.75+fb(p*.55+2.)*.28;float pd=smoothstep(.53,.60,lo-c.a*.035)*wet;float damp=smoothstep(.36,.55,lo)*wet;a*=mix(1.,.42,damp);a=mix(a,a*.45,pd);gPud=pd*k;
  A=mix(A,a,k);gn=mix(gn,mix(n,vec3(.5,.5,1.),pd*.97),k);gRg=mix(gRg,mix(mix(n.z,.40,damp),.035,pd),k);
  if(gPud>.05){vec2 rp=vec2(0.);for(int i=0;i<4;i++){vec2 w=p-rip[i].xy;float l=length(w),t=time-rip[i].z;float a_=rip[i].w*exp(-t*1.6)*exp(-abs(l-t*3.4)*1.7);rp+=w/max(l,.01)*sin((l-t*3.4)*15.)*a_;}gn.xy+=(rp*.12+(vec2(vn(p*7.+time*.9),vn(p*7.+31.-time*.8))-.5)*.012)*gPud;}}
 float shd=1.;diffuseColor.rgb=A;`).replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(gRg,.03,1.);')
 .replace('#include <normal_fragment_maps>','{vec2 q=(gn.xy*2.-1.)*mix(.8,.12,smoothstep(6.,40.,dist));vec3 N=normalize((viewMatrix*vec4(normalize(vec3(q.x,1.,-q.y)),0.)).xyz);normal=normalize(normal+N-normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz));}')
 .replace('#include <aomap_fragment>',`if(rk>.0&&(gPud>.02||roughnessFactor<.5)){vec4 q=reflM*vec4(vP,1.);vec2 w=q.xy/q.w+(gn.xy-.5)*.10;float lod=clamp((roughnessFactor-.03)*11.,0.,5.5);vec3 rc=textureLod(refl,w,lod).rgb;float F=.02+.98*pow(1.-saturate(dot(normalize(vViewPosition),normal)),5.);float w2=rk*smoothstep(.55,.1,roughnessFactor);reflectedLight.indirectSpecular=mix(reflectedLight.indirectSpecular,rc*F,w2);}`)};
 const me=add(new T.Mesh(g,fogU(m)));me.receiveShadow=true;X.ground=me;}
 /* ---- the land past the fence ---- */
 {const m=std({color:'#3c4a26',roughness:1});const g=new T.RingGeometry(140,880,64,6).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z);p.setY(i,r<170?-.35:Math.max(0,(r-260)/40)*(1.2+Math.sin(x*.009+1)*1.0+Math.sin(z*.013)*.9)-.35)}g.computeVertexNormals();const q=add(new T.Mesh(g,m));q.receiveShadow=false}
 /* ---- grass that bends ---- */
 {const N=Q.grass,g=new T.InstancedBufferGeometry(),P=[],I=[];const L=4;for(let i=0;i<=L;i++){const t=i/L,w=(1-t*t*.9)*.5;if(i<L)P.push(-w,t,0,w,t,0);else P.push(0,1,0)}for(let i=0;i<L-1;i++)I.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);I.push(L*2-2,L*2-1,L*2);g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(P.map((_,i)=>i%3===1?1:0),3));g.setIndex(I);const o=new Float32Array(N*4);for(let i=0;i<N;i++){o[i*4]=Math.random();o[i*4+1]=Math.random();o[i*4+2]=Math.random();o[i*4+3]=Math.random()}g.setAttribute('o',new T.InstancedBufferAttribute(o,4));g.instanceCount=N;
 const m=new T.MeshStandardMaterial({color:0xffffff,roughness:.62,side:T.DoubleSide});m.customProgramCacheKey=()=>'grass';U.gR={value:Q.gr};U.pl=U.pl||{value:new T.Vector4(0,0,0,1)};
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U,{grassC:{value:TX.grass.c}});s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
attribute vec4 o;uniform float time,gR,wind;uniform vec3 cam;uniform vec4 pl;varying float vT;varying vec3 vC;${GN}${MASK}
float hg(vec2 p){float n=sin(p.x*.06+1.3)*sin(p.y*.05)*.38+sin(p.x*.021-p.y*.03)*.5;vec2 a=abs(rr(p,vec2(${BT.x.toFixed(2)},${BT.z.toFixed(2)}),${BT.a}))-vec2(${BT.hx},${BT.hz.toFixed(1)}),b=abs(rr(p,vec2(${GYM.x.toFixed(2)},${GYM.z.toFixed(2)}),${GYM.a}))-vec2(${GYM.hx.toFixed(1)},${GYM.hz.toFixed(1)});float k=clamp(max(a.x,a.y)/9.,0.,1.)*clamp(max(b.x,b.y)/9.,0.,1.)*clamp((distance(p,vec2(${PG.x.toFixed(1)},${PG.z.toFixed(1)}))-${PG.r.toFixed(1)})/8.,0.,1.)*clamp((distance(p,vec2(${TRI[0].toFixed(1)},${TRI[1].toFixed(1)}))-3.)/6.,0.,1.)*clamp((52.-p.x)/10.,0.,1.);return n*k*k*(3.-2.*k);}`)
 .replace('#include <beginnormal_vertex>',`vec2 c0=(fract(o.xy-cam.xz/(2.*gR)+.5)-.5)*2.*gR+cam.xz;float dd=distance(c0,cam.xz)/gR;float t=position.y;float lm=land(c0);float dt=mDT(c0);float cl=fb(c0*.7);float ht=(.07+.13*o.z*o.z+.13*smoothstep(.42,.72,cl))*(1.-smoothstep(-.05,.18,dt)*.9);ht*=smoothstep(.0,.35,lm)*smoothstep(1.,.72,dd);ht*=1.+1.3*smoothstep(.5,.05,lm)*step(.0,lm)*o.w;
 float an=o.w*6.283;vec2 fd=vec2(cos(an),sin(an));vec2 wd=vec2(.8,.6);float gu=fb(c0*.16-wd*time*.75);float bd=(.25+.35*o.z)+(.25+gu*1.5*wind)*.55;vec2 lean=(fd*(.3+.3*o.z)+wd*(gu*1.35-.35)*wind)*ht;lean+=wd*sin(time*5.+o.x*40.)*.05*ht*wind;
 vec2 tp=c0-pl.xz;float pd=length(tp);lean+=tp/max(pd,.05)*smoothstep(.55,.1,pd)*ht*1.3*step(pl.y,.4);float sq=1.-.55*smoothstep(.5,.1,pd)*step(pl.y,.4);
 vec3 wp=vec3(c0.x,hg(c0),c0.y);float wi=(.009+.010*o.z)*(1.+dd*1.7);wp.xz+=vec2(-fd.y,fd.x)*position.x*wi*step(.002,ht);wp.xz+=lean*t*t;wp.y+=ht*sq*t*(1.-.18*t*length(lean)/max(ht,.01));if(ht<.004)wp=vec3(0.,-99.,0.);
 vec3 objectNormal=normalize(vec3(fd.x*.35,1.,fd.y*.35)+vec3(-lean.x,0.,-lean.y)*2.);vT=t;vC=mix(vec3(.045,.095,.018),vec3(.11,.19,.035),o.z*.6+cl*.5);vC=mix(vC,vec3(.24,.23,.08),smoothstep(.80,.97,o.x)*.55);`)
 .replace('#include <begin_vertex>','vec3 transformed=wp;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vT;varying vec3 vC;').replace('#include <color_fragment>','diffuseColor.rgb=vC*(.30+.95*vT*vT+.2*vT);').replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;').replace('#include <aomap_fragment>',`{
#if NUM_DIR_LIGHTS>0
 vec3 L=directionalLights[0].direction;float b=pow(max(dot(normalize(-vViewPosition),L),0.),3.);reflectedLight.directDiffuse+=directionalLights[0].color*vC*vec3(1.5,1.35,.5)*b*vT*.55*gSh;
#endif
 reflectedLight.indirectDiffuse*=.35+.65*vT;}`).replace('#include <lights_fragment_begin>',`float gSh=1.;
#if defined(USE_SHADOWMAP)&&NUM_DIR_LIGHT_SHADOWS>0
 gSh=getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,directionalLightShadows[0].shadowIntensity,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]);
#endif
#include <lights_fragment_begin>`)};
 const me=add(new T.Mesh(g,fogU(m)));me.frustumCulled=false;me.receiveShadow=true;me.layers.set(1);X.grass=me;}
 return X};
