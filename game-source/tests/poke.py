# everybody, up against a wall: how much of them goes through it
import os
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033);window.ky=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}))}")
A=[k for k in E("()=>Object.keys(LX.pw())") if not k.startswith('q_')]
if os.environ.get('WHO'):A=os.environ['WHO'].split(',')
# a clear place and a wall nobody else has
E("""()=>{let b=null;for(let x=-340;x<320&&!b;x+=9)for(let z=-550;z<1150;z+=9){let ok=1;for(let a=-24;a<=24&&ok;a+=4)for(let c=-24;c<=24;c+=4)if(near(x+a,z+c).length||Math.abs(gnd(x+a,z+c,5,6,.3))>.15){ok=0;break}if(ok){b=[x,z];break}}window.PB=b;ins({x:b[0]+20,z:b[1],hx:8,hz:20,y0:0,y1:30,c:1,s:0})}""");print(E("()=>PB"))
R=[]
for who in A:
    r=E("""who=>{const X=LX,h=__g.h,W=PB[0]+12,v=new T.Vector3();X.beP(who);for(const n of X.N)if(Math.hypot(n.p.x-PB[0],n.p.z-PB[1])<30)n.p.x-=60;let mx=0,mn=99,w='',ty=0;const tv=[];for(const[c,lab]of[[1.571,'front'],[2.0,'sl1'],[2.5,'sl2'],[.8,'sl3']]){h.p.set(W-4,.1,PB[1]);h.v.set(0,0,0);ky('KeyW',1);if(lab==='back'){/* walk into it then turn round */for(let i=0;i<25;i++){__g.cyaw=1.571;__g.step(.033)}}for(let i=0;i<30;i++){__g.cyaw=c;if(lab==='side'&&i>4)h.p.x=Math.max(h.p.x,W-.95);if(lab==='back'&&i>5)ky('KeyW',0);__g.step(.033);if(i<12||i%3||Math.abs(h.p.z-PB[1])>13)continue;X.cam(.033);__g.draw(0);const r=X.meR();r.updateMatrixWorld(true);let p=-99;r.traverse(m=>{if(!m.isMesh||!m.visible||!m.geometry.attributes.position||m.material.transparent&&m.material.opacity<.3)return;let q=m,ok=1;while(q&&q!==r){if(!q.visible)ok=0;q=q.parent}if(!ok)return;const a=m.geometry.attributes.position,s=Math.max(1,a.count/300|0);for(let j=0;j<a.count;j+=s){v.fromBufferAttribute(a,j);if(m.isSkinnedMesh)m.boneTransform(j,v);v.applyMatrix4(m.matrixWorld);if(v.y>.2&&v.x-W>p&&Math.hypot(v.x-h.p.x,v.z-h.p.z)<14)p=v.x-W}});if(p>mx){mx=p;w=lab+' at '+(W-h.p.x).toFixed(2)}}ky('KeyW',0);for(let i=0;i<4;i++)__g.step(.033)}return[mx,w]}""",who)
    R.append((r[0],who,r[1]))
R.sort(reverse=True);print({a[1]:round(a[0]+.95,2) for a in R if a[0]>.45});
for a in R[:60]:print('%.2f %s %s'%a)
print(len(R),'over .3:',sum(1 for a in R if a[0]>.3))
