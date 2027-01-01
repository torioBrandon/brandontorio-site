import base64,io,os
from PIL import Image,ImageDraw
W=os.environ.get('WHAT','pow');P=int(os.environ.get('P','0'));VP=os.environ.get('VP')
pg.set_viewport_size({'width':390,'height':600} if VP else {'width':640,'height':420});E=pg.evaluate;pg.on('pageerror',lambda e:print('PE',str(e)[:200]))
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{window.RR=__g.R.render;__g.R.render=()=>{};document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
K=E("""()=>{const g=__g,X=g.LX;for(let i=0;i<120;i++)g.step(.033);return [...new Set([...Object.keys(X.pw()),...X.N.map(n=>n.id.k)])].filter(k=>!k.startsWith('q_'))}""")
K=K[P*24:P*24+24];tw,th=(200,308) if VP else (380,250)
O=Image.new('RGB',(tw*6,(th*((len(K)+5)//6))))
for i,k in enumerate(K):
  u=E("""([k,W])=>{const g=__g,X=g.LX,h=g.h;const st=n=>{for(let i=0;i<n;i++){g.step(.033);X.cam(.033)}};X.beP(k);h.p.set(60,.2,250);h.v.set(0,0,0);h.down=0;h.yaw=g.cyaw=.4;
  const s=Math.sin(.4),c=Math.cos(.4);X.N.filter(n=>!n.bnd&&!n.id.k.startsWith('q_')&&!n.hkd&&n.id.k!==k&&n.id.k!=='crane'&&n.id.k!=='dclk').slice(0,5).forEach((n,i)=>{n.rl=null;n.foe=null;n.sit=0;n.air=0;const d=13+i%2*5,e=(i-2)*5;n.p.set(60+s*d+c*e,.2,250+c*d-s*e);n.hx=n.p.x;n.hz=n.p.z});h.p.y=.2;st(6);
  if(W==='pow')X.special();else X.fire();st(W==='pow'?9:5);g.R.render=RR;g.draw(.016);const r=cv.toDataURL('image/jpeg',.85);g.R.render=()=>{};st(70);return r}""",[k,W])
  m=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((tw,th));ImageDraw.Draw(m).text((4,4),k,fill=(255,0,0));O.paste(m,(i%6*tw,i//6*th))
O.save('/tmp/al_%s%d%s.jpg'%(W,P,'p' if VP else ''),quality=86);print(W,P,len(K))
