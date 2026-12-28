# who walks through things? env IDS, SECS ; REEL=1 for the title scenes
import os,json
E=pg.evaluate
E("""()=>{const g=__g;window.__hit={};window.__tag='';const V=new g.T.Vector3();window.__pp=(c,o)=>{if(!c||!c.r||!c.r.visible||c.r===window.__hero)return;let p=c.r;while(p){if(!p.visible)return;if(p.parent===null&&p!==g.S)return;p=p.parent}c.r.getWorldPosition(V);__n=(window.__n||0)+1;const L=c._l;c._l=[V.x,V.y,V.z];if(!L)return;const mv=Math.hypot(V.x-L[0],V.z-L[2]);if(mv<.02||mv>4)return;let b=0,w=null;for(const s of g.near(V.x,V.z)){if(s.y1<V.y+1.4||s.y0>V.y+4||s.ramp)continue;const dx=V.x-s.x,dz=V.z-s.z,a=Math.abs(dx*s.c-dz*s.s),d=Math.abs(dx*s.s+dz*s.c),q=Math.min(s.hx-a,s.hz-d);if(q>b){b=q;w=s}}if(b>.12){const k=__tag+'|'+[w.x,w.z,w.hx,w.hz,w.y1].map(v=>v.toFixed(1)).join(',');const q=__hit[k]=__hit[k]||{n:0,d:0,at:[V.x,V.y,V.z].map(v=>+v.toFixed(1))};q.n++;q.d=Math.max(q.d,+b.toFixed(2))}}}""")
def rep(t):
    r=E("()=>{const h=__hit;__hit={};return Object.entries(h).sort((a,b)=>b[1].n-a[1].n).map(([k,v])=>k+' n'+v.n+' d'+v.d+' @'+v.at.join('/'))}")
    print("==",t,len(r),"checked",E("()=>{const n=window.__n;window.__n=0;return n}")); [print('  ',x) for x in r[:int(os.environ.get('SH','10'))]]
if os.environ.get('REEL'):
    E("()=>{__g.titleUp();for(let i=0;i<3;i++)__g.REEL.up(.03)}")
    for n in(1,2,3,4,5,6,14,16,19):
        E("n=>{const R=__g.REEL;for(let k=0;k<=1;k+=.0025){if(!k)R.at(n,0);else R.up(11*.0025)}}",n); rep('reel %d'%n)
else:
    for n in json.loads(os.environ['IDS']):
        E("([n,s])=>{const g=__g;g.startLv(n);for(let i=0;i<5;i++)g.step(.033);g.WATCH.start(n);window.__hero=null;for(let i=0;i<s*30;i++){g.step(.033);if(i%30===0)__hero=g.C&&g.C.r}}",[n,int(os.environ.get('SECS','60'))]); rep(n)
