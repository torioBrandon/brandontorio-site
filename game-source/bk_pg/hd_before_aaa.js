/* ===== the big graphics. the same game, the same everything, drawn with real light. one switch, any time ===== */
let HDM=null,HDB=null;/* the one in use, and the one that is built */const HDOK=R.capabilities.isWebGL2,HDX={25:1};/* these copy the look of another game on purpose */const HGL=new Set(),hdGloss=r=>{r.traverse(o=>{if(o.isMesh&&o.material===TOON)o.userData.gl=1});return r};
const HDsw=on=>{on=!!(on&&HDOK);if(on===!!HDM)return;if(on){try{HDB=HDB||HDmake()}catch(e){console.warn('HD',e);HDsw.x=1;return}HDB.on();HDM=HDB}else{HDM=null;HDB.off()}for(const m of LIVE)m.dispose();LIVE.clear();if(R.renderLists)R.renderLists.dispose()},hdFor=n=>!!SV.hq&&!HDX[n],HDset=v=>{SV.hq=v?1:0;save();if(mode!=='shelf')HDsw(hdFor(LV));hdUI()},hdUI=()=>{for(const b of document.querySelectorAll('.hdt'))b.setAttribute('aria-checked',SV.hq?'true':'false')};
const HDmake=()=>{for(const e of['EXT_color_buffer_float','EXT_color_buffer_half_float','OES_texture_float_linear'])R.getContext().getExtension(e);
 const F=new Float32Array([0,0,0,0]),U_={/* mode: 0 a picture for the screen, 1 light, 2 the ground from above */uHF:{value:F},uHS:{value:new Float32Array([.5,.42,.4,0])},uHC:{value:new Float32Array([1,1,1,0])},uHA:{value:new Float32Array(8)},uHB:{value:new Float32Array(4)},uHK:{value:new Float32Array(16)},uHV:{value:new Float32Array(16)}},C=T.ShaderChunk,N_=`
uniform vec4 uHF;uniform vec4 uHS;uniform vec4 uHC;uniform vec4 uHA[2];uniform vec4 uHB;uniform vec4 uHK[4];
float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float hn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}
float hf(vec2 p){return hn(p)*.5+hn(p*2.03+7.)*.27+hn(p*4.1+3.)*.15+hn(p*8.3)*.08;}
vec3 hToS(vec3 c){c=max(c,0.);c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);return pow(clamp(c,0.,1.),vec3(1./2.2));}
vec3 hSky(vec3 d){float n=uHF.w,y=d.y;vec3 z=uHK[0].rgb,m=uHK[1].rgb,h=uHK[2].rgb;float s=max(dot(d,uHS.xyz),0.);vec3 c=mix(m,z,smoothstep(.05,.75,y));c=mix(c,h*(.55+.75*pow(s,2.)),exp(-max(y,0.)*mix(5.2,7.,n)));c=mix(c,h*mix(.22,1.,uHK[3].w),smoothstep(0.,-.35,y));c+=uHK[3].z*uHC.rgb*(pow(s,6.)*.055+pow(s,90.)*.35);return c;}
`,V_='#define HDV\nvarying vec3 vHW;varying vec3 vHN;varying vec3 vHP;\n';
 const SL={};for(const k of['toon','lambert','basic','sprite','points','physical','phong'])SL[k]=[{vertexShader:T.ShaderLib[k].vertexShader,fragmentShader:T.ShaderLib[k].fragmentShader}];const WPV=[C.worldpos_vertex],HID=new Set();
 C.worldpos_vertex=C.worldpos_vertex.replace('worldPosition = modelMatrix * worldPosition;','worldPosition = modelMatrix * worldPosition;\n#ifdef BNDV\nworldPosition.xyz=bnd_(worldPosition.xyz);\n#endif');
 const sv=k=>{const s=T.ShaderLib[k];return s},own=s=>Object.assign(s.uniforms,U_);
 const vert=(h)=>'#define BNDV\n'+V_+h+`
#include <common>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
void main(){
 #include <uv_vertex>
 #include <color_vertex>
 #include <beginnormal_vertex>
 #include <morphnormal_vertex>
 #include <skinbase_vertex>
 #include <skinnormal_vertex>
 #include <defaultnormal_vertex>
 #include <begin_vertex>
 #include <morphtarget_vertex>
 #include <skinning_vertex>
 #include <project_vertex>
 #include <worldpos_vertex>
 #include <shadowmap_vertex>
 #include <fog_vertex>
 vec4 hw=vec4(transformed,1.);vec3 hnn=objectNormal;
 #ifdef USE_INSTANCING
 hw=instanceMatrix*hw;hnn=mat3(instanceMatrix)*hnn;
 #endif
 hw=modelMatrix*hw;vHW=hw.xyz;vHN=mat3(modelMatrix)*hnn;vHP=bnd_(hw.xyz);
}`;
 const frag=(h)=>h+`
varying vec3 vHW;varying vec3 vHN;varying vec3 vHP;uniform vec3 diffuse;uniform vec3 emissive;uniform float opacity;uniform vec4 uHE;
#include <common>
${N_}
#include <packing>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
void main(){
 vec4 diffuseColor=vec4(diffuse,opacity);
 #include <map_fragment>
 #include <color_fragment>
 #include <alphatest_fragment>
 {vec3 a=pow(max(diffuseColor.rgb,0.),vec3(2.2)),N=vHN,V=normalize(uHE.xyz-vHP);{float q=length(N);if(!(q>.0001)){N=cross(dFdx(vHW),dFdy(vHW));q=max(length(N),1e-9);}N/=q;}
 #ifdef DOUBLE_SIDED
 if(dot(N,V)<0.)N=-N;
 #endif
 float gl=0.,ro=.62,sp=.35,wr=.0,gr=0.;
 #ifdef HDW
 /* ground, walls, roofs: give flat paint some grain, wear and unevenness */vec3 A=abs(N);vec2 q=A.y>.6?vHW.xz:A.x>A.z?vHW.zy:vHW.xy;float ds=distance(uHE.xyz,vHP),fd=exp(-ds*.018);float g1=hf(q*.33),g2=hf(q*2.7+11.),g3=hn(q*17.);float lum=dot(a,vec3(.3,.6,.1));gr=smoothstep(.012,.09,a.g-max(a.r*.93,a.b))*smoothstep(.7,.9,N.y);a*=.80+.42*g1;a*=mix(1.,.86+.28*g2,.35+.65*fd);a*=mix(1.,.9+.2*g3,fd);
 if(gr>0.){vec3 gc=a*mix(vec3(.55,.66,.34),vec3(1.02,.98,.62),smoothstep(.3,.72,hf(q*.09+3.)))*(.62+.6*g2);a=mix(a,gc,gr);}
 {float e=.06;float h0=g2,hx=hf((q+vec2(e,0.))*2.7+11.),hy=hf((q+vec2(0.,e))*2.7+11.);vec2 b=(vec2(hx,hy)-h0)/e*(.085+.32*gr)*fd;vec3 t=A.y>.6?vec3(1,0,0):A.x>A.z?vec3(0,0,1):vec3(1,0,0),u=A.y>.6?vec3(0,0,1):vec3(0,1,0);N=normalize(N-t*b.x-u*b.y);}
 ro=mix(.55,.92,g1);ro=mix(ro,.95,gr);sp=mix(.5,.12,gr);
 #ifdef LEAF
 a*=vec3(.74,.92,.52);wr=.35;ro=.9;sp=.15;
 #endif
 #else
 wr=.28;ro=.55;sp=.3;
 #endif
 #ifdef GLOSS
 ro=.16;sp=1.;gl=1.;wr=0.;
 #endif
 if(uHF.x>1.5){gl_FragColor=vec4(a,vHW.y);return;}
 a/=1.+.4*dot(a,vec3(.3333));
 vec3 L=uHS.xyz,H=normalize(L+V);float nl=dot(N,L),sh=1.;
 #ifdef USE_SHADOWMAP
 #if NUM_DIR_LIGHT_SHADOWS>0
 {DirectionalLightShadow ds_=directionalLightShadows[0];sh=receiveShadow?getShadow(directionalShadowMap[0],ds_.shadowMapSize,ds_.shadowBias,ds_.shadowRadius,vDirectionalShadowCoord[0]):1.;float ed=distance(vHP.xz,uHE.xz);sh=mix(sh,1.,smoothstep(uHE.w*.8,uHE.w*.98,ed));}
 #endif
 #endif
 float df=max(0.,(nl+wr)/(1.+wr));df*=mix(1.,df,wr);vec3 sun=uHC.rgb*sh;
 float up=N.y*.5+.5,nv=max(dot(N,V),0.);vec3 am=mix(uHA[1].rgb,uHA[0].rgb,up);vec3 col=a*(sun*df+am);
 /* skin and leaves let a little light through */
 #ifdef LEAF
 col+=a*vec3(1.1,1.2,.4)*sun*pow(max(dot(-L,V),0.),3.)*.5;
 #endif
 float r2=ro*ro,nh=max(dot(N,H),0.),dd=nh*nh*(r2*r2-1.)+1.,D_=r2*r2/(3.14159*dd*dd+1e-4),fr=pow(1.-nv,5.);
 col+=sun*max(nl,0.)*min(D_,24.)*(.04+.96*pow(1.-max(dot(H,V),0.),5.))*sp;
 vec3 rf=reflect(-V,N);col+=hSky(vec3(rf.x,abs(rf.y),rf.z))*(.035+.965*fr)*sp*mix(1.,.12,ro)*(gl>0.?1.5:.8)*uHK[0].w;
 #ifndef HDW
 col+=uHK[0].w*(a*.5+.08)*mix(uHA[0].rgb,sun,.45)*pow(1.-nv,3.)*.75*(.4+.6*up);
 #endif
 #if NUM_POINT_LIGHTS>0
 {PointLight pl;vec3 vp=-(viewMatrix*vec4(vHP,1.)).xyz;vec3 n2=normalize((viewMatrix*vec4(N,0.)).xyz);for(int i=0;i<NUM_POINT_LIGHTS;i++){vec3 lv=pointLights[i].position+vp;float d=length(lv);col+=a*pow(max(pointLights[i].color,0.),vec3(2.2))*max(dot(n2,lv/d),0.)*punctualLightIntensityToIrradianceFactor(d,pointLights[i].distance,pointLights[i].decay);}}
 #endif
 col+=pow(max(emissive,0.),vec3(2.2))*1.6;
 #ifdef USE_FOG
 {float d=distance(uHE.xyz,vHP),f=smoothstep(fogNear*mix(uHB.z,.8,uHK[3].w),fogFar*mix(.6,1.,uHK[3].w),d);f*=mix(uHB.w,1.,uHK[3].w);vec3 dr=-V;col=mix(col,hSky(normalize(vec3(dr.x,max(dr.y,.03),dr.z)))*.9,f);}
 #endif
 if(!(col.r+col.g+col.b<1e4))col=a;
 gl_FragColor=vec4(uHF.x>.5?col*uHB.x:hToS(a*(.62+.6*max(dot(N,normalize(vec3(.4,.7,.6))),0.))*1.35),diffuseColor.a);}
}`;
 for(const[k,h]of[['toon','#define HDT\n'],['lambert','#define HDW\n']]){const s=T.ShaderLib[k];s.vertexShader=vert(h);s.fragmentShader=frag(h);own(s)}
 U_.uHE={value:new Float32Array(4)};for(const k of['toon','lambert'])T.ShaderLib[k].uniforms.uHE=U_.uHE;
 /* what is already lit, and everything that glows: just put it in the same units */const E_='\nif(uHF.x>1.5)discard;if(uHF.x>.5)gl_FragColor.rgb=pow(max(gl_FragColor.rgb,0.),vec3(2.2))*uHB.y;\n';for(const k of['basic','sprite','points','physical','phong']){const s=T.ShaderLib[k];own(s);s.fragmentShader='uniform vec4 uHF;uniform vec4 uHB;\n'+s.fragmentShader.replace('#include <encodings_fragment>','#include <encodings_fragment>'+(k==='basic'?E_.replace('discard;','{if(gl_FragColor.a<.97)discard;gl_FragColor=vec4(0.);return;}'):E_))}
 for(const k in SL)SL[k].push({vertexShader:T.ShaderLib[k].vertexShader,fragmentShader:T.ShaderLib[k].fragmentShader});WPV.push(C.worldpos_vertex);
 /* ---------- the sky ---------- */const skyM=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,depthTest:false,uniforms:{...U_,t:{value:0},iv:{value:new T.Matrix4()}},vertexShader:'varying vec3 d;uniform mat4 iv;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position*100.,1.);gl_Position.z=gl_Position.w*.99999;}',fragmentShader:N_+`varying vec3 d;uniform float t;
 vec3 st(vec3 v,float s,float k){vec3 a=abs(v);vec2 u=a.y>a.x&&a.y>a.z?v.xz/a.y:a.x>a.z?v.yz/a.x:v.xy/a.z;u*=s;vec2 i=floor(u),f=fract(u)-.5;float h=hh(i+floor(a.y*3.)*7.),b=step(k,h);vec2 o=(vec2(hh(i+3.1),hh(i+9.7))-.5)*.6;float l=smoothstep(.10,.0,length(f-o))*b*(.5+.5*sin(t*(1.+3.*h)+h*40.)*.5+.25);return l*mix(vec3(.6,.75,1.),vec3(1.,.85,.65),hh(i+5.));}
 void main(){vec3 v=normalize(d);vec3 c=hSky(v);float n=uHF.w,u=smoothstep(.02,.4,v.y);
 float a=atan(v.z,v.x);vec2 p=vec2(abs(a)*2.2,v.y*3.4);float w=hf(p*1.4+hf(p*2.)*1.6);float band=exp(-pow((v.y-.42-.22*cos(a))*3.2,2.));
 c+=mix(vec3(.55,.16,.62),vec3(.10,.30,.85),hf(p*.8+9.))*pow(w,3.2)*band*uHK[3].x;c+=(st(v,38.,.84)*1.6+st(v,90.,.86)*.8+st(v,14.,.93)*3.)*u*uHK[3].x*1.2;
 /* long thin clouds, lit from underneath */if(v.y>.0&&uHK[3].y>0.){vec2 q=v.xz/(v.y+.16)*vec2(.55,1.1)+vec2(t*.004,0.);float k=smoothstep(.52,.86,hf(q)+.18*hf(q*3.1))*smoothstep(.0,.1,v.y)*smoothstep(.62,.18,v.y);float s=max(dot(v,uHS.xyz),0.);vec3 lc=mix(uHK[2].rgb*.72+uHC.rgb*.7*pow(s,3.),vec3(.05,.06,.13),n);c=mix(c,lc*(.55+.5*hf(q*2.4+2.)),k*.72*uHK[3].y);}
 float s=dot(v,uHS.xyz);c+=uHC.rgb*uHK[3].z*(smoothstep(.99925,.99965,s)*mix(9.,2.2,n));gl_FragColor=vec4(c*uHB.x,1.);}`});const skyO=new T.Mesh(new T.SphereGeometry(1,32,20),skyM);skyO.frustumCulled=false;skyO.renderOrder=-99;skyO.visible=false;
 /* ---------- shadows. the light sees the same bent world you do ---------- */R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;const MOB=matchMedia('(pointer:coarse)').matches,SM=MOB?1024:2048;sun.castShadow=true;sun.shadow.mapSize.set(SM,SM);sun.shadow.bias=-.0006;sun.shadow.normalBias=.09;sun.shadow.radius=1.6;{const o=sun.shadow.updateMatrices;sun.shadow.updateMatrices=function(l){o.call(this,l);BNV.set(this.camera.matrixWorldInverse.elements)};const p=R.shadowMap.render;R.shadowMap.render=(a,b,c)=>{p.call(R.shadowMap,a,b,c);BNV.set(c.matrixWorldInverse.elements)}}
 /* ---------- grass: the ground tells it where to grow and what color ---------- */const GP=[1040,MOB?1536:2560,150,MOB?512:1024],GSv=new T.Vector3(0,0,1040),GT=new T.WebGLRenderTarget(4,4,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false}),NB=MOB?15000:70000,GR_=MOB?26:40;const gg=new T.InstancedBufferGeometry();{const P=[],I=[];for(let i=0;i<4;i++){const y=i/3,w=.055*(1-y*.92);P.push(-w,y,0,w,y,0)}for(let i=0;i<3;i++){const k=i*2;I.push(k,k+1,k+2,k+1,k+3,k+2)}gg.setAttribute('position',new T.Float32BufferAttribute(P,3));gg.setIndex(I);const r=new Float32Array(NB*4);for(let i=0;i<r.length;i++)r[i]=Math.random();gg.setAttribute('r',new T.InstancedBufferAttribute(r,4));gg.instanceCount=NB}
 const gm=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U_,uBV:{value:BNV},uBA:{value:BNA},uBB:{value:BNB},g:{value:GT.texture},gs:{value:GSv},t:{value:0},o:{value:new T.Vector2()},ft:{value:new T.Vector3()},rad:{value:GR_}},vertexShader:'#define BNDV\n#include <common>\n'+N_+`attribute vec4 r;uniform sampler2D g;uniform vec3 gs;uniform float t,rad;uniform vec2 o;uniform vec3 ft;varying vec3 c;varying float h;varying vec3 wp;
 void main(){vec2 p=(r.xy-.5)*rad*2.;p=o+mod(p-o+rad,rad*2.)-rad;vec2 q=(p-gs.xy)/gs.z+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.){gl_Position=vec4(2.,2.,2.,1.);return;}vec4 s=texture2D(g,vec2(q.x,1.-q.y));float gr=smoothstep(.02,.13,(s.g-max(s.r*.95,s.b*1.45))/(s.g+.03));if(s.a>1.1)gr=0.;float d=distance(p,o);float k=gr*smoothstep(rad,rad*.72,d);float H=(.62+.75*r.z*r.z+.5*hf(p*.13))*k;if(k<.05){gl_Position=vec4(2.,2.,2.,1.);return;}
 float a=r.w*6.283;vec3 v=vec3(position.x*(1.+d*.05),0.,0.);v.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*v.xz;float w=hn(p*.12+t*.7)*.8+hn(p*.5+t*1.6)*.35-.35;float y=position.y;vec2 l=vec2(cos(a+1.6),sin(a+1.6))*(.35*r.z)+vec2(.8,.3)*w;/* it gets out of your way */vec2 fd=p-ft.xy;float f=smoothstep(2.4,.4,length(fd))*step(abs(ft.z-s.a),3.);l+=normalize(fd+.001)*f*1.3;v.xz+=l*y*y*H;v.y=y*H*(1.-.55*f);
 vec3 W=vec3(p.x,s.a,p.y)+v;wp=bnd_(W);h=y;c=s.rgb*mix(vec3(.50,.86,.40),vec3(.92,1.10,.50),hf(p*.21+4.)*.8+r.z*.3);gl_Position=projectionMatrix*uBV*vec4(wp,1.);}`,fragmentShader:N_+`uniform vec4 uHE;varying vec3 c;varying float h;varying vec3 wp;void main(){if(uHF.x>1.5)discard;vec3 V=normalize(uHE.xyz-wp);float b=pow(max(dot(-uHS.xyz,V),0.),3.);vec3 a=c*(.35+1.15*h);vec3 col=a*(uHC.rgb*(.42+.5*h+1.5*b*h)+uHA[0].rgb*(.4+.6*h));gl_FragColor=vec4((uHF.x>.5?col*uHB.x:hToS(col)),1.);}`});gm.uniforms.uHE=U_.uHE;const grass=new T.Mesh(gg,gm);grass.frustumCulled=false;grass.visible=false;
 let gy_=0;const mapUp=()=>{const P_=LX&&LX.hdP,GS=GP[P_?0:2],sz=GP[P_?1:3];if(GT.width!==sz)GT.setSize(sz,sz);if(P_)GSv.set(0,0,GS);else{const f=V3(0,0,-1).applyQuaternion(cam.quaternion);GSv.set(cam.position.x+f.x*GR_*.62,cam.position.z+f.z*GR_*.62,GS)}gy_=h.p.y;const c=new T.OrthographicCamera(-GS/2,GS/2,GS/2,-GS/2,.3,200);c.position.set(GSv.x,P_?2.6:h.p.y+(LX&&LX.hdY||2.6),GSv.y);c.up.set(0,0,-1);c.lookAt(GSv.x,-1e4,GSv.y);c.updateProjectionMatrix();c.updateMatrixWorld();const k=BNB[3],v=[grass,skyO,leafs].filter(Boolean).map(o=>[o,o.visible]);v.forEach(q=>q[0].visible=false);BNB[3]=0;F[0]=2;const o=R.getRenderTarget(),cc=new T.Color();R.getClearColor(cc);const bg=S.background;S.background=null;R.setClearColor(0,0);R.setRenderTarget(GT);R.clear();const e=R.shadowMap.enabled;R.shadowMap.autoUpdate=false;R.render(S,c);R.shadowMap.autoUpdate=true;R.setRenderTarget(o);R.setClearColor(cc,1);S.background=bg;BNB[3]=k;F[0]=0;v.forEach(q=>q[0].visible=q[1])};
 /* ---------- leaves: every round tree gets a coat of them ---------- */let leafs=null;const leafUp=()=>{const M=[];S.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||o.material.map!==TX.leaf[1]||!o.geometry.attributes.position)return;for(let q=o;q;q=q.parent)if(!q.visible)return;M.push(o)});if(!M.length)return;if(leafs){S.remove(leafs);leafs.geometry.dispose()}let tot=0;const L=[],a=V3(),b=V3(),c=V3(),n=V3(),e1=V3(),e2=V3();for(const o of M){o.updateWorldMatrix(true,false);const g=o.geometry,p=g.attributes.position,x=g.index,k=g.attributes.color,N3=(x?x.count:p.count)/3;for(let i=0;i<N3;i++){const I_=[0,1,2].map(j=>x?x.getX(i*3+j):i*3+j);a.fromBufferAttribute(p,I_[0]).applyMatrix4(o.matrixWorld);b.fromBufferAttribute(p,I_[1]).applyMatrix4(o.matrixWorld);c.fromBufferAttribute(p,I_[2]).applyMatrix4(o.matrixWorld);n.crossVectors(e1.subVectors(b,a),e2.subVectors(c,a));const ar=n.length()/2;if(ar<.02||ar>400)continue;n.multiplyScalar(.5/ar);tot+=ar;L.push([a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z,n.x,n.y,n.z,tot,k?k.getX(I_[0]):1,k?k.getY(I_[0]):1,k?k.getZ(I_[0]):1])}}if(!L.length)return;const NL=Math.min(MOB?16000:60000,tot*1.1|0),P=new Float32Array(NL*4),N2=new Float32Array(NL*3),C2=new Float32Array(NL*3);let j=0;for(let i=0;i<NL;i++){const t=(i+Math.random())/NL*tot;while(j<L.length-1&&L[j][12]<t)j++;const q=L[j];let u=Math.random(),v=Math.random();if(u+v>1){u=1-u;v=1-v}for(let z=0;z<3;z++)P[i*4+z]=q[z]+(q[3+z]-q[z])*u+(q[6+z]-q[z])*v+q[9+z]*(Math.random()*.5-.1);P[i*4+3]=Math.random();N2.set([q[9],q[10],q[11]],i*3);C2.set([q[13],q[14],q[15]],i*3)}
  const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('p',new T.InstancedBufferAttribute(P,4));g.setAttribute('n',new T.InstancedBufferAttribute(N2,3));g.setAttribute('k',new T.InstancedBufferAttribute(C2,3));g.instanceCount=NL;const cv_=document.createElement('canvas');cv_.width=cv_.height=128;const x=cv_.getContext('2d');for(let i=0;i<11;i++){x.save();x.translate(64+Math.cos(i*2.4)*(8+i*3.4),64+Math.sin(i*2.4)*(8+i*3.4));x.rotate(i*2.1);const l=170+(i*37)%80;x.fillStyle=`rgb(${l},${l},${l})`;x.beginPath();x.moveTo(-19,0);x.quadraticCurveTo(-2,-14,21,0);x.quadraticCurveTo(-2,14,-19,0);x.fill();x.restore()}const tx=new T.CanvasTexture(cv_);
  const m=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U_,uBV:{value:BNV},uBA:{value:BNA},uBB:{value:BNB},m:{value:tx},t:{value:0}},vertexShader:'#define BNDV\n#include <common>\n'+N_+`attribute vec4 p;attribute vec3 n;attribute vec3 k;uniform float t;varying vec2 u;varying vec3 c,wp,N;void main(){u=position.xy*.5+.5;vec3 up=abs(n.y)>.9?vec3(1,0,0):vec3(0,1,0),a=normalize(cross(n,up)+vec3(hh(p.xz)-.5,hh(p.zy)-.5,hh(p.yx)-.5)*.9),b=normalize(cross(n,a)+n*(p.w-.5)*1.1);float s=.62+.55*p.w;float w=sin(t*1.7+p.x*.6+p.z*.4)*.10+sin(t*3.1+p.w*30.)*.05;vec3 W=p.xyz+(a*position.x+b*position.y)*s+vec3(w,w*.4,w*.6);wp=bnd_(W);N=n;c=pow(k,vec3(2.2))*mix(vec3(.55,.80,.36),vec3(1.05,1.05,.42),p.w)*.62;gl_Position=projectionMatrix*uBV*vec4(wp,1.);}`,fragmentShader:N_+`uniform vec4 uHE;uniform sampler2D m;varying vec2 u;varying vec3 c,wp,N;void main(){if(uHF.x>1.5)discard;vec4 x=texture2D(m,u);if(x.a<.5)discard;vec3 V=normalize(uHE.xyz-wp),L=uHS.xyz,n=normalize(N);float d=max(0.,(dot(n,L)+.45)/1.45),b=pow(max(dot(-L,V),0.),2.);vec3 a=c*x.r;vec3 col=a*(uHC.rgb*(d*.95+b*.9)+mix(uHA[1].rgb,uHA[0].rgb,n.y*.5+.5));float f=smoothstep(40.,900.,distance(uHE.xyz,wp))*.8;col=mix(col,hSky(normalize(vec3(-V.x,max(-V.y,.03),-V.z)))*.9,f);gl_FragColor=vec4(uHF.x>.5?col*uHB.x:hToS(col),1.);}`});m.uniforms.uHE=U_.uHE;leafs=new T.Mesh(g,m);leafs.frustumCulled=false;S.add(leafs)};
 /* ---------- the lens ---------- */const HT={type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter};let A_=null,B_=[],Cc=null,O_=null;const fs=new T.Scene(),fc=new T.OrthographicCamera(-1,1,1,-1,0,1),fq=new T.Mesh(new T.PlaneGeometry(2,2),null);fq.frustumCulled=false;fs.add(fq);const pm=(f,u)=>new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:u,vertexShader:'varying vec2 v;void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;'+f});
 const dn=pm('uniform sampler2D a;uniform vec2 p;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);vec3 s=min(texture2D(a,v+o*p).rgb,vec3(14.));c+=s;}c*=.25;if(th>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(th,th*2.2,l);}gl_FragColor=vec4(c,1.);}',{a:{value:null},p:{value:new T.Vector2()},th:{value:0}}),
 up=pm('uniform sampler2D a,b;uniform vec2 p;void main(){vec3 c=texture2D(b,v).rgb;vec3 s=texture2D(a,v).rgb*4.;s+=(texture2D(a,v+vec2(p.x,0.)).rgb+texture2D(a,v-vec2(p.x,0.)).rgb+texture2D(a,v+vec2(0.,p.y)).rgb+texture2D(a,v-vec2(0.,p.y)).rgb)*2.;s+=texture2D(a,v+p).rgb+texture2D(a,v-p).rgb+texture2D(a,v+vec2(p.x,-p.y)).rgb+texture2D(a,v+vec2(-p.x,p.y)).rgb;gl_FragColor=vec4(c+s/16.,1.);}',{a:{value:null},b:{value:null},p:{value:new T.Vector2()}}),
 ao=pm('uniform sampler2D d;uniform mat4 P,Q;uniform vec2 z;float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}vec3 pos(vec2 u){vec4 c=Q*vec4(vec3(u,texture2D(d,u).x)*2.-1.,1.);return c.xyz/c.w;}void main(){float z0=texture2D(d,v).x;if(z0>.9999){gl_FragColor=vec4(1.);return;}vec3 p=pos(v),n=normalize(cross(dFdx(p),dFdy(p)));float o=0.,r=1.7,a=hh(gl_FragCoord.xy)*6.283;for(int i=0;i<10;i++){float f=(float(i)+.5)/10.,g=a+float(i)*2.4;vec2 u=v+vec2(cos(g),sin(g))*r*sqrt(f)*z/max(-p.z,1.);vec3 q=pos(u)-p;float l=length(q);o+=max(0.,dot(q,n)/max(l,.001)-.12)*smoothstep(r*1.6,r*.3,l);}gl_FragColor=vec4(vec3(clamp(1.-o*.26,0.,1.)),1.);}',{d:{value:null},P:{value:new T.Matrix4()},Q:{value:new T.Matrix4()},z:{value:new T.Vector2()}});ao.extensions={derivatives:true};
 const fin=pm(N_.replace('uniform vec4 uHF;uniform vec4 uHS;uniform vec4 uHC;uniform vec4 uHA[2];uniform vec4 uHB;','uniform vec4 uHF,uHS,uHC,uHB;').replace('uniform vec4 uHK[4];','uniform vec4 uHK[4];')+'uniform sampler2D a,b,o;uniform float t,ok;uniform vec2 p;void main(){vec3 c=texture2D(a,v).rgb;if(ok>.5){float k=0.;for(int i=0;i<4;i++)k+=texture2D(o,v+(vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.))*p*1.5).r;c*=mix(vec3(k*.25),vec3(1.),.12);}c+=texture2D(b,v).rgb*.05*uHK[0].w;vec2 q=v-.5;c*=1.-dot(q,q)*.62*uHK[0].w;c=hToS(c*1.06);float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,1.12);c*=mix(vec3(1.),mix(vec3(.95,.985,1.07),vec3(1.05,1.,.94),smoothstep(.1,.8,l)),uHK[0].w);c+=(hh(gl_FragCoord.xy+fract(t)*91.)-.5)*.018;gl_FragColor=vec4(c,1.);}',{...U_,a:{value:null},b:{value:null},o:{value:null},t:{value:0},ok:{value:1},p:{value:new T.Vector2()}}),
 fx=pm('uniform sampler2D a;uniform vec2 p;float L(vec3 c){return dot(c,vec3(.299,.587,.114));}void main(){vec3 m=texture2D(a,v).rgb;float M=L(m),A=L(texture2D(a,v+vec2(-p.x,-p.y)).rgb),B=L(texture2D(a,v+vec2(p.x,-p.y)).rgb),C=L(texture2D(a,v+vec2(-p.x,p.y)).rgb),D=L(texture2D(a,v+p).rgb);float lo=min(M,min(min(A,B),min(C,D))),hi=max(M,max(max(A,B),max(C,D)));vec2 d=vec2(-((A+B)-(C+D)),((A+C)-(B+D)));float r=max((A+B+C+D)*.03125,.0078);d=clamp(d/(min(abs(d.x),abs(d.y))+r),-8.,8.)*p;vec3 x=.5*(texture2D(a,v+d*(-.16667)).rgb+texture2D(a,v+d*.16667).rgb),y=x*.5+.25*(texture2D(a,v-d*.5).rgb+texture2D(a,v+d*.5).rgb);float l=L(y);gl_FragColor=vec4(l<lo||l>hi?x:y,1.);}',{a:{value:null},p:{value:new T.Vector2()}});
 const p_y=()=>h.p.y;const go_=(m,t)=>{fq.material=m;R.setRenderTarget(t);R.render(fs,fc)};let W=0,H=0;const sz=()=>{const q=R.getDrawingBufferSize(new T.Vector2()),w=Math.max(2,q.x|0),e=Math.max(2,q.y|0);if(w===W&&e===H)return;W=w;H=e;for(const r of[A_,Cc,O_,...B_])r&&r.dispose();A_=new T.WebGLRenderTarget(W,H,{...HT,depthTexture:new T.DepthTexture(W,H,T.UnsignedIntType)});Cc=new T.WebGLRenderTarget(W,H,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false});O_=new T.WebGLRenderTarget(W>>1||1,H>>1||1,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false});B_=[];let a=W,b=H;for(let i=0;i<6;i++){a=Math.max(2,a>>1);b=Math.max(2,b>>1);B_.push(new T.WebGLRenderTarget(a,b,{...HT,depthBuffer:false}),i<5?new T.WebGLRenderTarget(a,b,{...HT,depthBuffer:false}):null)}};
 /* outlines and painted-on shadows are for cartoons */const gone_=new Set([INK,INK2,shM]);/* a house that is waiting off stage still has a floor */const shown=f=>{const L=LX&&LX.hdV?LX.hdV().map(o=>[o,o.visible]):[];for(const q of L)q[0].visible=true;f();for(const q of L)q[0].visible=q[1]},MU=()=>shown(mapUp),LU=()=>shown(leafUp);let pl_=-1,lt_=0,sc=0,mt=0,ml=0,mp=0,lk=0;const sweep=()=>{for(const m of gone_){m.visible=false;HID.add(m)}S.traverse(o=>{if(!o.isMesh)return;const m=o.material;if(!m||m.isShaderMaterial)return;if(m.isMeshBasicMaterial&&m.side===T.BackSide&&m.color.getHex()===0x1d1826){m.visible=false;HID.add(m);return}if(o.userData.gl&&m===TOON){o.material=glsM();HGL.add(o)}if((m.isMeshToonMaterial||m.isMeshLambertMaterial)&&!o.userData.hd){o.userData.hd=1;o.receiveShadow=true;o.castShadow=!m.transparent&&!(m.defines&&m.defines.NOBEND!==undefined)&&m.map!==(TX.grass||[])[1]&&m.side!==T.BackSide;if(m.map===TX.leaf[1]&&!(m.defines&&m.defines.LEAF)){m.defines={...(m.defines||{}),LEAF:''};m.needsUpdate=true}}})};
 let gls=null;const glsM=()=>gls=gls||(()=>{const m=TOON.clone();m.onBeforeCompile=TOON.onBeforeCompile;m.defines={...(m.defines||{}),GLOSS:''};return m})();
 const L3=(c,k,o,i)=>{o[i]=Math.pow(c.r,2.2)*k;o[i+1]=Math.pow(c.g,2.2)*k;o[i+2]=Math.pow(c.b,2.2)*k},cs=new T.Color(),sd=V3(.62,.36,.52).normalize(),nd=V3(-.35,.72,.42).normalize();let tt=0;
 /* what the game says the light is, turned into real light: golden hour for a day, stars for a night, the room itself for a room, the water for under water */
 let cur=null;const cl=(v,a,b)=>v<a?a:v>b?b:v;const TG_=new Float32Array(32),li=(c,k=1)=>[Math.pow(c.r,2.2)*k,Math.pow(c.g,2.2)*k,Math.pow(c.b,2.2)*k],lu=c=>c[0]*.3+c[1]*.6+c[2]*.1,mx=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),sm=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},dd=V3();
 const mood=(X,dt)=>{const o=TG_;let n,ins=0,wr=1,Z,M_,H_,S_,A1,A2,st,cd=1,sg=1;const put=(i,c)=>{o[i]=c[0];o[i+1]=c[1];o[i+2]=c[2]};
  if(X&&X.hdP){n=X.hdN?X.hdN():0;Z=mx([.030,.040,.155],[.006,.009,.034],n);M_=mx([.21,.19,.52],[.028,.032,.105],n);H_=mx([1.55,.70,.33],[.10,.10,.24],n);const k=n<.5?1-n*1.7:(n-.5)*1.4;S_=(n<.5?[2.75,1.72,.98]:[.42,.58,1.15]).map(v=>v*k);A1=mx([.44,.47,.80],[.075,.10,.24],n);A2=mx([.30,.21,.17],[.03,.035,.07],n);st=.55+.8*n;dd.copy(n<.5?sd:nd)}
  else{const F_=li(S.fog.color),L_=lu(F_),D=li(dome.material.color),blue=dome.material.map===skyT,sn=li(sun.color,sun.intensity/.82),hi=hemi.intensity/.66,hs=li(hemi.color,hi),hg=li(hemi.groundColor,hi);
   ins=X&&X.hdIn&&X.hdIn()?1:!dome.visible||L_>.9||L_<.05&&F_[0]>F_[2]*1.15?1:0;n=ins?0:1-sm(.035,.2,L_);
   if(ins){const w=F_[2]>F_[0]*1.6,vd=L_>.9;if(vd)wr=.08;Z=F_.map(v=>v*(vd?3.4:w?1.15:.8));M_=F_.map(v=>v*(vd?3.4:1.25));H_=F_.map(v=>v*(vd?3.4:1.5));S_=mx(sn,[1,.86,.66],w||vd?0:.35).map(v=>v*(w?1.5:1.9));A1=mx(hs,[.62,.60,.66],.35).map(v=>v*.62);A2=mx(hg,[.42,.30,.2],.5).map(v=>v*.62);if(w){S_=[.62,1.02,1.08];A1=[.10,.30,.40];A2=[.10,.22,.24]}st=0;cd=0;sg=0}
   else{/* how much of an evening the game already thinks it is */const pk=sm(1.05,1.9,F_[0]/Math.max(F_[2],.02)),B=blue?[.24,.47,.86]:D;
    Z=mx([.030,.085,.30],[.032,.040,.155],pk);Z=mx(Z,B.map(v=>v*.22),.35);M_=mx([.17,.30,.68],[.24,.19,.50],pk);M_=mx(M_,B.map(v=>v*.62),.35);H_=mx([.98,.76,.60],[1.55,.72,.36],pk);H_=mx(H_,F_.map(v=>v*1.15),.38);
    S_=mx([2.35,1.72,1.08],[2.75,1.70,.98],pk);S_=S_.map((v,i)=>v*(.55+.45*Math.min(1.25,sn[i]/[1,.86,.62][i])));A1=mx([.54,.59,.78],[.46,.46,.78],pk).map((v,i)=>v*(.6+.4*hs[i]/.8));A2=mx([.42,.34,.26],[.32,.22,.18],pk).map((v,i)=>v*(.6+.4*Math.min(1.6,hg[i]/.25)));st=.10+.30*pk;
    if(n>0){const q=sn.map(v=>v*1.25);Z=mx(Z,mx([.006,.009,.034],F_.map(v=>v*.2),.3),n);M_=mx(M_,mx([.028,.032,.105],F_.map(v=>v*.7),.4),n);H_=mx(H_,mx([.10,.10,.24],F_.map(v=>v*1.3),.4),n);S_=mx(S_,mx([.46,.60,1.15],q,.4),n);A1=mx(A1,[.13,.16,.33],n);A2=mx(A2,[.07,.07,.11],n);st+=(1.3-st)*n}}
   dd.copy(sun.position).sub(sun.target.position);if(dd.lengthSq()<1e-6)dd.set(.5,.8,.4);dd.normalize();const e=ins?.86:n>.5?.70:.46;if(dd.y>e){const q=Math.sqrt((1-e*e)/Math.max(1e-4,1-dd.y*dd.y));dd.x*=q;dd.z*=q;dd.y=e;dd.normalize()}else if(dd.y<.2){dd.y=.2;dd.normalize()}}
  put(0,Z);put(3,M_);put(6,H_);put(9,S_);put(12,A1);put(15,A2);o[18]=st;o[19]=cd;o[20]=sg;o[21]=ins;o[22]=n;o[23]=1.15-.5*n;
  if(!cur){cur=new Float32Array(o);cur[24]=dd.x;cur[25]=dd.y;cur[26]=dd.z}else{const k=1-Math.exp(-dt*2.6);for(let i=0;i<24;i++)cur[i]+=(o[i]-cur[i])*k;cur[21]=o[21];if(Math.abs(dd.x-cur[24])+Math.abs(dd.z-cur[26])+Math.abs(dd.y-cur[25])>.02){cur[24]=dd.x;cur[25]=dd.y;cur[26]=dd.z}}
  const c=cur,K=U_.uHK.value,A=U_.uHA.value,SS=U_.uHS.value,C_=U_.uHC.value;for(let i=0;i<3;i++){K[i]=c[i];K[4+i]=c[3+i];K[8+i]=c[6+i];C_[i]=c[9+i];A[i]=c[12+i];A[4+i]=c[15+i];SS[i]=c[24+i]}K[3]=wr;K[12]=c[18];K[13]=c[19];K[14]=c[20];K[15]=c[21];F[3]=c[22];U_.uHB.value[0]=1;U_.uHB.value[1]=c[23];U_.uHB.value[2]=X&&X.hdP?.16:.42;U_.uHB.value[3]=X&&X.hdP?.72:.62;return dd.set(c[24],c[25],c[26])};
 const fresh=()=>{mp=ml=mt=0;sc=0;pl_=-1;lt_=0;cur=null;if(leafs){S.remove(leafs);leafs.geometry.dispose();leafs=null}lx_=LX;lv_=LV};let lx_=null,lv_=-1;
 const hdrw=dt=>{tt+=dt;const X=LX;if(X!==lx_||lv_!==LV)fresh();if(skyO.parent!==S)S.add(skyO,grass);sz();R.shadowMap.enabled=R.shadowMap.autoUpdate=true;R.shadowMap.type=T.PCFSoftShadowMap;if((sc-=dt)<0){sc=.6;sweep()}/* the map of the grass, again after the old places have come in */mt+=dt;if(mt>[.4,2.5,6,14,30][mp]){mp++;MU()}if(mt>[1,7,20][ml]){ml++;LU()}if(!(X&&X.hdP)&&mp>0&&(Math.hypot(cam.position.x-GSv.x,cam.position.z-GSv.y)>(MOB?30:22)+GR_*.62||Math.abs(p_y()-gy_)>2.4))MU();if(X&&X.hdP){const c=X.hdP();if(c!==pl_){pl_=c;lt_=.5}if(lt_>0&&(lt_-=dt)<=0){LU();MU()}}
  const d=mood(X,dt),p=h.p,shR=MOB?52:78;sun.shadow.camera.left=sun.shadow.camera.bottom=-shR;sun.shadow.camera.right=sun.shadow.camera.top=shR;sun.shadow.camera.near=10;sun.shadow.camera.far=420;sun.shadow.camera.updateProjectionMatrix();const tx=2*shR/SM,ox=sun.position.clone(),ot=sun.target.position.clone(),r=V3().crossVectors(d,V3(0,1,0)).normalize(),u=V3().crossVectors(r,d).normalize(),q=V3(p.x,p.y,p.z),f=V3(0,0,-1).applyQuaternion(cam.quaternion);q.x+=f.x*shR*.5;q.z+=f.z*shR*.5;const a=Math.round(q.dot(r)/tx)*tx,b=Math.round(q.dot(u)/tx)*tx,c=q.dot(d);q.set(0,0,0).addScaledVector(r,a).addScaledVector(u,b).addScaledVector(d,c);sun.target.position.copy(q);sun.position.copy(q).addScaledVector(d,200);sun.target.updateMatrixWorld();sun.updateMatrixWorld();
  const E=U_.uHE.value;E[0]=cam.position.x;E[1]=cam.position.y;E[2]=cam.position.z;E[3]=shR;skyM.uniforms.t.value=gm.uniforms.t.value=tt;if(leafs)leafs.material.uniforms.t.value=tt;gm.uniforms.o.value.set(cam.position.x+f.x*GR_*.62,cam.position.z+f.z*GR_*.62);gm.uniforms.ft.value.set(p.x,p.z,p.y);const inside=X&&X.hdIn&&X.hdIn();
  if(X&&X.hdH)for(const o of X.hdH())if(o)o.visible=false;if(X&&X.hdS){const o=X.hdS();if(o&&!o.userData.gw){o.userData.gw=1;o.material.defines.GLOSS='';o.material.needsUpdate=true}}
  const dv=dome.visible;dome.visible=false;skyO.visible=true;grass.visible=mp>0&&(p.y<60||!(X&&X.hdP))&&!inside&&!(X&&X.noGrass);if(leafs)leafs.visible=true;const bg=S.background;S.background=null;F[0]=1;if(cam.parent===null)cam.updateMatrixWorld();R.setRenderTarget(A_);R.render(S,cam);F[0]=0;skyO.visible=grass.visible=false;if(leafs)leafs.visible=false;dome.visible=dv;S.background=bg;sun.position.copy(ox);sun.target.position.copy(ot);sun.target.updateMatrixWorld();const au=R.shadowMap.enabled;
  let s=A_.texture,w=W,e=H;for(let i=0;i<6;i++){dn.uniforms.a.value=s;dn.uniforms.p.value.set(1/w,1/e);dn.uniforms.th.value=i?0:.85;go_(dn,B_[i*2]);s=B_[i*2].texture;w=B_[i*2].width;e=B_[i*2].height}for(let i=4;i>=0;i--){up.uniforms.a.value=s;up.uniforms.b.value=B_[i*2].texture;up.uniforms.p.value.set(1/B_[i*2+2].width,1/B_[i*2+2].height);go_(up,B_[i*2+1]);s=B_[i*2+1].texture}
  fin.uniforms.ok.value=MOB||lk>1?0:1;if(!MOB&&lk<2){ao.uniforms.d.value=A_.depthTexture;ao.uniforms.Q.value.copy(cam.projectionMatrix).invert();ao.uniforms.z.value.set(cam.projectionMatrix.elements[0]*.5,cam.projectionMatrix.elements[5]*.5);go_(ao,O_)}
  fin.uniforms.a.value=A_.texture;fin.uniforms.b.value=s;fin.uniforms.o.value=O_.texture;fin.uniforms.p.value.set(2/W,2/H);fin.uniforms.t.value=tt;go_(fin,Cc);fx.uniforms.a.value=Cc.texture;fx.uniforms.p.value.set(1/W,1/H);go_(fx,null)};
 return{GT,draw:hdrw,sweep,mapUp:MU,leafUp:LU,get grass(){return grass},less(){lk++;if(lk===1){gg.instanceCount=NB*.5|0}else if(lk===3)gg.instanceCount=NB*.25|0;return lk<5},heavy:()=>lk>=5,F,on:()=>{for(const k in SL)Object.assign(T.ShaderLib[k],SL[k][1]);C.worldpos_vertex=WPV[1];sun.castShadow=true;fresh()},off:()=>{for(const k in SL)Object.assign(T.ShaderLib[k],SL[k][0]);C.worldpos_vertex=WPV[0];sun.castShadow=false;R.shadowMap.enabled=false;for(const m of HID)m.visible=true;HID.clear();for(const o of HGL)if(o.material===gls)o.material=TOON;HGL.clear();S.remove(skyO,grass);if(leafs){S.remove(leafs);leafs.geometry.dispose();leafs=null}for(const q of[A_,Cc,O_,...B_])q&&q.dispose();A_=Cc=O_=null;B_=[];W=H=0},fresh}};
