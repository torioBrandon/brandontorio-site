# look around with the game's own camera. V="x,y,z,yaw,pitch;..." OUT LV K=who HD
import base64,io,os
from PIL import Image
pg.set_viewport_size({'width':900,'height':520});E=pg.evaluate
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
LVN=int(os.environ.get('LV','16'))
E("n=>{document.getElementById('title').style.display='none';__g.startLv(n)}",LVN);pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
E("()=>{window.RR=__g.R.render;__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033)}")
if os.environ.get('K'):E("k=>LX.beP(k)",os.environ['K'])
P=[tuple(float(v) for v in q.split(',')) for q in os.environ['V'].split(';')];N=len(P);O=Image.new('RGB',(1800,520*((N+1)//2)))
for i,(x,y,z,a,p) in enumerate(P):
    u=E("([x,y,z,a,p])=>{const h=__g.h;h.p.set(x,y,z);h.v.set(0,0,0);for(let i=0;i<14;i++){__g.step(.033);LX.cam&&LX.cam(.033)}h.p.set(x,Math.max(y,0),z);__g.cyaw=h.yaw=a;__g.cpit=p;for(let i=0;i<45;i++){__g.step(.02);LX.cam?LX.cam(.033):0;if(y>6){h.p.y=y;h.v.y=0}}__g.R.render=RR;__g.draw(.016);const r=cv.toDataURL('image/jpeg',.85);__g.R.render=()=>{};return r}",[x,y,z,a,p])
    O.paste(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((900,520)),(i%2*900,i//2*520))
O.save(os.environ.get('OUT','/tmp/view.jpg'),quality=82)
