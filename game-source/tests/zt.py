import os
E=pg.evaluate
E("()=>{window.TD=(n,d=.033)=>{const R=__g.R,o=R.render;R.render=()=>{};for(let i=0;i<n;i++){__g.step(d);__g.draw(d)}R.render=o};window.clr=()=>document.querySelectorAll('.evx').forEach(b=>b.click());window.TS_=()=>JSON.stringify(__g.LX.test());__g.startLv(26);__g.inp.bot=1;TD(150);clr();TD(4)}")
if os.environ.get('W'):
    pg.set_viewport_size({'width':int(os.environ['W']),'height':int(os.environ['HH'])});E("()=>{document.body.classList.add('touch')}");pg.wait_for_timeout(300)
n=0
def sh(js,w=150):
    global n
    r=E("()=>{%s;__g.draw(.01);return TS_().slice(0,900)}"%js);pg.wait_for_timeout(w);pg.screenshot(path=f'f{n}.png');print(n,r[:60],r[r.find('"zo"'):r.find('"zo"')+260]);n+=1
exec(open(os.environ['T']).read())
os.system(f'python3 tilehd.py {n} {os.environ.get("C","3")}')
