# go through everything holes.py says is drawn without a box, and see what you really walk through. F=/tmp/holes_16.txt MIN=
import os
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=120000)
E("()=>{__g.R.render=()=>{};for(let i=0;i<330;i++)__g.step(.033)}")
L=[]
for q in open(os.environ.get('F','/tmp/holes_16.txt')).read().split('\n')[1:]:
    w=q.split()
    if len(w)>=7 and int(w[0])>=int(os.environ.get('MIN','24')) and float(w[5])<2.5 and float(w[3])<14 and float(w[4])<14 and float(w[6])-float(w[5])>.9:L.append([float(v) for v in w[:7]])
R=E("""L=>{const h=__g.h,o=[];for(const[n,x,z,w,d,lo,hi]of L){let thr=0,tr=0;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const r=Math.max(w,d)/2+3,X=x-a*r,Z=z-b*r,y=gnd(X,Z,1.5,2,.3);if(y<-1||y>1.4||wall(X,Z,y,.95))continue;tr++;h.p.set(X,y+.1,Z);h.v.set(0,0,0);let c=0,up=0;for(let i=0;i<60;i++){h.v.x=a*14;h.v.z=b*14;__g.step(.033);const u=(h.p.x-x)*a+(h.p.z-z)*b,s=(h.p.x-x)*b-(h.p.z-z)*a;if(Math.abs(u)<.5&&Math.abs(s)<Math.min(1.2,(a?d:w)/2+.4)){c=1;if(h.p.y>hi-.8)up=1}if(u>1)break}if(c&&!up)thr++}if(thr)o.push([n,x,z,w,d,lo,hi,thr+'/'+tr].join(' '))}return o}""",L)
open('/tmp/ghosts.txt','w').write('\n'.join(R));print(len(L),'tried',len(R),'walked through')
