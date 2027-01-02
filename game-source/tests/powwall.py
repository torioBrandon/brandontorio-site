# use every power with your back, face and side against something: does it put you inside it, under it, or leave you somewhere silly. WHO= / part of all
import os
E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
E("hd=>{document.getElementById('title').style.display='none';if(hd)__g.SV.hq=1;__g.startLv(16)}",bool(os.environ.get('HD')));pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
A=[k for k in E("()=>Object.keys(LX.pw())") if not k.startswith('q_')];i,n=map(int,os.environ.get('PART','0/1').split('/'));A=os.environ['WHO'].split(',') if os.environ.get('WHO') else A[i::n]
for who in A:
    r=E("""who=>{const X=LX,h=__g.h,o=[],st=n=>{for(let i=0;i<n;i++){__g.step(.033);if(__g.mode==='play')X.cam(.033)}};let sd=who.length*977+who.charCodeAt(0);const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;const SO_=window.SOw=window.SOw||[...new Set([...GR.values()].flat())].filter(s=>!s.thru&&!s.cap&&!s.ramp&&s.y0<1&&s.y1>5&&Math.min(s.hx,s.hz)>.6);for(let t=0;t<9;t++){if(X.veh)X.getOut();if(X.test().me!==who)X.beP(who);let s,x,z,a,g;for(let k=0;k<40;k++){s=SO_[rn()*SO_.length|0];const ax=rn()<.5,sg=rn()<.5?1:-1,u=ax?sg*(s.hx+1.25):(rn()*2-1)*s.hx*.7,v=ax?(rn()*2-1)*s.hz*.7:sg*(s.hz+1.25);x=s.x+u*s.c+v*s.s;z=s.z-u*s.s+v*s.c;a=Math.atan2(s.x-x,s.z-z);g=gnd(x,z,1,2,.3);if(!wall(x,z,g,.8)&&g>-1)break;s=null}if(!s)continue;h.p.set(x,g+.05,z);h.v.set(0,0,0);h.yaw=__g.cyaw=a+(t%3)*1.571;st(6);__g.inp.sp=1;st(2);__g.inp.sp=0;if(t%2){ky('KeyW',1);st(30);ky('KeyW',0)}st(110);if(X.inG||X.rm)continue;const bad=[];if(h.p.y<-16)bad.push('under');if(!isFinite(h.p.x+h.p.y+h.p.z))bad.push('NaN');if(X.lock||__g.busy){st(260);if(X.lock||__g.busy)bad.push('locked')}if(h.gr&&!X.veh&&!(X.dig>0)&&wall(h.p.x,h.p.z,h.p.y,.45))bad.push('in a wall');if(bad.length)o.push(bad.join()+' at '+[h.p.x|0,h.p.y.toFixed(1),h.p.z|0]+' from '+[x|0,z|0])}return o}""",who)
    if r or er:print(who,r[:4],er[:2],flush=True)
    er.clear()
print('done',len(A))
