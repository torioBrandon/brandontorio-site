E=pg.evaluate
import os
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{window.RNx_=__g.R.render;__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033)}")
for who in os.environ['WHO'].split(','):
  print(who,E("""who=>{LX.beP(who);const h=__g.h,o=[];for(let i=0;i<LX.gaN;i++){const g=LX.gaP[i],s=Math.sin(g.a),c=Math.cos(g.a);for(let k=0;k<40;k++)__g.step(.033);h.p.set(g.x+s*22,.1,g.z+c*22);h.v.set(0,0,0);__g.cyaw=Math.atan2(-s,-c);let r='stuck',my=0;const K=(d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'KeyW',key:'w'}));K(1);for(let k=0;k<160;k++){__g.cyaw=Math.atan2(-s,-c);__g.step(.033);if(k%22===12)dispatchEvent(new KeyboardEvent('keydown',{code:'Space',key:' '})),dispatchEvent(new KeyboardEvent('keyup',{code:'Space',key:' '}));my=Math.max(my,h.p.y);if(Math.hypot(h.p.x-g.x,h.p.z-g.z)>40){r='through at '+k;break}}K(0);if(r==='stuck'){const x=h.p.x-g.x,z=h.p.z-g.z;r+=' f'+(x*s+z*c).toFixed(1)+' u'+(x*c-z*s).toFixed(1)+' y'+h.p.y.toFixed(1)}else{for(let k=0;k<50;k++)__g.step(.033);const w=wall(h.p.x,h.p.z,h.p.y+.3,.5);r+=' lands '+[h.p.x,h.p.y,h.p.z].map(v=>v.toFixed(0))+(w?' IN WALL':'')}o.push(i+' '+r)}return o.join(' | ')}""",who))
