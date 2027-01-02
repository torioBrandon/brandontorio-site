# the Fire Hydrant of Chaos: leave it at every kind of moment, by every way out, and see whether the menu, the shelf or the next game are any different. VP=phone PART=i/n
import os,base64,io
from PIL import Image
import numpy as np
E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
VP=os.environ.get('VP');pg.set_viewport_size({'width':390,'height':700} if VP else {'width':700,'height':420})
if VP:E("()=>document.body.classList.add('touch')")
src=open('leak.py').read();a=src.index('E("""()=>{document');b=src.index('""")',a)+4;exec(src[a:b].replace('const s=cv.style;','const s=getComputedStyle(cv);'))
E("""()=>{window.BTq=t=>[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.innerText.trim().startsWith(t));window.goL=n=>{if(SHF.on){SHF.set(n,1);document.getElementById('sfG').click()}else __g.startLv(n)};window.stp=n=>{__g.R.render=NR;for(let i=0;i<n;i++)__g.step(.033);__g.R.render=R0}}""")
im=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((200,120))).astype(int)
def pic():return im(E("()=>{fz(4);__g.draw(.016);return cv.toDataURL('image/jpeg',.9)}"))
def lv1():
    E("()=>goL(1)");pg.wait_for_function("()=>!SHF.on&&LV===1",timeout=30000);E("()=>stp(60)");s=E("()=>sgn()");return s,pic()
def shelf():E("()=>{stp(3);const b=document.getElementById('bM');b.click();stp(3)}");m=E("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.innerText.trim()).join('|')");E("()=>{BTq('Pick another game').click();fz(60)}");return m,E("()=>sgn()"),pic(),E("()=>mode")
def cl(k,v):return ','.join(x for x in v.split(',') if x!='banon') if k=='cls' and v else v
def dif(a,b,sh=0):return {k:(a.get(k),b.get(k)) for k in set(a)|set(b) if cl(k,a.get(k))!=cl(k,b.get(k)) and k not in('gl','sunI','hemiI','bf' if sh else '-','fog' if sh else '-')}
E("()=>__g.startLv(1)");lv1();E("()=>goL(11)");pg.wait_for_function("()=>__g.mode==='play'&&LV===11&&!SHF.on&&LX&&LX.test",timeout=60000);E("()=>stp(110)");M0,S0,P0,_=shelf();L0,Q0=lv1();E("()=>stp(330)");L1=E("()=>sgn()")
go="()=>goL(11)"
T=[('at the title','()=>{}'),('2 s in','()=>stp(60)')]
for n in['DUCKS','PIANOS','TORNADO','MOON','MORE OF ME','PINBALL','UPSIDE DOWN']:
    for w in(8,50):T.append((n+' +%d'%w,"()=>{stp(90);LX.ev('%s');stp(%d)}"%(n,w)))
T+=[('everything at once',"()=>{stp(90);const e=LX.ev;for(const n of['DUCKS','TORNADO','MOON','MORE OF ME','PINBALL','UPSIDE DOWN'])e(n);stp(20)}"),
 ('wrong colors',"()=>{stp(90);LX.ang=5;LX.hue=1;stp(4)}"),('flood',"()=>{stp(90);LX.fl=9;LX.fr=10;LX.fx=0;LX.fz=0;stp(30)}"),('wind',"()=>{stp(90);LX.wnd=5;LX.wa=1;stp(20)}"),('clock stopped',"()=>{stp(90);LX.frz=5;stp(20)}"),
 ('throwing',"()=>{stp(90);key('KeyW',1);stp(90);key('ShiftLeft',1);stp(4)}"),('holding keys in the air',"()=>{stp(90);key('KeyW',1);key('KeyF',1);key('Space',1);stp(8)}"),('big',"()=>{stp(90);LX.add(9000);stp(60)}"),
 ('last second',"()=>{stp(90);LX.clk_(.3);stp(5)}"),('time is up',"()=>{stp(90);LX.clk_(.1);stp(12)}"),('time is up, later',"()=>{stp(90);LX.clk_(.1);stp(150)}"),('time is up, upside down',"()=>{stp(90);const e=LX.ev;e('UPSIDE DOWN');e('PINBALL');stp(20);LX.clk_(.05);stp(10)}"),
 ('try again',"()=>{stp(90);LX.clk_(.1);stp(150);const u=LX.use();u&&u[1]();stp(3)}")]
for k in(2,15,40,70,100,130,160,190,220,250,280,320,400):T.append(('winning +%d'%k,"()=>{stp(90);LX.add(99999);stp(%d)}"%k))
T.append(('winning while upside down',"()=>{stp(90);LX.ev('UPSIDE DOWN');stp(10);LX.add(99999);stp(60)}"))
T.append(('play again after winning',"()=>{stp(90);LX.add(99999);stp(420);const u=LX.use();u&&u[1]();stp(3)}"))
i,n=map(int,os.environ.get('PART','0/1').split('/'));bad=0;cnt=0
if os.environ.get('ONLY'):T=[t for t in T if any(t[0].startswith(o) for o in os.environ['ONLY'].split(','))]
for nm,js in T[i::n]:
    for way in os.environ.get('WAYS','menu,start over,back in,straight').split(','):
        B=[];er.clear();cnt+=1
        try:
            E(go);pg.wait_for_function("()=>__g.mode==='play'&&LV===11&&!SHF.on&&LX&&LX.test",timeout=60000);E(js);ph=E("()=>LX.test().ph+' '+LX.test().ch")
            if way=='start over':
                E("()=>{document.getElementById('bM').click();stp(2);BTq('Start over').click()}");E("()=>{stp(1)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=30000);E("()=>stp(100)");t=E("()=>[LX.test().ph,LX.test().ch,cv.style.filter,+cam.rotation.z.toFixed(2)]")
                if t[0]!='go' or t[1]>3 or t[2]:B.append(('start over',t))
            if way!='straight':
                m,s,p,md=shelf();d=float(abs(p-P0).mean());q=dif(S0,s)
                if not all(w in m for w in('Keep playing','Pick another game','Start over','Music','Sound')):B.append(('menu',m))
                if q:B.append(('shelf',q))
                if d>6:B.append(('shelf picture',round(d,1)))
                if md!='shelf':B.append(('mode',md))
            if way=='back in':
                E(go);pg.wait_for_function("()=>__g.mode==='play'&&LV===11&&!SHF.on",timeout=30000);E("()=>stp(100)");t=E("()=>[LX.test().ph,LX.test().ch,cv.style.filter,getComputedStyle(document.getElementById('bF')).display]")
                if t[0]!='go' or t[1]>3 or t[2]:B.append(('back in',t))
                shelf()
            E("()=>{for(const k of['KeyW','KeyF','Space','ShiftLeft'])key(k,0)}")
            s,p=lv1();q=dif(L0,s);d=float(abs(p-Q0).mean())
            if q:B.append(('next game',q))
            if d>40:B.append(('next game picture',round(d,1)))
            E("()=>stp(330)");q=dif(L1,E("()=>sgn()"))
            if q:B.append(('10 s later',q))
        except Exception as e:B.append(('EXC',str(e)[:260]))
        if B or er:bad+=1;print('BAD',nm,'|',way,'|',ph if 'ph' in dir() else '',str(B)[:700],er[:2],flush=True)
E('()=>1');print('moments x ways',cnt,'bad',bad)
