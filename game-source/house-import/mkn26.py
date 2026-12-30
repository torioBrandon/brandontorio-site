# writes nanny.js: the house pack plus the painter for its textures. Loaded only when somebody opens that story.
import json,re
L=open('ref26/n.html').read().split('\n'); P=json.load(open('ref26/pack.json'))
O=open('refnan/house.html').read().split('\n'); unz='\n'.join(O[110:117])
a=next(i for i,l in enumerate(L) if l.startswith('/* ---- textures, all painted here'));b=next(i for i,l in enumerate(L) if l.startswith('/* ---- geometry batches'));f=next(i for i,l in enumerate(L) if l.startswith('const FLAT={'));m=next(i for i,l in enumerate(L) if l.startswith('const toy='))
tex='\n'.join(L[a:f]+['TEX.floralrug=TEX.floral;']+L[m+1:b])
js="""/* The house, for The Not Club. Loaded when that story opens. */
(()=>{%s
const PK=%s;
window.NANNY={sol:PK.sol,make(T,HPL){
%s
const raw=unz(PK.z,PK.n),MT={},cp={clippingPlanes:HPL,clipIntersection:true};let o=0;
const mat=k=>{if(MT[k])return MT[k];const B=q=>{const m=new T.MeshBasicMaterial({...cp,...q});return m};if(k==='flat')return MT[k]=B({vertexColors:true});if(k==='glass')return MT[k]=B({color:0xcfe6f2,transparent:true,opacity:.28,side:T.DoubleSide,depthWrite:false});if(k==='water')return MT[k]=B({color:0x3aa9d8,transparent:true,opacity:.72,side:T.DoubleSide,depthWrite:false});
 const c=document.createElement('canvas'),q=TEX[k];let t;if(k==='leaded'){c.width=c.height=64;const g=c.getContext('2d');g.fillStyle='rgba(30,38,44,.55)';g.fillRect(0,0,64,64);g.strokeStyle='#1a1411';g.lineWidth=4;for(let i=-64;i<128;i+=32){g.beginPath();g.moveTo(i,0);g.lineTo(i+64,64);g.moveTo(i+64,0);g.lineTo(i,64);g.stroke()}t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return MT[k]=B({map:t,transparent:true})}
 if(q[2]){[c.width,c.height]=q[2];q[1](c.getContext('2d'));t=new T.CanvasTexture(c);t.minFilter=T.LinearFilter;t.generateMipmaps=false}else{c.width=c.height=128;const g=c.getContext('2d');g.scale(2,2);q[1](g);t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4}
 const m=B({map:t,vertexColors:!/desktop|cartoon/.test(k),alphaTest:/woods/.test(k)?.5:0});if(m.vertexColors)m.color.setScalar(2);return MT[k]=m};
const S16=(n,d)=>{const a=new Float32Array(n*d);const N=n*d;for(let j=0;j<d;j++){let v=0;for(let i=0;i<n;i++){const k=j*n+i;v=(v+(raw[o+k]|raw[o+N+k]<<8))&65535;a[i*d+j]=v>32767?v-65536:v}}o+=N*2;return a};
const G={};for(const[g,m,n,ni]of PK.meta){const p=S16(n,3);for(let i=0;i<p.length;i++)p[i]/=64;let u=null;if(m!=='flat'){u=S16(n,2);for(let i=0;i<u.length;i++)u[i]/=128}const c=new Uint8Array(n*3);for(let j=0;j<3;j++){let v=0;for(let i=0;i<n;i++){v=(v+raw[o+j*n+i])&255;c[i*3+j]=v}}o+=n*3;const I=new Uint32Array(ni);{let v=0;for(let i=0;i<ni;i++){const d=raw[o+i]|raw[o+ni+i]<<8|raw[o+2*ni+i]<<16;v+=d>8388607?d-16777216:d;I[i]=v}}o+=ni*3;
 const b=new T.BufferGeometry();b.setAttribute('position',new T.BufferAttribute(p,3));if(u)b.setAttribute('uv',new T.BufferAttribute(u,2));b.setAttribute('color',new T.BufferAttribute(c,3,true));b.setIndex(new T.BufferAttribute(I,1));const M=new T.Mesh(b,mat(m));M.name=m;if(m==='water'||m==='glass')M.renderOrder=2;(G[g]=G[g]||new T.Group()).add(M)}
return G}}})();
"""%(unz,json.dumps(P,separators=(',',':')),tex)
open('nanny.js','w').write(js); print(len(js))
