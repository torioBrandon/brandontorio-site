# pictures of places in Free Play. AT="x y z;x y z" OUT=
import os,io,base64
from PIL import Image
E=pg.evaluate;pg.set_viewport_size({'width':700,'height':460})
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{const r=__g.R.render;__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);__g.R.render=r;window.BDD=%s;window.mkr=new T.Mesh(new T.SphereGeometry(.35,8,6),new T.MeshBasicMaterial({color:0xff00ff,depthTest:false}));S.add(mkr)}".replace('%s',os.environ.get('D','5')))
L=[tuple(map(float,a.split()[:3])) for a in os.environ['AT'].split(';')];im=[]
for x,y,z in L:
    im.append(Image.open(io.BytesIO(base64.b64decode(E("""([x,y,z])=>{const h=__g.h;const r=__g.R.render;__g.R.render=()=>{};h.p.set(x,y-1.8,z);h.v.set(0,0,0);for(let i=0;i<12;i++){__g.step(.033);LX.cam(.033);h.p.set(x,y-1.8,z);h.v.set(0,0,0)}__g.R.render=r;if(LX.lock)0;mkr.position.set(x,y,z);let bd=0,ba=0;for(let i=0;i<8;i++){const a=i*.785;let d=0;for(d=1;d<13;d++)if(wall(x+Math.sin(a)*d,z+Math.cos(a)*d,y-1.5,.4))break;if(d>bd){bd=d;ba=a}}bd=Math.max(+(window.BDD||5),bd);const c=cam;c.position.set(x+Math.sin(ba)*bd,y+4,z+Math.cos(ba)*bd);c.up.set(0,1,0);c.lookAt(x,y,z);BNB[3]=0;const q=S.fog.far;R.render(S,c);BNB[3]=1;return cv.toDataURL('image/jpeg',.85)}""",[x,y,z]).split(',')[1]))).convert('RGB').resize((600,394)))
n=len(im);O=Image.new('RGB',(1800,394*((n+2)//3)))
for i,m in enumerate(im):O.paste(m,(600*(i%3),394*(i//3)))
O.save(os.environ.get('OUT','/tmp/la.jpg'))
