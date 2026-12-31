# every cannon, every landing pad and the top of every climb: fly it, then can you walk away, and is the camera all right
import json
E=pg.evaluate;pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:300]))
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
print(E("""()=>{const g=__g,X=g.LX,K=(t,c)=>dispatchEvent(new KeyboardEvent(t,{code:c}));const st=(n)=>{for(let i=0;i<n;i++){g.step(.033);X.cam(.033)}};st(150);const o=[];
const walk=()=>{let b=0;const x=g.h.p.x,z=g.h.p.z,y=g.h.p.y;for(let a=0;a<8;a++){g.h.p.set(x,y,z);g.h.v.set(0,0,0);K('keydown','KeyW');for(let k=0;k<40;k++){g.cyaw=a*.785;if(k===8)K('keydown','Space');if(k===12)K('keyup','Space');g.step(.033)}K('keyup','KeyW');K('keyup','Space');b=Math.max(b,Math.hypot(g.h.p.x-x,g.h.p.z-z))}g.h.p.set(x,y,z);return b|0};
const land=n=>{let i=0;for(;i<400;i++){st(1);if(!X.lock&&g.h.gr&&i>20)break}st(20);const w_=g.wall(g.h.p.x,g.h.p.z,g.h.p.y+.05,.9),c=cam.position.distanceTo(g.h.p),r=walk();const bad=[];if(i>=400)bad.push('never lands');if(w_)bad.push('inside something');if(c<7)bad.push('camera '+c.toFixed(1));if(r<9)bad.push('cannot walk '+r);if(bad.length)o.push(n+' at '+g.h.p.toArray().map(v=>v|0)+': '+bad.join(', '))};
X.CN.forEach((c,i)=>{g.h.p.set(c.p.x+Math.sin(0)*5,c.p.y+.2,c.p.z+5);g.h.v.set(0,0,0);st(3);X.launch(i);land('cannon '+c.t+' '+(c.p.x|0)+','+(c.p.z|0))});
X.PLN.forEach((q,i)=>{X.goPl(i);land('fly to '+q.n)});
return JSON.stringify([X.CN.length,X.PLN.length,o])}"""))
