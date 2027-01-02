# go to every star thing as somebody, use it, run around for a while after: does the prompt show, does anything break. WHO=a,b VP=phone HD=1
import os
E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
E("hd=>{document.getElementById('title').style.display='none';if(hd)__g.SV.hq=1;__g.startLv(16)}",bool(os.environ.get('HD')));pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{window.RN_=__g.R.render;__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
for who in os.environ['WHO'].split(','):
    r=E("""who=>{const o=[],h=__g.h,X=LX,st=(n,d=.033)=>{for(let i=0;i<n;i++){__g.step(d);if(__g.mode==='play')X.cam(d)}};X.beP(who);for(const q of X.gems()){if(X.veh)X.getOut();if(X.meR&&X.test().me!==who)X.beP(who);const R_=(q.r&&q.r[0]?Math.max(q.r[0],q.r[1]):0)+3.2,at=q.at||[0,0];let ok=0;for(let a=0;a<8&&!ok;a++){const x=q.x+at[0]+Math.sin(a*.785)*R_,z=q.z+at[1]+Math.cos(a*.785)*R_;const y=gnd(x,z,(q.y||0)+3,3,.3);if(wall(x,z,y,1))continue;h.p.set(x,y+.1,z);h.v.set(0,0,0);h.yaw=__g.cyaw=Math.atan2(q.x-x,q.z-z);st(4);if(__g.use&&__g.use[0]===q.l)ok=1}
      if(!ok){o.push(q.k+' noprompt'+(__g.use?' '+__g.use[0]:''));continue}
      try{__g.doUse()}catch(e){o.push(q.k+' threw '+e.message);continue}
      st(8);for(const e of document.querySelectorAll('.stb'))if(e.getAttribute('aria-label')==='Close')e.click();let out=0,vis=0;for(let k=0;k<260;k++){const a=(k/40|0)*1.3;if(k%40===0){ky('KeyW',0);ky('KeyW',1)}__g.cyaw+=.02;st(1);if(!X.lock&&!__g.busy&&!X.veh&&h.p.y<-16)out++;if(!isFinite(h.p.x+h.p.y+h.p.z))out+=100}ky('KeyW',0);st(40);
      const t=[];if(X.lock)t.push('LOCKED');if(__g.busy)t.push('BUSY');if(__g.mode!=='play')t.push('mode '+__g.mode);if(out)t.push('under '+out);const ins=h.gr&&!X.veh&&!X.inG&&wall(h.p.x,h.p.z,h.p.y,.55);if(ins)t.push('IN WALL '+[h.p.x|0,h.p.y.toFixed(1),h.p.z|0]);const d=cam.position.distanceTo(h.p);if(d>120)t.push('cam '+(d|0));const m=X.meR();if(m&&!m.visible&&!X.veh){__g.draw(0);if(!m.visible&&!(h.inv>0))t.push('no body')};
      const lk=X.lock||__g.busy;if(lk){const b=document.getElementById('bX'),c=!b.hidden;if(c)b.click();for(const e of document.querySelectorAll('[data-esc]'))if(e.offsetParent)e.click();st(60);if(X.lock||__g.busy){for(let i=0;i<20&&(X.lock||__g.busy);i++)st(30);o.push(q.k+(X.lock||__g.busy?' STILL locked, exit button '+c:' let go by itself'))}}
      const u=t.filter(v=>v!=='LOCKED'&&v!=='BUSY');if(u.length)o.push(q.k+': '+u.join(', '))}
     return [X.gems().length,...o]}""",who)
    print(who,r,er[:3],flush=True);er.clear()
