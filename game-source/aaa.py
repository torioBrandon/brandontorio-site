raise SystemExit('Old. hd.js is edited by hand now; running this would undo that work.')
# the bigger look: builds hd.js from hd_base.js
import re
s=open('bk_pg/hd_before_aaa.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# ---------- uniforms + sky with a real sun side and real clouds ----------
r("uHV:{value:new Float32Array(16)}}","uHV:{value:new Float32Array(16)},/* time, wet ground, water, thin air */uHT:{value:new Float32Array([0,.0,0,0])}}")
r("uniform vec4 uHK[4];\nfloat hh","uniform vec4 uHK[4];uniform vec4 uHT;\nfloat hh")
a=s.index("vec3 hSky(vec3 d){");b=s.index("`,V_='#define HDV")
s=s[:a]+"""vec3 hSky(vec3 d){float n=uHF.w,y=max(d.y,0.),day=(1.-n)*(1.-uHK[3].w);vec3 z=uHK[0].rgb,m=uHK[1].rgb,h=uHK[2].rgb;float s=max(dot(d,uHS.xyz),0.),sd=dot(normalize(d.xz+1e-5),normalize(uHS.xz+1e-5))*.5+.5;sd*=sd;
 vec3 c=mix(m,z,smoothstep(.02,.62,y));vec3 far=mix(h,mix(m*1.5,h,.12+.88*sd),day);far*=mix(1.,.70+.22*sd,day);far=mix(far,far*(.55+.75*s*s),n*(1.-uHK[3].w));
 c=mix(c,far,exp(-y*mix(7.6,7.,n)));c=mix(c,far*mix(.30,1.,uHK[3].w),smoothstep(0.,-.35,d.y));
 c+=uHK[3].z*uHC.rgb*(pow(s,6.)*.035*day+pow(s,44.)*.16+pow(s,300.)*.5);return c;}
"""+s[b:]
r("uniform vec4 uHK[4];','uniform vec4 uHK[4];')+","uniform vec4 uHK[4];','uniform vec4 uHK[4];')+")
a=s.index(" /* long thin clouds");b=s.index(" float s=dot(v,uHS.xyz);c+=")
s=s[:a]+""" /* big clouds with the sun behind their edges, thin ones above */if(v.y>.0&&uHK[3].y>0.){vec3 L=uHS.xyz;float s=max(dot(v,L),0.);vec3 sc=uHC.rgb*mix(.42,.30,n),bs=mix(uHK[0].rgb*1.1+uHK[1].rgb*.9,uHK[1].rgb*.5,n);
  vec2 q=v.xz/(v.y+.09)*1.15+vec2(t*.006,t*.002),l=normalize(L.xz+1e-4)*.16;float hz=smoothstep(.015,.14,v.y);
  float cv=.50+.10*hn(q*.23+4.),d0=hf(q+hf(q*1.7)*.45),k=smoothstep(cv,cv+.17,d0)*hz*smoothstep(1.,.45,v.y);
  if(k>.003){float d1=smoothstep(cv-.03,cv+.3,hf(q+l+hf((q+l)*1.7)*.45)),li=exp(-d1*2.3);float ed=1.-smoothstep(.0,.8,k);
   vec3 cc=bs*(.62+.5*d0)+sc*li*(.55+.9*pow(s,3.))+sc*ed*pow(s,8.)*2.2;c=mix(c,cc,k*.93*uHK[3].y);}
  vec2 q2=v.xz/(v.y+.25)*vec2(.8,2.4)+vec2(t*.003,0.);float k2=smoothstep(.50,.85,hf(q2)+.2*hf(q2*3.3))*smoothstep(.12,.4,v.y)*(1.-k);c=mix(c,uHK[2].rgb*.5+sc*(.5+pow(s,3.)),k2*.38*uHK[3].y);}
"""+s[b:]
# ---------- surfaces ----------
r("varying vec3 vHW;varying vec3 vHN;varying vec3 vHP;\\n';","varying vec3 vHW;varying vec3 vHN;varying vec3 vHP;varying vec3 vHL;\\n';")
r("hw=modelMatrix*hw;vHW=hw.xyz;","vHL=position;hw=modelMatrix*hw;vHW=hw.xyz;")
r("varying vec3 vHW;varying vec3 vHN;varying vec3 vHP;uniform vec3 diffuse;","varying vec3 vHW;varying vec3 vHN;varying vec3 vHP;varying vec3 vHL;uniform vec3 diffuse;")
r("float gl=0.,ro=.62,sp=.35,wr=.0,gr=0.;","float gl=0.,ro=.62,sp=.35,wr=.0,gr=0.,wt=0.,ds=distance(uHE.xyz,vHP),win=0.;vec3 glow=vec3(0.);")
r("float ds=distance(uHE.xyz,vHP),fd=exp(-ds*.018);","float fd=exp(-ds*.018),f3=exp(-ds*.05);")
r(" ro=mix(.55,.92,g1);ro=mix(ro,.95,gr);sp=mix(.5,.12,gr);\n","""
 ro=mix(.55,.92,g1);ro=mix(ro,.95,gr);sp=mix(.5,.12,gr);
 #if defined(HDM) && defined(USE_MAP)
 /* the picture on it becomes its shape: mortar, boards, shingles, gravel */
 {vec3 q0=dFdx(vHP),q1=dFdy(vHP);vec2 s0=dFdx(vUv),s1=dFdy(vUv);float dt=s0.x*s1.y-s0.y*s1.x;if(abs(dt)>1e-12){vec3 S=(q0*s1.y-q1*s0.y)/dt,T_=(q1*s0.x-q0*s1.x)/dt;S/=max(length(S),1e-5);T_/=max(length(T_),1e-5);vec3 lw=vec3(.3,.6,.1);float e=.0042;float m0=dot(texture2D(map,vUv).rgb,lw),mx=dot(texture2D(map,vUv+vec2(e,0.)).rgb,lw),my=dot(texture2D(map,vUv+vec2(0.,e)).rgb,lw);float k=HDM*exp(-ds*.012)*(1.-gr);N=normalize(N-S*(mx-m0)*k-T_*(my-m0)*k);a*=mix(1.,smoothstep(.15,.95,m0)*.55+.55,.6*(1.-gr));}}
 #endif
 {float gy=smoothstep(.10,.03,abs(a.r-a.b)+abs(a.r-a.g))*smoothstep(.42,.24,lum)*step(.8,N.y)*(1.-gr);/* a road: stones in tar, and last night's rain */
  if(gy>0.){float sp1=hn(q*31.),sp2=hh(floor(q*24.));a*=mix(1.,.62+.5*sp1+.35*step(.93,sp2),gy*f3);a*=mix(1.,.72,gy);float pu=smoothstep(.50,.60,hf(q*.085+21.)+.10*hn(q*1.3))*uHT.y;wt=gy*mix(.16*uHT.y,1.,pu);a*=mix(1.,.42,wt);N=normalize(mix(N,vec3(0.,1.,0.),pu*gy*.985));ro=mix(ro,.07,wt);sp=mix(sp,1.,wt);}}
 #ifndef USE_MAP
 if(a.g>a.r*1.3&&a.g>a.b*1.7&&max(A.x,max(A.y,A.z))<.985){a*=vec3(.42,.50,.42);ro=.95;sp=.08;}/* what is under the leaves is in shade */
 {/* dark glass in a wall is a window: it holds the sky, and somebody left a light on */float gs=step(A.y,.35)*smoothstep(.16,.07,lum)*smoothstep(1.0,1.35,a.b/max(a.r,.004))*step(a.b,.34)*step(.006,lum);if(gs>.0){win=gs;vec2 c=floor(vHW.xz*.13+vHW.y*.21);float li=step(.80,hh(c+floor(vHW.y*.10)*3.7));glow+=vec3(1.5,.80,.30)*li*gs*mix(.16,1.,uHF.w)*(.55+.45*hn(q*.9));a*=mix(1.,.45,gs);ro=mix(ro,.05,gs);sp=mix(sp,1.,gs);N=normalize(mix(N,normalize(vHN),gs*.97)+vec3(hn(q*.35)-.5,0.,hn(q*.35+9.)-.5)*.05*gs);if(dot(N,V)<0.)N=reflect(N,V);}}
 #endif
 if(uHT.z>.5){/* water */float wa=step(.93,N.y)*smoothstep(1.35,1.8,a.b/max(a.r,.002))*smoothstep(.75,1.1,a.b/max(a.g,.002))*step(.03,a.b);if(wa>0.){float t=uHT.x;vec2 w=q*.16;vec2 g=vec2(hn(w+vec2(t*.35,t*.2))-hn(w+vec2(.35+t*.35,t*.2)),hn(w+vec2(t*.35,t*.2))-hn(w+vec2(t*.35,.35+t*.2)))*1.3+vec2(hn(q*.9-t*.9)-hn(q*.9+vec2(.3,0.)-t*.9),hn(q*.9-t*.9)-hn(q*.9+vec2(0.,.3)-t*.9))*.8*exp(-ds*.012);N=normalize(vec3(g.x*.42,1.,g.y*.42));a=mix(a,vec3(.012,.075,.082)+a*.10,wa);ro=.05;sp=1.;wt=wa*.8;gl=.5;}}
""")
r(" wr=.28;ro=.55;sp=.3;\n",""" wr=.22;ro=.55;sp=.3;
 #ifndef USE_MAP
 {/* people: skin stays skin, hair gets strands, cloth gets thread and folds */float lm=dot(a,vec3(.3,.6,.1)),hue=a.r/max(a.b,.003);float hr=smoothstep(1.22,1.5,hue)*smoothstep(.115,.05,lm)*step(.002,lm),sk=smoothstep(1.35,1.9,hue)*smoothstep(1.02,1.2,a.r/max(a.g,.003))*smoothstep(3.6,2.4,a.r/max(a.g,.003))*smoothstep(.07,.13,lm);float nr=exp(-ds*.045);vec3 L_=vHL;
  if(hr>.01){float st=hn(vec2(atan(L_.x,L_.z+.001)*13.,L_.y*1.3))*.6+hn(vec2(atan(L_.x,L_.z+.001)*34.,L_.y*2.6))*.4;a*=mix(1.,.55+.95*st,hr*nr);vec3 tn=normalize(cross(N,vec3(0.,1.,.001)));N=normalize(N+tn*(st-.5)*.85*hr*nr);ro=mix(ro,.34,hr);sp=mix(sp,.9,hr);}
  float cl=(1.-hr)*(1.-sk);if(cl>.01){float fo=hf(L_.xy*1.5+L_.z*.9),fx=hf(L_.xy*1.5+vec2(.12,0.)+L_.z*.9),fy=hf(L_.xy*1.5+vec2(0.,.12)+L_.z*.9);vec3 tn=normalize(cross(N,vec3(.001,1.,0.)));N=normalize(N-(tn*(fx-fo)+vec3(0.,1.,0.)*(fy-fo))*1.15*cl*nr);float wv=sin(L_.x*70.+L_.z*70.)*sin(L_.y*70.);a*=1.+wv*.10*cl*exp(-ds*.12);a*=mix(1.,.88+.24*fo,cl*nr);ro=mix(ro,.82,cl);sp=mix(sp,.22,cl);}
  if(sk>.01){ro=mix(ro,.42,sk);sp=mix(sp,.5,sk);wr=mix(wr,.42,sk);a*=mix(vec3(1.),vec3(1.05,.95,.90)*(.94+.12*hn(L_.xy*9.)),sk);}}
 #endif
""")
r(" a/=1.+.4*dot(a,vec3(.3333));\n"," a/=1.+.95*dot(a,vec3(.3333));\n")
r("vec3 rf=reflect(-V,N);col+=hSky(vec3(rf.x,abs(rf.y),rf.z))*(.035+.965*fr)*sp*mix(1.,.12,ro)*(gl>0.?1.5:.8)*uHK[0].w;",
  "vec3 rf=reflect(-V,N);{vec3 rs=hSky(vec3(rf.x,abs(rf.y),rf.z));float kf=(.035+.965*fr)*sp*mix(1.,.10,ro)*(gl>0.?1.4:.75)*uHK[0].w;col+=rs*kf*(1.-max(wt,win));if(win>0.){float k=(.16+.84*fr)*win;col=mix(col,rs*1.05,k)+glow*(1.-k);}if(wt>0.){float k=(.05+.95*fr)*wt;col=mix(col,rs,k);wt=k;}}")
r("*pow(1.-nv,3.)*.75*(.4+.6*up);","*pow(1.-nv,3.)*(.45+1.5*pow(max(dot(-V,L),0.),2.))*(.4+.6*up);")
r("f=smoothstep(fogNear*mix(uHB.z,.8,uHK[3].w),fogFar*mix(.6,1.,uHK[3].w),d);","f=smoothstep(fogNear*mix(uHB.z,.8,uHK[3].w),fogFar*mix(.95,1.,uHK[3].w),d);wt*=1.-f;")
r("vec3 dr=-V;col=mix(col,hSky(normalize(vec3(dr.x,max(dr.y,.03),dr.z)))*.9,f);}","vec3 dr=-V;col=mix(col,hSky(normalize(vec3(dr.x,max(dr.y,.02),dr.z)))*.92,f);}")
r("1.35),diffuseColor.a);}\n}`;","1.35),diffuseColor.a);\n #ifdef HDOP\n if(uHF.x>.5&&uHF.x<1.5)gl_FragColor.a=1.+wt;\n #endif\n }\n}`;")
# ---------- shadows reach further ----------
r("SM=MOB?1024:2048","SM=MOB?1024:4096");r("shR=MOB?52:78","shR=MOB?52:118");r("sun.shadow.radius=1.6","sun.shadow.radius=MOB?1.6:1.3")
# ---------- more grass, further ----------
r("NB=MOB?15000:70000,GR_=MOB?26:40","NB=MOB?18000:120000,GR_=MOB?28:58");r("150,MOB?512:1024]","MOB?150:190,MOB?512:1280]")
r("position.x*(1.+d*.05)","position.x*(1.+d*.06)")
r("vec3 a=c*(.35+1.15*h);","vec3 a=c*(.22+1.05*h);")

# ---------- what each surface is ----------
r("m.defines={...(m.defines||{}),LEAF:''};m.needsUpdate=true}}})};","m.defines={...(m.defines||{}),LEAF:''};m.needsUpdate=true}if(!m.userData.hdk){m.userData.hdk=1;const d={...(m.defines||{})};if(!m.transparent)d.HDOP='';const k=m.isMeshLambertMaterial&&BMP.get(m.map);if(k)d.HDM=k.toFixed(2);m.defines=d;m.needsUpdate=true}}})};")
r(" let gls=null;const glsM="," const BMP=new Map([['gravel',3],['pave',1.1],['stone',2.6],['wall',1],['rib',2.6],['bark',3],['shingle',2.4]].filter(q=>TX[q[0]]).map(q=>[TX[q[0]][1],q[1]]));\n let gls=null;const glsM=")
# ---------- leaves on every tree, near ones thick, far ones thin ----------
a=s.index("let leafs=null;const leafUp=()=>{");b=s.index("const cv_=document.createElement('canvas');cv_.width=cv_.height=128;")
s=s[:a]+"""let leafs=null,lfn=-1,lfT=null,lfM=null;const LCS=90,leafUp=()=>{const M=[];let sig=0;S.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||!o.material||!o.geometry.attributes.position)return;const lf=o.material.map===TX.leaf[1],gr=!lf&&o.material.isMeshLambertMaterial&&o.material.vertexColors&&!o.material.map&&!o.material.transparent&&o.geometry.attributes.color&&(o.geometry.index||o.geometry.attributes.position).count>600;if(!lf&&!gr)return;for(let q=o;q;q=q.parent)if(!q.visible)return;M.push([o,lf]);sig+=o.id*7+o.geometry.id});if(sig===lfn&&leafs)return;lfn=sig;if(leafs){S.remove(leafs);for(const c of leafs.children)c.geometry.dispose();leafs=null}if(!M.length||LX&&LX.hdNL)return;
  let tot=0,cap=1<<18,n=0,Q_=new Float32Array(cap*16);const a=V3(),b=V3(),c=V3(),nn=V3(),e1=V3(),e2=V3();
  for(const[o,lf]of M){o.updateWorldMatrix(true,false);const g=o.geometry,p=g.attributes.position,x=g.index,k=g.attributes.color,N3=(x?x.count:p.count)/3;for(let i=0;i<N3;i++){const i0=x?x.getX(i*3):i*3;let kr=1,kg=1,kb=1;if(k){kr=k.getX(i0);kg=k.getY(i0);kb=k.getZ(i0)}if(!lf&&!(kg>kr*1.13&&kg>kb*1.28&&kg<.82))continue;const i1=x?x.getX(i*3+1):i*3+1,i2=x?x.getX(i*3+2):i*3+2;a.fromBufferAttribute(p,i0).applyMatrix4(o.matrixWorld);b.fromBufferAttribute(p,i1).applyMatrix4(o.matrixWorld);c.fromBufferAttribute(p,i2).applyMatrix4(o.matrixWorld);nn.crossVectors(e1.subVectors(b,a),e2.subVectors(c,a));const ar=nn.length()/2;if(ar<.02||ar>(lf?400:70))continue;nn.multiplyScalar(.5/ar);if(!lf&&(Math.max(Math.abs(nn.x),Math.abs(nn.y),Math.abs(nn.z))>.985||ar<.12||nn.y>.8&&ar>26))continue;tot+=ar;if(n===cap){cap*=2;const q=new Float32Array(cap*16);q.set(Q_);Q_=q}Q_.set([a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z,nn.x,nn.y,nn.z,tot,kr,kg,kb],n*16);n++}}
  if(!n)return;const NL=Math.min(MOB?60000:300000,tot*2.1|0),big=Math.min(1.9,Math.max(1,Math.sqrt(tot*1.7/NL))),CE=new Map();let j=0;for(let i=0;i<NL;i++){const t=(i+Math.random())/NL*tot;while(j<n-1&&Q_[j*16+12]<t)j++;const q=j*16;let u=Math.random(),v=Math.random();if(u+v>1){u=1-u;v=1-v}const w=Math.random()*1.5-.2,P=[0,1,2].map(z=>Q_[q+z]+(Q_[q+3+z]-Q_[q+z])*u+(Q_[q+6+z]-Q_[q+z])*v+Q_[q+9+z]*w),ky=Math.floor(P[0]/LCS)+','+Math.floor(P[2]/LCS);let L=CE.get(ky);if(!L)CE.set(ky,L=[]);L.push([...P,Math.random(),Q_[q+9],Q_[q+10],Q_[q+11],Q_[q+13],Q_[q+14],Q_[q+15]])}
  """+s[b:]
r("const cv_=document.createElement('canvas');cv_.width=cv_.height=128;","if(!lfT){const cv_=document.createElement('canvas');cv_.width=cv_.height=128;")
r("const tx=new T.CanvasTexture(cv_);\n","lfT=new T.CanvasTexture(cv_)}\n")
r("const m=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U_,uBV:{value:BNV},uBA:{value:BNA},uBB:{value:BNB},m:{value:tx},t:{value:0}},","const m=lfM=lfM||new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U_,uBV:{value:BNV},uBA:{value:BNA},uBB:{value:BNB},m:{value:lfT},t:{value:0},bg:{value:1}},")
r("attribute vec3 k;uniform float t;varying vec2 u;varying vec3 c,wp,N;","attribute vec3 k;uniform float t,bg;uniform vec4 uHE;varying vec2 u;varying vec3 c,wp,N;")
r("float s=.62+.55*p.w;","float s=(.62+.55*p.w)*bg*(1.+clamp((distance(uHE.xyz,p.xyz)-60.)/170.,0.,1.)*1.5);")
r("mix(vec3(.55,.80,.36),vec3(1.05,1.05,.42),p.w)*.62;","mix(vec3(.46,.74,.30),vec3(1.12,1.04,.40),p.w)*.56;")
r("vec3 a=c*x.r;vec3 col=a*(uHC.rgb*(d*.95+b*.9)","vec3 a=c*x.r*mix(.55,1.12,smoothstep(-.6,.7,n.y));vec3 col=a*(uHC.rgb*(d*.85+b*.7)")
r("leafs=new T.Mesh(g,m);leafs.frustumCulled=false;S.add(leafs)};","m.uniforms.bg.value=big;leafs=new T.Group();for(const L of CE.values()){for(let i=L.length-1;i>0;i--){const q=Math.random()*(i+1)|0,w=L[i];L[i]=L[q];L[q]=w}const k=L.length,P=new Float32Array(k*4),N2=new Float32Array(k*3),C2=new Float32Array(k*3),B3=new T.Box3();L.forEach((q,i)=>{P.set([q[0],q[1],q[2],q[3]],i*4);N2.set([q[4],q[5],q[6]],i*3);C2.set([q[7],q[8],q[9]],i*3);B3.expandByPoint(a.set(q[0],q[1],q[2]))});const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('p',new T.InstancedBufferAttribute(P,4));g.setAttribute('n',new T.InstancedBufferAttribute(N2,3));g.setAttribute('k',new T.InstancedBufferAttribute(C2,3));g.instanceCount=k;g.boundingSphere=B3.getBoundingSphere(new T.Sphere());g.boundingSphere.radius+=3;const o=new T.Mesh(g,m);o.n=k;leafs.add(o)}S.add(leafs)};\n const leafLod=()=>{if(!leafs)return;leafs.visible=true;const bent=BNB[3]>.5;for(const o of leafs.children){const s=o.geometry.boundingSphere,d=Math.max(0,s.center.distanceTo(cam.position)-s.radius);o.frustumCulled=!bent;o.visible=d<(MOB?240:560);o.geometry.instanceCount=Math.max(1,o.n*(lk>2?.5:1)/(1+Math.pow(Math.min(1,Math.max(0,d-20)/190),1)*5)|0)}};")
r("if(leafs)leafs.visible=true;const bg=S.background;","leafLod();const bg=S.background;")
r("if(leafs)leafs.material.uniforms.t.value=tt;","if(lfM)lfM.uniforms.t.value=tt;")
s=s.replace("S.remove(leafs);leafs.geometry.dispose();leafs=null","S.remove(leafs);for(const c of leafs.children)c.geometry.dispose();leafs=null;lfn=-1")
i=s.index("/* ---------- the lens");i0=s.index("const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3))") if 0 else 0
# ---------- lens: sun shafts, reflections on wet ground, depth ----------
r("const fin=pm(","const ry=pm('uniform sampler2D a,d;uniform vec2 s;uniform float k,f;float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}void main(){vec2 st=(s-v)*k;vec3 c=vec3(0.);float w=0.;vec2 u=v+st*hh(gl_FragCoord.xy)*(f>.5?1.:0.);for(int i=0;i<12;i++){vec3 x;if(f>.5){x=texture2D(d,u).x>.99995?min(texture2D(a,u).rgb,vec3(5.)):vec3(0.);x*=smoothstep(.75,.0,length((u-s)*vec2(1.6,1.)));}else x=texture2D(a,u).rgb;float g=1.-float(i)*.055;c+=x*g;w+=g;u+=st;}gl_FragColor=vec4(c/w,1.);}',{a:{value:null},d:{value:null},s:{value:new T.Vector2()},k:{value:0},f:{value:0}}),\n sr=pm('uniform sampler2D a,d;uniform mat4 P,Q,V_;uniform float t;float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}vec3 pos(vec2 u){vec4 c=Q*vec4(vec3(u,texture2D(d,u).x)*2.-1.,1.);return c.xyz/c.w;}void main(){vec4 m=texture2D(a,v);float k=m.a-1.;if(k<.02){gl_FragColor=vec4(0.);return;}vec3 p=pos(v),n=normalize((V_*vec4(0.,1.,0.,0.)).xyz),r=reflect(normalize(p),n);float l=.35+.5*hh(gl_FragCoord.xy+t),st=.9;vec3 h=vec3(0.);float hit=0.;for(int i=0;i<22;i++){vec3 q=p+r*l;vec4 c=P*vec4(q,1.);if(c.w<=0.)break;vec2 u=c.xy/c.w*.5+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)break;float z=pos(u).z,e=z-q.z;if(e>0.&&e<st*2.4+l*.05){h=min(texture2D(a,u).rgb,vec3(6.));vec2 b=smoothstep(vec2(0.),vec2(.12),u)*smoothstep(vec2(1.),vec2(.88),u);hit=b.x*b.y;break;}l+=st;st*=1.17;}gl_FragColor=vec4(h*hit*k,hit*k);}',{a:{value:null},d:{value:null},P:{value:new T.Matrix4()},Q:{value:new T.Matrix4()},V_:{value:new T.Matrix4()},t:{value:0}});\n const fin=pm(")
r("'uniform sampler2D a,b,o;uniform float t,ok;uniform vec2 p;void main(){vec3 c=texture2D(a,v).rgb;","'uniform sampler2D a,b,o,g,e,d,hb;uniform float t,ok,sk;uniform vec2 p,cl;uniform vec3 dof;uniform float spd;void main(){vec3 c=texture2D(a,v).rgb;if(spd>.01){vec2 q=v-.5;float w=smoothstep(.16,.62,length(q))*spd;if(w>.003){float j=hh(gl_FragCoord.xy+t);for(int i=0;i<5;i++)c+=texture2D(a,v-q*w*.16*(float(i)+j)/5.).rgb;c/=6.;}}if(sk>.5){vec4 s=texture2D(e,v)*.5+(texture2D(e,v+p).rgba+texture2D(e,v-p).rgba)*.25;c=c*(1.-s.a)+s.rgb;}")
r("c*=mix(vec3(k*.25),vec3(1.),.12);}","c*=mix(vec3(k*.25),vec3(1.),.06);}float z_=texture2D(d,v).x;if(dof.z>.0){float zz=cl.x*cl.y/(cl.y-z_*(cl.y-cl.x));float f=smoothstep(dof.x,dof.y,zz)*dof.z*step(z_,.99995);if(f>.01){vec3 b_=(texture2D(hb,v).rgb*2.+texture2D(hb,v+p*vec2(1.6,0.)).rgb+texture2D(hb,v-p*vec2(1.6,0.)).rgb+texture2D(hb,v+p*vec2(0.,1.6)).rgb+texture2D(hb,v-p*vec2(0.,1.6)).rgb)/6.;c=mix(c,b_,f);}}")
r("c+=texture2D(b,v).rgb*.05*uHK[0].w;vec2 q=v-.5;c*=1.-dot(q,q)*.62*uHK[0].w;c=hToS(c*1.06);","c+=texture2D(b,v).rgb*.046*uHK[0].w+texture2D(g,v).rgb;vec2 q=v-.5;c*=1.-dot(q,q)*.72*uHK[0].w;c=hToS(c*1.12);")
r("c=mix(vec3(l),c,1.12);c*=mix(vec3(1.),mix(vec3(.95,.985,1.07),vec3(1.05,1.,.94),smoothstep(.1,.8,l)),uHK[0].w);","c=mix(vec3(l),c,1.16);c=mix(c,c*c*(3.-2.*c),.34*uHK[0].w);c*=mix(vec3(1.),mix(vec3(.90,.985,1.12),vec3(1.06,1.,.92),smoothstep(.05,.75,l)),uHK[0].w);")
r("{...U_,a:{value:null},b:{value:null},o:{value:null},t:{value:0},ok:{value:1},p:{value:new T.Vector2()}}","{...U_,a:{value:null},b:{value:null},o:{value:null},g:{value:null},e:{value:null},d:{value:null},hb:{value:null},sk:{value:0},spd:{value:0},cl:{value:new T.Vector2()},dof:{value:new T.Vector3()},t:{value:0},ok:{value:1},p:{value:new T.Vector2()}}")
r("o=0.,r=1.7,","o=0.,r=2.1,");r("clamp(1.-o*.26,0.,1.)","clamp(1.-o*.36,0.,1.)")
r("let A_=null,B_=[],Cc=null,O_=null;","let A_=null,B_=[],Cc=null,O_=null,Y_=[],E_2=null;const BLK=new T.DataTexture(new Uint8Array([0,0,0,0]),1,1);BLK.needsUpdate=true;")
r("for(const r of[A_,Cc,O_,...B_])r&&r.dispose();A_=new","for(const r of[A_,Cc,O_,E_2,...Y_,...B_])r&&r.dispose();Y_=[0,1].map(()=>new T.WebGLRenderTarget(Math.max(2,W>>2),Math.max(2,H>>2),{...HT,depthBuffer:false}));E_2=MOB?null:new T.WebGLRenderTarget(W>>1||1,H>>1||1,{...HT,depthBuffer:false});A_=new")
r("for(const q of[A_,Cc,O_,...B_])q&&q.dispose();A_=Cc=O_=null;","for(const q of[A_,Cc,O_,E_2,...Y_,...B_])q&&q.dispose();A_=Cc=O_=E_2=null;Y_=[];")
r("  fin.uniforms.a.value=A_.texture;","""  const fu=fin.uniforms,wet=U_.uHT.value[1]>.01||U_.uHT.value[2]>.5;fu.d.value=A_.depthTexture;fu.hb.value=B_[1].texture;fu.cl.value.set(cam.near,cam.far);{const q=X&&X.hdF?X.hdF():null,t_=typeof Q!=='undefined'&&Q?1:0;dfk+=((t_?1:.0)-dfk)*Math.min(1,dt*3);const pd=cam.position.distanceTo(p);fu.dof.value.set(q?q[0]:Math.max(26,pd*1.5)+(1-dfk)*110,q?q[1]:Math.max(70,pd*4)+(1-dfk)*420,MOB&&lk?0:.35+.55*dfk)}fu.spd.value=X&&X.hdB&&!MOB?X.hdB():0;
  /* the sun, through the trees */{const v_=V3().copy(cam.position).addScaledVector(d,500).project(cam),fr_=f.dot(d);const on=U_.uHK.value[14]>.2&&fr_>.12&&lk<4;if(on){const g_=.16*Math.min(1,(fr_-.12)*2.4)*(1-.55*F[3])*U_.uHK.value[14];ry.uniforms.s.value.set(v_.x*.5+.5,v_.y*.5+.5);ry.uniforms.d.value=A_.depthTexture;ry.uniforms.a.value=B_[0]&&B_[2]?A_.texture:null;ry.uniforms.k.value=.075;ry.uniforms.f.value=1;go_(ry,Y_[0]);ry.uniforms.a.value=Y_[0].texture;ry.uniforms.k.value=.0068;ry.uniforms.f.value=0;go_(ry,Y_[1]);fu.g.value=Y_[1].texture;RYK.value=g_}else{fu.g.value=BLK;RYK.value=0}}
  fu.sk.value=0;if(!MOB&&lk<1&&wet&&E_2){sr.uniforms.a.value=A_.texture;sr.uniforms.d.value=A_.depthTexture;sr.uniforms.P.value.copy(cam.projectionMatrix);sr.uniforms.Q.value.copy(cam.projectionMatrix).invert();sr.uniforms.V_.value.copy(cam.matrixWorldInverse);sr.uniforms.t.value=tt%7;go_(sr,E_2);fu.e.value=E_2.texture;fu.sk.value=1}
  fin.uniforms.a.value=A_.texture;""")
r("+texture2D(g,v).rgb;vec2 q=v-.5;","+texture2D(g,v).rgb*gk;vec2 q=v-.5;")
r("uniform float t,ok,sk;","uniform float t,ok,sk,gk;");r("sk:{value:0},spd","sk:{value:0},gk:RYK,spd")
r("const ry=pm(","const RYK={value:0};let dfk=0;const ry=pm(")
# ---------- light ----------
r("X=LX;if(X!==lx_||lv_!==LV)fresh();","X=LX;if(X!==lx_||lv_!==LV)fresh();{const w=U_.uHT.value,k=X&&X.hdW?X.hdW():null;w[0]=tt%900;w[1]=k?k[0]:.35;w[2]=k?k[1]:0}")

r("Z=mx([.030,.085,.30],[.032,.040,.155],pk);Z=mx(Z,B.map(v=>v*.22),.35);M_=mx([.17,.30,.68],[.24,.19,.50],pk);M_=mx(M_,B.map(v=>v*.62),.35);H_=mx([.98,.76,.60],[1.55,.72,.36],pk);H_=mx(H_,F_.map(v=>v*1.15),.38);",
  "const pk=Math.max(pk0,X&&X.hdE!==undefined?X.hdE:.42);Z=mx([.016,.060,.25],[.022,.030,.125],pk);Z=mx(Z,B.map(v=>v*.20),.22);M_=mx([.10,.22,.56],[.17,.15,.42],pk);M_=mx(M_,B.map(v=>v*.55),.25);H_=mx([.84,.62,.48],[1.45,.62,.26],pk);H_=mx(H_,F_.map(v=>v*1.0),.18);")
r("const pk=sm(1.05,1.9,F_[0]/Math.max(F_[2],.02)),B=","const pk0=sm(1.05,1.9,F_[0]/Math.max(F_[2],.02)),B=")
r("S_=mx([2.35,1.72,1.08],[2.75,1.70,.98],pk);","S_=mx([3.1,2.4,1.6],[3.7,2.15,1.08],pk);")
r("A1=mx([.54,.59,.78],[.46,.46,.78],pk)","A1=mx([.50,.54,.68],[.42,.42,.62],pk)");r("A2=mx([.42,.34,.26],[.32,.22,.18],pk)","A2=mx([.25,.21,.17],[.22,.15,.13],pk)")
r("st=.10+.30*pk;","st=Math.max(0,pk-.6)*.6;")
r("const e=ins?.86:n>.5?.70:.46;","const e=ins?.86:n>.5?.62:.40;")
r("dd.copy(sun.position).sub(sun.target.position);if","dd.copy(sun.position).sub(sun.target.position);if(X&&X.hdD&&!ins){const y=X.hdD();sy_=sy_===null||X.hdDn&&X.hdDn()?y:sy_+Math.atan2(Math.sin(y-sy_),Math.cos(y-sy_))*Math.min(1,dt*.35);const q=Math.hypot(dd.x,dd.z)||1;dd.x=Math.sin(sy_)*q;dd.z=Math.cos(sy_)*q}else sy_=null;if")
r("let cur=null;const cl=","let sy_=null;let cur=null;const cl=")
r(">.02){cur[24]=dd.x;",">(sy_===null?.02:.0004)){cur[24]=dd.x;")
r("U_.uHB.value[3]=X&&X.hdP?.72:.62;","U_.uHB.value[3]=X&&X.hdP?.72:.66;")
# greener greens
r("vec3 gc=a*mix(vec3(.55,.66,.34),vec3(1.02,.98,.62),smoothstep(.3,.72,hf(q*.09+3.)))*(.62+.6*g2);","vec3 gc=vec3(dot(a,vec3(.3,.6,.1)))*mix(vec3(.50,.98,.22),vec3(1.10,1.02,.36),smoothstep(.3,.72,hf(q*.09+3.)))*(.50+.55*g2);")
r("c=s.rgb*mix(vec3(.50,.86,.40),vec3(.92,1.10,.50),hf(p*.21+4.)*.8+r.z*.3);","c=dot(s.rgb,vec3(.3,.6,.1))*mix(vec3(.46,1.02,.20),vec3(1.16,1.14,.36),hf(p*.21+4.)*.8+r.z*.3);")
r("step(A.y,.35)*smoothstep(.16,.07,lum)*smoothstep(1.0,1.35,a.b/max(a.r,.004))*step(a.b,.34)","step(A.y,.35)*smoothstep(.26,.15,lum)*smoothstep(1.12,1.5,a.b/max(a.r,.004))*smoothstep(1.75,1.35,a.b/max(a.g,.004))*step(a.b,.40)")

# ---------- space, a white room, and a room with lamps on ----------
r("n=ins?0:1-sm(.035,.2,L_);","n=ins?0:1-sm(.035,.2,L_);const sp_=X&&X.hdSp&&X.hdSp();U_.uHT.value[3]=sp_?1:0;if(sp_)ins=0;")
r("if(ins){const w=","if(sp_){n=1;Z=F_.map((v,i)=>v*.10+[.002,.003,.012][i]);M_=F_.map((v,i)=>v*.22+[.006,.006,.022][i]);H_=F_.map((v,i)=>v*.35+[.01,.008,.03][i]);S_=[2.35,1.98,1.66];A1=[.13,.16,.42];A2=[.30,.07,.30];st=1.5;cd=0;sg=0}\n   else if(ins){const w=")
r("wr=.08;Z=F_.map(v=>v*(vd?3.4:w?1.15:.8));M_=F_.map(v=>v*(vd?3.4:1.25));H_=F_.map(v=>v*(vd?3.4:1.5));","wr=.28;Z=F_.map(v=>v*(vd?1.15:w?1.15:.8));M_=F_.map(v=>v*(vd?1.3:1.25));H_=F_.map(v=>v*(vd?1.6:1.5));")
r("map(v=>v*(w?1.5:1.9));A1=mx(hs,[.62,.60,.66],.35).map(v=>v*.62);A2=mx(hg,[.42,.30,.2],.5).map(v=>v*.62);","map(v=>v*(w?1.5:vd?2.3:2.1));A1=mx(hs,[.62,.60,.66],.35).map(v=>v*(vd?.62:1.2));A2=mx(hg,[.42,.32,.24],.5).map(v=>v*(vd?.5:1.25));")
r("const e=ins?.86:n>.5?.62:.40;","const e=ins?.86:sp_?.45:n>.5?.62:.40;")
# colored light around the edge of everything in space
r(" col+=pow(max(emissive,0.),vec3(2.2))*1.6;"," if(uHT.w>.5){float e=pow(1.-nv,2.6);col+=(a*.7+.10)*e*(mix(vec3(.25,.75,2.6),vec3(2.7,.35,1.7),N.x*.5+.5)*(.55+.45*up)*1.5);}\n col+=pow(max(emissive,0.),vec3(2.2))*1.6;")
r(" /* big clouds with"," /* gas, dust and far too many stars */if(uHT.w>.5){vec3 w3=v*1.7;vec2 q=vec2(w3.x+w3.y*.6,w3.z-w3.y*.5)+3.;float r1=hf(q*1.1),r2=hf(q*1.3+r1*2.2+5.),r3=hf(q*2.2+r2*2.6+11.);float g=smoothstep(.38,.86,r3),dust=smoothstep(.46,.74,hf(q*3.1+r2*3.));vec3 hue=mix(mix(vec3(.05,.20,1.0),vec3(1.0,.10,.55),smoothstep(.35,.65,r1)),vec3(1.3,.62,.20),smoothstep(.52,.74,r2)*.8);c+=hue*pow(g,1.7)*.72*(1.-.80*dust);c+=hue*vec3(1.2,1.,1.)*pow(max(r3-.62,0.)*3.6,3.)*2.6*(1.-.6*dust);c*=1.-.45*dust*g;c+=(st(v,60.,.80)*1.1+st(v,130.,.82)*.7+st(-v,24.,.93)*3.4)*1.2*(1.-.5*dust);c=min(c,vec3(6.));}\n /* big clouds with")
# less syrup
r("vec3 sun=uHC.rgb*sh;","vec3 sun=uHC.rgb;\n #ifndef HDW\n sun=mix(sun,vec3(dot(sun,vec3(.3,.6,.1))),.42);\n #endif\n sun*=sh;")
r("vec3(1.16,1.14,.36),hf(p*.21+4.)*.8+r.z*.3)","vec3(.74,1.10,.26),hf(p*.21+4.)*.8+r.z*.3)")
r("c=mix(c,c*c*(3.-2.*c),.34*uHK[0].w);","c=mix(c,c*c*(3.-2.*c),(.34-.20*uHK[3].w)*uHK[0].w);")
r("c=mix(vec3(l),c,1.16);","c=mix(vec3(l),c,1.10);")

# ---------- leaves for trees that are their own thing, and stay with them if they fall over ----------
r("attribute vec4 p;attribute vec3 n;attribute vec3 k;uniform float t,bg;uniform vec4 uHE;varying vec2 u;varying vec3 c,wp,N;void main(){","attribute vec4 p;attribute vec3 n;attribute vec3 k;uniform float t,bg;uniform vec4 uHE;varying vec2 u;varying vec3 c,wp,N;void main(){vec4 p_=vec4((modelMatrix*vec4(p.xyz,1.)).xyz,p.w);vec3 n_=normalize(mat3(modelMatrix)*n);float ms=min(1.,length(modelMatrix[0].xyz)*1.0);")
i=s.index("vec4 p_=vec4((modelMatrix");i=s.index("ms=min",i);i=s.index(";",i)+1;j=s.index("gl_Position=projectionMatrix*uBV*vec4(wp,1.);}`",i)
v=s[i:j];v=re.sub(r'(?<![\w.])p\.',"p_.",v);v=re.sub(r'(?<![\w.])n\b(?!_)',"n_",v);v=v.replace("*bg*(1.","*bg*mix(.45,1.15,ms)*(1.");s=s[:i]+v+s[j:]
r(" const leafLod=()=>{if(!leafs)return;",""" const kidG=new Map(),kids=new Map(),kidOff=()=>{for(const[o,k]of kids)o.remove(k);kids.clear()},kidUp=()=>{if(LX&&LX.hdNL||!lfM)return;for(const[o,k]of kids)if(!o.parent){kids.delete(o)}const au=LX&&LX.hdAu;let bud=MOB?14000:90000;S.traverse(o=>{if(kids.size>400||!o.isMesh||o.isInstancedMesh||kids.has(o)||!o.material||!o.material.isMeshToonMaterial||o.material.map||o.isSkinnedMesh)return;const g0=o.geometry;if(!g0.attributes.position||g0.attributes.position.count<40)return;let L=kidG.get(g0);if(L===undefined){L=null;const p=g0.attributes.position,x=g0.index,k=o.material.vertexColors&&g0.attributes.color,q=o.material.color,T3=[],a=V3(),b=V3(),c=V3(),n=V3(),e1=V3(),e2=V3();let tot=0,N3=(x?x.count:p.count)/3;if(N3<60000)for(let i=0;i<N3;i++){const i0=x?x.getX(i*3):i*3,i1=x?x.getX(i*3+1):i*3+1,i2=x?x.getX(i*3+2):i*3+2,r_=k?k.getX(i0):q.r,g_=k?k.getY(i0):q.g,b_=k?k.getZ(i0):q.b;if(!(g_>r_*1.13&&g_>b_*1.28&&g_<.86||au&&r_>b_*1.9&&g_>b_*1.18&&r_>.45&&g_>.24&&g_<.8))continue;a.fromBufferAttribute(p,i0);b.fromBufferAttribute(p,i1);c.fromBufferAttribute(p,i2);n.crossVectors(e1.subVectors(b,a),e2.subVectors(c,a));const ar=n.length()/2;if(ar<.001)continue;n.multiplyScalar(.5/ar);if(Math.max(Math.abs(n.x),Math.abs(n.y),Math.abs(n.z))>.995)continue;tot+=ar;T3.push([a.x,a.y,a.z,b.x,b.y,b.z,c.x,c.y,c.z,n.x,n.y,n.z,tot,r_,g_,b_])}if(tot>0){const B=new T.Box3();for(const q of T3)B.expandByPoint(a.set(q[0],q[1],q[2]));B.getSize(b);const hi=Math.max(b.x,b.y,b.z),lo=Math.min(b.x,b.y,b.z);if(T3.length>1500||hi<lo*2.6)L={T3,tot}}kidG.set(g0,L)}if(!L)return;o.updateWorldMatrix(true,false);const sc=o.matrixWorld.getMaxScaleOnAxis(),A=L.tot*sc*sc;if(A<60||A>90000||L.T3.length<24||A/L.T3.length>45)return;const NL=Math.min(A>4000?(MOB?6000:26000):MOB?380:1500,A*3.4|0);if((bud-=NL)<0)return;const P=new Float32Array(NL*4),N2=new Float32Array(NL*3),C2=new Float32Array(NL*3);let j=0;for(let i=0;i<NL;i++){const t=(i+Math.random())/NL*L.tot;while(j<L.T3.length-1&&L.T3[j][12]<t)j++;const q=L.T3[j];let u=Math.random(),v=Math.random();if(u+v>1){u=1-u;v=1-v}const w=(Math.random()*1.4-.2)/sc;for(let z=0;z<3;z++)P[i*4+z]=q[z]+(q[3+z]-q[z])*u+(q[6+z]-q[z])*v+q[9+z]*w;P[i*4+3]=Math.random();N2.set([q[9],q[10],q[11]],i*3);C2.set([q[13],q[14],q[15]],i*3)}const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('p',new T.InstancedBufferAttribute(P,4));g.setAttribute('n',new T.InstancedBufferAttribute(N2,3));g.setAttribute('k',new T.InstancedBufferAttribute(C2,3));g.instanceCount=NL;const m=new T.Mesh(g,lfM);m.frustumCulled=false;m.userData.lk=1;o.add(m);kids.set(o,m)})};
 const leafLod=()=>{for(const[o,m]of kids)m.visible=true;if(!leafs)return;""")
r("if(leafs)leafs.visible=false;dome.visible=dv;","if(leafs)leafs.visible=false;for(const[o,m]of kids)m.visible=false;dome.visible=dv;")
r("if(mt>[1,7,20][ml]){ml++;LU()}","if(mt>[1,7,20][ml]){ml++;LU();lfMk();kidUp()}")
r("S.remove(skyO,grass);if(leafs)","kidOff();S.remove(skyO,grass);if(leafs)")
r("const fresh=()=>{","const fresh=()=>{kidOff();kidG.clear();")
# the leaf paint, ready even where no tree is part of the ground
a=s.index("if(!lfT){const cv_=");b=s.index("m.uniforms.bg.value=big;")
blk=s[a:b];s=s[:a]+"lfMk();const m=lfM;"+s[b:]
r("const LCS=90,leafUp=()=>{","const lfMk=()=>{"+blk.replace("const m=lfM=lfM||new","if(lfM)return;const m=lfM=new")+"};const LCS=90,leafUp=()=>{")
r("v=[grass,skyO,leafs].filter(Boolean)","v=[grass,skyO,leafs,...kids.values()].filter(Boolean)")

r("A1=mx(A1,[.13,.16,.33],n);A2=mx(A2,[.07,.07,.11],n);","A1=mx(A1,[.19,.22,.42],n);A2=mx(A2,[.10,.10,.15],n);")
r("float H=(.62+.75*r.z*r.z+.5*hf(p*.13))*k;","float H=(.45+.60*r.z*r.z+.45*hf(p*.13))*k;")

# ---------- eyes that get used to the light ----------
r("const RYK={value:0};","const exP=pm('uniform sampler2D a,b;uniform float k;void main(){float s=0.;for(int i=0;i<8;i++)for(int j=0;j<8;j++){vec2 u=(vec2(float(i),float(j))+.5)/8.;u=mix(u,vec2(.5),.18);vec3 c=min(texture2D(a,u).rgb,vec3(4.));s+=log(max(dot(c,vec3(.3,.6,.1)),.004));}s=exp(s/64.);float o=texture2D(b,vec2(.5)).r;gl_FragColor=vec4(o<=0.?s:mix(o,s,k),0.,0.,1.);}',{a:{value:null},b:{value:null},k:{value:1}});let EX=[],exi=0,exn=0;const RYK={value:0};")
r("  fin.uniforms.a.value=A_.texture;","  if(!EX.length)EX=[0,1].map(()=>new T.WebGLRenderTarget(1,1,{type:T.HalfFloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:false}));exP.uniforms.a.value=A_.texture;exP.uniforms.b.value=EX[exi].texture;exP.uniforms.k.value=exn<4?1:Math.min(1,dt*1.6);exn++;exi^=1;go_(exP,EX[exi]);fu.ex.value=EX[exi].texture;fu.exr.value.set(...(U_.uHT.value[3]>.5?[.95,1.1]:U_.uHK.value[3]<.4?[1,1]:F[3]>.5?[.95,1.45]:U_.uHK.value[15]>.5?[.85,1.7]:[.72,1.5]));\n  fin.uniforms.a.value=A_.texture;")
r("uniform vec2 p,cl;uniform vec3 dof;","uniform vec2 p,cl,exr;uniform sampler2D ex;uniform vec3 dof;")
r("c=hToS(c*1.12);","c=hToS(c*1.08*clamp(pow(.30/max(texture2D(ex,vec2(.5)).r,.003),.62),exr.x,exr.y));")
r("sk:{value:0},gk:RYK,","sk:{value:0},gk:RYK,ex:{value:null},exr:{value:new T.Vector2(1,1)},")
r("const fresh=()=>{","const fresh=()=>{exn=0;")
_a='put(9,S_)'
assert s.count(_a)==1
s=s.replace(_a,'put(9,X&&X.hdSn?S_.map(v=>v*X.hdSn()):S_)')
_a='*step(a.b,.40)*step(.006,lum);'
assert s.count(_a)==1
s=s.replace(_a,'*step(a.b,.40)*step(.006,lum)*(1.-uHS.w);')
_a='K[3]=wr;K[12]=c[18];'
assert s.count(_a)==1
s=s.replace(_a,'SS[3]=X&&X.hdSn&&X.hdSn()<1?1:0;'+_a)
open('hd.js','w').write(s)
