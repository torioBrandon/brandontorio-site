# the picker, in every story that has one: at the start, from the menu, closing it, and being somebody else
import base64,io,os
from PIL import Image,ImageDraw
VP=os.environ.get('VP','desk');W,H=(390,780) if VP=='phone' else (900,560)
pg.set_viewport_size({'width':W,'height':H});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
if VP=='phone':E("()=>document.body.classList.add('touch')")
ims=[];shot=lambda t:ims.append((t,pg.screenshot(type='jpeg',quality=75)))
st=lambda n=30:E("n=>{for(let i=0;i<n;i++){__g.step(.033);if(i%6==5)__g.draw(.2)}__g.draw(.016)}",n)
WANT={1:'claw',3:'claw',12:'claw',13:'claw',2:'claw',24:'acl',15:'acl',4:None,10:None,30:'acl',32:None,26:'dia',16:None}
LL=[int(x) for x in os.environ.get('L','').split(',') if x] or list(WANT)
E("()=>{document.getElementById('title').style.display='none'}")
for n in LL:
  try:
    E("n=>{document.querySelectorAll('.pkw').forEach(p=>p.remove());if(__g.mode==='menu')document.querySelector('#card .mb.y').click();__g.SV.hero='wither';__g.startLv(n)}",n);pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);pg.wait_for_timeout(300);st(40);pg.wait_for_timeout(200);st(40)
    p=E("()=>{const p=document.querySelector('.pkw');return p&&[p.querySelector('h2').textContent,[...p.querySelectorAll('.pkb')].map(b=>b.textContent+(b.querySelector('img')?'':' NOPIC'))]}")
    if p:
        shot('%d start'%n);pg.keyboard.press('Escape');pg.wait_for_timeout(120);a=E("()=>[__g.mode,!!document.querySelector('.pkw')]");shot('%d start+Esc'%n);pg.keyboard.press('Escape');pg.wait_for_timeout(120);b=E("()=>[__g.mode,!!document.querySelector('.pkw')]");print(n,'start',p,'Esc',a,'Esc',b)
        pg.locator('.pkw .pkb').nth(1).click();st(60)
    for c in range(6):
        pg.keyboard.press('Escape');pg.wait_for_timeout(100)
        if E("()=>__g.mode")=='menu':break
        st(50)
    k=pg.locator('#card button',has_text='Be somebody else')
    print(n,'menu button',k.count(),'hk',E("()=>__g.hk"),'taps to menu',c+1)
    if k.count() and n!=16:
        k.click();pg.wait_for_timeout(150);shot('%d change'%n);q=E("()=>{const p=document.querySelector('.pkw');return p&&[[...p.querySelectorAll('.pkb')].map(b=>b.textContent+(b.querySelector('img')?'':' NOPIC')+(b.classList.contains('on')?' *':'')),getComputedStyle(p).visibility]}");print('   ',q)
        pg.keyboard.press('Escape');pg.wait_for_timeout(100);m1=E("()=>[__g.mode,!!document.querySelector('.pkw'),document.getElementById('menu').classList.contains('on')]")
        pg.locator('#card button',has_text='Be somebody else').click();pg.wait_for_timeout(100);w=WANT[n]
        b=pg.locator('.pkw .pkb:not(.on)') if not w else pg.locator('.pkw .pkb[data-w="%s"]'%('mcl' if n==30 else w))
        nm=b.first.text_content();b.first.click();pg.wait_for_timeout(300);st(60);pg.wait_for_timeout(100);st(30);shot('%d as %s'%(n,nm));print('    Esc from picker',m1,'picked',nm,'->',E("()=>[__g.hk,__g.mode,!!document.querySelector('.pkw'),document.body.className]"))
    if er:print('   ERR',er);er.clear()
  except Exception as x:print(n,'FAIL',str(x)[:300]);er.clear()
w,h=(195,390) if VP=='phone' else (450,280);C=8 if VP=='phone' else 4
O=Image.new('RGB',(w*C,h*((len(ims)+C-1)//C)))
for i,(t,b) in enumerate(ims):
    m=Image.open(io.BytesIO(b)).convert('RGB').resize((w,h));d=ImageDraw.Draw(m);d.rectangle((0,0,110,14),fill=(0,0,0));d.text((3,1),t,fill=(255,255,0));O.paste(m,(i%C*w,i//C*h))
O.save('/tmp/who_%s.jpg'%VP,quality=82)
