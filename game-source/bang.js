/* ===== the Big Bang, seen from much too close ===== */
/* draw something on top of the fire instead of behind it */
const OVM=new Map(),onTop=(o,on)=>o.traverse(m=>{if(!m.isMesh)return;if(on&&!m.userData.m0){m.userData.m0=m.material;let c=OVM.get(m.material);if(!c){c=m.material.clone();c.onBeforeCompile=m.material.onBeforeCompile;if(m.material.customProgramCacheKey)c.customProgramCacheKey=m.material.customProgramCacheKey;c.transparent=true;c.fog=false;OVM.set(m.material,c)}m.material=c;m.renderOrder=70}else if(!on&&m.userData.m0){m.material=m.userData.m0;m.userData.m0=null;m.renderOrder=0}});
const mkBang=(add,D)=>{
 const NZ='float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}';
 const U={t:{value:0},k:{value:0},as:{value:1.6},c:{value:new T.Vector2()}};
 const fm=new T.ShaderMaterial({uniforms:U,transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending,fog:false,
  vertexShader:'varying vec2 v;void main(){v=position.xy;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:'precision highp float;uniform float t,k,as;uniform vec2 c;varying vec2 v;'+NZ+`
void main(){vec2 p=(v-c)*vec2(as,1.);float r=length(p)+1e-3;vec2 d=p/r;float lz=log(r);
 vec3 q=vec3(d*2.3,lz*1.7-t*2.6);float n=ns(q)*.55+ns(q*2.1+3.)*.28+ns(q*4.3-t)*.17;
 float n2=ns(vec3(d*7.,lz*.5-t*1.4))*.65+ns(vec3(d*17.,lz*.4-t*2.))*.35;
 float fr=t*2.2,fire=smoothstep(fr,fr-1.1,r*(.55+.9*n))*exp(-max(0.,t-1.4)*.4);
 float heat=fire*(.18+2.1*pow(n,2.2))+(.05+.05*n)/(r*r+.03)*exp(-t*.42);
 float ray=pow(n2,3.2)*3.4*exp(-t*.28)*smoothstep(fr*1.4+.1,0.,r);heat+=ray*.6;
 vec3 col=mix(vec3(.34,.05,.62),vec3(1.,.16,.34),smoothstep(.08,.42,heat));col=mix(col,vec3(1.,.5,.1),smoothstep(.36,.72,heat));col=mix(col,vec3(1.,.9,.5),smoothstep(.7,1.15,heat));col=mix(col,vec3(1.),smoothstep(1.15,1.9,heat));
 vec3 rb=.5+.5*cos(6.2832*(vec3(0.,.33,.67)+r*.55+n*.5-t*.22));col=mix(col,rb*1.15,.55*smoothstep(1.6,4.,t)*(1.-smoothstep(.9,1.6,heat)));
 vec3 rg=vec3(0.);for(int i=0;i<5;i++){float ti=i==0?0.:i==1?.32:i==2?2.2:i==3?2.55:4.4;float a=t-ti;if(a>0.){float w=.02+.07*a;for(int j=0;j<3;j++){float R=a*(1.7+float(j)*.07)+n*.12*a;float e=exp(-pow((r-R)/w,2.))*exp(-a*.85);rg+=e*(j==0?vec3(1.,.25,.3):j==1?vec3(.3,1.,.6):vec3(.35,.5,1.));}}}
 gl_FragColor=vec4((col*min(heat,2.2)+rg*1.1)*k,1.);}`});
 const quad_=add(new T.Mesh(new T.PlaneGeometry(2,2),fm));quad_.frustumCulled=false;quad_.renderOrder=60;quad_.visible=false;
 /* streaks */const N=1300,dir=new Float32Array(N*6),sd=new Float32Array(N*2),en=new Float32Array(N*2),co=new Float32Array(N*6);for(let i=0;i<N;i++){const y=1-2*(i+.5)/N,a=i*2.39996,r=Math.sqrt(1-y*y),c=rgb(['#ffffff','#ffd98a','#ff8ad0','#8ad0ff','#c79bff','#ff7a4a'][i%6]),s=(i*.6180339)%1;for(let e=0;e<2;e++){dir.set([Math.cos(a)*r,y,Math.sin(a)*r],(i*2+e)*3);sd[i*2+e]=s;en[i*2+e]=e;co.set(c,(i*2+e)*3)}}
 const lg=new T.BufferGeometry();lg.setAttribute('position',new T.BufferAttribute(dir,3));lg.setAttribute('sd',new T.BufferAttribute(sd,1));lg.setAttribute('en',new T.BufferAttribute(en,1));lg.setAttribute('co',new T.BufferAttribute(co,3));
 const LU={q:{value:0},len:{value:30},k:{value:0},D:{value:D.clone()}};const lm=new T.ShaderMaterial({uniforms:LU,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'attribute float sd,en;attribute vec3 co;uniform float q,len;uniform vec3 D;varying vec4 c;void main(){float s=mod(sd*700.+q,700.);float e=s+(en-1.)*len*(.4+sd);c=vec4(co,en*smoothstep(0.,30.,s)*(1.-smoothstep(480.,700.,s)));gl_Position=projectionMatrix*viewMatrix*vec4(D+position*max(e,.1),1.);}',fragmentShader:'uniform float k;varying vec4 c;void main(){gl_FragColor=vec4(c.rgb,c.a*k);}'});
 const lines=add(new T.LineSegments(lg,lm));lines.frustumCulled=false;lines.visible=false;
 /* a wall of light that goes through you */const SH=Array.from({length:5},(_,i)=>{const m=add(new T.Mesh(new T.SphereGeometry(1,72,48),new T.MeshBasicMaterial({color:[0xffe9a0,0xff7ad0,0x8ad0ff,0xc79bff,0xffa050][i],transparent:true,opacity:0,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending,fog:false})));m.position.copy(D);m.visible=false;return m});
 /* everything that was ever going to exist */const hyd=[[CYL,'#d8362f',0,0,0,0,0,0,.8,2.6,.8],[BALL,'#d8362f',0,1.4,0,0,0,0,.84,.7,.84],[CYL,'#ffd84a',0,2.1,0,0,0,0,.25,.4,.25],[CYL,'#d8362f',0,.5,0,0,0,1.57,.4,2.5,.4]];
 const wh=(x,z)=>[CYL,'#23202a',x,-.7,z,0,0,1.57,.6,.4,.6];
 const KIND=[hyd,[[CYL,'#fff3d6',0,0,0,0,0,1.57,.4,2.4,.4],...[-1,1].flatMap(s=>[-1,1].map(t=>[BALL,'#fff3d6',s*1.3,t*.4,0,0,0,0,.55]))],
  [[BALL,'#8a4a2a',0,0,0,0,0,0,1.9,1.15,1.15],[CYL,'#f4efe2',1,0,0,0,0,1.57,.95,.16,.95],[CYL,'#f4efe2',-1,0,0,0,0,1.57,.95,.16,.95]],
  [[TOR,'#23202a',0,0,0,0,0,0,1.5,1.5,3.4]],
  [[CUBE,'#c9a37f',0,0,0,0,0,0,4,2.6,3],[CONE,'#a5452f',0,2.2,0,0,.78,0,3.4,2,3],[CUBE,'#5a3a2a',0,-.5,1.55,0,0,0,.8,1.6,.1],[CUBE,'#9fc0cf',1.2,.2,1.55,0,0,0,.8,.8,.1]],
  [[CUBE,'#3f8fc4',0,0,0,0,0,0,2.2,1,4.6],[CUBE,'#9fd0e6',0,.85,-.3,0,0,0,1.9,.9,2.3],wh(1.1,1.4),wh(-1.1,1.4),wh(1.1,-1.4),wh(-1.1,-1.4)],
  [[BALL,'#e6c98c',0,0,0,0,0,0,2],[TOR,'#f4e2b4',0,0,0,1.3,0,0,3,3,.9]],
  [[BALL,'#3f86dc',0,0,0,0,0,0,1.8],[BALL,'#5fae5a',.6,.6,1.1,0,0,0,1,.8,.8],[BALL,'#5fae5a',-.9,-.3,1,0,0,0,.7,.9,.7]],
  [[CYL,'#17151d',0,.8,0,0,0,0,1.2,1.9,1.2],[CYL,'#17151d',0,-.1,0,0,0,0,2,.2,2],[CYL,'#d8362f',0,.15,0,0,0,0,1.24,.4,1.24]],
  [[CUBE,'#d9b06a',0,.7,0,0,0,0,2.6,.2,1.8],[CUBE,'#8a8f98',1.1,-.4,.7,0,0,0,.14,2.1,.14],[CUBE,'#8a8f98',-1.1,-.4,.7,0,0,0,.14,2.1,.14],[CUBE,'#8a8f98',1.1,-.4,-.7,0,0,0,.14,2.1,.14],[CUBE,'#8a8f98',-1.1,-.4,-.7,0,0,0,.14,2.1,.14]],
  [[CONE,'#f4c64a',0,0,0,0,0,0,1.6,3,.3],[CYL,'#c98a42',0,-1.55,0,0,0,1.57,.3,3,.3],[BALL,'#c8402c',.3,-.6,.2,0,0,0,.35,.35,.14],[BALL,'#c8402c',-.35,-.1,.2,0,0,0,.32,.32,.14]],
  [[CYL,'#ff8a3a',0,0,0,1.57,0,0,1.5,.5,1.5]],
  [[CUBE,'#2a2c33',0,0,0,0,0,0,3.4,.6,2.6],[CUBE,'#3f6fe0',-.8,.05,1.32,0,0,0,.9,.08,.05]],
  [[CYL,'#7a5a42',0,-1.4,0,0,0,0,.4,2.4,.4],[BALL,'#6fae5a',0,.8,0,0,0,0,1.9,1.7,1.9]]];
 const DB=Array.from({length:40},(_,i)=>{const m=add(melt(KIND[i%KIND.length],TOON,1));m.visible=false;onTop(m,1);return{m,v:V3(),w:V3(),t0:.12+i*.115}});
 const dot=add(new T.Sprite(new T.SpriteMaterial({map:glowT,color:0xffffff,transparent:true,depthWrite:false,depthTest:false,fog:false})),D);dot.renderOrder=61;dot.visible=false;const core=add(new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:0x140a22,fog:false})),D);core.visible=false;
 const _p=V3();return{dot,core,go(){quad_.visible=lines.visible=true;for(const s of SH){s.visible=false;s.hit=0}for(const o of DB){o.on=0;o.m.visible=false}dot.visible=core.visible=false;LU.q.value=0},
 suck(k){lines.visible=true;LU.q.value-=0;LU.k.value=k*2.4;LU.len.value=-60-k*170},pull(dt,k){LU.q.value-=dt*(60+k*900)},
 up(b,dt,eye,cam_,calm){const kF=b<8?1:Math.max(0,1-(b-8)/3);U.t.value=b;U.k.value=kF*(calm?.55:1);U.as.value=cam_.aspect;cam_.updateMatrixWorld();_p.copy(D).project(cam_);if(_p.z<1)U.c.value.set(cl(_p.x,-3,3),cl(_p.y,-3,3));else U.c.value.set(_p.x>0?-3:3,0);
  LU.q.value+=dt*(b<1?1500:b<3?900:b<6?460:200);LU.len.value=b<1?210:b<4?120:Math.max(8,120-(b-4)*22);LU.k.value=kF;let kick=0;
  SH.forEach((s,i)=>{const a=b-[0,.35,2.2,2.6,4.4][i];s.visible=a>0&&a<2.6;if(!s.visible)return;const R=2+a*a*150+a*70;s.scale.setScalar(R);s.material.opacity=.17*Math.exp(-a*1.5);if(!s.hit&&R>D.distanceTo(eye)){s.hit=1;kick=i===0||i===2?1:.6}});
  for(const o of DB){if(!o.on){if(b<o.t0||b>7)continue;o.on=1;o.m.visible=true;const a=Math.random()*TAU,q=.07+Math.random()*.5,sp=55+Math.random()*120;_p.subVectors(eye,D).normalize();const ux=_p.z,uz=-_p.x;o.v.set(_p.x+(ux*Math.cos(a))*q,_p.y+Math.sin(a)*q*.8,_p.z+uz*Math.cos(a)*q).multiplyScalar(sp);o.m.position.copy(D).addScaledVector(o.v,.02);o.w.set(Math.random()*9-4.5,Math.random()*9-4.5,Math.random()*9-4.5);o.s=.55+Math.random()*1.1;o.a=0}
   o.a+=dt;o.m.position.addScaledVector(o.v,dt);o.m.rotation.x+=o.w.x*dt;o.m.rotation.y+=o.w.y*dt;o.m.rotation.z+=o.w.z*dt;o.m.scale.setScalar(o.s*Math.min(1,.15+o.a*2.4));if(o.a>3.2){if(b<4.6){o.on=0;o.t0=b+.05}else{o.on=2;o.m.visible=false}o.a=o.on===2?-1e9:0}}
  return kick},
 stop(){quad_.visible=lines.visible=false;for(const s of SH)s.visible=false;for(const o of DB)o.m.visible=false;dot.visible=core.visible=false}}};
