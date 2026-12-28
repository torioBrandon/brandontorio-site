import os,json,time
E=pg.evaluate
ids=json.loads(os.environ['IDS'])
E("()=>{window.TD=(n,d=.033)=>{for(let i=0;i<n;i++){__g.step(d);const c=__g.LX&&__g.LX.cam;if(typeof c==='function')c(d)}}}")
n=0
for lv in ids:
    try: E("l=>{__g.HDset(0);__g.startLv(l);TD(5);__g.WATCH.start(l);TD(%s)}"%os.environ.get('T','420'),lv)
    except Exception as e: print(lv,'EXC',str(e)[:200])
    E("()=>{__g.HDset(1);for(let i=0;i<3;i++)__g.draw(.45)}"); pg.wait_for_timeout(100); pg.screenshot(path=f'f{n}.png'); n+=1
os.system(f'python3 tests/tilehd.py {n} 3')
