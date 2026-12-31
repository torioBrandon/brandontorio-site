# the camera at random spots all over Free Play: can it see you, and is it inside anything. OUT /tmp/cams.png shows the worst
import json,os
from PIL import Image,ImageDraw
E=pg.evaluate;vp=os.environ.get('VP','640x400').split('x');pg.set_viewport_size({'width':int(vp[0]),'height':int(vp[1])});pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:200]))
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
E("()=>{for(let i=0;i<150;i++)__g.step(.033)}")
B=[]
if os.environ.get('BOX'):E('b=>{window.BOX=b}',json.loads(os.environ['BOX']))
for k in range(int(os.environ.get('K','10'))):
  r=E("""k=>{const g=__g,X=g.LX,o=[];let sd=k*7919+13+0;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;const rc=new T.Raycaster(),d=new T.Vector3(),hd=new T.Vector3();const T0=performance.now();for(let n=0;n<40&&performance.now()-T0<9000;n++){let x,z,f,t=0;do{if(window.BOX){x=BOX[0]+R()*(BOX[1]-BOX[0]);z=BOX[2]+R()*(BOX[3]-BOX[2])}else{x=-366+R()*705;z=-574+R()*1756}f=g.gnd(x,z,R()<.5?1:30,6,.3)}while((g.wall(x,z,f+.05,1.2)||f<-1)&&t++<60);const yaw=R()*6.28;g.h.p.set(x,f+.1,z);g.h.v.set(0,0,0);g.cyaw=yaw;g.h.yaw=yaw;for(let i=0;i<24;i++){g.step(.033);X.cam(.033);g.cyaw=yaw}g.draw(.001);const c=cam.position;hd.copy(g.h.p);hd.y+=4.4*Math.max(.2,1);d.subVectors(c,hd);const L=d.length();d.normalize();const near=[];S.traverseVisible(m=>{if(!m.isMesh||m.isInstancedMesh||!m.layers.mask||!m.material||m.material.transparent&&m.material.opacity<.9||m.material.isShaderMaterial)return;for(let q=m;q;q=q.parent)if(q===C.r||q===dome)return;if(/leaf|hedge|bush/i.test(m.name))return;if(!m.geometry.boundingSphere)m.geometry.computeBoundingSphere();near.push(m)});rc.set(hd,d);rc.near=.6;rc.far=L-.1;const H=rc.intersectObjects(near,false).filter(q=>q.object.material.side!==T.BackSide&&!(q.object.material.alphaTest));/* a lens inside something: the first face straight ahead is a back one, close */const fw=new T.Vector3();cam.getWorldDirection(fw);rc.set(c,fw);rc.near=0;rc.far=6;const I=rc.intersectObjects(near,false)[0];const y=X.cam&&g.h.p.y;const bad=[];if(H.length&&!PPL_(H[0].object))bad.push('hidden by '+(H[0].object.name||'thing')+' '+H[0].distance.toFixed(1)+' of '+L.toFixed(1));if(L<5.5)bad.push('very close '+L.toFixed(1));if(I&&!PPL_(I.object)&&I.distance<1.2)bad.push('lens on '+(I.object.name||'thing'));if(bad.length)o.push([g.h.p.x|0,+g.h.p.y.toFixed(1),g.h.p.z|0,+yaw.toFixed(2),bad.join(', ')]);o.n=(o.n||0)+1}return[o.n,o.slice()];function PPL_(m){for(let q=m;q;q=q.parent)for(const c of PPL.keys())if(c.r===q||c.sh===q)return 1;return 0}}""",k)
  B.append(r)
A=[q for r in B for q in r[1]];print('spots',sum(r[0] or 0 for r in B),'bad',len(A));[print(q) for q in A[:60]]
im=[]
for x,y,z,a,t in A[:12]:
  E("([x,y,z,a])=>{const g=__g;g.h.p.set(x,y+.1,z);g.h.v.set(0,0,0);g.cyaw=a;g.h.yaw=a;for(let i=0;i<24;i++){g.step(.033);g.LX.cam(.033);g.cyaw=a}g.draw(.001)}",[x,y,z,a]);pg.screenshot(path='/tmp/cq.png');i=Image.open('/tmp/cq.png').convert('RGB').resize((500,312));ImageDraw.Draw(i).text((6,296),t[:70],fill=(255,0,0));im.append(i)
o=Image.new('RGB',(1500,316*((len(im)+2)//3 or 1)))
for i,q in enumerate(im):o.paste(q,(i%3*502,i//3*316))
o.save('/tmp/cams.png')
