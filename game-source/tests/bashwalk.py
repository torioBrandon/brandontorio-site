# knock a bush away, then walk over the spot it stood on. WHO=
import os
E=pg.evaluate
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c}))}")
for who in os.environ['WHO'].split(','):
    print(who,E("""who=>{const X=LX,h=__g.h;X.beP(who);const T=[...new Set([...GR.values()].flat())].filter(s=>!s.it&&!s.thru&&!s.ramp&&s.y0<.5&&s.y1<4.6&&s.y1>1.5&&s.hx<1.6&&s.hz<1.6&&s.x>-345&&s.x<-190&&s.z>-110&&s.z<80);let n=0,bad=[];for(let t=0;t<60&&n<12;t++){const s=T[Math.random()*T.length|0];if(s.it)continue;const c0=X.bsh.n;X.bash(s.x,s.y0,s.z,2,20,5,3);__g.step(.033);if(X.bsh.n===c0)continue;const a=Math.random()*6.28,x0=s.x-Math.sin(a)*4,z0=s.z-Math.cos(a)*4;if(wall(x0,z0,.1,1)||wall(s.x,s.z,.1,.9))continue;n++;X.setS&&X.setS(1);for(let i=0;i<45;i++)__g.step(.033);h.p.set(x0,gnd(x0,z0,3,.5,.3)+.1,z0);h.v.set(0,0,0);__g.cyaw=a;ky('KeyW',1);let k=99;for(let i=0;i<40;i++){__g.cyaw=a;__g.step(.033);k=Math.min(k,Math.hypot(h.p.x-s.x,h.p.z-s.z))}ky('KeyW',0);if(k>1.8)bad.push([s.x|0,s.z|0,+k.toFixed(1)])}return n+' tried, stopped '+JSON.stringify(bad)}""",who))
