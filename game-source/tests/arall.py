# everybody plays the three arena things, on foot, with the keys. PART=i/n VP=phone HD=1
import base64,io,os
from PIL import Image,ImageDraw
PART=os.environ.get('PART','0/1');VP=os.environ.get('VP');E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:260]))
pg.set_viewport_size({'width':390,'height':700} if VP else {'width':900,'height':560})
if VP:E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
K=E("""()=>{window.RR=__g.R.render;window.NR_=()=>{};__g.R.render=NR_;window.key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c==='Space'?' ':c}));
window.bad_L=[];window.mxs=0;window.ck_=t=>{const h=__g.h,F=Number.isFinite;if(!F(h.p.x+h.p.y+h.p.z))bad_L.push(t+' NaN');const d=cam.position.distanceTo(h.p);if(!F(d)||d>110)bad_L.push(t+' camera '+(d|0));if(h.p.y<-14)bad_L.push(t+' under');if(busy)bad_L.push(t+' busy')};
window.st=(n,t='')=>{for(let i=0;i<n;i++){const a=performance.now();__g.step(.033);LX.cam(.033);mxs=Math.max(mxs,performance.now()-a);if(i%10===9)ck_(t)}};
/* walk to a place, around things if it has to */window.walk=(f,r,T,o={})=>{const h=__g.h;let t=0,lx=h.p.x,lz=h.p.z,sk=0,dv=0,dt_=0;key('KeyW',1);while(t<T){const q=f();if(!q)break;const dx=q.x-h.p.x,dz=q.z-h.p.z;if(Math.hypot(dx,dz)<r)break;if(o.done&&o.done())break;if(dt_>0)dt_-=.33;else dv=0;__g.cyaw=Math.atan2(dx,dz)+dv;st(10,o.t||'walk');t+=.33;if(Math.hypot(h.p.x-lx,h.p.z-lz)<1.2){sk++;key('Space',1);st(3,'');key('Space',0);dv=(sk%2?1:-1)*(1+sk*.2);dt_=.9}lx=h.p.x;lz=h.p.z}key('KeyW',0);return t};
window.snap=()=>{__g.R.render=RR;__g.draw(.016);const r=cv.toDataURL('image/jpeg',.8);__g.R.render=NR_;return r};
st(330);return [...new Set([...Object.keys(LX.pw()),...LX.N.map(n=>n.id.k)])].filter(k=>!k.startsWith('q_')&&k!=='q_btn')}""")
i,n=map(int,PART.split('/'));K=[k for j,k in enumerate(K) if j%n==i]
if os.environ.get('K'):K=os.environ['K'].split(',')
J="""([k,f])=>{const g=__g,X=LX,A=X.ar,h=g.h,o={k},im=[];bad_L=[];mxs=0;const S0=A.SNC;A.arWoff();if(A.flt>0||A.flv>-9){A.floOff();st(130)}if(A.ARC.cut)A.sncEnd();A.arWoff();A.BTN.bnc=0;if(X.veh)X.getOut();X.beP(k);X.setS(1);h.v.set(0,0,0);h.down=0;h.p.set(0,.3,50);
/* the cone */S0.st=0;S0.t=.01;S0.pop=0;S0.f=f;for(const p of S0.P)p.on=0;st(6,'lay');if(S0.st!==1||S0.P.some(p=>p.on!==1))bad_L.push('not laid '+S0.P.map(p=>p.on));o.w=[];
for(let i=0;i<3;i++){const p=S0.P[i];if(p.on!==1)continue;const a=Math.atan2(h.p.x-p.x,h.p.z-p.z);let D=20;for(;D>8;D-=3)if(!wall(p.x+Math.sin(a)*D,p.z+Math.cos(a)*D,0,2.5))break;h.p.set(p.x+Math.sin(a)*D,p.y+.3,p.z+Math.cos(a)*D);h.v.set(0,0,0);st(3);o.w.push(+walk(()=>p.on===1?p:null,0,14,{t:'piece'}).toFixed(1));if(p.on!==2){bad_L.push('could not get piece '+i+' d '+Math.hypot(p.x-h.p.x,p.z-h.p.z).toFixed(1)+' y '+h.p.y.toFixed(1));A.sncGet(p)}if(i===1){/* and its power while it carries two */X.special();st(25,'power with pieces');o.drop=S0.n()<2?1:0;if(o.drop){const q=S0.P.find((q,j)=>q.on===1&&j<2);if(q){walk(()=>q.on===1?q:null,0,10,{t:'again'});if(q.on!==2){bad_L.push('dropped one and could not get it');A.sncGet(q)}}}}}
st(45,'cone');if(S0.st!==2)bad_L.push('no cone '+S0.st);im.push(snap());{const m=S0.done[S0.f],v=m.position.clone().project(cam);o.cone=[v.x.toFixed(2),v.y.toFixed(2)].join()}
for(let z=0;z<60&&(h.down>0||busy||X.lock);z++)st(3);let u=X.use();if(!u||!/Send/.test(u[0])){bad_L.push('no Send: '+(u&&u[0])+' lock '+X.lock+' busy '+busy);if(S0.st===2)X.arUse()&&X.arUse()[1]()}else u[1]();X.special();X.fire();st(40,'cut');im.push(snap());st(100,'cut');if(A.ARC.cut||X.lock)bad_L.push('still watching');if(!A.ARC.w)bad_L.push('no weather');
/* out in the weather */for(let r=0;r<4;r++){key('KeyW',1);__g.cyaw+=1.7;st(28,A.ARC.w);X.special();st(8,A.ARC.w);X.fire();key('KeyW',0);st(6,A.ARC.w)}if(A.ARC.w==='torn'){for(let z=0;z<4;z++){h.p.set(A.ARC.tx+6,.3,A.ARC.tz);A.ARC.tc=0;st(6,'torn')}im.push(snap());st(150,'torn');if(h.p.y>120)bad_L.push('blown away '+h.p.y)}else im.push(snap());A.arWoff();st(60,'after weather');
/* the button */const B=A.BTN,put=(d)=>{B.st=1;B.pf=0;B.t=0;B.sm=7;B.rest=0;B.go=0;B.ha=undefined;const n=B.n;n.hkd=0;n.bnd=null;n.air=0;n.fall=0;n.kv.set(0,0,0);h.p.set(0,.3,50);h.v.set(0,0,0);h.down=0;if(X.hkOff)0;const a=g.cyaw=h.yaw=2.6;n.p.set(Math.sin(a)*d,.1,50+Math.cos(a)*d);n.tx=n.p.x;n.tz=n.p.z;n.lk=1};
if(B.n){B.bag=[7,7];put(17);for(let z=0;z<60&&h.down>0;z++)st(2);o.btn=+walk(()=>B.st===1?B.n.p:null,0,30,{t:'chase'}).toFixed(1);if(B.st===1)bad_L.push('never caught it');st(20,'pressed');
 /* and with its power */B.bag=[7,7];put(9);st(1);if(h.down<=0&&!X.lock){X.special();st(14,'power');o.pp=B.st>1?1:0;if(!o.pp){X.fire();st(10,'hit');o.pp=B.st>1?2:0}}st(45,'pressed');if(B.n&&B.st>1&&B.n.p.y>-50&&B.t>1.5)bad_L.push('button still here')}else bad_L.push('no button');
/* the flood */const q=X.gems().find(o=>o.k==='valve');h.p.set(q.x+Math.sin(q.yaw)*17,.3,q.z+Math.cos(q.yaw)*17);h.v.set(0,0,0);st(5);for(let z=0;z<60&&(h.down>0||X.lock);z++)st(2);o.v=+walk(()=>{const u=X.use();return u&&/Flood/.test(u[0])?null:q},0,14,{t:'valve'}).toFixed(1);u=X.use();if(!u||!/Flood/.test(u[0])){bad_L.push('no Flood: '+(u&&u[0]));q.f(q)}else u[1]();st(175,'water');
const by=A.arH();o.by=+by.toFixed(1);o.sw=+(h.p.y).toFixed(1);if(h.p.y>A.flv+.5)o.on='above';else if(h.p.y+by<A.flv-.3)bad_L.push('head under water '+(h.p.y+by).toFixed(1));u=X.use();if(!u||!/Let the/.test(u[0]))o.nolet=u&&u[0];im.push(snap());const p0=h.p.clone();key('KeyW',1);g.cyaw=q.yaw;st(40,'swim');key('KeyW',0);o.swam=+Math.hypot(h.p.x-p0.x,h.p.z-p0.z).toFixed(1);if(o.swam<5)bad_L.push('can not swim '+o.swam);X.special();st(12,'power in water');X.fire();st(12);key('Space',1);st(8);key('Space',0);let my=-9;for(let z=0;z<12;z++){st(2);my=Math.max(my,h.p.y)}o.jump=+(my-A.flv).toFixed(1);walk(()=>q,7,14,{t:'back'});u=X.use();if(!u||!/Let the/.test(u[0]))bad_L.push('no way to let it out: '+(u&&u[0])+' d '+Math.hypot(q.x-h.p.x,q.z-h.p.z).toFixed(1));else u[1]();st(260,'drain');if(A.flv>-9)bad_L.push('still wet '+A.flv);
/* and can it still walk */const p1=h.p.clone();let b=0;for(const c of[0,1.57,3.14,4.71]){h.down=0;g.cyaw=c;key('KeyW',1);st(14);key('KeyW',0);b=Math.max(b,Math.hypot(h.p.x-p1.x,h.p.z-p1.z))}if(b<2)bad_L.push('stuck after '+p1.toArray().map(v=>v|0));if(X.lock)bad_L.push('lock');o.ms=mxs|0;return[o,bad_L,im]}"""
ims=[]
for j,k in enumerate(K):
    try:r=E(J,[k,j%3])
    except Exception as x:print(k,'FAIL',str(x)[:400],flush=True);er.clear();continue
    print(r[0],flush=True)
    for s in list(dict.fromkeys(r[1]))[:8]:print('   !!',k,s,flush=True)
    if er:print('   ERR',k,er[:2],flush=True);er.clear()
    ims.append((k,r[2]))
w,h=(150,270) if VP else (240,150)
C=3 if VP else 2;O=Image.new('RGB',(w*4*C,h*((len(ims)+C-1)//C)))
for i,(k,L) in enumerate(ims):
    for j,u in enumerate(L[:4]):
        m=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((w,h));ImageDraw.Draw(m).text((3,2),k if j==0 else '',fill=(255,255,0));O.paste(m,((i%C*4+j)*w,i//C*h))
O.save(os.environ.get('OUT','/tmp/arall.jpg'),quality=82);print('END')
