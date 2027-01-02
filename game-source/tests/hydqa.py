# the Fire Hydrant of Chaos, played by three kinds of player: does it ever put you inside something, lose you, stall, or throw
import os
E=pg.evaluate;pg.set_viewport_size({'width':600,'height':380})
BOTJS=open('hydbot.js').read()
for k in range(int(os.environ.get('N','6'))):
    m=['ok','good','bad'][k%3]
    E("()=>{document.getElementById('title').style.display='none';__g.startLv(11)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);E(BOTJS,m)
    r=E("""()=>{const C={in:0,loose:0,cam:0,fr:0,still:0,mx:0,nan:0,ev:{}},X=LX,h=__g.h;let lx=0,lz=0,ls=0,why={};for(let i=0;i<5600;i++){bot();const a=performance.now();__g.step(.033);C.mx=Math.max(C.mx,performance.now()-a|0);LX.cam&&LX.cam(.033);__g.inp.fp=__g.inp.sp=__g.inp.jp=0;const t=X.test();if(t.ev)C.ev[t.ev]=1;if(t.ph!=='go'){if(t.ph==='out'){C.end=t.ch+' at '+t.t;break}continue}C.fr++;if(!isFinite(h.p.x+h.p.y+h.v.x+__g.cam.position.x)){C.nan++;break}
     if(i%30===0){if(Math.hypot(h.p.x-lx,h.p.z-lz)<2)ls++;else ls=0;C.still=Math.max(C.still,ls);lx=h.p.x;lz=h.p.z}
     const s=t.s,c=__g.cam.position;for(const p of X.P_){if(!p.on||p.st>2||p.r<3)continue;if(p.st===0&&p.bx){const e=p.bx*p.s-.5;if(Math.abs(p.p.x-h.p.x)<e&&Math.abs(p.p.z-h.p.z)<e&&h.p.y<p.p.y+p.h/2-1.5&&h.p.y+6*s>p.p.y-p.h/2){C.in++;why[p.k]=1}if(Math.abs(p.p.x-c.x)<p.bx&&Math.abs(p.p.z-c.z)<p.bx&&Math.abs(p.p.y-c.y)<p.h/2)C.cam++}
      else if(p.st===2&&p.r*p.s>X.g0()&&Math.hypot(p.p.x-h.p.x,p.p.z-h.p.z)<p.r*p.s*.5&&h.p.y<p.p.y+p.h*p.s*.3-1.5)C.loose++}}C.why=Object.keys(why).join();C.ev=Object.keys(C.ev).length;return JSON.stringify(C)}""")
    print(m,r,flush=True)
