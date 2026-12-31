# every place in Free Play you can stand: can you get out of it? prints the pockets you can not leave
import json
E=pg.evaluate
pg.route('**/nanny.js',lambda r:r.fulfill(body=open('nanny.js').read(),content_type='text/javascript'))
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
r=E("""()=>{const g=__g,X=g.LX;for(let i=0;i<150;i++)g.step(.033);const Q=2,x0=-370,z0=-578,W=358,H=884,N=W*H;
// levels of floor at each cell: walk the heights from the top down
const F=new Array(N),st=[];let nn=0;const id=[];
for(let j=0;j<H;j++)for(let i=0;i<W;i++){const x=x0+i*Q,z=z0+j*Q,L=[];let y=46;for(let k=0;k<7;k++){const f=g.gnd(x,z,y,0,.3);if(L.length&&f>=L[L.length-1]-.3)break;if(!g.wall(x,z,f+.05,1))L.push(f);if(f<=-13)break;y=f-1.2}F[j*W+i]=L;nn+=L.length}
const at=[],off=new Int32Array(N+1);for(let c=0;c<N;c++){off[c]=at.length;for(const f of F[c])at.push(f)}off[N]=at.length;const M=at.length,R=new Uint8Array(M);
const near=(c,f,w)=>{};const cellOf=new Int32Array(M);for(let c=0;c<N;c++)for(let k=off[c];k<off[c+1];k++)cellOf[k]=c;
// start in town, go BACKWARDS: who can reach me
const s=(Math.round((20-z0)/Q))*W+Math.round((0-x0)/Q);const q=[off[s]];R[off[s]]=1;const UP=8.4;
const nb=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1],[2,0],[-2,0],[0,2],[0,-2]];
const clear=(x,z,xx,zz,y)=>{for(let t=1;t<4;t++){if(g.wall(x+(xx-x)*t/4,z+(zz-z)*t/4,y+.05,1))return 0}return 1};
while(q.length){const k=q.pop(),c=cellOf[k],i=c%W,j=c/W|0,f=at[k];for(const[a,b]of nb){let ii=(i+a+W)%W,jj=(j+b+H)%H;const d=jj*W+ii;for(let m=off[d];m<off[d+1];m++){if(R[m])continue;const e=at[m];if(f-e>UP)continue;const y=Math.max(e,f);
 // step across at the height of the higher one
 const xa=x0+ii*Q,za=z0+jj*Q,xb=x0+i*Q,zb=z0+j*Q;if(Math.abs(xa-xb)<20&&Math.abs(za-zb)<20){let ok=0;for(const h of[0,3,6,8.4])if((y+h<=e+8.5||!h)&&clear(xa,za,xb,zb,y+h)){ok=1;break}if(!ok)continue}R[m]=1;q.push(m)}}}
// and where you can get to from town
const R2=new Uint8Array(M);R2[off[s]]=1;q.push(off[s]);while(q.length){const k=q.pop(),c=cellOf[k],i=c%W,j=c/W|0,f=at[k];for(const[a,b]of nb){let ii=(i+a+W)%W,jj=(j+b+H)%H;const d=jj*W+ii;for(let m=off[d];m<off[d+1];m++){if(R2[m])continue;const e=at[m];if(e-f>UP)continue;const y=Math.max(e,f),xa=x0+ii*Q,za=z0+jj*Q,xb=x0+i*Q,zb=z0+j*Q;if(Math.abs(xa-xb)<20&&Math.abs(za-zb)<20){let ok=0;for(const h of[0,3,6,8.4])if((y+h<=f+8.5||!h)&&clear(xa,za,xb,zb,y+h)){ok=1;break}if(!ok)continue}R2[m]=1;q.push(m)}}}
// what is left, in pockets
const P=[],S_=new Uint8Array(M);for(let k=0;k<M;k++){if(R[k]||S_[k])continue;const st=[k],G=[];S_[k]=1;while(st.length){const u=st.pop();G.push(u);const c=cellOf[u],i=c%W,j=c/W|0;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const ii=i+a,jj=j+b;if(ii<0||jj<0||ii>=W||jj>=H)continue;const d=jj*W+ii;for(let m=off[d];m<off[d+1];m++)if(!R[m]&&!S_[m]&&Math.abs(at[m]-at[u])<3){S_[m]=1;st.push(m)}}}let x=0,z=0,y=0;for(const u of G){const c=cellOf[u];x+=x0+c%W*Q;z+=z0+(c/W|0)*Q;y+=at[u]}const n=G.length,inn=G.filter(u=>R2[u]).length;let best=G[0],bd=1e9;for(const u of G){const c=cellOf[u],d=Math.hypot(x0+c%W*Q-x/n,z0+(c/W|0)*Q-z/n);if(d<bd){bd=d;best=u}}const bc=cellOf[best];P.push([n,inn,x0+bc%W*Q,+at[best].toFixed(1),z0+(bc/W|0)*Q])}
P.sort((a,b)=>b[0]-a[0]);return JSON.stringify([M,P.length,P])}""")
M,n,P=json.loads(r);open('/tmp/trap.json','w').write(json.dumps(P));print('floor spots',M,'pockets',n);print('you can get in:',[p for p in P if p[1]>0][:60]);print('sealed:',[p for p in P if p[1]==0 and p[0]>5])
