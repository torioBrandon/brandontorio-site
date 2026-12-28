import json,os
E=pg.evaluate
E("()=>{__g.startLv(26);__g.WATCH.start(26);window.lg=[];window.pv=''}")
for k in range(int(os.environ.get('K','14'))):
    r=E("""()=>{const g=__g,o=[];for(let i=0;i<900;i++){g.step(.033);const c=g.LX&&g.LX.cam;if(typeof c==='function')c(.033);const t=g.LX&&g.LX.test&&g.LX.test();if(!t)return['no LX',o];const s=[t.ph,t.zo,t.n,t.t.join('+'),t.tgt,t.cl&&t.cl.k+t.cl.s+t.cl.r].join(' ');if(s!==pv){pv=s;o.push(s+' @'+g.h.p.toArray().map(v=>v|0).join(','))}}return o}""")
    print(k*30,'s',*r[-14:],sep='\n   ',flush=True)
