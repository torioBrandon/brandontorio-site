# the shelf has to look like the shelf, whatever was going on when you left. FILE=
import base64,io,os
from PIL import Image
pg.set_viewport_size({'width':1200,'height':560});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
E("()=>{window.fz=n=>{for(let i=0;i<n;i++){__g.step(.033);__g.draw(.016)}};window.sn=()=>{const r=cv.toDataURL('image/png');return[r,cv.width,cv.style.cssText,cv.className,document.body.className]}}")
def shelf():
    E("()=>{__g.SHF.open(window.LX?()=>{}:undefined)}");E("()=>fz(70)");return E("()=>{__g.draw(.016);return sn()}")
E("()=>{document.getElementById('title').style.display='none'}");base=shelf();im=[base];print('base',base[1:])
def cmp(n,a):
    import numpy as np
    A,B=[np.asarray(Image.open(io.BytesIO(base64.b64decode(q[0].split(',')[1]))).convert('RGB').resize((300,140))).astype(int) for q in(base,a)]
    d=abs(A-B).mean();print('ok  ' if d<6 and a[1]==base[1] and a[2]==base[2] else 'BAD ',n,'difference',round(d,1),a[1:],er[:2]);er.clear();im.append(a)
import json
K=[("free play","LX=>0")]+[("free play, "+k,"LX=>{const q=LX.gems().find(o=>o.k==='%s');q.f(q)}"%k) for k in ('ps2','pencil','eclp','valve')]+[("free play, night","LX=>{LX.BT_.find(b=>b.t==='NIGHT').f()}"),("free play, lightning","LX=>LX.ar.arW(1)"),("free play, snow","LX=>LX.ar.arW(0)"),("free play, in a car","LX=>LX.getIn(LX.VH[6])"),("free play, in the air","LX=>{__g.h.p.y=300}"),("free play, cannon","LX=>LX.launch(0)")]
K=K[:int(os.environ.get('KN','99'))]
L=[int(v) for v in os.environ.get('LV','0,1,26,19,33,25,12').split(',') if v]
for n,f in K:
    E("()=>{__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);E("()=>{const r=__g.R.render;__g.R.render=()=>{};fz(150);__g.R.render=r}");E("()=>{const f=(%s);f(__g.LX);fz(25)}"%f);cmp(n,shelf())
for l in L:
    E("n=>{__g.startLv(n)}",l);pg.wait_for_function("()=>__g.mode==='play'",timeout=90000);E("()=>fz(40)");cmp('level %d'%l,shelf())
W=600;O=Image.new('RGB',(W*3,280*((len(im)+2)//3)))
for i,a in enumerate(im):O.paste(Image.open(io.BytesIO(base64.b64decode(a[0].split(',')[1]))).convert('RGB').resize((W,280)),(i%3*W,i//3*280))
O.save('/tmp/shelfq.jpg',quality=80)
