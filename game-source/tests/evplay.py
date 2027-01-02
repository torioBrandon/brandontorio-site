# East Village: do things in a random order, press anything, stop at a random moment any way there is, and see whether you can still play. SEED= N= VP= HD=
import os
E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(26)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("""sd=>{__g.R.render=()=>{};window.qs=sd*7919+3;window.rn_=()=>(qs=(qs*16807)%2147483647)/2147483647;window.st_=n=>{for(let i=0;i<n;i++){__g.step(.033);LX.cam&&LX.cam(.033)}};window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c==='Escape'?'Escape':c}));
const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>8&&r.height>8&&c.visibility!=='hidden'&&+c.opacity>.1&&c.display!=='none'};
window.bts_=()=>[...document.querySelectorAll('button,.pkw [role=button],[onclick]')].filter(b=>vis(b)&&!/bM|menu|hud/i.test(b.id)&&!/^(Menu|Shelf|Back to the shelf|Settings|Quit)/i.test(b.textContent.trim())&&b.getBoundingClientRect().top<innerHeight);
window.Kz=['KeyW','KeyA','KeyS','KeyD','Space','KeyF','KeyE'];
window.fzz_=n=>{const s=new Set([LX.test().ph]);for(let i=0;i<n;i++){if(rn_()<.25){const k=Kz[rn_()*7|0];ky(k,1);st_(1+rn_()*8|0);ky(k,0)}else if(rn_()<.12){const b=bts_().filter(b=>b.id!=='bX');if(b.length){const q=b[rn_()*b.length|0];q.click()}}st_(2);if(__g.Q)__g.nextLine();if(__g.mode!=='play'||LV!==26)break;s.add(LX.test().ph)}for(const k of Kz)ky(k,0);return[...s]};
window.fre_=()=>{/* get back to walking however the game says */let n=0;const log=[];while(n++<14){if(__g.mode!=='play')return['mode '+__g.mode];const t=LX.test();if(/^(cine|go|train)$/.test(t.ph)||t.ph==='walk'&&LX.lock){let j=0;while(j++<1500&&(/^(cine|go|train)$/.test(LX.test().ph)||LX.lock&&LX.test().ph==='walk')){if(__g.Q)__g.nextLine();st_(1)}if(j>1490)return['a scene that does not end '+t.ph+' '+LX.lock];continue}if(t.ph==='walk'&&!LX.lock&&!busy&&!__g.Q)return 0;if(__g.Q){for(let i=0;i<40&&__g.Q;i++){__g.nextLine();st_(3)}continue}const b=document.getElementById('bX');const p=document.querySelector('.pkw');if(b&&!b.hidden&&vis(b)){log.push(t.ph+':'+b.textContent.trim());b.click()}else if(LX.quit&&LX.quit()){log.push(t.ph+': quit() but no button');LX.quit()[1]()}else{ky('Escape',1);ky('Escape',0);log.push(t.ph+': Esc')}st_(50)}return log}}""",int(os.environ.get('SEED','1')))
N=int(os.environ.get('N','40'));seen={}
ks=E("()=>Object.keys(LX.SPOT)");print(ks)
for i in range(N):
    try:r=E("""()=>{const X=LX,h=__g.h;let t=X.test();const o=[];const fr=fre_();if(fr)return{bad:['not free at start',JSON.stringify(fr),t.ph,'lock',X.lock,'busy',busy]};t=X.test();const ks=Object.keys(X.SPOT);const k=ks[rn_()*ks.length|0];if(rn_()<.15)X.sim.beF?0:0;
    const nm0=t.zo;const g={vital:'toLES',beach:'rkIn',bath:'bhIn',track:'tkIn'}[k];
    if(t.zo==='H'){X.sim.aptOut();st_(20)}else if(t.zo){const q=X.quit&&X.quit();q&&q[1]();st_(200);fre_()}
    let p;if(g&&rn_()<.7){X.sim[g]();st_(260);fre_();p=X.sim.wayTo(k)}else p=X.sim.wayTo(k);
    p=p.slice();if(k==='mogador')p[1]+=2.6;h.p.set(p[0],gnd(p[0],p[1],h.p.y+3,3,.4)+.1,p[1]);h.v.set(0,0,0);st_(12);let u=X.use();if(!u&&/^(game|musubi|sell|dinner|dance|track|lovers|jazz|dog|lucky|key)$/.test(k))for(let a=0;a<12&&!u;a++){h.p.set(p[0]+Math.sin(a)*(2+a*.5),h.p.y,p[1]+Math.cos(a)*(2+a*.5));st_(2);u=X.use()}const lb=u?u[0]:'nothing';ky('KeyE',1);st_(2);ky('KeyE',0);st_(6);const s=fzz_(10+rn_()*260|0);if(rn_()<.45&&LX.test().ph==='walk'){/* something gets finished right now, whatever you are in the middle of */const q=ks[rn_()*ks.length|0];X.sim.got(q);s.push('GOT '+q);st_(rn_()*30|0);if(rn_()<.5)s.push(...fzz_(20))}
    const ph=X.test?LX.test().ph:'?',zo=LX.test().zo;if(__g.mode!=='play'||LV!==26){const m=[__g.mode,LV];__g.startLv(26);st_(60);return{k,lb,s,ph,bad:['left the level',...m]}}
    const f=fre_(),bad=[];if(f)bad.push('cannot stop',JSON.stringify(f));st_(20);
    const b=h.p.clone();let m=0;for(let d=0;d<8&&m<2;d++){ky('KeyW',1);for(let i=0;i<14;i++){__g.cyaw=d*.785;st_(1)}ky('KeyW',0);m=Math.max(m,Math.hypot(h.p.x-b.x,h.p.z-b.z))}
    if(m<1.5&&LX.test().ph==='walk')bad.push('cannot walk '+m.toFixed(1)+' at '+b.toArray().map(v=>v.toFixed(1)));if(C.b&&C.b.rotation&&Math.abs(C.b.rotation.x)+Math.abs(C.b.rotation.z)>.7)bad.push('body tilted '+C.b.rotation.x.toFixed(1)+' '+C.b.rotation.z.toFixed(1));if(C.r&&Math.abs(C.r.rotation.x)+Math.abs(C.r.rotation.z)>.5)bad.push('lying '+[C.r.rotation.x,C.r.rotation.z].map(v=>v.toFixed(1)));if(C.r&&!C.r.visible)bad.push('hidden');if(h.p.y<-7)bad.push('under '+h.p.y.toFixed(1));const w=wall(h.p.x,h.p.z,h.p.y+.2,.3);if(w)bad.push('in wall '+h.p.toArray().map(v=>v.toFixed(1)));
    const pk_=[...document.querySelectorAll('.pkw')].length;if(pk_)bad.push('a card is still open');const br=document.getElementById('bar');if(br&&br.offsetWidth&&br.textContent.trim())bad.push('bar left: '+br.textContent.trim());
    return{k,lb,s:s.join('>'),ph,zo,n:LX.test().n,bad}}""")
    except Exception as x:print(i,'FAIL',str(x)[:400]);break
    for q in r.get('s','').split('>') if isinstance(r.get('s'),str) else []:seen[q]=seen.get(q,0)+1
    if r['bad'] or er or os.environ.get('ALL'):print(i,r,er[:3],flush=True);er.clear()
print('phases',seen)
