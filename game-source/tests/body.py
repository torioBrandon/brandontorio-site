# can you see yourself? every character, pixels, not flags. SC=pool|walk|water|car
import os
pg.set_viewport_size({'width':420,'height':260});E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
W=E("""()=>{window.RR=__g.R.render;const gl=__g.R.getContext();window.st=n=>{__g.R.render=()=>{};for(let i=0;i<n;i++){__g.step(.033);LX.cam(.033)}__g.R.render=RR};st(330);window.px=()=>{const w=cv.width,h=cv.height,a=new Uint8Array(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);return a};
window.mine=()=>{const id=LX.N&&LX.me_?LX.me_():null;return id};window.seen=()=>{const k=LX.test().me;__g.draw(0);const A=px();const r=window.ME();const s=r.scale.x;r.scale.setScalar(.0001);r.updateMatrixWorld(true);const o=__g.R.render;__g.R.render=(a,b)=>{r.scale.setScalar(.0001);r.updateMatrixWorld(true);o(a,b)};__g.draw(0);const B=px();__g.R.render=o;r.scale.setScalar(s);let n=0;for(let i=0;i<A.length;i+=4)if(Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2])>24)n++;return n};
return [...new Set([...Object.keys(LX.pw()),...LX.N.map(n=>n.id.k)])].filter(k=>!k.startsWith('q_'))}""")
E("()=>{window.ME=()=>LX.meR()}")
for k in (os.environ['K'].split(',') if os.environ.get('K') else W):
    try:r=E("""k=>{const h=__g.h;LX.beP(k);h.p.set(6,17.4,1075);h.v.set(0,0,0);__g.cyaw=h.yaw=0;st(12);h.p.set(6,17.4,1078);h.v.set(0,26,34);h.gr=0;const L=[];for(let i=0;i<9;i++){st(6);h.v.z=i<5?30:h.v.z;L.push(seen())}st(60);L.push(seen());return[L,h.p.toArray().map(v=>v|0)]}""",k)
    except Exception as x:print(k,'FAIL',str(x)[:200]);continue
    L=r[0];bad=[i for i,v in enumerate(L) if v<12]
    print(k,L,r[1],'<<<<' if len(bad)>1 or L[-1]<12 else '',flush=True)
