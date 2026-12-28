/* ===== more than one place: every level is its own world with its own solid things ===== */
const WD={};let LV=1,LX=null;
for(const k in HERO)WHO[k]=[HERO[k].name,HERO[k].col];
const goLevel=n=>{TM.length=0;BU.forEach(b=>{b.t=0;b.e.style.opacity=0});banT=.01;leaveT();if(LX){LX.end&&LX.end();LX=null}if(LV===1&&n!==1){wipe();if(M){M.end();M=null}homeAll()}LV=n;const w=n===1?null:WD[n]||(WD[n]=newWorld(LEVELS[n].build));W1.visible=CAST.visible=n===1;for(const k in WD)WD[k].grp.visible=+k===n;GR=w?w.GR:GR1;BD=w?w.BD:BD1;const q=n===1?null:LEVELS[n];setEnv(q);
 for(const k in HM){const c=HM[k];if(c.wing)for(const g of c.wing)g.w.visible=n===1;c.neck.visible=k==='wither'||(n===1&&SV.med.length>0);c.coins.forEach((q,i)=>q.visible=n===1&&has(i))}
 document.body.dataset.lv=n;if(q)LX=q.mk(w)};
/* someone who moves on their own */
const actor=(c,x=0,z=0,o={})=>({c,p:V3(x,0,z),v:V3(),yaw:0,fall:0,cheer:0,act:0,...o});
const actStep=(a,dt,tx,tz,sp,o={})=>{const dx=tx-a.p.x,dz=tz-a.p.z,d=Math.hypot(dx,dz),k=Math.min(1,dt*(o.acc||6));let vx=0,vz=0;if(d>(o.near||.6)&&a.fall<=0){const s=Math.min(sp,d*5);vx=dx/d*s;vz=dz/d*s}a.v.x=lerp(a.v.x,vx,k);a.v.z=lerp(a.v.z,vz,k);a.p.x+=a.v.x*dt;a.p.z+=a.v.z*dt;if(o.wall)pushOut(a.p);const s=Math.hypot(a.v.x,a.v.z);if(s>2)a.yaw+=aw(Math.atan2(a.v.x,a.v.z)-a.yaw)*Math.min(1,dt*10);else if(o.look)a.yaw+=aw(Math.atan2(o.look.x-a.p.x,o.look.z-a.p.z)-a.yaw)*Math.min(1,dt*6);return s};
const actShow=(a,dt,o={})=>{a.fall-=dt;a.cheer-=dt;a.act-=dt;const s=o.spd===undefined?Math.hypot(a.v.x,a.v.z):o.spd;a.c.r.position.set(a.p.x,a.p.y+(a.hop||0),a.p.z);a.c.r.rotation.y=a.yaw;pose(a.c,{spd:a.fall>0?0:s,down:a.fall>0,cheer:a.cheer>0,act:a.act>0?1:0,talk:spk&&a.key===spk,...o},dt);if(a.c.sh)a.c.sh.position.set(a.p.x,.14,a.p.z)};
const tailUp=dt=>{const c=HM.yellow;if(c===C||!c.r.visible)return;c.r.updateMatrixWorld(true);_v.set(0,.12,-.42);c.hip.localToWorld(_v);br.up(Math.min(dt,.03),_v)};
/* a neighbor, a big kid, anybody */
const folk=o=>{const H_=o.hc||'#4a3324',h_=o.h||0;return mk({w:1,leg:1.05,skin:'#e0b08a',top:'#7a8aa0',pant:'#4b5a72',shoe:'#e9e4d6',brow:H_,belt:0,hs:1.1,hy:2.24,...o,hair:[h_===3?[BALL,'#c9ccd2',0,.02,-.3,0,0,0,.6,.42,.36]:[BALL,H_,0,.22,-.12,0,0,0,.66,.55,.62],...(h_===1?[[BALL,H_,0,-.2,-.42,0,0,0,.52,.62,.32],[BALL,H_,.5,-.05,.02,0,0,0,.14,.5,.26],[BALL,H_,-.5,-.05,.02,0,0,0,.14,.5,.26]]:[]),...(h_===2?[[BALL,o.cap||'#c2332c',0,.34,-.04,0,0,0,.65,.4,.66],[CUBE,o.cap||'#c2332c',0,.36,.66,.1,0,0,.8,.07,.5]]:[]),...(h_===4?[0,1,2,3,4].map(i=>[BALL,H_,-.36+i*.18,.6+(i%2)*.06,.1,0,0,0,.18,.2,.24]):[])]})};
/* skies and far hills for a new world */
const hills=(cx,cz,r,a,b)=>{const n=44;for(let i=0;i<n;i++){const p=i/n*TAU,q=(i+1)/n*TAU,h=v=>26+12*Math.sin(v*5)+8*Math.sin(v*11+1);quad('flat',i%2?a:b,[cx+Math.cos(p)*r,0,cz+Math.sin(p)*r],[cx+Math.cos(q)*r,0,cz+Math.sin(q)*r],[cx+Math.cos(q)*r,h(q),cz+Math.sin(q)*r],[cx+Math.cos(p)*r,h(p),cz+Math.sin(p)*r])}};
const lawn=(x0,x1,z0,z1,n,c)=>{const q=bat('grass');for(let x=x0;x<x1;x+=n)for(let z=z0;z<z1;z+=n){const k=q.p.length/3;for(const[a,b]of[[x,z+n],[x+n,z+n],[x+n,z],[x,z]]){q.p.push(a,0,b);q.n.push(0,1,0);q.u.push(a/14,-b/14);const v=Math.sin(a*.05)*Math.sin(b*.043+1)*.06+Math.sin(a*.17+b*.11)*.035;q.c.push(c[0]+v,c[1]+v,c[2]+v*.6)}q.i.push(k,k+1,k+2,k,k+2,k+3)}};
const tree2=(x,z,q,C_,k=0)=>{shade(x+3*q,z-2*q,12*q);const H2=13*q;tube('#6b5545',[[x,0,z],[x+.6*q,H2*.55,z],[x+q,H2,z+q]],[1.2*q,.85*q,.6*q],7,'bark');solid(x,z,.9*q,.9*q,0,H2);for(let i=0;i<4;i++){const a=k+i*1.6,l=5.5*q;leaf(C_[(i+k)%C_.length],x+Math.cos(a)*l,H2+(3+(i%2)*2.4)*q,z+Math.sin(a)*l,6.4*q,5*q,6.4*q,9,6)}leaf(C_[(k+1)%C_.length],x,H2+8*q,z,6.8*q,5.2*q,6.8*q,9,6)};
/* a sign you can read */
const plate=(par,x,y,z,ry,w,h,W,H_,paint)=>{const c=document.createElement('canvas');c.width=W;c.height=H_;paint(c.getContext('2d'),W,H_);const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshLambertMaterial({map:new T.CanvasTexture(c),transparent:true}));m.position.set(x,y,z);m.rotation.y=ry;par.add(m);return m};
/* a house with a porch, a garage and somebody's taste in bushes */
const HB=['#a5674f','#c9a37f','#8e7f74','#b9826a','#d8c6a6','#7f8f9c','#a08a6a'],HR=['#54483f','#69463e','#46505a','#5c5a4c'],HD=['#8a2f2f','#2f5d4a','#2d4a77','#c98a2e','#5a3a68'];
/* a plate with real thickness, from the four corners of its top */
const slabQ=(h_,e,a,b,c,d,t,tx='shingle')=>{const L=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]),D=p=>[p[0],p[1]-t,p[2]],w=L(a,b),l=L(b,c);quad(tx,h_,a,b,c,d,w,l);quad('flat',e,D(b),D(a),D(d),D(c),w,l);for(const[p,q]of[[a,b],[b,c],[c,d],[d,a]])both('flat',e,D(p),D(q),q,p,1,1)};
/* two plates that meet at a ridge along x: half length, half width, eave height, ridge height */
const gableRoof=(h_,e,hl,hw,y0,y1,t)=>{slabQ(h_,e,[-hl,y0,hw],[hl,y0,hw],[hl,y1,0],[-hl,y1,0],t);slabQ(h_,e,[hl,y0,-hw],[-hl,y0,-hw],[-hl,y1,0],[hl,y1,0],t)};
const house=(x,z,a,k)=>at(x,0,z,a,()=>{/* local +z faces the street */const c=HB[k%7],r=HR[k%4],m=k%2?1:-1,tr='#f1ece0';box(c,0,5,0,40,10,26,{s:1});box('#8d877c',0,.4,0,41,.8,27);
 gableRoof(r,tr,21.4,15.6,9.2,18.4,.7);for(const e of[-1,1]){const g_=(y,z)=>[e*20,y,z];both('flat',c,g_(10,-13),g_(10,13),g_(17.7,0),g_(17.7,0))}
 /* front gable over the garage */at(m*11.5,0,6,0,()=>{box(k%3?c:'#cfc0a4',0,5,6,16,10,14,{s:1});slabQ(r,tr,[9.2,9.3,14.8],[9.2,9.3,7.4],[0,15.8,-2.5],[0,15.8,14.8],.6);slabQ(r,tr,[-9.2,9.3,7.4],[-9.2,9.3,14.8],[0,15.8,14.8],[0,15.8,-2.5],.6);both('flat',k%3?c:'#cfc0a4',[-8,10,13],[8,10,13],[0,15.4,13],[0,15.4,13]);box('#f4f1e8',0,4,13.1,12.4,7.6,.2);for(let i=0;i<4;i++)box('#d5d0c2',0,1.6+i*1.8,13.22,12,.12,.08)});
 /* door, porch, windows */const dx=-m*4;box('#8d877c',dx,.5,15,12,1,5,{s:1});box(HD[k%5],dx,4.6,13.15,3.6,7.2,.25);box('#e9c25a',dx+1.2,4.4,13.35,.3,.3,.2);box(tr,dx,8.6,13.1,4.6,.6,.3);for(const s of[-5,5])box(tr,dx+s,4.4,17,.6,7.8,.6);slabQ(r,tr,[dx-6.2,8.5,18.2],[dx+6.2,8.5,18.2],[dx+6.2,9.9,13],[dx-6.2,9.9,13],.45);
 for(const wx of[-m*13.5]){box(tr,wx,5.6,13.1,7,5.2,.25);box('#9fc0cf',wx,5.6,13.2,6.2,4.4,.2);box(tr,wx,5.6,13.32,.25,4.4,.1);box(tr,wx,5.6,13.32,6.2,.25,.1)}for(const s of[-1,1])box('#9fc0cf',s*20.05,5.6,-3,.2,4,6);
 box('#8a5a4a',-m*15,17,-4,3,7,3);/* bushes, drive, walk */for(let i=0;i<4;i++)leaf(['#5f8143','#6f9150','#4f7340'][(i+k)%3],-m*(10+i*3.4),1.6,15.6,2,1.8+(i%2)*.5,1.7,8,5);solid(-m*15.1,15.5,6.6,1.3,0,3.2);pad('pave','#cdc7ba',m*11.5-6.5,m*11.5+6.5,19,46,.05);pad('pave','#d8d2c4',dx-1.6,dx+1.6,17.6,40,.05);
 /* mailbox */const mx=m*20;box('#7a5a3c',mx,2,43,.4,4,.4,{s:1});box(['#33527a','#7a2f2f','#3a3f45','#e8e4da'][k%4],mx,4.4,43,1.2,1.3,2.2);box('#d8362f',mx+.75,5,42.6,.12,.9,.3)});
/* ---- level select data; the levels themselves follow ---- */
const LEVELS={};
