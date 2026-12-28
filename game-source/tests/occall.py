import os,json
E=pg.evaluate
try: pg.add_script_tag(path='nanny.js')
except Exception: pass
O=open('occ.js').read()
for n,box,y in json.loads(os.environ['L']):
    E("n=>{const g=__g;g.startLv(n);g.WATCH.start(n);for(let i=0;i<420;i++)g.step(.033);g.WATCH.off();for(let i=0;i<10;i++){g.step(.033);while(g.Q)g.nextLine()}g.inp.bot=1;g.draw(.033)}",n)
    r=E(O,{'n':n,'home':n in(1,5),'ys':[y],'box':box,'rel':False}); json.dump(r,open(f'occ_{n}.json','w'))
    for L in r:
        print('---',n,'open:',len(L['out']),'ghost:',[(g['n'],g['x'],g['z']) for g in L['gh']][:8])
        for c in L['out'][:int(os.environ.get('SH','25'))]:
            if c['n']>=2 and c['lf']<=.5: print(' ',c['n'],'x',c['x'],'z',c['z'],'h',c['h'],c['c'],c['s'][:14],end=' |')
        print(flush=True)
