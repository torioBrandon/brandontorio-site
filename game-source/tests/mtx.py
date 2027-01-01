# every character's hit and power: MODE=area (in every part of the planet) or MODE=who (against everybody else). PART=i/n, VP=phone|desk
import os,json
PART=os.environ.get('PART','0/1');MODE=os.environ.get('MODE','area');VP=os.environ.get('VP','desk')
pg.set_viewport_size({'width':390,'height':780} if VP=='phone' else {'width':1200,'height':760})
E=pg.evaluate;errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
if VP=='phone': E("()=>document.body.classList.add('touch')")
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
K=E("""()=>{const g=__g,X=g.LX;for(let i=0;i<150;i++)g.step(.033);window.key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c}));
window.qbad=(tag,o)=>{const h=g.h,F=Number.isFinite;if(!F(h.p.x+h.p.y+h.p.z))o.push(tag+' me NaN');if(h.p.y<g.gnd(h.p.x,h.p.z,h.p.y+2,3)-3.5&&!X.wet_(h.p.x,-9,h.p.z))o.push(tag+' me under '+h.p.y.toFixed(1));const c=cam.position;if(!F(c.x+c.y+c.z))o.push(tag+' cam NaN');const cd=c.distanceTo(h.p);if(cd>75)o.push(tag+' cam far '+cd.toFixed(0));if(cd<.8)o.push(tag+' cam in head');
for(const n of X.N){if(!F(n.p.x+n.p.y+n.p.z)){o.push(tag+' '+n.id.k+' NaN');n.p.set(n.hx,2,n.hz)}if(n.p.y<-12){o.push(tag+' '+n.id.k+' fell '+n.p.y.toFixed(0));n.p.y=3}if(n.bnd&&!n.hkd&&!X.rt().some(v=>v.n_===n)&&n.p.distanceTo(h.p)<60&&!n.fixd&&n.bnd0!==1)n.bnd0=1,o.push(tag+' '+n.id.k+' still bound')}
for(const v of X.VH)if(!F(v.p.x+v.p.y+v.p.z)||v.p.y<-12){o.push(tag+' car '+v.ty+' '+v.p.y);v.p.set(v.hx,2,v.hz);v.vy=0}};
window.stuck=()=>{const h=g.h,a=h.p.clone(),sv=h.v.clone();let best=0;for(const q of[0,1.57,3.14,4.71]){h.p.copy(a);h.v.set(0,0,0);g.cyaw=q;key('KeyW',1);for(let i=0;i<14;i++)g.step(.033);key('KeyW',0);best=Math.max(best,Math.hypot(wdx(h.p.x-a.x),wdz(h.p.z-a.z)));if(best>3)break}return best};
const P=X.pw();return Object.keys(P).filter(k=>!k.startsWith('q_')&&FOLK[k])}""")
i,n=map(int,PART.split('/'));K=[k for j,k in enumerate(K) if j%n==i];out=[]
JSA="""k=>{const g=__g,X=g.LX,o=[],h=g.h;let mx=0,mxw='';for(let a=0;a<X.PLN.length;a++){const q=X.PLN[a];X.beP(k);h.p.set(q.to[0],q.to[1]+.3,q.to[2]);h.v.set(0,0,0);g.cyaw=h.yaw=(a*1.3)%6.28;h.down=0;const t=q.n+'/'+k;for(let i=0;i<10;i++){g.step(.033);X.cam(.033)}X.fire();
for(let i=0;i<62;i++){if(i===6||i===48)X.special();if(i===30)X.fire();if(i===10){key('KeyW',1)}if(i===40)key('KeyW',0);const t0=performance.now();g.step(.033);X.cam(.033);const d=performance.now()-t0;if(d>mx&&a+i>2){mx=d;mxw=t+'@'+i}if(i%9===0)qbad(t,o)}
if(k==='x_tow')continue;for(let i=0;i<30&&!(h.gr&&h.down<=0);i++){g.step(.033);X.cam(.033)}const s=stuck();if(s<2)o.push(t+' STUCK '+s.toFixed(1)+' at '+[h.p.x,h.p.y,h.p.z].map(v=>v|0));if(X.hk_().n)X.special(),g.step(.033);if(X.lk)o.push(t+' lock')}
return[o,mx|0,mxw]}"""
JSW="""k=>{const g=__g,X=g.LX,o=[],h=g.h;let mx=0,mxw='',miss=[];const L=[...new Set(X.N.map(n=>n.id.k))];X.beP(k);for(const b of L){if(b===k)continue;if(k==='x_tow')X.beP(k);const n=X.N.find(n=>n.id.k===b);if(!n)continue;const sv=[n.hx,n.hz,n.p.clone(),n.sit,n.fix,n.rl];if(n.bnd)continue;h.p.set(60,.2,250);h.v.set(0,0,0);h.down=0;h.yaw=g.cyaw=0;n.rl=null;n.sit=0;n.air=0;n.fall=0;n.p.set(60,.2,256);n.hx=60;n.hz=256;n.tx=60;n.tz=256;n.w=9;n.lk=0;for(let i=0;i<2;i++)g.step(.033);const p0=n.p.clone();let hitA=0;X.fire();const t=k+'>'+b;
for(let i=0;i<24;i++){if(i===9)X.special();const t0=performance.now();g.step(.033);if(i%3===0)X.cam(.033);const d=performance.now()-t0;if(d>mx){mx=d;mxw=t}if(n.air||n.fz>0||n.hkd||n.cheer>0||n.fall>0)hitA=1}qbad(t,o);if(X.hk_().n){X.special();for(let i=0;i<8;i++)g.step(.033)}if(!hitA&&n.p.distanceTo(p0)<1.5)miss.push(b);if(X.N.includes(n)){n.hx=sv[0];n.hz=sv[1];n.p.copy(sv[2]);n.sit=sv[3];n.air=0;n.rl=sv[5];n.fz=0;n.sc=1}}return[o,mx|0,mxw,miss]}"""
for k in K:
    r=E(JSA if MODE=='area' else JSW,k)
    print(k,'max',r[1],'ms',r[2],('no effect '+str(len(r[3]))+' '+','.join(r[3][:8]) if MODE=='who' and len(r[3])>0 else ''),flush=True)
    for s in r[0][:12]: print('   !!',s,flush=True)
    if len(errs)>0: print('   ERR',errs[:3]);errs.clear()
print('END',PART)
