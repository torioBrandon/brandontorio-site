# the whole world of Free Play from straight above, for the board game on the rug
import base64,io
from PIL import Image,ImageEnhance
E=pg.evaluate;pg.set_viewport_size({'width':800,'height':500})
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
E("()=>{const r=__g.R.render;for(let i=0;i<330;i++){if(i>45)__g.R.render=()=>{};__g.step(.033)}__g.R.render=r}")
u=E("""()=>{const X=LX;for(const c of X.culL?[]:[])0;const k3=BNB[3];BNB[3]=0;const vis=new Set();const show=o=>{o.visible=true};for(const q of X.hdV(1))show(q);for(const k in X.D_)if(!X.D_[k].sky)X.D_[k].g.visible=true;const own=new Set();for(const n of X.N)own.add((n.id.c||n.id).r);for(const k in HM){own.add(HM[k].r);own.add(HM[k].sh)}for(const b of X.babies_||[])b.m&&own.add(b.m);S.traverse(o=>{if(own.has(o)||o.isPoints||o.isSprite)o.visible=false;else if(o.isMesh){const m=[].concat(o.material)[0];if(m.defines&&m.defines.NOBEND!==undefined||m.transparent&&m.opacity<.5||m.side===T.BackSide)o.visible=false}});
S.fog.near=5e3;S.fog.far=9e3;const W=3340,H=1400;const c=new T.OrthographicCamera(-835,835,350,-350,1,400);c.position.set(0,130,355);c.up.set(1,0,0);c.lookAt(0,0,355);c.updateMatrixWorld();const rt=new T.WebGLRenderTarget(W,H);rt.texture.encoding=T.LinearEncoding;const bg=S.background;S.background=new T.Color('#a9da7f');R.setRenderTarget(rt);R.clear();R.render(S,c);const a=new Uint8Array(W*H*4);R.readRenderTargetPixels(rt,0,0,W,H,a);R.setRenderTarget(null);const q=document.createElement('canvas');q.width=W;q.height=H;const x=q.getContext('2d'),d=x.createImageData(W,H);for(let j=0;j<H;j++)d.data.set(a.subarray((H-1-j)*W*4,(H-j)*W*4),j*W*4);x.putImageData(d,0,0);return q.toDataURL('image/jpeg',.92)}""")
im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).resize((2048,858),Image.LANCZOS);im.save('/tmp/map.jpg',quality=92)
b=io.BytesIO();ImageEnhance.Color(im).enhance(1.08).save(b,'JPEG',quality=74,optimize=True);print(len(b.getvalue()))
open('/home/claude/sky/mapj.js','w').write('/* taken by mapp.py */const MAPJ="data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()+'";\n')
