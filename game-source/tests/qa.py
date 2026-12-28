import sys,random,json
from playwright.sync_api import sync_playwright
js=open('app/dl/x/three-0.128.0/package/build/three.min.js').read(); IDS=[int(x) for x in sys.argv[1].split(',')]; SEC=int(sys.argv[2]) if len(sys.argv)>2 else 60
FZ="""([sec,seed])=>{const g=__g,I=g.inp;let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;I.bot=1;let worst=0,tot=0,n=0,dMax=0,tMax=0,bad='',stuck=0,lastP='',mv=0,dr=0,dn=0;const N=sec/.033|0;for(let i=0;i<N;i++){
 if(i%14===0){I.x=(r()*3|0)-1;I.y=r()<.6?1:(r()*3|0)-1;I.hold=r()<.4;if(r()<.2)g.cyaw+=r()*2-1}if(r()<.10)I.jp=1;I.jump=r()<.5;if(r()<.16)I.fp=1;if(r()<.05)I.sp=1;if(r()<.10&&g.Q)g.nextLine();if(r()<.05&&!g.Q){g.uses();g.doUse()}
 if(r()<.03){const b=[...document.querySelectorAll('.stb,button.pg,.hs,body>div button:not(#title button):not(#menu button):not(#hud button)')].filter(b=>b.offsetParent!==null&&!b.disabled);if(b.length)b[r()*b.length|0].click()}
 if(g.mode==='menu'){const b=[...document.querySelectorAll('#card button')].find(b=>b.textContent==='Keep playing');b&&b.click()}
 const t=performance.now();g.step(.033);const e=performance.now()-t;tot+=e;n++;worst=Math.max(worst,e);if(i%20===0){const t2=performance.now();g.draw(.033);dr+=performance.now()-t2;dn++;const q=g.info();dMax=Math.max(dMax,q.calls);tMax=Math.max(tMax,q.triangles)}
 const p=g.h.p;if(!isFinite(p.x+p.y+p.z)||!isFinite(g.cam.position.x+g.cam.position.y+g.cam.position.z)){bad='NaN at '+i;break}if(p.y<-90){bad='fell '+p.y;break}
}I.x=I.y=I.hold=I.jump=0;return{avg:+(tot/n).toFixed(2),worst:+worst.toFixed(1),draw:+(dr/dn).toFixed(1),calls:dMax,tris:tMax,bad,ph:g.LX&&g.LX.test?String(g.LX.test().ph):'',mode:g.mode}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    for nm,w,h,m in(('desk',1280,720,0),('tall',390,844,1),('wide',844,390,1)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(m),is_mobile=bool(m)); pg=c.new_page(); E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:260])); pg.add_init_script('window.__hold=1')
        pg.route('**/three.min.js',lambda r:r.fulfill(body=js,content_type='text/javascript')); pg.goto('file://'+__import__('os').path.abspath('index.html')+'#test'); pg.wait_for_timeout(600); pg.add_script_tag(path='nanny.js')
        if m: pg.evaluate("()=>document.body.classList.add('touch')")
        for i in IDS:
            pg.evaluate("i=>__g.startLv(i)",i); r=[]
            try:
                pg.evaluate("()=>{for(let i=0;i<20;i++){__g.step(.033);__g.draw(.033)}}"); pg.screenshot(path=f'qa_{i}_{nm}0.png')
                r=pg.evaluate(FZ,[SEC,7+i*31+w]); pg.evaluate("()=>{for(let i=0;i<6;i++){__g.step(.033);__g.draw(.033)}}"); pg.screenshot(path=f'qa_{i}_{nm}1.png')
            except Exception as e: r='EXC '+str(e)[:300]
            print(nm,i,json.dumps(r),E[:2]); E.clear()
        if nm=='desk':
            for i in IDS:
                L=[]
                for k in range(4): L.append(pg.evaluate("i=>{__g.startLv(i);for(let k=0;k<20;k++){__g.step(.033);__g.draw(.033)}const m=__g.R.info.memory;return[m.geometries,m.textures]}",i))
                print('  reopen',i,L,'dom',pg.evaluate("()=>document.body.children.length"))
        c.close()
    b.close()
