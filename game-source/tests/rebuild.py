# everything broken in one go is back, drawn and solid, the next time
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
E("""()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.KKq=()=>{const q=new Map();for(const L of GR.values())for(const s of L)if(!s.tl)q.set(s,1);const r=new Map();for(const s of q.keys()){const k=[s.x,s.z,s.hx,s.hz,s.y0,s.y1].map(v=>v.toFixed(1)).join(' ');r.set(k,(r.get(k)||0)+1)}return r};window.DDq=(a,b)=>{const o=[];for(const[k,n]of a)if((b.get(k)||0)<n)o.push(k);return o}}""")
E("()=>{window.A0=KKq();__g.startLv(1)}");pg.wait_for_timeout(300)
E("()=>{__g.startLv(16);for(let i=0;i<330;i++)__g.step(.033);window.A1=KKq()}")
print('quiet',E("()=>[A0.size,A1.size,DDq(A0,A1).length]"))
print('broke',E("()=>{let n=0;const T=[...A1.keys()].map(k=>k.split(' ').map(Number)).filter(s=>s[4]<2);for(let i=0;i<900;i++){const s=T[(i*7919)%T.length];n+=LX.bash(s[0],Math.max(0,s[4]),s[1],5,20,5,3);if(i%3===0)__g.step(.033)}window.A2=KKq();return[n,DDq(A1,A2).length]}"))
E("()=>{__g.startLv(1)}");pg.wait_for_timeout(300)
E("()=>{__g.startLv(16);for(let i=0;i<330;i++)__g.step(.033);window.A3=KKq()}")
print('again',E("()=>{const q=new Set(DDq(A0,A1));const d=DDq(A1,A3).filter(k=>!q.has(k));const e=new Set(DDq(A1,A2));return[A3.size,d.length,d.filter(k=>e.has(k)).length,d.slice(0,25)]}"))
