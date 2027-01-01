# the game plays itself as one person (WHO=claw / acl), and we write down every moment with no way out
import base64,io,os
from PIL import Image,ImageDraw
VP=os.environ.get('VP','desk');W,H=(390,780) if VP=='phone' else (900,560)
pg.set_viewport_size({'width':W,'height':H});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:220]))
if VP=='phone':E("()=>document.body.classList.add('touch')")
LL=[int(x) for x in os.environ['L'].split(',')];SEC=float(os.environ.get('SEC','40'))
PICK={2:'claw',24:'acl',15:'acl',4:'claw',30:'mcl',26:'acl',16:'acl'}
import time
E("""()=>{document.getElementById('title').style.display='none';window.RR=__g.R.render;
window.vis=e=>{if(!e||!e.isConnected)return 0;const r=e.getBoundingClientRect();return r.width>8&&r.height>8&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none'&&r.right>0&&r.left<innerWidth&&r.bottom>0&&r.top<innerHeight};
window.exits=()=>{const o=[];const b=document.getElementById('bX');if(!b.hidden&&vis(b))o.push('bX:'+b.textContent);for(const e of document.querySelectorAll('button'))if(e.id!=='bM'&&!/Take over/.test(e.textContent)&&!e.closest('#pad')&&!e.closest('#hud')&&vis(e))o.push(e.getAttribute('aria-label')||e.textContent.slice(0,20));if(vis(document.getElementById('say')))o.push('say');return o};
window.EVK=Object.keys(WHO).find(k=>WHO[k][0]==='Cristian'&&k!=='acl'&&k!=='claw'&&!/^m|^g|^s/.test(k))||'cri';window.LOG={};window.hold=0;window.look_=()=>{const X=__g.LX,L=(X&&X.lock)||busy,x=exits();if(L&&!x.length&&__g.mode==='play'){hold+=.33;const how=(document.getElementById('how')||{}).textContent||'',bn=document.getElementById('ban').textContent,k=(X&&X.ph||'')+'|'+how.slice(0,60)+'|'+bn.slice(0,50);if(hold>6){const q=LOG.hold=LOG.hold||{};q[k]=Math.max(q[k]||0,hold|0);return hold>6.3&&hold<6.7}}else hold=0;return 0}}""")
ims=[];shot=lambda t:ims.append((t,pg.screenshot(type='jpeg',quality=70)))
for n in LL:
  try:
    w=PICK.get(n)
    E("""([n,w])=>{if(document.getElementById('menu').classList.contains('on'))document.querySelector('#card .mb.y').click();__g.WATCH.off&&__g.WATCH.off();document.querySelectorAll('.pkw').forEach(p=>p.out?p.out():p.remove());__g.SV.hero='claw';LOG={};hold=0;if([1,3,12,13].includes(n))__g.hk;__g.startLv(n)}""",[n,w]);pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);pg.wait_for_timeout(400)
    if n in(1,3,12,13) and E("()=>__g.hk")!='claw':
        pg.keyboard.press('Escape');pg.locator('#card button',has_text='Be somebody else').click();pg.locator('.pkw [data-w=claw]').click();pg.wait_for_timeout(300)
    E("([n,w])=>{if(n===2||n===24)__g.HP_.k=w;__g.WATCH.start(n);if(n===16)__g.LX.beP(w||'claw');if(n===26)setTimeout(()=>{const q=__g.LX.who;q&&q.be(EVK)},50)}",[n,w]);pg.wait_for_timeout(300)
    if n==26:
        for z in range(20):
            if E("()=>{for(let i=0;i<10;i++)__g.step(.033);const q=__g.LX.who;if(__g.hk!==EVK&&q)q.be(EVK);return __g.hk===EVK}"):break
    seen={};t0=time.time();shots=0;hks=set();i=0
    while time.time()-t0<SEC:
        r=E("""w=>{let s=0;const mm=document.getElementById('menu');if(mm.classList.contains('on'))return[__g.hk,0,true,'menu',1];if(w){const b=document.querySelector('.pkw [data-w="'+w+'"]');if(b)b.click()}__g.R.render=()=>{};for(let i=0;i<30;i++){__g.step(.033);if(i%3===2)__g.draw(.1);if(i%10===9&&look_())s=1}__g.R.render=RR;__g.draw(.016);const h=__g.h;return[__g.hk,s,Number.isFinite(h.p.x+h.p.y+h.p.z),__g.mode,__g.LX?1:0]}""",w)
        hks.add(r[0]);i+=1
        if not r[2]:print(n,'NaN')
        if r[3]=='menu':print(n,'reached the end, at',i,'s');break
        if os.environ.get('ESC') and r[3]=='play':
            q=E("()=>{const b=document.getElementById('bX'),X=__g.LX,t=topX();return [b.hidden?'':b.textContent,t?(t.getAttribute('aria-label')||t.textContent):'',document.getElementById('how').textContent.slice(0,40),!!document.querySelector('.pkw')]}")
            kk=q[0]+'/'+q[1]+'/'+q[2];
            if (q[0] or q[1]) and not q[3] and seen.setdefault(kk,0)<2 and i%3==0:
                seen[kk]+=1;pg.keyboard.press('Escape');z=E("()=>{const o=()=>{const b=document.getElementById('bX'),t=topX(),X=__g.LX;return [__g.mode,b.hidden?'':b.textContent,t?(t.getAttribute('aria-label')||t.textContent):'',X&&X.lock?1:0,busy?1:0]};const a=o();__g.R.render=()=>{};for(let i=0;i<75;i++){__g.step(.033);if(i%3==2)__g.draw(.1)}__g.R.render=RR;return [a,o()]}")
                print('   Esc on',q[:3],'->',z[0],'2.5s later',z[1],'  <<< MENU' if z[0][0]=='menu' else '  <<< SAME' if (z[0][1]==q[0] and q[0] and not q[1]) else '',flush=True)
                if z[0][0]=='menu':E("()=>document.querySelector('#card .mb.y').click()")
        if r[1]:shot('%d HELD'%n)
        elif i%25==3 and shots<9:shots+=1;shot('%d @%ds'%(n,i))
    print(n,'played',i,'s as',hks,'held:',E("()=>LOG.hold||{}"),'ERR' if er else '',er[:3],flush=True);er.clear()
  except Exception as x:print(n,'FAIL',str(x)[:300],flush=True);er.clear()
w,h=(195,390) if VP=='phone' else (300,187);C=8 if VP=='phone' else 6
O=Image.new('RGB',(w*C,h*((len(ims)+C-1)//C)))
for i,(t,b) in enumerate(ims):
    m=Image.open(io.BytesIO(b)).convert('RGB').resize((w,h));d=ImageDraw.Draw(m);d.rectangle((0,0,80,13),fill=(0,0,0));d.text((3,1),t,fill=(255,90,90) if 'HELD' in t else (255,255,0));O.paste(m,(i%C*w,i//C*h))
O.save(os.environ.get('OUT','/tmp/cri.jpg'),quality=82)
