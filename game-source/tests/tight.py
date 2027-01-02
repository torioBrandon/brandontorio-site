# crawl somewhere small while tiny, then grow back (or turn into somebody bigger, or a giant): can you still get out, and are you inside anything. WHO= SEED= N= HD= VP=
import os
E=pg.evaluate
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
n=int(os.environ.get('N','60'))
for i,who in enumerate(os.environ['WHO'].split(',')):
    r=E("""([who,sd,N])=>{const X=LX,h=__g.h;let q=sd*7919+3;const rn=()=>(q=(q*16807)%2147483647)/2147483647;const sp=n=>{for(let i=0;i<n;i++)__g.step(.033)};const go=()=>{let m=0;const p=[h.p.x,h.p.z];for(const c of[0,1.57,3.14,4.71,.8,2.4,3.9,5.5]){const a=[h.p.x,h.p.z];__g.cyaw=c;ky('KeyW',1);for(let i=0;i<14;i++){__g.cyaw=c;__g.step(.033)}ky('Space',1);sp(3);ky('Space',0);for(let i=0;i<14;i++){__g.cyaw=c;__g.step(.033)}ky('KeyW',0);m=Math.max(m,Math.hypot(h.p.x-p[0],h.p.z-p[1]));if(m>5)break}return m};
    const SO=window.SO_t=window.SO_t||[...new Set([...GR.values()].flat())].filter(s=>!s.cap&&!s.rf&&!s.ramp&&s.y0>1&&s.y0<20&&s.y1>s.y0&&Math.min(s.hx,s.hz)>.5&&s.x>-345&&s.x<318&&s.z>-550&&s.z<1150);const out=[];let t=0,k=0;while(t<N&&k++<N*2500){const s=SO[rn()*SO.length|0],u=(rn()*2-1)*s.hx,v=(rn()*2-1)*s.hz,x=s.x+u*s.c+v*s.s,z=s.z-u*s.s+v*s.c,g=gnd(x,z,s.y0-1,.1,.1);if(!(g>-8)||s.y0-g>4.6||s.y0-g<1||wall(x,z,g+.1,.25))continue;t++;if(X.veh)X.getOut();if(X.test().me!==who)X.beP(who);X.setS(.34);h.p.set(x,g+.05,z);h.v.set(0,0,0);sp(6);const a=[h.p.x,h.p.y,h.p.z].map(v=>+v.toFixed(1));const tm=Math.hypot(a[0]-x,a[2]-z);X.setS(1);sp(50);const b=[h.p.x,h.p.y,h.p.z].map(v=>+v.toFixed(1));const w=wall(h.p.x,h.p.z,h.p.y+.2,.35);const m=go();if(m<2||Math.abs(b[1]-a[1])>6||Math.hypot(b[0]-a[0],b[2]-a[2])>7)out.push((m<2?'STUCK':'MOVED')+' '+a+' -> '+b+' go '+m.toFixed(1)+(w?' in wall':''))}return[t,out]}""",[who,i+int(os.environ.get('SEED','1'))*100,n])
    print(who,r[0],'tries',len(r[1]),'bad',*[('\n   '+x) for x in r[1][:14]],flush=True)
