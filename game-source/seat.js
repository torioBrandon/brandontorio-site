/* ===== sitting =====
   One rule for everybody who sits, in every story: you sit on top of the thing that is drawn under you, your knees come over its front edge, and your back
   does not go into the back of it. Where a level puts a sitting person only has to be close. It is worked out from the shapes on screen, once for each
   seat, and only changes the picture: nothing in the games moves. On a bed or on the ground, where there is no edge, the legs go out straight. */
const SEATS=(()=>{const M=new WeakMap(),v=new T.Vector3(),bx=new T.Box3(),bb=new T.Box3(),tm=new T.Matrix4();let bud=0;
 /* every triangle near one spot: nine numbers and which way it faces */
 const near_=(x,y,z,r,lo,hi)=>{const A=[],skip=new Set();for(const c of PPL.keys()){if(c.r)skip.add(c.r);if(c.sh)skip.add(c.sh)}bx.min.set(x-r,y-lo,z-r);bx.max.set(x+r,y+hi,z+r);
  const tri=(p,ix,n,E)=>{const g=i=>{const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i);return[E[0]*X+E[4]*Y+E[8]*Z+E[12],E[1]*X+E[5]*Y+E[9]*Z+E[13],E[2]*X+E[6]*Y+E[10]*Z+E[14]]};
    const fast=!p.isInterleavedBufferAttribute&&p.itemSize===3&&!p.normalized,a_=p.array;tm.fromArray(E);const inv=tm.clone().invert();bb.copy(bx).applyMatrix4(inv);const x0=bb.min.x,x1=bb.max.x,y0=bb.min.y,y1=bb.max.y,z0=bb.min.z,z1=bb.max.z;
    for(let i=0;i<n;i+=3){const a=ix?ix[i]:i,b=ix?ix[i+1]:i+1,c=ix?ix[i+2]:i+2;if(fast){const q=a*3,w=b*3,e=c*3;if(a_[q]<x0&&a_[w]<x0&&a_[e]<x0||a_[q]>x1&&a_[w]>x1&&a_[e]>x1||a_[q+2]<z0&&a_[w+2]<z0&&a_[e+2]<z0||a_[q+2]>z1&&a_[w+2]>z1&&a_[e+2]>z1||a_[q+1]<y0&&a_[w+1]<y0&&a_[e+1]<y0||a_[q+1]>y1&&a_[w+1]>y1&&a_[e+1]>y1)continue}
     const P=g(a),Q=g(b),R_=g(c);if(Math.min(P[0],Q[0],R_[0])>bx.max.x||Math.max(P[0],Q[0],R_[0])<bx.min.x||Math.min(P[2],Q[2],R_[2])>bx.max.z||Math.max(P[2],Q[2],R_[2])<bx.min.z)continue;
     const ny=(Q[2]-P[2])*(R_[0]-P[0])-(Q[0]-P[0])*(R_[2]-P[2]),nx=(Q[1]-P[1])*(R_[2]-P[2])-(Q[2]-P[2])*(R_[1]-P[1]),nz=(Q[0]-P[0])*(R_[1]-P[1])-(Q[1]-P[1])*(R_[0]-P[0]),l=Math.hypot(nx,ny,nz);if(!(l>1e-9)||Math.abs(ny)/l<.25)continue;A.push(P[0],P[1],P[2],Q[0],Q[1],Q[2],R_[0],R_[1],R_[2],(ny>0?1:-1)*(tri.d?.5:1))}};
  const go=o=>{if(!o.visible||o.isSprite||o.isPoints||o.isLine||skip.has(o))return;if(o.isMesh&&!o.isSkinnedMesh&&o.geometry&&o.geometry.attributes.position&&!o.userData.blk){const m=Array.isArray(o.material)?o.material[0]:o.material;if(m&&m.visible!==false&&m.side!==1&&!(m.transparent&&m.opacity<.6)&&m.depthTest!==false){const G_=o.geometry,p=G_.attributes.position;if(!G_.boundingBox)G_.computeBoundingBox();const ix=o.userData.ixF||G_.index&&G_.index.array,n=Math.min(ix?ix.length:p.count,o.userData.ixF?1e9:G_.drawRange.start+G_.drawRange.count);tri.d=m.side===2;
     if(o.isInstancedMesh){for(let i=0;i<Math.min(o.count,4000);i++){o.getMatrixAt(i,tm);tm.premultiply(o.matrixWorld);bb.copy(G_.boundingBox).applyMatrix4(tm);if(bb.intersectsBox(bx))tri(p,ix,n,tm.elements.slice())}}
     else{bb.copy(G_.boundingBox).applyMatrix4(o.matrixWorld);if(o.userData.ixF||bb.intersectsBox(bx))tri(p,ix,n,o.matrixWorld.elements)}}}for(const c of o.children)go(c)};go(S);return A};
 /* the heights of what is above and below one point, lowest first */
 const col=(A,x,z)=>{const L=[];for(let i=0;i<A.length;i+=10){const ax=A[i],az=A[i+2],bx_=A[i+3],bz=A[i+5],cx=A[i+6],cz=A[i+8],d=(bz-cz)*(ax-cx)+(cx-bx_)*(az-cz);if(Math.abs(d)<1e-9)continue;const u=((bz-cz)*(x-cx)+(cx-bx_)*(z-cz))/d,w=((cz-az)*(x-cx)+(ax-cx)*(z-cz))/d;if(u<-1e-4||w<-1e-4||u+w>1.0001)continue;L.push([u*A[i+1]+w*A[i+4]+(1-u-w)*A[i+7],A[i+9]])}return L.sort((a,b)=>a[0]-b[0])};
 /* the top of a thing with room above it, closest to a height */
 const top_=(L,y,lo,hi,rm)=>{let b=null;for(let i=0;i<L.length;i++){const[t,n]=L[i];if(n<0||t<y-lo||t>y+hi)continue;let ok=1;for(let j=i+1;j<L.length;j++){if(L[j][0]<t+.03)continue;if(L[j][1]>0||L[j][0]<t+rm){ok=L[j][0]>t+6&&L[j][1]<=0?1:L[j][1]>0&&L[j][0]>t+rm?0:L[j][0]<t+rm?0:1}break}if(ok&&(b===null||Math.abs(t-y)<Math.abs(b-y)))b=t}return b};
 /* x,y,z: the hips. H: where the underside of the legs is now */
 const find=(x,z,H,yw,k,L)=>{const f=[Math.sin(yw),Math.cos(yw)],A=near_(x,H,z,4.6,3,6);let ox=0,oz=0;const at=(e,s=0)=>col(A,x+ox+f[0]*e+f[1]*s+.013,z+oz+f[1]*e-f[0]*s+.017);
  /* the seat is close to where they are: first right under them, then a little around, and only then a long way up or down */let t=null;const O=[[0,0],[.3,0],[-.3,0],[0,.3],[0,-.3],[.6,0],[.9,0],[-.6,0],[0,.6],[0,-.6],[1.2,0]];
  for(const[lo,up]of[[.6,.95],[.6,1.45],[1.75,.95]]){for(const[e,s]of O){t=top_(at(e*k,s*k),H,lo*k,Math.max(up*k,up*.9),.7*k);if(t!==null){const g=e?e+Math.sign(e)*.15:0,r=s?s+Math.sign(s)*.15:0;ox=(f[0]*g+f[1]*r)*k;oz=(f[1]*g-f[0]*r)*k;break}}if(t!==null)break}if(t===null)return null;
  const t0=t,rise=(a,b)=>{let q=t0;for(let e=a;e<=b;e+=.15)for(const s of[-.3,0,.3]){const v=top_(at(e,s*k),t0,.02,.5*k,.7*k);if(v!==null&&v>q)q=v}return q};
  /* the front edge */let e=0;for(;e<4;e+=.1)if(top_(at(e),t0,.45,.5,.3)===null)break;
  const wide=()=>[1,1.8].every(e=>[-1.1,1.1].every(s=>top_(at(e*k,s*k),t0,.5,.5,.3)!==null));let flat=e-L+.34*k>1.6*k?1:0;if(flat&&e<3.3*k&&!wide())flat=2;let m=flat===1||flat===2?0:Math.max(0,e-L+.34*k);const blk=o=>at(o).some(q=>q[1]>=0&&q[0]>t0+1.1*k&&q[0]<t0+5*k);
  /* the back of it */for(let i=0;i<8;i++)if(blk(m-.5*k))m+=.1;else break;/* a table in front */let g=0;while(m>0&&g<16&&blk(m+.62*k)){m-=.1;g++}m=Math.max(0,m);
  /* on top of the highest part that the legs touch, so a round cushion does not swallow them */t=rise(m-.2,Math.min(e-.05,m+(flat?2:1)*L));
  return{dy:t-H,m,flat:flat?1:0,t,e,dx:ox,dz:oz}};
 const hip=c=>{c.lL.updateWorldMatrix(true,false);return c.lL.matrixWorld.elements[13]};
 /* lying down: on your back on top of it, not in it */const lie=(x,z,y,k)=>{const A=near_(x,y,z,.6,3,4),L=col(A,x+.013,z+.017);let b=null;for(let i=L.length-1;i>=0;i--)if(L[i][1]>0&&L[i][0]<y+1.1*k&&L[i][0]>y-1.6*k){b=L[i][0];break}return b};
 const LM=new WeakMap(),down=(c,p,k)=>{if(!SEATS.on||!c.tor)return 0;c.tor.updateWorldMatrix(true,false);const e=c.tor.matrixWorld.elements,x=e[12],y=e[13],z=e[14];if(y>p.y+.6)return 0;let o=LM.get(c);if(!o)LM.set(c,o={x:1e9,z:0,n:0});const mv=Math.hypot(x-o.x,z-o.z)+Math.abs(p.y-o.y)>.12;o.n=mv?0:o.n+1;o.x=x;o.z=z;o.y=p.y;if(mv)o.t=gnd(x,z,p.y+.6);else if(o.n===6&&bud>0){bud--;const q=lie(x,z,p.y,k);if(q!==null)o.t=q}return Math.min(3,Math.max(0,o.t+.1*k-y))};
 return{lie,down,find,near_,col,top_,hip,on:1,fr(){bud=2},M,
  /* a: {c,x,y,z,s,yw}. what to add to the picture of somebody sitting */
  of(a){if(!this.on)return null;const c=a.c;if(!c.lL||!c.sL||!c.J)return null;let o=M.get(c);if(!o||time-o.t>.5||time<o.t)M.set(c,o={x:1e9,y:0,z:0,r:null,n:0,px:0,pz:0});o.t=time;const yt=-1.02*((c.o&&c.o.leg)||1.08);if(Math.abs(c.J.y-yt)>.04)return o.r;
   const mv=Math.hypot(a.x-o.px,a.z-o.pz)>.02;o.px=a.x;o.pz=a.z;o.n=mv?0:o.n+1;const far=Math.hypot(a.x-o.x,a.z-o.z)>.2||Math.abs(a.y-o.y)>.15||Math.abs(aw(a.yw-o.w))>.2;
   if((o.x===1e9||far&&o.n>3||o.n>14&&o.re<4&&(!o.r||o.r.dy<-.6)&&(o.re*20<o.n-14))&&bud>0){bud--;o.re=far&&o.x!==1e9?0:(o.re||0)+1;const H=hip(c)-.34*a.s;o.x=a.x;o.y=a.y;o.z=a.z;o.w=a.yw;const L=Math.abs(c.sL.position.y)*a.s;o.r=find(a.x,a.z,H,a.yw,a.s,L);if(o.r&&TEST&&window.__seat)__seat(c,a,o.r)}
   return o.r}}})();
