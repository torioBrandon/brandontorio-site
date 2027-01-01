# open everything that opens, in every story; Escape has to close it and give you back your feet, and so does a tap beside it
import os
VP=os.environ.get('VP','desk')
pg.set_viewport_size({'width':390,'height':780} if VP=='phone' else {'width':1000,'height':640});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
if VP=='phone':E("()=>document.body.classList.add('touch')")
st=lambda n=20:E("n=>{for(let i=0;i<n;i++)__g.step(.033);__g.draw(.016)}",n)
S="()=>{const X=__g.LX;return [__g.mode,X&&X.lock?1:0,busy?1:0,topX()?(topX().getAttribute('aria-label')||topX().textContent):null,document.getElementById('bX').hidden?'':document.getElementById('bX').textContent]}"
def go(n,pre=None):
    E("([n,pre])=>{if(document.getElementById('menu').classList.contains('on'))document.querySelector('#card .mb.y').click();document.querySelectorAll('.pkw').forEach(p=>p.out?p.out():p.remove());document.getElementById('title').style.display='none';if(pre)__g.HP_.k=pre;__g.startLv(n)}",[n,pre]);pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);pg.wait_for_timeout(300);st(90)
def t(name,js,tap=True):
    for how in(['Esc','tap'] if tap else ['Esc']):
        try:
            a0=E(S);E(js);pg.wait_for_timeout(120);st(12);a=E(S)
            if how=='Esc':pg.keyboard.press('Escape')
            else:pg.mouse.click(3,pg.viewport_size['height']//2)
            pg.wait_for_timeout(120);st(12);b=E(S)
            ok=(b[0]=='play' and not b[3] and b[1]==a0[1] and b[2]==a0[2])
            print(' ','ok  ' if ok else 'LOOK',name,how,'before',a0,'open',a,'after',b,er[:2] if er else '');er.clear()
            if b[0]=='menu':E("()=>document.querySelector('#card .mb.y').click()")
            for _ in range(4):
                if E(S)[3]:E("()=>topX().click()");st(5)
        except Exception as x:print('  FAIL',name,str(x)[:200])
exec(open(os.environ['T']).read())
