import os
E=pg.evaluate
E("()=>{__g.startLv(26);__g.WATCH.start(26);for(let i=0;i<20;i++)__g.step(.033);window.pv='';const s=__g.LX.sim;s.st.dn=(%s);s.st.plan=(%s);s.toST()}"%(os.environ['DN'],os.environ['PL']))
for k in range(int(os.environ.get('K','8'))):
    r=E("""()=>{const g=__g,o=[];for(let i=0;i<900;i++){g.step(.033);const c=g.LX&&g.LX.cam;if(typeof c==='function')c(.033);const t=g.LX&&g.LX.test&&g.LX.test();if(!t)return['no LX',o];const s=[t.ph,t.zo,t.n,t.t.join('+'),t.tgt,t.surf&&t.surf.s,t.au&&'r'+t.au.r,t.plg].join(' ');if(i%225===0)o.push('.'+g.h.p.toArray().map(v=>v|0).join(','));if(s!==pv){pv=s;o.push(s+' @'+g.h.p.toArray().map(v=>v|0).join(','))}}return o}""")
    print(k*30,'s',*r[-26:],sep='\n   ',flush=True)
