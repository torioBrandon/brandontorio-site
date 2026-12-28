import os,json,time
E=pg.evaluate
IDS=[int(x) for x in os.environ['IDS'].split(',')]; N=int(os.environ.get('N','160'))
JS="""([lv,N,seed])=>{const g=__g,T=THREE,I=g.inp;let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;g.startLv(lv);for(let i=0;i<150;i++)g.step(.033);document.querySelectorAll('.evx').forEach(b=>b.click());(new Function(window.__sp))();for(let i=0;i<10;i++){g.step(.033);while(g.Q)g.nextLine()}I.bot=1;const h=g.h,P0=h.p.clone();const skip=new Set();for(const k in g.HM||{}){g.HM[k].r.traverse(o=>skip.add(o));g.HM[k].sh&&skip.add(g.HM[k].sh)}
 const rc=new T.Raycaster();rc.camera=g.cam;const cast=(o,d,far)=>{rc.set(o,d);rc.far=far;rc.near=0;for(const q of rc.intersectObjects(M,false)){const m=[].concat(q.object.material)[q.face&&q.face.materialIndex||0]||q.object.material;const rp=q.object.RR.position;if(Math.hypot(rp.x-h.p.x,rp.z-h.p.z)<1.4&&q.object.RR.type==='Group'&&(rp.x||rp.z))continue;if(m.side===T.BackSide||(m.transparent&&m.opacity<.5)||m.visible===false)continue;return q}return null};let M=[];const grab=()=>{M=[];g.S.traverseVisible(o=>{if(o.isMesh&&!o.isSkinnedMesh&&!skip.has(o)&&!o.isInstancedMesh&&o.geometry.attributes.position){let p=o,bad=0,R_=o;while(p){if(p.isSprite)bad=1;if(p.parent===g.S)R_=p;p=p.parent}o.RR=R_;if(!bad)M.push(o)}})};
 const out={thru:[],wall:[],n:0,mode:g.mode};let base=P0.clone();const trail=[P0.clone()];const v=new T.Vector3(),d=new T.Vector3();
 for(let t=0;t<N;t++){if(t%20===0)grab();if(g.mode!=='play')break;while(g.Q)g.nextLine();const from=trail[r()*trail.length|0];h.p.copy(from);h.v.set(0,0,0);I.x=I.y=0;for(let i=0;i<4;i++)g.step(.033);const p0=h.p.clone(),yaw=r()*6.283;d.set(Math.sin(yaw),0,Math.cos(yaw));
  let D=1e9,H=null;for(const y of[1.2,2.6]){v.copy(p0);v.y+=y;const q=cast(v,d,40);if(q&&q.distance<D){D=q.distance;H=q}}
  g.cyaw=yaw;I.y=1;I.x=0;let L=0,st=0,last=h.p.clone(),crossed=0;for(let i=0;i<46;i++){g.cyaw=yaw;I.y=1;g.step(.033);const m=(h.p.x-p0.x)*d.x+(h.p.z-p0.z)*d.z;const off=Math.abs((h.p.x-p0.x)*d.z-(h.p.z-p0.z)*d.x);if(off>.7||Math.abs(h.p.y-p0.y)>.7)break;if(m>D+.35)crossed=Math.max(crossed,m-D);if(m>D+3)break;if(m-L<.02)st++;else st=0;L=Math.max(L,m);if(st>6)break}
  I.y=0;out.n++;if(crossed&&D>.7)out.thru.push([H.point.x,H.point.y-p0.y,H.point.z,(H.object.RR.type==='Group'&&(H.object.RR.position.x||H.object.RR.position.z)?'G':'')+(H.object.name||H.object.geometry.attributes.position.count),'deep',+crossed.toFixed(1),+D.toFixed(1),H.object.material.color?H.object.material.color.getHexString():'',+yaw.toFixed(2),'from',+p0.x.toFixed(1),+p0.y.toFixed(1),+p0.z.toFixed(1)]);else if(st>6&&D>L+3)out.wall.push([h.p.x,h.p.y,h.p.z,+(D-L).toFixed(1),yaw]);
  if(!crossed&&isFinite(h.p.x)&&h.p.y>P0.y-30)trail.push(h.p.clone());if(trail.length>90)trail.splice(1+(r()*30|0),1)}
 return JSON.stringify(out)}"""
def dd(L):
    o=[]
    for a in L:
        if not any(abs(a[0]-b[0])+abs(a[2]-b[2])<3 for b in o): o.append(a)
    return o
i=26
for sp in json.loads(os.environ['SP']):
    E('s=>{window.__sp=s}',sp)
    t=time.time()
    try: o=json.loads(E(JS,[i,N,int(os.environ.get('SEED','7'))]))
    except Exception as e: print(i,'EXC',str(e)[:300],flush=True); continue
    f=lambda L:[[round(q,1) if isinstance(q,(int,float)) else q for q in a] for a in L]
    print(i,'n',o['n'],'thru',len(o['thru']),dd(sorted(f(o['thru']),key=lambda a:-a[5]))[:int(os.environ.get('SH','14'))],'WALL',len(o['wall']),f(o['wall'])[:10],round(time.time()-t),'s',flush=True)
