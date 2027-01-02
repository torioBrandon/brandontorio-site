# everywhere you can walk, from where you start. LV=12 : how many spots, by floor, and a picture as text diff. OUT=
import os,json
E=pg.evaluate
E("n=>{document.getElementById('title').style.display='none';__g.startLv(n)}",int(os.environ['LV']));pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
r=E("""b=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);const s0=b||[__g.h.p.x,__g.h.p.y,__g.h.p.z];const C=.8,V=new Map(),Q=[s0];const k=(x,z,y)=>Math.round(x/C)+','+Math.round(z/C)+','+Math.round(y/2);V.set(k(s0[0],s0[2],s0[1]),1);const R_=b?b[3]:150;while(Q.length&&V.size<260000){const[x,y,z]=Q.shift();for(const[a,c]of[[C,0],[-C,0],[0,C],[0,-C]]){const nx=x+a,nz=z+c;if(Math.abs(nx-s0[0])>R_||Math.abs(nz-s0[2])>R_)continue;if(wall(nx,nz,y,.9))continue;const g=gnd(nx,nz,y,1.5,.35);if(g<y-14)continue;const q=k(nx,nz,g);if(V.has(q))continue;V.set(q,1);Q.push([nx,g,nz])}}return[...V.keys()]}""",json.loads(os.environ['B']) if os.environ.get('B') else None)
json.dump(r,open(os.environ['OUT'],'w'));print(len(r))
