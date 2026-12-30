import json,base64,sys
from playwright.sync_api import sync_playwright
three=open('/home/claude/sky/ref26/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--allow-file-access-from-files']); pg=b.new_page(viewport={'width':300,'height':200})
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.add_init_script("window.__hold=1;window.__test=1")
    pg.goto('file:///home/claude/sky/ref26/n.html'); pg.wait_for_function("()=>window.HDMESH&&window.SOL",timeout=120000)
    print(pg.evaluate("()=>{const o={};for(const m of HDMESH){const g=m.name.split('|')[0];o[g]=(o[g]||0)+m.geometry.index.count/3}return JSON.stringify([o,HDX.stats,SOL.length,typeof FLAT])}"))
    D=pg.evaluate("""()=>{const o=[],b64=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};const seen=new Map();
    for(const m of HDMESH){const g=m.geometry,k=g.attributes.position.array;let e=seen.get(k);if(!e){e={g:m.name.split('|')[0],m:m.name.split('|')[1],p:b64(k),t:b64(g.attributes.uv.array),l:b64(g.attributes.l.array),v:g.attributes.vcl?b64(g.attributes.vcl.array):'',i:[]};seen.set(k,e);o.push(e)}e.i.push(b64(new Uint32Array(g.index.array)))}
    return {b:o,sol:SOL.map(s=>[...s.slice(0,6),s.v||'',s.st||0]),rooms:ROOMS,pz:PZ,H:HDX.stats.H}}""")
    b.close()
json.dump(D,open('/home/claude/sky/ref26/raw.json','w')); print(len(D['b']),len(D['sol']),D['pz'],D['H'])
