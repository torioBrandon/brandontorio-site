import os,json,time
E=pg.evaluate
for lv in [int(x) for x in os.environ['IDS'].split(',')]:
    E("i=>{__g.startLv(i);for(let k=0;k<20;k++)__g.step(.033);__g.WATCH.start(i)}",lv); t0=time.time(); last='';log=[]
    while time.time()-t0<int(os.environ.get('MAX','120')):
        s=E("()=>{for(let k=0;k<240;k++)__g.step(.033);const X=__g.LX,t=X&&X.test?X.test():{};return JSON.stringify([t.ph,t.dn&&(t.dn.length||t.dn),__g.mode,X&&!!X.endE,X&&X.fin])}")
        if s!=last: log.append((round(time.time()-t0),s)); last=s
        if '"end"' in s or ',true' in s: break
    print(lv,len(log),log[:3],log[-6:],flush=True)
