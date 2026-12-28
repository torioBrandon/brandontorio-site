# every game in HD and back: no errors, no GL complaints
import os,json
E=pg.evaluate
E("()=>{window.TD=(n,d=.033)=>{for(let i=0;i<n;i++){__g.step(d);const c=__g.LX&&__g.LX.cam;if(typeof c==='function')c(d)}}}")
for lv in json.loads(os.environ['IDS']):
    try:
        r=E("l=>{const g=__g;g.HDset(0);g.startLv(l);TD(5);g.WATCH.start(l);TD(150);g.HDset(1);for(let i=0;i<4;i++){TD(4);g.draw(.6)}const e=g.R.getContext().getError();const on=!!g.HDM;g.HDset(0);g.draw(.03);return [on,e,g.R.getContext().getError()]}",lv); print(lv,r,flush=True)
    except Exception as e: print(lv,'EXC',str(e)[:300],flush=True)
