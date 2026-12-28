# regular / HD frames of a few spots. env SPOTS json: [[lv, js], ...]
import os,json,time
E=pg.evaluate
pg.set_viewport_size({'width':int(os.environ.get('W',1200)),'height':int(os.environ.get('HH',760))})
E("()=>{window.__run='abr';window.TD=(n,d=.033)=>{for(let i=0;i<n;i++){__g.step(d);const c=__g.LX&&__g.LX.cam;if(typeof c==='function')c(d)}}}")
n=0;both=int(os.environ.get('BOTH','0'))
for lv,js in json.loads(os.environ['SPOTS']):
    E("([l,js])=>{__g.HDset(0);if(l>=0)__g.startLv(l);TD(30);(new Function(js))()}",[lv,js])
    for hq in([0,1] if both else [1]):
        t=time.time();E("q=>{__g.HDset(q);for(let i=0;i<3;i++)__g.draw(.45)}",hq); pg.wait_for_timeout(150); pg.screenshot(path=f'f{n}.png'); n+=1; print(lv,hq,round(time.time()-t,1))
os.system(f'python3 tests/tilehd.py {n} 2')
