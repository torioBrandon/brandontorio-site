# every platform in Free Play (stars and climbs): room to stand, nothing poking through, and the last one reachable
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
print(E("""()=>{const g=__g,X=g.LX;for(let i=0;i<150;i++)g.step(.033);const o=[];const MS=[];S.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&m.geometry.attributes.position&&!m.isSkinnedMesh)MS.push(m)});
const L=[];X.crs().forEach((c,i)=>c.L.forEach((p,j)=>L.push(['climb '+c.k+' '+j,p])));
for(const[n,p]of L){g.h.p.set(p.x,p.y+6,p.z);let b=[];for(const[a,d]of[[0,0],[1.4,0],[-1.4,0],[0,1.4],[0,-1.4]]){const w=g.wall(p.x+a,p.z+d,p.y+.1,.9);if(w)b.push('wall '+[w.x|0,w.y0|0,w.y1|0,w.z|0])}if(b.length)o.push(n+' at '+[p.x|0,p.y|0,p.z|0]+' '+b[0])}
return JSON.stringify([L.length,o])}"""))
