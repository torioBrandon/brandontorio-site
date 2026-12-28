s=open('bk_pg/shelf_before_cases.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i); s=s[:i]+new+s[j:]
cut("const SECT=","const STO=[","""const CASES=[{t:'Real Life',L:[1,3,4,14,2,15,12,19,30,26,32,31,33,5],w:[5,3],n:[[4,5,5],[3,3,3,3,2]],up:3.7},{t:'Simulated Life',L:[25,28,29,17],w:[2,2],n:[[2,2],[2,2]],up:9.4},{t:'Fantastical Worlds',L:[0,20,6,11,10,7,18],w:[3,3],n:[[1,3,3],[1,3,3]],up:8.6},{t:'Would You Rather',L:[8,9,13,21],w:[2,2],n:[[2,2],[2,2]],up:8.2},{t:'Puzzles',L:[23,24],w:[1,1],n:[[1,1],[1,1]],up:11}],CIN={};CASES.forEach((c,k)=>c.L.forEach(i=>CIN[i]=k));CIN[16]=-1;
/* where everything stands: v 0 is a wide screen, 1 is a phone held up */
const LAYC=v=>{let x=0;const P={},B=[];CASES.forEach((c,k)=>{const W=c.w[v]*8,N=c.n[v],R=N.length;if(k)x+=W/2+4.6;let q=0;const rows=[];N.forEach((n,a)=>{const y=2.2+(R-1-a)*7;rows.push({n,y});for(let j=0;j<n;j++)P[c.L[q++]]={x:x+(j-(n-1)/2)*8,y,a}});B.push({x,w:W,rows,top:2.2+R*7,h:2.2+R*7+c.up});x+=W/2+4.6});P[16]={x:0,y:B[0].h+.1,a:-1};return{P,B}};
""")
r("...(i===16?{x:0,r:3}:SPOT[i]||{x:-4,r:2,off:1})}));","...(CIN[i]===undefined?{off:1}:{})}));")
cut("/* the order the arrows go in */const SORD=","\nconst stoDone","/* the order the arrows go in */const SORD=[16,...CASES.flatMap(c=>c.L)];")
a=s.index(" const BOT=RY[RLO]");b=s.index(" s.add(new T.HemisphereLight(0xffe6c4")
s=s[:a]+open('cases3d.js').read()+s[b:]
r("0x4a3224,.42)","0x4a3224,.62)");r("new T.SpotLight(0xffd2a0,2.35,95,.72,.75,1.05)","new T.SpotLight(0xffd2a0,2.5,140,.78,.8,1)")
r("l2.position.set(20,8,14);s.add(l2);","l2.position.set(20,8,14);s.add(l2);const l3=new T.PointLight(0xffd9a0,0,11,1.6);s.add(l3);/* a gold line around the one you are on */const fr_=G();{const m=fr_.m=new T.MeshStandardMaterial({color:C('#ffb000'),emissive:C('#ff9500'),roughness:.3});for(const e of[-1,1]){bx(fr_,.17,6.5,.12,m,e*3.86,0,2.62,{nc:1});bx(fr_,7.9,.17,.12,m,0,e*3.2,2.62,{nc:1})}s.add(fr_)}")
r("FG.position.set(STO[i].x-(OLD[i]?OLD[i][0]:0),RY[STO[i].r]-(OLD[i]?OLD[i][1]:0),0);FG.visible=!STO[i].off;s.add(FG)};","FG.position.set(OLD[i]?-OLD[i][0]:0,OLD[i]?-OLD[i][1]:0,0);ND[i].visible=!STO[i].off;ND[i].add(FG)};")
r("let FG=s;const cell=","let FG=s;const ND=STO.map(()=>{const g=G();s.add(g);return g});const cell=")
r("g.position.set(o.x,RY[o.r],0);s.add(g);return{o,g,","ND[i].add(g);return{o,g,nd:ND[i],")
r("q.pl=bx(s,5,","q.pl=bx(q.nd,5,");r("dbr],q.o.x,RY[q.o.r]-.31,2.46);","dbr],0,-.31,2.46);")
r("q.st=add(s,","q.st=add(q.nd,");r("q.o.x+2.85,RY[q.o.r]-.31,2.44)}","2.85,-.31,2.44)}")
r("m.position.set(q.o.x,RY[q.o.r]+(F_?3.2:2.9),2.2);m.q=q.i;m.updateMatrixWorld();return m}).filter(m=>!STO[m.q].off);","m.position.set(0,F_?3.2:2.9,2.2);m.q=q.i;m.visible=false;q.nd.add(m);return m}).filter(m=>!STO[m.q].off);")
r("return{s,it,du,hit,l,l2,hw,hn,cam:","return{s,it,du,hit,l,l2,l3,cs,fr_,cam:")
a=s.index("const ray=new T.Raycaster()");b=s.index("const close=()=>{on=0;")
s=s[:a]+open('cases_nav.js').read()+s[b:]
a=s.index("const up=dt=>{t+=dt;const{s,it");b=s.index(" for(const q of it){const w=q.i===sel?1")
s=s[:a]+open('cases_cam.js').read()+s[b:]
a=s.index("cv.addEventListener('pointermove',e=>{if(!on)return;px=");b=s.index("const go_=()=>{const o=STO[sel]")
s=s[:a]+open('cases_ptr.js').read()+s[b:]
r("$('sfU').onclick=()=>{boot();vert_(1)};$('sfV').onclick=()=>{boot();vert_(0)};let wh_=0;","let wh_=0;")
r("if(n-wh_<260||Math.abs(e.deltaY)+Math.abs(e.deltaX)<8)return;wh_=n;if(Math.abs(e.deltaX)>Math.abs(e.deltaY))step_(e.deltaX>0?1:-1);else vert_(e.deltaY<0)}","if(Math.abs(e.deltaY)+Math.abs(e.deltaX)<10)return;const q=n-wh_<620;if(!q||n-wl_<90)wl_=n;if(q||n-wl_>1&&n-wl_<90)return;wh_=n;wl_=n;hop((Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY)>0?1:-1)}")
r("let wh_=0;","let wh_=0,wl_=0;")
r("if(k==='ArrowRight'||k==='KeyD')step_(1);else if(k==='ArrowLeft'||k==='KeyA')step_(-1);else if(k==='ArrowDown'||k==='KeyS')vert_(0);else if(k==='ArrowUp'||k==='KeyW')vert_(1);","if(k==='ArrowRight'||k==='KeyD')nb(1,0);else if(k==='ArrowLeft'||k==='KeyA')nb(-1,0);else if(k==='ArrowDown'||k==='KeyS')nb(0,-1);else if(k==='ArrowUp'||k==='KeyW')nb(0,1);")
open('shelf.js','w').write(s)
