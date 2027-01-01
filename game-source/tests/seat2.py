# every place you can sit, lie, float or stand at: finds the button, presses it, takes two pictures. N=level HK='js to get ready' RE='sit|...'
import os,base64,io,json
from PIL import Image,ImageDraw
n=int(os.environ['N']);RE=os.environ.get('RE','sit|lie|lay|lounge|couch|chair|bench|stool|tub|float|swim|pool|table|booth|ride|train|nap|bed|hammock|swing|bar|desk|eat|dinner|watch|join|play|toilet')
pg.set_viewport_size({'width':900,'height':600});E=pg.evaluate;errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
E("()=>{window.__rr=__g.R.render.bind(__g.R);window.__on=0;__g.R.render=(a,b)=>{if(__on)__rr(a,b)}}")
E("n=>{document.getElementById('title').style.display='none';__g.startLv(n)}",n);pg.wait_for_timeout(1500)
if os.environ.get('HK'): E("()=>{"+os.environ['HK']+"}")
E("()=>{for(let i=0;i<120;i++){__g.step(.033);if(i%4==0)__g.draw(.03)}}")
L=E("""re=>{const g=__g,X=g.LX,R_=new RegExp(re,'i'),o=new Map(),all={};const p0=g.h.p.clone();const b=WD[g.LV===undefined?0:g.LV]?WD[g.LV].BD:null,B=window.BX||[...BD];const st=Math.max(2,Math.sqrt((B[1]-B[0])*(B[3]-B[2])/9000));const ys=window.YS||[p0.y];for(const y of ys)for(let x=B[0];x<=B[1];x+=st)for(let z=B[2];z<=B[3];z+=st){const gy=g.gnd(x,z,y+1,2);if(Math.abs(gy-y)>3)continue;if(g.wall(x,z,gy,.9))continue;g.h.p.set(x,gy,z);let u=null;try{u=X.use&&X.use()}catch(e){}if(!u||!u[0])continue;const t=String(u[0]).replace(/<[^>]*>/g,'');all[t]=(all[t]||0)+1;if(R_.test(t)){const k=t;const a=o.get(k)||[];if(a.length<2&&!a.some(q=>Math.hypot(q[0]-x,q[2]-z)<7)){a.push([x,gy,z]);o.set(k,a)}}}g.h.p.copy(p0);return[[...o].flatMap(([k,a])=>a.map(q=>[k,q])),all]}""",RE)
print(n,'all buttons',json.dumps(L[1])[:1500]);ims=[]
for k,q in L[0][:int(os.environ.get('MAX','16'))]:
    r=E("""([k,q])=>{const g=__g,X=g.LX,h=g.h;const o=[];h.p.set(...q);h.v.set(0,0,0);for(let i=0;i<4;i++)g.step(.033);h.p.set(...q);const u=X.use&&X.use();if(!u)return null;try{u[1]()}catch(e){return'ERR '+e.message}for(let i=0;i<50;i++){g.step(.033);if(i%3==0)g.draw(.03)}const c=g.LX===X&&C;if(!c||g.LX!==X)return null;const snap=()=>{__on=1;g.draw(.001);const a=cv.toDataURL('image/jpeg',.8);__on=0;return a};o.push(snap());const P=c.r.getWorldPosition(new T.Vector3()),y=c.r.rotation.y;for(const d of[1.1,-1.3]){cam.position.set(P.x+Math.sin(y+d)*7.5,P.y+5,P.z+Math.cos(y+d)*7.5);cam.lookAt(P.x,P.y+2.2,P.z);cam.updateMatrixWorld();__rr(S,cam);o.push(cv.toDataURL('image/jpeg',.8))}const u2=X.use&&X.use();const lab=u2?String(u2[0]).replace(/<[^>]*>/g,''):'-';let out='';if(u2){try{u2[1]()}catch(e){out='ERR '+e.message}}for(let i=0;i<50;i++)g.step(.033);const a=h.p.clone();let m=0;for(const t of[0,1.57,3.14,4.71]){g.cyaw=t;dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW'}));for(let i=0;i<12;i++)g.step(.033);dispatchEvent(new KeyboardEvent('keyup',{code:'KeyW'}));m=Math.max(m,Math.hypot(h.p.x-a.x,h.p.z-a.z))}return[o,lab,m.toFixed(1),out]}""",[k,q])
    if not r or isinstance(r,str): print('  ',k,q,r);continue
    print('  ',k,[round(v,1) for v in q],'then:',r[1],'moved after',r[2],r[3])
    row=Image.new('RGB',(1350,300))
    for i,u in enumerate(r[0]): row.paste(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((450,300)),(i*450,0))
    ImageDraw.Draw(row).text((8,8),k+' > '+r[1]+' > '+r[2],fill='white',stroke_width=2,stroke_fill='black');ims.append(row)
if errs: print('ERR',errs[:3])
if ims:
    O=Image.new('RGB',(1350,300*len(ims)));[O.paste(q,(0,i*300)) for i,q in enumerate(ims)];O.save(f'/tmp/st_{n}{os.environ.get("TAG","")}.jpg',quality=80)
