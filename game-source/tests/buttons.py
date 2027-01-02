# walk at every big button from four sides: you go up on it, it goes down, and it does its thing. WHO=
import os
E=pg.evaluate
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
for who in os.environ.get('WHO','wither').split(','):
    print(who,E("""who=>{const X=LX,h=__g.h,o=[];X.beP(who);for(const b of X.BT_){if(b.y<-50||b.t==='TUB')continue;const r=[];for(const a of[0,1.571,3.142,4.712]){X.setS(1);h.p.set(b.x-Math.sin(a)*8,b.y+.1,b.z-Math.cos(a)*8);h.v.set(0,0,0);if(wall(h.p.x,h.p.z,b.y,.9)){r.push('-');continue}for(let i=0;i<8;i++)__g.step(.033);const c0=b.cd;b.cd=-1;let my=0,on=0,sink=0;ky('KeyW',1);for(let i=0;i<30;i++){__g.cyaw=a;__g.step(.033);const d=Math.hypot(h.p.x-b.x,h.p.z-b.z);if(d<1.4){my=Math.max(my,h.p.y-b.y);if(h.p.y-b.y<1.5)sink++}if(b.on)on=1}ky('KeyW',0);r.push(my.toFixed(1)+(on?'*':'')+(sink?'SINK'+sink:''))}o.push(b.t+' '+r.join(' '))}return'\\n   '+o.join('\\n   ')}""",who))
