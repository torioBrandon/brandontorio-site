# East Village: the game plays itself, day after day, every activity to its real end. after each: can you walk, are you whole, is anything left on screen. all the time: is anybody inside a wall. K= SKIP=
import json,os
E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
if os.environ.get('VP'):pg.set_viewport_size({'width':390,'height':700});E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("""()=>{__g.R.render=()=>{};document.getElementById('title').style.display='none';__g.startLv(26);__g.WATCH.start(26);window.pv='';window.DN={};window.IW=new Map();window.lastDn=0;window.phT=0;window.lp='';window.LONG={}}""")
tot={}
for k in range(int(os.environ.get('K','40'))):
    r=E("""()=>{const g=__g,o=[],h=g.h;const X0=LX;for(let i=0;i<900;i++){g.step(.033);const X=g.LX;if(!X||!X.test)return{end:'left the level '+g.mode,o};if(typeof X.cam==='function')X.cam(.033);const t=X.test();
      if(t.ph!==lp){if(lp==='cine'&&t.ph==='walk')window.chk=i+4;if(phT>1500&&lp!=='walk')LONG[lp]=Math.max(LONG[lp]||0,phT);lp=t.ph;phT=0}else if(++phT===3600)o.push('same thing for two minutes: '+t.ph+' '+t.tgt+' zone '+t.zo+' at '+h.p.toArray().map(v=>v|0));
      for(const k of t.t)if(!DN[k]){DN[k]=1}
      if(i%30===0){window.NP=window.NP||0;const P=[];for(const k in X.sim.FRD){const a=X.sim.FRD[k];if(a.p&&a.c&&a.c.r&&a.c.r.visible)P.push([k,a.p,a])}for(const q of X.PE||[])if(q.p&&q.m&&q.m.visible!==false)P.push(['passer-by',q.p,q]);for(const[n,p,a]of P){if(Math.hypot(p.x-h.p.x,p.z-h.p.z)>90||p.y>h.p.y+12)continue;NP++;const v=p.clone?p.clone():new T.Vector3(p.x,p.y,p.z),d=X.sim.slv(v),s=Math.max(typeof d==='number'?d:0,Math.hypot(v.x-p.x,v.z-p.z));const e=IW.get(a)||{n:0};if(s>.45){e.n++;if(e.n===3)o.push('IN SOMETHING '+n+' '+[p.x,p.y,p.z].map(v=>v.toFixed(1))+' by '+s.toFixed(1)+' md '+a.md+' st '+a.st+' sit '+(a.sit||a.o&&JSON.stringify(a.o).slice(0,60))+' while '+t.ph+' zone '+t.zo)}else e.n=0;IW.set(a,e)}}
      if(window.chk&&i===chk){chk=0;const b=[];if(t.ph==='walk'){if(C.r&&!C.r.visible)b.push('invisible');if(Math.abs(C.b.rotation.x)+Math.abs(C.b.rotation.z)>.7)b.push('tilted');if(h.p.y<-7)b.push('under');const v=h.p.clone();X.sim.slv(v);if(Math.hypot(v.x-h.p.x,v.z-h.p.z)>.5)b.push('inside something by '+Math.hypot(v.x-h.p.x,v.z-h.p.z).toFixed(1));const br=document.getElementById('bar');if(br&&br.offsetWidth&&br.textContent.trim())b.push('bar '+br.textContent.trim())}if(b.length)o.push('AFTER '+t.t[t.t.length-1]+' '+b.join()+' at '+h.p.toArray().map(v=>v.toFixed(1)))}
      const s=t.t.join('+');if(s!==pv){pv=s;o.push('- done: '+s)}}return{o,dn:Object.keys(DN)}}""")
    for l in r['o']:print(k*30,l,flush=True)
    if er:print(er[:2]);er.clear()
    if r.get('end'):print(r['end']);break
print('all done at least once:',len(r.get('dn',[])),r.get('dn'),E("()=>JSON.stringify(LONG)+' people looked at '+NP"))
