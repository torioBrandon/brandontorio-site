# walk, and drive, over the place where the world joins up with itself. WHO= 
import os
E=pg.evaluate
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
print(E("()=>[WXA,WXB,WZA,WZB]"))
for who in os.environ['WHO'].split(','):
    r=E("""who=>{const X=LX,h=__g.h,o=[];X.beP(who);let n=0;const WL=WXB-WXA,ZL=WZB-WZA;for(let t=0;t<120;t++){const ax=t%2,sg=t%4<2?1:-1,f=Math.random();let x,z;if(ax){x=(sg>0?WXB-9:WXA+9);z=WZA+20+f*(ZL-40)}else{z=(sg>0?WZB-9:WZA+9);x=WXA+20+f*(WL-40)}const y=gnd(x,z,6,6,.3);if(wall(x,z,y+.2,1))continue;h.p.set(x,y+.1,z);h.v.set(0,0,0);const c=ax?sg*1.571:sg>0?0:3.14159;for(let i=0;i<4;i++)__g.step(.033);ky('KeyW',1);let d=0,px=h.p.x,pz=h.p.z,mj=0,cj=0,pd=0,st=0;for(let i=0;i<60;i++){__g.cyaw=c;__g.step(.033);X.cam(.033);let ex=h.p.x-px,ez=h.p.z-pz;if(Math.abs(ex)>WL/2)ex-=Math.sign(ex)*WL;if(Math.abs(ez)>ZL/2)ez-=Math.sign(ez)*ZL;const m=Math.hypot(ex,ez);d+=m;if(m<.05&&i>5)st++;if(m>4)mj=m;const cd=cam.position.distanceTo(h.p);if(i>3&&Math.abs(cd-pd)>9)cj=Math.abs(cd-pd);pd=cd;px=h.p.x;pz=h.p.z}ky('KeyW',0);n++;if(st>10){const w=wall(h.p.x+Math.sin(c)*1.2,h.p.z+Math.cos(c)*1.2,h.p.y+.3,.4);o.push((w?'bump ':'STOP ')+[h.p.x,h.p.y,h.p.z].map(v=>v.toFixed(0))+' from '+[x,z].map(v=>v.toFixed(0)))}if(mj)o.push('JUMP '+mj.toFixed(0)+' at '+[h.p.x,h.p.z].map(v=>v.toFixed(0)));if(cj)o.push('CAM '+cj.toFixed(0)+' '+[h.p.x,h.p.z].map(v=>v.toFixed(0)))}return[n,o,X.bxL]}""",who)
    print(who,r[0],r[2],*['\n  '+x for x in r[1][:20]])
