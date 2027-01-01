# awkward situations for every power. SIT=... PART=i/n
import os,json
PART=os.environ.get('PART','0/1');VP=os.environ.get('VP','desk');E=pg.evaluate;errs=[]
pg.set_viewport_size({'width':390,'height':780} if VP=='phone' else {'width':1200,'height':760});pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
if VP=='phone':E("()=>document.body.classList.add('touch')")
if os.environ.get('HD'):E("()=>{__g.SV.hq=1}")
E("()=>{__g.R.render=()=>{};document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
K=E("""()=>{const g=__g,X=g.LX;for(let i=0;i<150;i++)g.step(.033);window.key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c}));window.ch0=WD[16].grp.children.length;
window.chk=(t,o)=>{const h=g.h,F=Number.isFinite,c=cam.position;if(!F(h.p.x+h.p.y+h.p.z))o.push(t+' NaN');const cd=c.distanceTo(h.p);if(!F(cd)||cd>80)o.push(t+' camera '+cd);if(h.p.y<-14)o.push(t+' under '+h.p.y.toFixed(1));for(const n of X.N)if(!F(n.p.x+n.p.y+n.p.z)||n.p.y<-14){o.push(t+' '+n.id.k+' lost');n.p.set(n.hx,2,n.hz)}};
window.S_={house:h=>{h.p.set(AP_[0]+12,AP_[1]+.2,AP_[2]+24)},bridge:h=>{h.p.set(0,.4,90)},water:h=>h.p.set(240,-1,760),pool:h=>h.p.set(-262,-.5,-55),air:h=>{h.p.set(30,60,200);h.v.y=0},edge:h=>h.p.set(345,.3,500),crowd:h=>{h.p.set(60,.2,250);X.N.filter(n=>!n.bnd&&!n.id.k.startsWith('q_')&&!n.hkd).slice(0,22).forEach((n,i)=>{n.rl=null;n.sit=0;n.air=0;n.p.set(60+Math.cos(i)*(4+i%5*2),.2,250+Math.sin(i)*(4+i%5*2))})},wall:h=>h.p.set(0,.2,-76),step:h=>{const c=X.crs()[0],p=c.L[3];h.p.set(p.x,p.y+.1,p.z)}};
return [...new Set([...Object.keys(X.pw()),...X.N.map(n=>n.id.k)])]}""")
i,n=map(int,PART.split('/'));K=[k for j,k in enumerate(K) if j%n==i]
J="""([k,nx])=>{const g=__g,X=g.LX,h=g.h,o=[];let mx=0,mt='';const st=(n,t)=>{for(let i=0;i<n;i++){const a=performance.now();g.step(.033);X.cam(.033);const d=performance.now()-a;if(d>mx){mx=d;mt=t}}};
for(const s in S_){X.beP(k);if(X.veh)X.getOut();S_[s](h);h.v.set(0,0,0);h.down=0;h.yaw=g.cyaw=1;st(4,s);const t=k+'/'+s;/* mash it */for(let r=0;r<5;r++){X.special();st(4,t);X.fire();st(4,t);chk(t,o)}key('KeyW',1);dispatchEvent(new KeyboardEvent('keydown',{code:'Space'}));st(12,t);key('KeyW',0);dispatchEvent(new KeyboardEvent('keyup',{code:'Space'}));X.special();st(5,t);/* and be somebody else in the middle of it */X.beP(nx);st(25,t);chk(t+'>switch',o);if(X.lock||busy){st(40,t);if(X.lock||busy){o.push(t+' LOCKED');X.lock=0;busy=0}}if(X.hk_().n)o.push(t+' still holding after switch')}
/* in a car */X.beP(k);h.p.set(60,.2,250);st(2,'car');const v=X.VH.find(v=>!v.drv&&!v.hkd&&!v.dead&&!v.kn&&v.ty==='car');if(v){v.p.set(64,.2,250);X.special();st(2,'car');X.getIn(v);st(10,k+'/car');X.fire();X.special();st(10,k+'/car');if(busy)X.closeP();X.getOut();st(10,k+'/car');chk(k+'/car',o)}
/* a minute of it */h.p.set(60,.2,250);for(let r=0;r<12;r++){X.special();st(9,k+'/again');X.fire();st(3,k+'/again')}chk(k+'/again',o);const left=[];X.beP(nx);st(70,k+'/after');/* anything still standing around */WD[16].grp.children.forEach((m,i)=>{if(i>=ch0&&m.visible)left.push(m.type+':'+(m.name||m.children.length))});let a=h.p.clone(),b=0;h.down=0;for(const c of[0,1.57,3.14,4.71]){g.cyaw=c;key('KeyW',1);st(12,'free');key('KeyW',0);b=Math.max(b,Math.hypot(wdx(h.p.x-a.x),wdz(h.p.z-a.z)))}if(b<2)o.push(k+' cannot move after');if(X.lock||busy){o.push(k+' locked');X.lock=0;busy=0};return[o,mx|0,mt,left.length,left.slice(0,4)]}"""
for j,k in enumerate(K):
    nx='abr' if k!='abr' else 'acl'
    r=E(J,[k,nx]);print(k,r[1],'ms',r[2],'left',r[3],r[4] if r[3] else '',flush=True)
    for s in r[0][:10]:print('   !!',s,flush=True)
    if errs:print('   ERR',errs[:3],flush=True);errs.clear()
print('END',PART)
