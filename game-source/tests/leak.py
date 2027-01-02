# play a story at random, leave in the middle of whatever is going on, and see whether anything stayed behind. LV=.. RUNS= ; WHO picks at random too
import os,json,base64,io
from PIL import Image
import numpy as np
pg.set_viewport_size({'width':700,'height':420});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:160]))
E("""()=>{document.getElementById('title').style.display='none';window.R0=__g.R.render;window.NR=()=>{};
window.sgn=()=>{const c=v=>v&&v.getHex?v.getHex().toString(16):v,q={};const s=cv.style;for(const k of['filter','transform','imageRendering','opacity','mixBlendMode','cursor'])q['cv.'+k]=s[k];q.fov=cam.fov;q.near=cam.near;q.far=cam.far;q.up=cam.up.toArray().join();q.zoom=cam.zoom;q.fog=[S.fog.near,S.fog.far].join();q.bnb=BNB[3];q.dome=dome.visible;q.sunI=+sun.intensity.toFixed(2);q.hemiI=+hemi.intensity.toFixed(2);q.over=!!S.overrideMaterial;q.R1=R1;q.HT=HT_;q.TL=TL_;q.cls=[...document.body.classList].filter(x=>!/^(touch|home|white|hw)$/.test(x)).sort().join();q.dom=[...document.body.children].filter(e=>{const g=getComputedStyle(e);return g.display!=='none'&&+g.opacity>.02&&g.position==='fixed'}).map(e=>e.id||e.className||e.style.cssText.slice(0,40)).sort().join('|');for(const k of['inv','down','slide','stomp','dash','tuck','cheer','dead'])if(h[k]>0.01)q['h.'+k]=h[k];q.par=h.p.x!==h.p.x;q.gl=S.children.length;q.cut=!!cut;q.busy=busy;q.calm=typeof CALM!=='undefined'?CALM:0;q.shm=R.shadowMap.enabled;q.exp=R.toneMappingExposure;q.auto=R.autoClear;q.C=C.r.visible&&C.r.scale.x;q.bf=document.getElementById('bF').style.display+document.getElementById('bS').style.display;q.hud=document.getElementById('hud').style.cssText;return q};
window.key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}));
window.wild=(n,sd)=>{let q=sd*7919+3;const r=()=>(q=(q*16807)%2147483647)/2147483647;const B=['KeyF','ShiftLeft','Space','KeyE','KeyW','KeyA','KeyD','KeyS','Enter'];const X0=LX;__g.R.render=NR;for(let i=0;i<n&&LX===X0&&mode!=='title'&&mode!=='shelf';i++){const a=r();if(a<.5){const k=B[r()*B.length|0];key(k,1);for(let j=0;j<(r()*10|0);j++)__g.step(.033);key(k,0)}else if(a<.62){const L=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!/Menu|Back|Full|shelf|Home|All games|Sound|HD|Watch|Quit|Leave|Start over|Erase/i.test(b.innerText)&&!b.closest('#menu')&&!b.closest('#shelf'));if(L.length)try{L[r()*L.length|0].click()}catch(e){}}else if(a<.7){const u=LX&&LX.use&&LX.use();if(u)try{u[1]()}catch(e){}}else if(a<.75&&LX&&LX.ev)try{LX.ev(['UPSIDE DOWN','WRONG COLORS','GIANT','MOON','TORNADO','PINBALL'][r()*6|0]);LX.add&&LX.add(30)}catch(e){}else if(a<.8){__g.cyaw=r()*6}else if(a<.84&&LX&&LX.who&&LX.who.L){try{const l=typeof LX.who.L==='function'?LX.who.L():LX.who.L;const k=l[r()*l.length|0];/* only now and then */if(r()<.25&&!document.querySelector('.pkw'))LX.who.be(k.k||k)}catch(e){}}if(Q)__g.nextLine();for(let j=0;j<4;j++)__g.step(.033)}__g.R.render=R0;if(LX&&LX.cam)try{__g.draw(.016)}catch(e){};for(const k of B)key(k,0)};
window.fz=n=>{for(let i=0;i<n;i++){__g.step(.033);__g.draw(.016)}}}""")
def shot():
    E("()=>fz(50)");return E("()=>{__g.draw(.016);return cv.toDataURL('image/jpeg',.9)}")
im=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((200,120))).astype(int)
E("()=>{__g.startLv(1)}");E("()=>fz(40)");S0=E("()=>sgn()");E("()=>{__g.SHF.open()}");B0=im(shot());E("()=>{document.getElementById('sfB').click();document.getElementById('sfB').click();__g.startLv(1);fz(40)}");S0=E("()=>sgn()");E("()=>{__g.SHF.open()}");shot();s0=E("()=>sgn()")
LV=[int(v) for v in os.environ.get('LV','0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,30,31,32,33,40').split(',')];n=0
def dif(a,b):return {k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k) and k!='gl'}
for l in LV:
    for run in range(int(os.environ.get('RUNS','3'))):
        bad=[]
        try:
            E("n=>{__g.startLv(n)}",l);pg.wait_for_function("n=>__g.mode==='play'&&(LV===n||!!LEVELS[n])",arg=l,timeout=60000)
            E("([n,s])=>{fz(6);wild(n,s)}",[[12,60,160][run%3],l*31+run])
            st=E("()=>LX&&LX.test?JSON.stringify(LX.test()).slice(0,90):''")
            # out to the shelf with the story still waiting behind it, the way the menu does
            E("()=>{__g.SHF.open(()=>{mode='play'})}");d=float(abs(im(shot())-B0).mean());q=dif(s0,E("()=>sgn()"))
            if d>7:bad.append(('shelf picture',round(d,1)))
            for k in('cv.filter','cv.transform','cv.imageRendering','cv.opacity'):
                if k in q:bad.append(('shelf',k,q[k]))
            if 1:E("()=>{document.getElementById('sfB').click();document.getElementById('sfB').click();fz(5)}")
            E("()=>{__g.startLv(1)}");E("()=>fz(60)");q=dif(S0,E("()=>sgn()"));q.pop('cls',None) if q.get('cls',['',''])[1]==q.get('cls',['',''])[0] else 0
            if q:bad.append(('after',q))
        except Exception as e:bad.append(('EXC',str(e)[:200]))
        if bad or er:print('BAD',l,run,st if 'st' in dir() else '',str(bad)[:600],er[:2],flush=True)
        else:print('ok',l,run,flush=True)
        er.clear()
