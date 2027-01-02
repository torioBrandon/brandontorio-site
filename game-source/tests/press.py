# push into everything, from every side, as anybody, and measure how deep the body goes into what is drawn. LV=24 WHO=abr,may|all PTS=220
import os
pg.set_viewport_size({'width':300,'height':200});E=pg.evaluate;er=[];pg.on('pageerror',lambda e:er.append(str(e)[:160]))
for LVN in map(int,os.environ.get('LV','24').split(',')):
    W0=os.environ.get('WHO','')
    E("([n,k])=>{document.getElementById('title').style.display='none';if(k)__g.HP_.k=k;__g.startLv(n)}",[LVN,W0.split(',')[0] if W0 not in('','all') else ('abr' if LVN==24 else 'wither' if LVN==2 else '')])
    try:pg.wait_for_function("n=>__g.mode==='play'&&LV===n",arg=LVN,timeout=90000)
    except Exception:print(LVN,'no start');continue
    pg.wait_for_timeout(300)
    K=E("()=>{window.R0_=window.R0_||__g.R.render;__g.R.render=()=>{};for(let i=0;i<200;i++)__g.step(.033);document.querySelectorAll('.pkw').forEach(p=>p.out?p.out():p.remove());const q=LX&&LX.who;const L=q?(typeof q.L==='function'?q.L():q.L):[];return L.map(x=>x&&x.k||x)}")
    WL=K if W0=='all' else (W0.split(',') if W0 else [None])
    for who in WL:
        try:r=E("""([who,PTS,START])=>{const X=LX,h=__g.h;if(who&&X&&X.who)X.who.be(who);const st=n=>{for(let i=0;i<n;i++){__g.step(.033);if(X&&X.cam)X.cam(.033)}};st(20);for(let k=0;k<12&&busy;k++){const e=document.elementFromPoint(innerWidth/2,innerHeight/2);e&&e.click&&e.click();st(12);for(let j=0;j<30&&(0,eval)('Q');j++){__g.nextLine();st(2)}}if(START){if(X.hub)0;h.p.set(...START);h.v.set(0,0,0);if(X)X.lock=0;st(6)}if(__g.mode!=='play')return['mode '+__g.mode,[],[]];
const g=LV===1?W1:WD[LV].grp,ppl=[];for(const[c]of __g.PPL)if(c.r&&c.r.parent){ppl.push([c.r.parent,c.r]);}ppl.forEach(([p,r])=>p.remove(r));const T0=TRW({grp:g},{y:[-40,90]});ppl.forEach(([p,r])=>p.add(r));const key=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:c}));
/* where can you get to: flood from where you start */const Q=[[h.p.x,h.p.y,h.p.z]],S_=new Map(),G=2.4,kk=(x,z,y)=>Math.round(x/G)+','+Math.round(z/G)+','+Math.round(y/4);S_.set(kk(...[h.p.x,h.p.z,h.p.y]),Q[0]);for(let i=0;i<Q.length&&i<9000;i++){const[x,y,z]=Q[i];for(let a=0;a<8;a++){const nx=x+Math.sin(a*.785)*G,nz=z+Math.cos(a*.785)*G;if(nx<BD[0]||nx>BD[1]||nz<BD[2]||nz>BD[3])continue;const ny=gnd(nx,nz,y+.2,1.3,.3),k=kk(nx,nz,ny);if(ny<y-4||S_.has(k)||wall(nx,nz,ny,.75))continue;S_.set(k,1);Q.push([nx,ny,nz])}}
/* the ones with something beside them */const C=Q.filter(([x,y,z])=>{for(let a=0;a<8;a++)if(T0.hit(x,y+2.4,z,Math.sin(a*.785),0,Math.cos(a*.785),3.4,.01)<3.3||T0.hit(x,y+1,z,Math.sin(a*.785),0,Math.cos(a*.785),3.4,.01)<3.3)return 1});let sd=7;const rn=()=>(sd=sd*16807%2147483647)/2147483647;const P=[];while(P.length<PTS&&C.length)P.push(C.splice(rn()*C.length|0,1)[0]);const M={},SK={};const sc=C_=>1;
for(const[x,y,z]of P){for(let a=0;a<8;a++){if(X&&X.lock||busy){document.querySelectorAll('.pkw').forEach(p=>p.out?p.out():p.remove());if(X&&X.quit){const q=X.quit();q&&q[1]()}st(3)}h.p.set(x,y+.05,z);h.v.set(0,0,0);h.down=0;const d=a*.785;if(T0.hit(x,y+2.4,z,Math.sin(d),0,Math.cos(d),3.6,.01)>3.5&&T0.hit(x,y+1,z,Math.sin(d),0,Math.cos(d),3.6,.01)>3.5)continue;__g.cyaw=d;key('KeyW',1);st(10);key('KeyW',0);const H_=C.r?1:1,me=h.p.clone(),rs=globalThis.C&&0;const q=me.clone(),L=T0.slv(q,null,4.4),e=Math.max(L,Math.hypot(q.x-me.x,q.z-me.z));let low=0;for(const[i,j]of[[0,0],[.4,0],[-.4,0],[0,.4],[0,-.4]]){const D=T0.hit(me.x+i,me.y+1.7,me.z+j,0,-1,0,3,.01);if(D<1.25)low=Math.max(low,1.7-D)}if(e>.28||low>.55){const k=[Math.round(me.x/3)*3,Math.round(me.y),Math.round(me.z/3)*3].join(' '),m=M[k]||(M[k]=[0,0,0]);m[0]++;m[1]=Math.max(m[1],e);m[2]=Math.max(m[2],low)}}
/* and can it leave */let mv=0;for(let a=0;a<8&&mv<1.5;a++){const p0=h.p.clone();__g.cyaw=a*.785;key('KeyW',1);st(9);key('KeyW',0);mv=Math.max(mv,Math.hypot(h.p.x-p0.x,h.p.z-p0.z))}if(mv<1)SK[[h.p.x|0,h.p.y|0,h.p.z|0].join(' ')]=mv.toFixed(2)}
return['spots '+Q.length+' tried '+P.length,Object.entries(M).sort((a,b)=>Math.max(b[1][1],b[1][2])-Math.max(a[1][1],a[1][2])).slice(0,16).map(([k,v])=>k+'  body '+v[1].toFixed(2)+' feet '+v[2].toFixed(2)+' x'+v[0]),Object.entries(SK).slice(0,8)]}""",[who,int(os.environ.get('PTS','220')),[float(v) for v in os.environ['START'].split(',')] if os.environ.get('START') else None])
        except Exception as x:print(LVN,who,'FAIL',str(x)[:260],flush=True);continue
        print('LEVEL',LVN,who,r[0],er[:2],flush=True);er.clear()
        for l in r[1]:print('    ',l)
        for l in r[2]:print('     STUCK',l)
print('END')
