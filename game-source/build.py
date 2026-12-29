s=open('index0.html').read(); k=open('kids.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("const HERO={\nwither"); j=s.index("const mkSkyler=()=>"); s=s[:i]+k+s[j:]
r("p=G.attributes.position,n=G.attributes.normal,col=rgb(h);","p=G.attributes.position,n=G.attributes.normal,col=h?rgb(h):null,vc=G.attributes.color;")
r("C.push(...col)}if(G.index)","if(col)C.push(...col);else C.push(vc.getX(i),vc.getY(i),vc.getZ(i))}if(G.index)")
r("[[LA([[.01,-.22],[.42*w,-.16],[.5*w,.05],[.46*w,.5],[.6*w,1.05],[.52*w,1.42],[.2,1.6],[.01,1.62]],14),o.top,0,0,0,0,0,0,1,1,.74],[LA(","[[LA(o.prof?o.prof.map(q=>[q[0]*w,q[1]]):[[.01,-.22],[.42*w,-.16],[.5*w,.05],[.46*w,.5],[.6*w,1.05],[.52*w,1.42],[.2,1.6],[.01,1.62]],o.prof?20:14),o.top,0,0,0,0,0,0,1,1,o.prof?.76:.74],...(o.prof?[[BALL,o.pant,0,-.12,0,0,0,0,.52*w,.3,.4*w]]:[]),...(o.belt===0?[]:[[LA(")
r("o.belt||'#4a3426',0,0,0,0,0,0,1,1,.78],[CYL,o.skin,0,1.62","o.belt||'#4a3426',0,0,0,0,0,0,1,1,.78]]),[CYL,o.skin,0,1.62")
r("C.head=put(C.tor,G(),0,2.18,0);C.head.add(melt([[LA(","C.head=put(C.tor,G(),0,o.hy||2.18,0);C.head.scale.setScalar(o.hs||1);C.head.add(melt(o.headg||[[LA(")
r(".25*(o.aw||1)]]));const f=put(u,G(),0,-.68,0)",".25*(o.aw||1)],...(o.armx||[])]));const f=put(u,G(),0,-.68,0)")
r("u.add(melt([[limb(.29*(o.lw||1),.23*(o.lw||1),lg),o.pant]]));","u.add(melt([[limb(.29*(o.lw||1),.23*(o.lw||1),lg),o.shin===o.skin&&o.legx?o.skin:o.pant],...(o.legx||[])]));")
# the yellow tail hangs from his belt now, so his own hair shows
r("_v.set(0,.5,-.78);C.head.localToWorld(_v)","_v.set(0,.12,-.42);C.hip.localToWorld(_v)")
r("_v.set(0,.5,-.78);c.head.localToWorld(_v)","_v.set(0,.12,-.42);c.hip.localToWorld(_v)")
r("br=braid(S,11,.25,'#ffc928','#f2a900',.29)","br=braid(S,8,.23,'#ffc928','#f2a900',.24)")
# classmates: Skyler and Ophelia get the same grade-school proportions
r("mk({w:.95,leg:1.16,skin:s,top:K","mk({w:.95,leg:1.02,hs:1.17,hy:2.28,skin:s,top:K")
r("mk({w:.86,leg:1.1,skin:'#e8bd98'","mk({w:.86,leg:.96,hs:1.17,hy:2.28,skin:'#e8bd98'")
r("HERO[k].make&&k==='claw'?4.35:k==='wither'?5:4.75,5.2)","HERO[k].fy,5.4)")
r("tk('sky',SKY_,5.1,6);tk('oph',OP,4.75,5.2)","tk('sky',SKY_,4.75,6.2);tk('oph',OP,4.5,5.6)")
pass
A,B,M=open('lore_a.js').read(),open('temples.js').read(),open('sham.js').read()
# plain (no outline) face parts and thin-lined locks
r("const INK=new T.MeshBasicMaterial({color:0x1d1826,side:T.BackSide});","const INK2=new T.MeshBasicMaterial({color:0x1d1826,side:T.BackSide});INK2.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normalize(normal)*.01;')};INK2.customProgramCacheKey=()=>'thin';\nconst INK=new T.MeshBasicMaterial({color:0x1d1826,side:T.BackSide});")
r("if(ink)o.add(new T.Mesh(g,INK))","if(ink)o.add(new T.Mesh(g,ink===2?INK2:INK))")
r("C.head.add(melt(o.headg||[[LA(","if(o.headx)C.head.add(melt(o.headx,TOON,0),melt(o.headl,TOON,2));C.head.add(melt(o.headg||[[LA(")
r("[[BALL,o.pant,0,-.12,0,0,0,0,.52*w,.3,.4*w]]","[[BALL,o.pant,0,-.14,0,0,0,0,.46*w,.3,.36*w]]")
r("C.tor.add(melt([[LA(o.prof","if(o.torx)C.tor.add(melt(o.torx,TOON,0));C.tor.add(melt([[LA(o.prof")
# heads are lit softly, so no hard shadow line cuts across a face
r("/* parts: [shape, colour,","const rampF=new T.DataTexture(new Uint8Array([196,196,196,232,232,232,255,255,255]),3,1,T.RGBFormat);rampF.minFilter=rampF.magFilter=T.NearestFilter;rampF.needsUpdate=true;const TOONF=new T.MeshToonMaterial({vertexColors:true,gradientMap:rampF});\n/* parts: [shape, colour,")
r("melt(o.headx,TOON,0)","melt(o.headx,TOONF,0)")
r("...face(o),...(o.hair||[])]));","...face(o),...(o.hair||[])],o.headg?TOONF:TOON));")
# the others get the same simple eyes
r("L.push([BALL,'#ffffff',s*.235*q,.06*q,z*.86,0,s*.2,0,.165*q,.225*q,.11*q],[BL2,e,s*.21*q,.04*q,z*1.03,0,s*.1,0,.085*q,.135*q,.05*q],[BL2,'#ffffff',s*.185*q,.1*q,z*1.115,0,0,0,.032*q]);","L.push([BALL,e,s*.225*q,.05*q,z*.985,0,s*.34,0,.088*q,.135*q,.055*q],[BL2,'#ffffff',s*.225*q-.03*q,.1*q,z*1.085,0,0,0,.034*q,.04*q,.02*q]);")
# shaman
i=s.index("const mkShaman=()=>"); j=s.index("const mkGhost=()=>"); s=s[:i]+M[M.index("const softT"):]+s[j:]
s=s.replace("const softT=","/* the Shaman has no body. Mostly he is a place where the light goes strange */\nconst softT=",1)
r("if(near2)faceTo(SH,h.p.x,h.p.z,dt);SH.r.rotation.y=SH.yaw;pose(SH,{staff:1,talk:spk==='sham'},dt);","SH.up(dt,near2||spk==='sham',spk==='sham');")
r("SH.yaw=2.2;SH.sh=mkSh(1.9);","SH.yaw=0;SH.sh=mkSh(1.9);SH.sh.visible=false;")
r("tk('sham',SH,4.75,7)","for(let i=0;i<60;i++)SH.up(.05,1,0);tk('sham',SH,3.7,12)")
r("'The Shaman blows his whistle. Shake it off and go again.'","'A whistle blows out of thin air. Shake it off and go again.'")
r("'The Shaman is waiting inside the railing.'","'Something is glowing inside the triangle railing.'")
r("ask:[['sham','Ah. You came. The whistle said you would. The whistle says that about everyone.'],","ask:[['sham','Ah. You came. No, do not look for me. I am not standing anywhere. I am mostly the light.'],me('A voice with no shape. Finally, somebody who gets it.','Hello, lamp.','Whoa! Who said that? The AIR said that?'),['sham','They call me the Shaman. Five TEMPLES are asleep on this field: Moon, Blood, Stone, Storm and Sun. Each one keeps a medallion. Each medallion lets you use its element. And each medallion is a KEY.'],['sham','There is a sixth temple, the big one. It has five locks. I need somebody with feet to go in there. You have feet.'],")
r("['sham','For the field. For the mail. For a quiet place to look at stars. GO.']","['sham','Moon. Blood. Stone. Storm. Sun. Five keys, round one neck. That has not happened since before there was a blacktop. Go to the big door.'],['sham','For the field. For the mail. For a quiet place to look at stars. GO.']")
r("'Laps are just circles that believe in you.']","'Laps are just circles that believe in you.','You can walk right through me. It tickles, but only on Tuesdays.']")
# the game is The Not Club; this is level one
r("<title>The Treacherous Skyler</title>","<title>The Not Club</title><meta name=\"claude:search\" content=\"The Not Club, a 3D cartoon adventure game in five levels with three friends: Witherwings, Clawfoot and Yellowtail. Explore a school field and five element temples whose medallions are powers and keys, chase a friend at run club, and shoot a short film at high school. Third person, with keyboard, touch and gamepad controls.\">")
r('<h1 class="big"><span>The Treacherous</span>Skyler</h1>','<h1 class="big"><span id="lvT">Level 1: The Treacherous Skyler</span>The Not Club</h1>')
r("ban('The End','...of Part One. The field is yours. Keep exploring.',4.5)","ban('Level 1 complete','The field is yours. Keep exploring.',4.5)")
r('font-size:clamp(40px,8.4vw,104px)','font-size:clamp(38px,7.2vw,84px)'); r('#title h1 span{display:block;font-size:.44em','#title h1 span{display:block;font-size:.4em')
exec(open('cast.py').read())
exec(open('lake.py').read())
# medallions
r("/* ---- the hero ---- */\n",A+"/* ---- the hero ---- */\n")
r("cars:1,music:1","med:[],cars:1,music:1")
r("HM[k].sh=mkSh(1.7)}","HM[k].sh=mkSh(1.7);necklace(HM[k])}wear();")
r("/* ===== menus ===== */",B+"/* ===== menus ===== */")
r("const fire=()=>{if(h.cd>0||h.down>0)return;","const fire=()=>{if(h.cd>0||h.down>0)return;if(!has(0)){nope(0);return}")
r("const special=()=>{if(h.scd>0||h.down>0)return;","const special=()=>{if(h.scd>0||h.down>0)return;if(!has(1)){nope(1);return}")
r("if(h.inv>0||mode!=='play'||busy)return 0;h.hp--;","if(h.inv>0||mode!=='play'||busy)return 0;if(has(2)&&!(h.skin>time)){h.skin=time+20;h.inv=1.3;sfx('ring');sfx('hit');shake=.3;burst(h.p.x,h.p.y+3,h.p.z,30,'#dcc79c',18);bub(C,'Stone skin!',1.4);hudUp();return 0}h.hp--;")
r("const run=H.run*(h.glide?1.12:1);","const run=H.run*(h.glide?1.12:1)*(has(3)?1.09:1);")
r("t.hit(1,h.p);hit=1","t.hit(has(4)?2:1,h.p);hit=1")
r("b.s.material.color.setHex(H.hue);","b.s.material.color.setHex(H.hue);b.g.scale.setScalar(has(4)?1.5:1);")
r("'</b> '+SV.stars.length+' / '+SP.length};","'</b> '+SV.stars.length+' / '+SP.length;$('meds').innerHTML=MED.map((m,i)=>medIcon(i,has(i)&&!(i===2&&h.skin>time))).join('')};") if "'</b> '+SV.stars" in s else r("$('stars').innerHTML='<b>★</b> '+SV.stars.length+' / '+SP.length};","$('stars').innerHTML='<b>★</b> '+SV.stars.length+' / '+SP.length;$('meds').innerHTML=MED.map((m,i)=>medIcon(i,has(i)&&!(i===2&&h.skin>time))).join('')};")
r('<div id="stars"></div></div>','<div id="stars"></div><div id="meds"></div></div>')
r("</style>","#meds{display:flex;gap:4px;margin-top:2px}.md{width:25px;height:25px;display:block}.md.on{filter:drop-shadow(0 0 4px rgba(255,216,74,.7))}#ml{display:flex;gap:6px;margin:0 0 12px}#ml div{flex:1;min-width:0;text-align:center;font-size:12px;line-height:1.2;font-weight:600;color:#b9add6}#ml .y{color:#fff}#ml svg{width:42px;height:42px;margin:0 auto 4px}@media (max-height:460px){.md{width:21px;height:21px}#ml svg{width:28px;height:28px}#ml{margin-bottom:6px}}</style>")
r("c.innerHTML='<h2 class=\"big\">Missions</h2>';","c.innerHTML='<h2 class=\"big\">Medallions</h2><div id=\"ml\">'+MED.map((m,i)=>`<div class=\"${has(i)?'y':''}\">${medIcon(i,has(i))}${m.n.split(' ')[0]}<br>${has(i)?m.s:'Asleep'}</div>`).join('')+'</div><h2 class=\"big\">Missions</h2>';")
r("if(M){M.end();M=null}talk(MS[i].ask,()=>begin(i))}","if(M){M.end();M=null}if(medFirst(i))return;talk(MS[i].ask,()=>begin(i))}")
r("if(SV.done<MS.length){const i=SV.done;talk(","if(medFirst(SV.done))return;if(SV.done<MS.length){const i=SV.done;talk(")
r("busy=0;talk(MS[i].win,()=>{","busy=0;talk(MS[i].win.concat(i<MED.length&&!has(i)?[['sham',MED[i].say]]:[]),()=>{")
r("else if(SV.done<MS.length)G_={p:SH.r.position,l:'See the Shaman'}","else if(TP){const t=TP.q.goal&&TP.q.goal(TP.w);G_=TP.out||TP.q.circ?null:t||{p:TP.w.alt||h.p,l:'Reach the '+MED[Math.min(4,TP.i)].n}}else if(owed()>=0){const i=owed();G_={p:SHR[i].f,l:'Enter '+TW1[i].n.replace('The','the')}}else if(SV.done===6&&doorAsk)G_={p:GATE.f,l:'Open the last temple'};else if(SV.done<MS.length)G_={p:SH.r.position,l:SV.done?'Go back to the Shaman':'Follow the strange light'}")
r("const goalNow=()=>{G_=null;if(mode!=='play')return;","const goalNow=()=>{G_=null;if(mode!=='play')return;if(LX){G_=LX.goal&&LX.goal();beam.visible=false;return}")
r("folks(dt);stars(dt);","if(LX)LX.always&&LX.always(dt);else{if(TP)templeTick(dt);if(!TP||TP.q.circ)folks(dt);if(!TP){shrines(dt);stars(dt)}}if(h.skin&&h.skin<time){h.skin=0;hudUp()}")
r("$('bS').textContent=H.sp;","$('bS').textContent=H.sp;btns();")
r("Space jumps, F blasts, Shift is your special move, E talks and reads.","Space jumps, E talks and reads. Medallions wake up F to blast and Shift for your special move.")
r("z:'See you there'}];","z:'See you there'},\n{n:2,f:'The Squad of Trickiness',d:'squad',s:'Medallion inspection',t:`It has come to our attention that you are wearing a MEDALLION.\n\nWe also have a medallion. Ours is a jar lid. It gives us the power to have a jar with no lid.\n\nPlease do not touch the red one if you are ticklish. It knows.`,z:'The Squad (jar enthusiasts)'}];")
r("window.__g={h,","window.__g={lk:(a,p)=>{cyaw=a;cpit=p},HP_,GN_,altH,pickWho,FNAME,dpv:0,SP,P2,h,HPL_:()=>HPL,HTOY,hNear,HN,HE,HU,HK,hPath,gnd,wall,finish,uses,TW1,SHR,GATE,enterT,leaveT,takeMed,goLevel,HM,LEVELS,get TP(){return TP},get LX(){return LX},get hk(){return hk},MED,has,owed,wear,SH,goalNow,")
pass

import os
L,L2,L3=[open(f).read() for f in('levels.js','lv2.js','lv3.js')]
L4=open('lv4.js').read() if os.path.exists('lv4.js') else ''
if os.environ.get('ONLY1'):L2=L3=L4=''
# My House is level 2 now, so the others move up by one
L2=L2.replace('LEVELS[2]','LEVELS[3]').replace('LV===2','LV===3').replace("'Level 2 complete'","'Level 3 complete'")
L3=L3.replace('LEVELS[3]','LEVELS[4]').replace('LV===3','LV===4').replace("'Level 3 complete'","'Level 4 complete'")
L4=L4.replace('LEVELS[4]','LEVELS[5]').replace('LV===4','LV===5')
LH='' if os.environ.get('ONLY1') else open('house18.js').read()+open('lvh.js').read()
r("const R1=.95;","let R1=.95;")
r("const gnd=(x,z,y,up=1.5,r=.35)=>{let b=0;","const gnd=(x,z,y,up=1.5,r=.35)=>{let b=LX&&LX.base?LX.base(x,z):0;")
LS=open('bang.js').read()+open('lvsp.js').read()
# the dog came first, so what people see is one more than what the code calls it
for q in(3,2,1):pass
def up(t,a):
    return t.replace("'Level %d complete'"%a,"'Level %d complete'"%(a+1))
LH=up(LH,2);L2=up(L2,3);L3=up(L3,4);L4=up(L4,5)
r("/* ===== menus ===== */",L+open('kids2.js').read()+open('fight.js').read()+LS+LH+L2+open('lvhw.js').read()+open('lvdbz.js').read()+open('lvx.js').read()+''.join(open(f).read() for f in('lvcity.js','lvbad.js','trik.js','lvbob.js','lvvivek.js','lvmeat.js','lvpets.js','lvwyr.js','lvatx.js','lvsome.js','lvduel.js','lvhyd.js','lvnan.js','lvpk.js','lvbro.js','lvch.js','cast2.js','cast3.js','lvund.js','planets.js','hd.js','lvfree.js','lvb2m.js','lvb2.js') if os.path.exists(f))+"/*@LIFE@*/\n/* ===== menus ===== */")
r("/* ---- to the card ---- */",open('shrine.js').read()+"/* ---- to the card ---- */")
i=s.index("const MT={};for(const k in BT){"); j=s.index("\n",i); ln=s[i:j]
ln=ln.replace("const MT={};for(const k in BT){","const MT={},flush=par=>{for(const k in BT){").replace("const m=new T.MeshLambertMaterial(","const m=MT[k]||new T.MeshLambertMaterial(").replace("S.add(q)}","par.add(q)}};flush(S);")
s=s[:i]+ln+s[j:]
r("const CSZ=16,GR=new Map(),gk=","let GR=new Map();const CSZ=16,gk=")
r("h.p.x=cl(h.p.x,X0+2,X1-2);h.p.z=cl(h.p.z,Z0+2,Z1-2);","h.p.x=cl(h.p.x,BD[0],BD[1]);h.p.z=cl(h.p.z,BD[2],BD[3]);if(TP&&TP.q.circ){const x=h.p.x+115,z=h.p.z-200,l=Math.hypot(x,z);if(l>84){h.p.x=x/l*84-115;h.p.z=z/l*84+200}}")
r("let cyaw=Math.PI,","let BD=[X0+2,X1-2,Z0+2,Z1-2];let cyaw=Math.PI,")
r("const go=!busy&&h.down<=0&&mode==='play';","const go=!busy&&h.down<=0&&mode==='play'&&!(LX&&LX.lock);")
r("if(go&&inp.fp){M&&M.fire&&M.fire()||fire()}if(go&&inp.sp)special();","if(LX){if(!busy&&mode==='play'){if(inp.fp)LX.fire&&LX.fire();if(inp.sp)LX.special&&LX.special()}}else{if(go&&inp.fp){M&&M.fire&&M.fire()||fire()}if(go&&inp.sp)special()}")
r("const run=H.run*(h.glide?1.12:1)*(has(3)?1.09:1);","const run=LX&&LX.run?LX.run():H.run*(h.glide?1.12:1)*(has(3)&&!LX?1.09:1);")
r("h.glide=hk==='wither'&&","h.glide=hk==='wither'&&LV===1&&")
r("if(h.stomp){g=h.v.y>0?60:190}","if(h.stomp){g=h.v.y>0?60:190}else if(TP&&TP.q.grav)g*=TP.q.grav;")
r("h.p.set(TRI[0]+14,0,TRI[1]-12);h.v.set(0,0,0);M&&M.out&&M.out()","if(TP&&!TP.q.circ){const s=TP.w.safe[TP.sf];h.p.set(s[0],s[1],s[2])}else if(TP)h.p.set(-115,0,235);else h.p.set(TRI[0]+14,0,TRI[1]-12);h.v.set(0,0,0);M&&M.out&&M.out()")
r("const openAt=(x,z,r=8)=>{","const openAt=(x,z,r=8)=>{if(TP&&TP.q.circ&&Math.hypot(x+115,z-200)>68)return 0;")
r("const td=Math.hypot(want.x-TREE[0],want.z-TREE[1]);if(td<42)","const td=Math.hypot(want.x-TREE[0],want.z-TREE[1]);if(td<42&&!TP&&LV===1)")
r("const uses=()=>{use=null;if(mode!=='play'||busy)return;","const uses=()=>{use=null;if(mode!=='play'||busy)return;if(LX){const u=LX.use&&LX.use();if(u)use=u;return}{const u=DUEL.use();if(u){use=u;return}}{const u=tuse();if(u){use=u;return}if(TP&&!TP.q.circ)return}")
r("const song=n=>playSong(n||(M&&M.song)||forced||'field');","const song=n=>playSong(n||(LX&&LX.song)||(M&&M.song)||forced||'field');")
r("const idle=dt=>{if(M||busy","const idle=dt=>{if(M||TP||busy")
r("if(OP.seat===0&&!busy&&!M&&banT<=0)homeAll();","if(!LX&&OP.seat===0&&!busy&&!M&&banT<=0){homeAll();leaveT()}")
r("if(!busy){M&&M.tick(dt);blasts(dt);tires(dt);rings(dt);idle(dt)}cars(dt);uses()","if(!busy){if(LX){LX.tick(dt);rings(dt)}else{M&&M.tick(dt);blasts(dt);tires(dt);rings(dt);idle(dt)}}if(!LX)cars(dt);uses()")
r("const begin=i=>{wipe();","const begin=i=>{if(i===6){enterT(5);OP.r.visible=false}else if(TP)leaveT();wipe();")
r("talk(MS[i].ask,()=>begin(i))}else talk(","talk(MS[i].ask,()=>{if(i===6){doorAsk=1;ban('The last temple','Five keys. Five locks. The big door by the blacktop.',3.4)}else begin(i)})}else talk(")
r("OP.seat=0;OP.book.visible=false;OP.r.position.set(h.p.x+1,","OP.r.visible=true;OP.seat=0;OP.book.visible=false;OP.r.position.set(h.p.x+1,")
r("const homeAll=()=>{if(!OP.seat){","const homeAll=()=>{OP.r.visible=true;if(!OP.seat){")
r("cut=null;d&&d();return}let[w,t]=l;","cut=null;d&&d();return}let[w,t]=l;")
r("const who={sham:SH,oph:OP,gh:GH,sky:SKY_,me:C}[spk];","const who=(LX&&LX.cast&&LX.cast[spk])||HM[spk]||{sham:SH,oph:OP,gh:GH,sky:SKY_,me:C}[spk];")
r("$('stars').innerHTML='<b>★</b> '+SV.stars.length+' / '+SP.length;","$('stars').innerHTML=LX?LX.line():'<b>★</b> '+SV.stars.length+' / '+SP.length;")
r("$('gD').textContent=d<6?","$('gD').textContent=g.d||(d<6?"); r(":Math.round(d)+' feet';",":Math.round(d)+' feet');")
# the ghost has a name
s=s.replace("Dwindle the Ghost","Mark the Ghost").replace("Dwindle","Mark")
r("const moods=dt=>{","const moods=dt=>{if(LX||(TP&&!TP.q.circ))return;")
r('h.v.set(Math.sin(a)*16,14,Math.cos(a)*16);h.gr=0;h.down=.7;','{const k=TP&&!TP.q.circ?8:16;h.v.set(Math.sin(a)*k,k===8?10:14,Math.cos(a)*k)}h.gr=0;h.down=TP&&!TP.q.circ?.3:.7;')
r('#goal{top:calc(62px + var(--sat))','#goal{top:calc(104px + var(--sat))'); r('#bar{top:calc(118px + var(--sat));width:70vw}','#bar{top:calc(158px + var(--sat));width:70vw}')
r("const camera=dt=>{","const camera=dt=>{if(LX){const f=LX.cam;if(f){f(dt);return}}")
r("hudT=.05;HUD()}R.render(S,cam)","hudT=.05;HUD()}R.render(S,cam);if(LX&&LX.after)LX.after()")
r("C.sh.scale.set(q,1,q);if(hk","C.sh.scale.set(q,1,q);C.sh.visible=true;if(hk")
r("</style>",".film .ab,.film #goal{display:none!important}#vf{position:absolute;inset:0;display:none}#vf.on{display:block}#vf i{position:absolute;width:46px;height:46px;border:4px solid #fff;opacity:.9}#vf.ok i{border-color:#6dff7a}#vf i:nth-of-type(1){left:14%;top:16%;border-right:0;border-bottom:0}#vf i:nth-of-type(2){right:14%;top:16%;border-left:0;border-bottom:0}#vf i:nth-of-type(3){left:14%;bottom:16%;border-right:0;border-top:0}#vf i:nth-of-type(4){right:14%;bottom:16%;border-left:0;border-top:0}#vf b{position:absolute;left:calc(14% + 16px);top:calc(16% + 12px);color:#ff4a4a;font-size:18px;text-shadow:0 1px 3px #000}#vf span{position:absolute;left:0;right:0;bottom:calc(16% + 24px);text-align:center;font-size:17px;text-shadow:0 1px 4px #000}#vf u{position:absolute;left:30%;right:30%;bottom:calc(16% + 10px);height:6px;border-radius:3px;background:rgba(0,0,0,.45);overflow:hidden}#vf s{display:block;height:100%;width:0;background:#ff4a4a}</style>")
# straight lettering
r("#ban.on{opacity:1;transform:rotate(-2deg)}","#ban.on{opacity:1;transform:none}"); r("transform:scale(1.3) rotate(-2deg)","transform:scale(1.25)"); r("#6a1a72;transform:rotate(-3deg);text-wrap","#6a1a72;text-wrap")
r("</style>","body:not([data-lv='1']) #hearts,body:not([data-lv='1']) #meds{display:none}#stars small{font-size:13px;color:#d9ccff}#lvs{display:flex;gap:8px;width:min(820px,100%);margin-bottom:8px}#lvs button{flex:1;min-width:0;min-height:46px;background:var(--pan);border-radius:12px;padding:6px 10px;text-align:left;border:3px solid transparent;font-size:14px;line-height:1.2}#lvs b{display:block;color:var(--sun);font-size:13px}#lvs button[aria-pressed=true]{border-color:var(--sun);background:rgba(52,34,92,.94)}@media (max-width:640px) and (orientation:portrait){#lvs{display:grid;grid-template-columns:1fr 1fr;gap:6px}}@media (max-height:460px){#lvs{margin-bottom:5px}#lvs button{min-height:38px;padding:3px 8px;font-size:12.5px}}</style>")
r('<div id="bot"><div id="pick">','<div id="bot"><div id="lvs"></div><div id="pick">')
# title and level picking
r("const titleUp=()=>{mode='title';","const LVN=()=>[[1,'The Treacherous Skyler'],...Object.keys(LEVELS).map(k=>[+k,LEVELS[k].n])];let pickLv=1;const titleUp=()=>{if(LV!==1)goLevel(1);leaveT();mode='title';document.body.dataset.lv=1;")
r("$('go').textContent=SV.done?'Keep playing':'Start'};","const V=$('lvs');V.innerHTML='';for(const[n,t]of LVN()){const b=document.createElement('button');b.innerHTML=`<b>Level ${n}</b>${t}`;b.setAttribute('aria-pressed',n===pickLv);b.onclick=()=>{boot();pickLv=n;sfx('page');for(const q of V.children)q.setAttribute('aria-pressed',q===b);$('lvT').textContent=`Level ${n}: ${t}`;$('go').textContent=n===1&&SV.done?'Keep playing':'Start'};V.appendChild(b);if(n===pickLv)$('lvT').textContent=`Level ${n}: ${t}`}V.style.display=V.children.length>1?'':'none';$('go').textContent=pickLv===1&&SV.done?'Keep playing':'Start'};")
r("$('go').onclick=()=>{boot();save();play()};","const startLv=n=>{pickLv=n;if(LV!==n||LX){goLevel(1)}if(n===1){play();return}mode='play';$('title').style.display='none';$('hud').classList.remove('off');setHero(hk);h.hp=H.hearts;h.stomp=h.dash=h.slide=0;h.jn=0;goLevel(n);$('bS').textContent=LX.sp||'Move';$('bF').textContent=LX.fb||'Blast';for(const[b,k]of[['bF','fire'],['bS','special']])$(b).style.display=LX[k]?'':'none';hudUp();song()};$('go').onclick=()=>{boot();save();startLv(pickLv)};")
r("$('bS').textContent=H.sp;btns();","$('bS').textContent=H.sp;$('bF').textContent='Blast';document.body.dataset.lv=1;btns();")
i=s.index("const menuUp=()=>{"); 
r("const c=$('card');c.innerHTML='<h2 class=\"big\">Medallions</h2>","const c=$('card');const lvRow=()=>{const h_=document.createElement('h2');h_.className='big';h_.textContent='Levels';h_.style.marginTop='14px';c.appendChild(h_);for(const[n,t]of LVN()){const b=document.createElement('button');b.className='m';b.innerHTML=`${t}<span>${n===LV?(n===1?'You are here':'Start over'):'Level '+n}</span>`;b.disabled=n===LV&&n===1;b.onclick=()=>{closeMenu();mode='play';startLv(n)};c.appendChild(b)}};if(LX){c.innerHTML='<h2 class=\"big\">'+LEVELS[LV].n+'</h2><p style=\"margin:0;font-weight:500\">'+LEVELS[LV].d+'</p>'}else{c.innerHTML='<h2 class=\"big\">Medallions</h2>")
r("talk(MS[i].ask,()=>begin(i))};c.appendChild(b)});const r=","talk(MS[i].ask,()=>begin(i))};c.appendChild(b)})}lvRow();const r=")
r("closeMenu();homeAll();if(M){M.end();M=null}if(medFirst(i))return;","closeMenu();if(M){M.end();M=null}homeAll();leaveT();if(medFirst(i))return;")
r("add(()=>SV.cars?'Surprise cars on'","if(TP&&!TP.q.circ){const b=document.createElement('button');b.className='q';b.textContent='Leave the temple';b.onclick=()=>{closeMenu();leaveT()};r.appendChild(b)}if(!LX)add(()=>SV.cars?'Surprise cars on'")
r("x.textContent='Back to the field'","x.textContent='Keep playing'")
r("ban('Level 1 complete','The field is yours. Keep exploring.',4.5)","{ban('Level 1 complete',LVN().length>1?'Level 2 is in the menu. The field is still yours.':'The field is yours. Keep exploring.',4.5)}")
r("tk('oph',OP,4.5,5.6)","tk('oph',OP,4.35,5.9)")
r('</style>','.hs{position:fixed;left:0;top:0;z-index:3;background:var(--sun);color:var(--ink);border-radius:18px;padding:8px 14px;min-height:36px;font-weight:800;font-size:15px;line-height:1.2;white-space:nowrap;box-shadow:0 2px 10px rgba(0,0,0,.35)}.white #ban{color:#7a2fd0;text-shadow:0 3px 0 #e6d2ff}.fp #stk,.fp #bJ,.fp #bF,.fp #bS{display:none!important}.fp #look{left:0;width:auto;top:0}.white #stars{color:#3a2a5e;text-shadow:none}.white #stars b{color:#8a3fd0}.white #stars small{color:#5a4a80}.white .bub{box-shadow:0 0 0 3px #2a1f45}</style>')
r("const step=dt=>{time+=dt;","const step=dt=>{if(LX&&LX.ts>0)dt*=LX.ts;time+=dt;")
# the title screen is a reel of every place
i=s.index("const titleCam=dt=>{"); j=s.index("\n",i); s=s[:i]+"const titleCam=dt=>REEL.up(dt);"+s[j:]
r("/* ===== menus ===== */",open('reel.js').read()+"/* ===== menus ===== */")
r("const startLv=n=>{pickLv=n;","const startLv=n=>{REEL.stop();pickLv=n;")
r("b.onclick=()=>{boot();setHero(k);HM[k].ch=1.6;","b.onclick=()=>{boot();setHero(k);REEL.go(1);HM[k].ch=2.4;")
r("b.onclick=()=>{boot();pickLv=n;","b.onclick=()=>{boot();pickLv=n;REEL.go(n);")
r("window.__g={","window.__g={REEL,MKA,pose,S,T,")
# Poncho is Level 1: everybody else is one later on screen
r("h.stomp){g=h.v.y>0?60:190}else if(TP","h.stomp){g=h.v.y>0?60:190}else if(LX&&LX.grav)g*=LX.grav();else if(TP")
r("<b>Level ${n}</b>${t}","<b>Level ${NUM(n)}</b>${t}"); r("`Level ${n}: ${t}`","`Level ${NUM(n)}: ${t}`",2); r("'Level '+n","'Level '+NUM(n)")
r("ban('Level 1 complete',LVN()","ban('Level 2 complete',LVN()"); r("'Level 2 is in the menu.","'Level 3 is in the menu.")
r('<span id="lvT">Level 1: The Treacherous Skyler','<span id="lvT">Level 1: Poncho and the Big Bang')
r("[+k,LEVELS[k].n])];","[+k,LEVELS[k].n])].sort((a,b)=>a[0]-b[0]),NUM=n=>LVN().findIndex(q=>q[0]===n)+1;")
r("let pickLv=1;","let pickLv=SV.sp?1:0;")
r("adventure game in five levels","adventure game"); r("Explore a school field","Start before the universe with a dog named Poncho, then explore a school field")
r("jump:()=>X(280,","gurgle:()=>{X(90,0,.5,'sine',.5,{to:55,vib:1});X(140,.12,.3,'triangle',.3,{to:70});X(70,.35,.45,'sine',.5,{to:120})},pfft:()=>{X(210,0,.34,'sawtooth',.16,{to:120,cut:900});H(0,.3,700,.16,{ty:'bandpass',to:350})},bang:()=>{X(150,0,3.6,'sine',1.3,{to:20});X(62,0,3.2,'sawtooth',.7,{to:21,cut:420});X(41,.05,4,'square',.4,{to:20,cut:260});H(0,4.4,3600,1.1,{ty:'lowpass',to:70});H(0,.5,1200,.9);H(.1,3,6500,.3,{to:900});[55,82.4,110,164.8,220,277,329.6,440,554].forEach((f,i)=>X(f*1.5,.5+i*.05,4.4,'sawtooth',.075,{to:f,cut:1500,a:.5,vib:1}))},boom2:()=>{X(110,0,2,'sine',1.1,{to:22});X(80,0,1.4,'sawtooth',.5,{to:24,cut:500});H(0,2.2,2600,.8,{ty:'lowpass',to:80});H(.02,.6,4000,.35)},suck:()=>{X(40,0,2,'sawtooth',.3,{to:900,cut:1800,a:1.3});X(80,0,2,'sine',.4,{to:2200,a:1.5});H(0,2,200,.5,{ty:'bandpass',to:6000,q:2})},ding:()=>{X(1174,0,.5,'sine',.3);X(1760,.02,.35,'sine',.14);X(2349,.04,.2,'sine',.08)},bark:()=>{X(230,0,.16,'sawtooth',.5,{to:120,cut:1100});H(0,.1,800,.3,{ty:'bandpass'});X(210,.24,.2,'sawtooth',.5,{to:95,cut:1000})},yell:()=>{X(520,0,.42,'sawtooth',.18,{to:760,cut:2200});X(530,.02,.4,'square',.08,{to:740})},warm:()=>{[330,415,494].forEach((f,i)=>X(f,i*.08,.3,'triangle',.24));H(0,.5,500,.2,{ty:'bandpass',to:1800})},cool:()=>{[1568,1319,1047,1319].forEach((f,i)=>X(f,i*.07,.3,'sine',.16))},grow:()=>{X(110,0,.9,'triangle',.4,{to:440});X(55,0,.9,'sawtooth',.2,{to:220,cut:700})},splat:()=>{H(0,.2,500,.6,{ty:'lowpass'});X(300,0,.16,'sine',.4,{to:60})},sniff:()=>H(0,.09,2200,.12,{ty:'bandpass'}),\n jump:()=>X(280,")
r("gurgle:()=>{","boom:()=>{X(100,0,.9,'sine',.8,{to:26});H(0,.9,1800,.5,{ty:'lowpass',to:90})},drill:()=>{X(180,0,.7,'sawtooth',.2,{to:320,cut:1600});X(186,0,.7,'square',.08,{to:330})},growl:()=>{X(90,0,1.1,'sawtooth',.6,{to:52,cut:600});X(63,0,1.1,'square',.3,{to:40,cut:400})},gurgle:()=>{")
# one title screen: the reel, the name of what you are looking at, and Play Game
r('<span id="lvT">Level 1: Poncho and the Big Bang</span>','')
r('<div id="lvs"></div><div id="pick"></div>','')
i=s.index('<p id="ctl">'); j=s.index('</p>',i)+4; s=s[:i]+s[j:]
i=s.index("const P=$('pick');P.innerHTML='';"); j=s.index("};\n",i); s=s[:i]+""+s[j:]
r("const titleUp=()=>{","let SHF;const nameUp=()=>{};const titleUp=()=>{")
r("$('go').onclick=()=>{boot();save();startLv(pickLv)};","$('go').onclick=()=>{boot();save();sfx('page');SHF.open()};")
r("h_.textContent='Levels';","h_.textContent='Stories';"); r("'You are here':'Start over'):'Level '+NUM(n)}","'You are here':'Start over'):'Play'}")
r("add(()=>'Change hero',()=>titleUp());","if([2,24,15].includes(LV))add(()=>'Be somebody else',()=>{closeMenu();mode='play';startLv(LV===2?2:24)});else if(LV!==5)add(()=>'Play as: '+HERO[hk in HERO&&HERO.propertyIsEnumerable(hk)?hk:SV.hero].name,()=>{const K_=Object.keys(HERO),n=K_[(K_.indexOf(SV.hero)+1)%K_.length];SV.hero=n;save();if(LX){SV.hero=n;closeMenu();mode='play';hk=n;const lv=LV;goLevel(1);setHero(n);startLv(lv)}else{setHero(n);hudUp();btns()}});add(()=>'Bookshelf',()=>{titleUp();SHF.open()});add(()=>'Main menu',()=>titleUp());")
import re
s=re.sub(r"ban\('Level \d complete'","ban('The End'",s); s=re.sub(r"const nm='Level '\+NUM\(4\)\+' complete'","const nm='The End'",s)
s=s.replace("'Level 3 is in the menu. The field is still yours.'","'The field is still yours.'")
r("</style>","#stry{display:flex;align-items:center;justify-content:center;gap:6px;color:#fff;width:min(620px,100%)}#stry b{flex:1;text-align:center;font-size:clamp(20px,2.6vw,28px);line-height:1.15;text-shadow:0 2px 12px #000}#stry button{background:none;color:var(--sun);font-size:26px;width:54px;height:54px;padding:0;text-shadow:0 2px 10px #000}#go{font-size:30px;padding:14px 52px}</style>")
# a plain click hits things in the fights
r("lookEnd=e=>{if(look0&&look0.id===e.pointerId)look0=null}","lookEnd=e=>{if(look0&&look0.id===e.pointerId){if(e.type==='pointerup'&&e.pointerType==='mouse'&&LX&&LX.clk&&Math.hypot(e.clientX-look0.x0,e.clientY-look0.y0)<9)inp.fp=1;look0=null}}")
r("look0={id:e.pointerId,x:e.clientX,y:e.clientY};","look0={id:e.pointerId,x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY};")
# the film is shot at the real playground: same world, no temples
r("const w=n===1?null:WD[n]||(WD[n]=newWorld(LEVELS[n].build));W1.visible=CAST.visible=n===1;","const hm=n===1||!!LEVELS[n].home,w=hm?null:WD[n]||(WD[n]=newWorld(LEVELS[n].build));W1.visible=hm;CAST.visible=n===1;")
sh=open('shrine.js').read(); assert s.count(sh)==1
s=s.replace(sh,"const BT0={};for(const k in BT){const b=BT[k];BT0[k]=[b.p.length,b.n.length,b.u.length,b.c.length,b.i.length]}const SO0=SO.length;\n"+sh+"const BTT={},TSO=SO.slice(SO0);for(const k in BT){const b=BT[k],o=BT0[k]||[0,0,0,0,0];if(b.p.length>o[0])BTT[k]={p:b.p.splice(o[0]),n:b.n.splice(o[1]),u:b.u.splice(o[2]),c:b.c.splice(o[3]),i:b.i.splice(o[4]).map(i=>i-o[0]/3)};if(!b.p.length)delete BT[k]}\n")
r("MT[k]=m;const q=new T.Mesh(g,m);q.matrixAutoUpdate=false;par.add(q)}};flush(S);","MT[k]=m;const q=new T.Mesh(g,m);q.matrixAutoUpdate=false;par.add(q)}};flush(S);const TMPG=new T.Group();{const a={...BT};for(const k in BT)delete BT[k];Object.assign(BT,BTT);flush(TMPG);for(const k in BT)delete BT[k];Object.assign(BT,a);S.add(TMPG)}")
r("const goLevel=n=>{","let tmOn=1;const temples=on=>{on=on?1:0;if(tmOn===on)return;tmOn=on;const g=GR;GR=GR1;for(const o of TSO)on?ins(o):del(o);GR=g;TMPG.visible=!!on;for(const o of TMX){if(on)o.visible=o.userData.tv!==false;else{o.userData.tv=o.visible;o.visible=false}}};const goLevel=n=>{")
i=s.index("/* doors on the field */"); j=s.index("const gateOn=",i); s=s[:i]+"const TMX=[],W1n=W1.children.length;"+s[i:j]+"for(const o of W1.children.slice(W1n))TMX.push(o);TMX.push(starM);\n"+s[j:]
r("window.__g={","window.__g={startLv:n=>startLv(n),SHF,HM,ODD,NBK,bobMan,hydMan,BOBS,stick,melt,TOON,TOON2,INK2,CUBE,BALL,CYL,CONE,badM,badX,smile,grump,nukMan,scribMan,")
r("const draw=dt=>{","const draw=dt=>{if(mode==='shelf'){SHF.up(dt);return}")
r("faces();size();titleUp();",open('shelf.js').read().replace("const SHF=","SHF=")+"faces();size();titleUp();")
r('id="go" class="big">Start','id="go" class="big">Play Game')
r("</style>",".pad{display:grid;grid-template-columns:44px 44px;grid-template-areas:'u u' 'l r' 'd d';gap:4px;justify-items:center}#sfU{grid-area:u}#sfP{grid-area:l}#sfN{grid-area:r}#sfV{grid-area:d}.pad .ar{width:44px;height:36px;min-height:36px;padding:0}@media(pointer:coarse){.pad .ar{height:44px;min-height:44px}}@media(max-height:480px){.pad{grid-template-columns:repeat(4,40px);grid-template-areas:'l u d r'}.pad .ar{width:40px}}#shelf{position:fixed;inset:0;display:none;flex-direction:column;justify-content:space-between;align-items:center;pointer-events:none;padding:calc(12px + var(--sat)) 12px calc(14px + var(--sab));z-index:4;font-family:Georgia,'Times New Roman',serif}#shelf>*{pointer-events:auto}#shelf button{font-family:inherit}#sfB{align-self:flex-start;background:rgba(24,14,8,.82);color:#f4e6c8;border-radius:10px;padding:9px 16px;min-height:44px;font-size:16px;font-weight:700}#sfC{display:flex;align-items:center;gap:14px;background:rgba(24,14,8,.9);color:#f4e6c8;border-radius:14px;padding:12px 14px;width:min(780px,100%);box-sizing:border-box;box-shadow:0 0 0 1px rgba(217,174,82,.45),0 10px 30px rgba(0,0,0,.45)}#sfX{flex:1;min-width:0}#sfS{font-size:14px;color:#d9ae52}#sfT{margin:1px 0 3px;font-size:clamp(21px,3vw,29px);line-height:1.1;font-weight:700;color:#fff6e0}#sfD{margin:0;font-size:16px;line-height:1.35}#sfG{background:#e3b64f;color:#2b1a08;border-radius:10px;font-size:19px;font-weight:700;padding:12px 26px;min-height:48px;white-space:nowrap}#sfG:disabled{background:#5b4a34;color:#d8c8a8}#shelf .ar{background:none;color:#e3b64f;font-size:30px;line-height:1;width:44px;height:48px;padding:0;flex:none}@media (max-width:640px){#sfC{flex-wrap:wrap;gap:8px 6px;padding:12px 10px}#sfX{flex:1 1 60%;text-align:center;order:2}#sfP{order:1}#sfN{order:3}#sfG{order:4;flex:1 1 100%}#sfD{font-size:15.5px}}@media (max-height:460px){#sfC{padding:6px 12px}#sfD{font-size:14px}#sfT{font-size:19px}#shelf{padding-top:6px;padding-bottom:6px}}</style>")
r('<div id="title" class="full">','<div id="shelf"><button id="sfB">Back</button><div id="sfC"><div class="pad"><button class="ar" id="sfU" aria-label="Shelf above">▲</button><button class="ar" id="sfP" aria-label="Previous story">◀</button><button class="ar" id="sfN" aria-label="Next story">▶</button><button class="ar" id="sfV" aria-label="Shelf below">▼</button></div><div id="sfX"><span id="sfS"></span><h2 id="sfT"></h2><p id="sfD"></p></div><button id="sfG">Play</button></div></div><div id="title" class="full">')
r("if(b.t<=0||mode!=='play'||busy||banT>.1)","if(b.t<=0||mode!=='play'||busy||banT>.1&&!(LX&&LX.bk))"); r("_v.y+=b.c===GH?3.2:6.4;","_v.y+=b.c.by||(b.c===GH?3.2:6.4);")
# leaving a story hands its memory back
r("if(LX){LX.end&&LX.end();LX=null}if(LV===1&&n!==1)","if(LX){const a_=memSet();LX.end&&LX.end();LX=null;const b_=memSet();for(const o of a_)if(!b_.has(o))o.dispose()}if(LV===1&&n!==1)")
r("let tmOn=1;const temples","const memSet=()=>{const s_=new Set();S.traverse(o=>{if(o.geometry&&o.geometry.dispose)s_.add(o.geometry);if(o.material)for(const m of[].concat(o.material)){s_.add(m);if(m.map)s_.add(m.map)}});for(const o of Object.values(HM))o.r.traverse(m=>{if(m.geometry)s_.add(m.geometry)});return s_};let tmOn=1;const temples")
# any chord by name, so a song can never stop the game
r("const nn=(c,o)=>hz(","const chord_=n=>{if(CH[n])return CH[n];const m=/^([A-G][#b]?)(m?)(7?)/.exec(n)||['','C','',''],N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'],r0=N.indexOf({Db:'C#',Eb:'D#',Gb:'F#',Ab:'G#',Bb:'A#'}[m[1]]||m[1]);return CH[n]=[0,m[2]?3:4,m[3]?10:7].map(i=>N[(r0+i+12)%12])};\nconst nn=(c,o)=>hz(")
r("ch=CH[cs.split(' ')[(bi/B)|0]]","ch=chord_(cs.split(' ')[(bi/B)|0])")
r("const m=/^([A-G])([#b]?)(\\d)$/.exec(n);return 440","const m=/^([A-G])([#b]?)(\\d)$/.exec(n)||['','A','','4'];return 440")
# only so many sounds at once
r("sfx=(n,v=1)=>{if(!AC||!snd||AC.state!=='running')return;const t=AC.currentTime,","sfx=(n,v=1)=>{if(!AC||!snd||AC.state!=='running')return;const t=AC.currentTime;if(!(t-sfx.w<.12)){sfx.w=t;sfx.k=0;sfx.o={}}if(sfx.k>=5||sfx.o[n]>=2)return;sfx.k++;sfx.o[n]=(sfx.o[n]||0)+1;const ")
# one bad frame is not the end of the world
r("bandTick();step(dt);draw(dt);if(!TEST&&ms<200)","try{bandTick()}catch(e){cur='';oops(e)}try{step(dt);draw(dt);bad=0}catch(e){oops(e);inp.jp=inp.fp=inp.sp=0;if(++bad>45){bad=0;try{busy=0;mode='play';SHF.open()}catch(_){location.reload()}}}if(!TEST&&ms<200)")
r("let last=0;const loop=n=>{","let last=0,bad=0;const oops=e=>{if(!oops.n)oops.n=0;if(oops.n++<5)console.error(e)};cv.addEventListener('webglcontextlost',e=>{e.preventDefault();save();setTimeout(()=>location.reload(),400)});const loop=n=>{")
# a hook for filming
r("else{show(dt);camera(dt);bubs(dt)}","else{show(dt);camera(dt);FILM&&FILM(dt);bubs(dt)}")
r("const titleCam=dt=>","let FILM=null;const titleCam=dt=>")
r("if(TEST)window.__g={","if(TEST)window.__g={LFX,LFR,film:f=>{FILM=f},boot,sfx,W1,GR1,TX,GRn:()=>GR,BDn:()=>BD,get WD(){return WD},burst,puff,begin,bandTick,HPL,leaveT,SONG,CH,playSong,get AC(){return AC},vox_:(()=>0),V3,ban,bub,SC_:0,CALM,",)
i_=s.index("at(PG[0],0,PG[1],PA,()=>{"); e_="shade(-12,4,6,8)});"; j_=s.index(e_,i_)
s=s[:i_]+"const PGND=(dr=1)=>{"+s[i_+len("at(PG[0],0,PG[1],PA,()=>{"):j_]+"shade(-12,4,6,8)};at(PG[0],0,PG[1],PA,()=>PGND());"+s[j_+len(e_):]
r(" at(-10,0,-44,.4,()=>"," if(dr)at(-10,0,-44,.4,()=>")
r("del=s=>{for(const k of s.cells)","del=s=>{if(!s||!s.cells)return;for(const k of s.cells)")
r("for(const k of s.cells){const a=GR.get(k),i=a.indexOf(s)","for(const k of s.cells){const a=GR.get(k)||[],i=a.indexOf(s)")
r("const begin=i=>{if(i===6){enterT(5)","const begin=i=>{if(!TP)wipe();if(i===6){enterT(5)")
r("gurgle:()=>{","moo:()=>{X(150,0,1.3,'sawtooth',.34,{to:118,cut:620,a:.12,vib:1});X(151,.02,1.25,'square',.12,{to:119,cut:420,a:.15})},gurgle:()=>{")
r("startLv=n=>{REEL.stop();","startLv=n=>{if(n===12&&!window.NANNY){nanLoad(()=>startLv(12));return}REEL.stop();")
r("faces();size();titleUp();","faces();size();titleUp();if(typeof TEST==='undefined'||!TEST)setTimeout(()=>nanLoad(),9000);")
OL="WD[n]||(WD[n]=newWorld(LEVELS[n].build))"
print('world getters',s.count(OL))
s=s.replace(OL,"getW(n)")
r("const newWorld=f=>{","const getW=n=>{const a=LEVELS[n].as;if(a&&!WD[n])WD[n]=getW(a);return WD[n]||(WD[n]=newWorld(LEVELS[n].build))};const newWorld=f=>{")
OV="WD[k].grp.visible=+k===n;GR=w?w.GR:GR1;"
print('vis',s.count(OV)); s=s.replace(OV,"WD[k].grp.visible=+k===n;if(w)w.grp.visible=true;GR=w?w.GR:GR1;")
r("if(n===12&&!window.NANNY){nanLoad(()=>startLv(12));return}","if((n===12||n===16||n===17)&&!window.NANNY){nanLoad(()=>startLv(n));return}")
# one line that always says what to do now
r('<button id="use"></button>','<div id="how" role="status"></div><button id="use"></button>')
r("</style>","#how{position:absolute;left:50%;bottom:calc(154px + var(--sab));transform:translateX(-50%);display:none;width:max-content;max-width:min(620px,calc(100vw - 32px));box-sizing:border-box;pointer-events:none;background:rgba(27,20,48,.94);color:#fff;border-radius:22px;padding:11px 20px;font:800 18px/1.28 'Trebuchet MS','Avenir Next',system-ui,sans-serif;text-align:center;text-wrap:balance}body.fp #how{bottom:calc(28px + var(--sab))}.touch #how{bottom:calc(266px + var(--sab));font-size:17px;padding:10px 16px}.touch.fp #how{bottom:calc(210px + var(--sab))}@media (max-height:460px){#how,.touch #how,.touch.fp #how{bottom:calc(66px + var(--sab));font-size:15.5px;padding:7px 14px;max-width:46vw}}.talking #how{display:none!important}</style>")
r("const HUD=()=>{","const tkH=()=>document.body.classList.contains('touch'),tkF=()=>tkH()?'Tap '+($('bF').textContent||'Hit'):'Press F',tkS=()=>tkH()?'Tap '+($('bS').textContent||'Special'):'Press Shift',tkC=()=>tkH()?'Tap':'Click';const howNow=()=>{if(mode!=='play'||busy&&!(LX&&LX.how&&!Q&&LX.bk)||Q)return'';if(LX)return LX.how?LX.how():'';if(M){const g=G_;switch(M.i){case 0:return g&&/^Take/.test(g.l)?'Take the letters to the big tree.':'Pick up all 8 letters.';case 1:return'Go up to each golden statue. '+tkF()+' until it falls.';case 2:return'Get all 5 boos. Jump, then jump again in the air.';case 3:return'Stand by a magnet. When the shadow comes, run.';case 4:return'Run through every ring before Skyler does.';case 5:return $('shot').style.display==='block'?tkF()+' when the marker is in the green.':'Go stand on the glowing spot.';case 6:return g&&/^Blast/.test(g.l)?'Go up to the glowing car. '+tkF()+' to blast it at Skyler.':'Stay off the shadows. Wait for a glowing car.'}return''}if(TP){if(TP.out||TP.q.circ)return'';const t=TP.q.goal&&TP.q.goal(TP.w);return t?t.l+'. '+tkF()+'.':'Get to '+MED[Math.min(4,TP.i)].n.replace('The','the')+'. '+TP.q.d}if(owed()>=0)return'Go into '+TW1[owed()].n.replace('The','the')+'.';if(SV.done===6&&doorAsk)return'Go open the last temple.';if(SV.done<MS.length)return'Go talk to the Shaman, by the light.';return unread()?'Go read your mail in the tree.':''};/* say it when it changes, get out of the way, and say it again if nothing happens for a while */let hwT='',hwK='',hwS=0,hwV=0;const howUp=dt=>{let s='';try{s=howNow()||''}catch(e){}const k=s.replace(/[0-9]+/g,'');if(k!==hwK){hwK=k;hwS=7}else if(s!==hwT&&hwS<=0)hwS=-1e-6;if(s!==hwT){hwT=s;$('how').textContent=s}hwS-=dt;if(hwS<-26)hwS=7;const v=s&&hwS>0?1:0;if(v!==hwV){hwV=v;$('how').style.display=v?'block':'none'}};const HUD=()=>{")
# fast feet cannot jump through thin things
r("h.p.x+=h.v.x*dt;h.p.z+=h.v.z*dt;pushOut(h.p);h.p.x=cl(","{const n=Math.max(1,Math.min(12,Math.ceil(Math.hypot(h.v.x,h.v.z)*dt/.6)));for(let i=0;i<n;i++){h.p.x+=h.v.x*dt/n;h.p.z+=h.v.z*dt/n;pushOut(h.p);LX&&LX.body&&LX.body()}}h.p.x=cl(")
r("q.matrixAutoUpdate=false;par.add(q)}};flush(S);","q.matrixAutoUpdate=false;q.name='bt_'+k;par.add(q)}};flush(S);")
# fitted boxes for everything that used to be walk-through (made by occ.py + bake.py)
import json as _j,math as _m
_X=_j.loads(open('xs.json').read())
def _pgx(L,ox,oz,A):
    c,s=_m.cos(A),_m.sin(A);o=[]
    for i in range(0,len(L),6):
        x,z=L[i]-ox,L[i+1]-oz;a,b=x*c-z*s,x*s+z*c
        if not(-46<a<34 and -36<b<41):o+=L[i:i+6]
    return o
_X['1']=_pgx(_X['1'],-117,362,-26.5*_m.pi/180)
if '16' in _X:_X['16']=_pgx(_X['16'],-99,97,0)
XSJ=_j.dumps(_X,separators=(',',':'))
r("const E0=[],near=","const XS="+XSJ+",boxUp=n=>{const a=XS[n];if(a)for(let i=0;i<a.length;i+=6)ins({x:a[i],z:a[i+1],hx:a[i+2],hz:a[i+3],y0:a[i+4],y1:a[i+5],c:1,s:0})};boxUp(1);const E0=[],near=")
r("WD[n]||(WD[n]=newWorld(LEVELS[n].build))};","WD[n]||(WD[n]=newWorld(LEVELS[n].build),(()=>{const g0=GR;GR=WD[n].GR;boxUp(n);GR=g0;if(SPL.has(n))try{splitW(WD[n])}catch(e){console.warn('split',e)}})(),WD[n])};")
r("const pushOut=(p,ht=4.9)=>{","let HT_=4.9;const pushOut=(p,ht=HT_)=>{")
r("...Object.keys(LEVELS).map(k=>[+k,LEVELS[k].n])]","...Object.keys(LEVELS).filter(k=>k!=='13'&&k!=='15').map(k=>[+k,LEVELS[k].n])]")
r("const bubs=dt=>{","const bubs=dt=>{howUp(dt);")
# build a place behind a loading screen, not in the player's face
r("startLv=n=>{if((n===12||n===16||n===17)&&!window.NANNY){nanLoad(()=>startLv(n));return}","ldB=v=>{let e=ldB.e;if(!e){e=ldB.e=document.createElement('div');e.style.cssText='position:fixed;inset:0;display:grid;place-items:center;background:#17131f;color:#fff;font:800 24px \"Trebuchet MS\",Arial,sans-serif;z-index:30';e.textContent='Loading';document.body.appendChild(e)}e.style.display=v?'grid':'none'},startLv=(n,go)=>{if((n===12||n===16||n===17)&&!window.NANNY){nanLoad(()=>startLv(n));return}const hv=n===16||n===17;if(!TEST&&!go&&n!==1&&!LEVELS[n].home&&(hv||!WD[LEVELS[n].as||n])){if(ldB.on)return;ldB.on=1;ldB(1);setTimeout(()=>{try{startLv(n,1);if(hv&&LX&&LX.stage)LX.stage()}finally{ldB.on=0;ldB(0)}},60);return}")
r("const bubs=dt=>{howUp(dt);","const bubs=dt=>{howUp(dt);inkLod();")
r("if(hv&&LX&&LX.stage)LX.stage()}","if(hv&&LX&&LX.stage)LX.stage();try{R.compile(S,cam);step(.016);draw(.016)}catch(e){}}")
# a conversation never follows you into another story
r("REEL.stop();pickLv=n;if(LV!==n||LX){goLevel(1)}","REEL.stop();Q=null;spk='';busy=0;banT=0;$('ban').style.opacity=0;$('say').style.display='none';document.body.classList.remove('talking');for(const b of BU){b.t=0;b.e.style.opacity=0}pickLv=n;if(LV!==n||LX){goLevel(1)}")
r("solid(-352,350,2,350,0,40);","fence(-349,0,-349,243);fence(-349,430,-349,692);solid(-352,350,2,350,0,40);")
r('</style>','body.fplay #bS{background:rgba(138,92,220,.9);width:80px;height:80px;line-height:1.1;padding:4px;box-sizing:border-box;text-align:center}body.fplay #stars{display:none}/* phones */.touch .ab{background:rgba(18,12,34,.30)!important;border:1.5px solid rgba(255,255,255,.5);color:#fff!important;font-size:14px;text-shadow:0 1px 3px rgba(0,0,0,.8)}.touch .ab.dn{background:rgba(255,255,255,.34)!important}.touch #bJ{width:74px;height:74px;right:calc(18px + var(--sar));bottom:calc(26px + var(--sab));font-size:15px}.touch #bF{width:62px;height:62px;right:calc(102px + var(--sar));bottom:calc(20px + var(--sab))}.touch #bS{width:58px;height:58px;right:calc(84px + var(--sar));bottom:calc(98px + var(--sab));font-size:13px!important;line-height:1.05;padding:3px;box-sizing:border-box;text-align:center}.touch.fplay #bS{display:none!important}.touch #nub0{opacity:.45;transition:opacity .2s;background:rgba(18,12,34,.22)}.touch #nub0.ever{opacity:0}.touch #nub0.on{opacity:.9}.touch #tr button{width:44px;padding:0;font-size:0;background:rgba(18,12,34,.34);border-radius:50%}.touch #tr button::before{content:\'\';display:block;width:18px;height:12px;margin:0 auto;border-top:2.5px solid #fff;border-bottom:2.5px solid #fff;background:linear-gradient(#fff,#fff) center/100% 2.5px no-repeat}.touch #how{bottom:auto!important;top:calc(116px + var(--sat));background:none;padding:0 6px;font:800 16px/1.25 Arial,system-ui,sans-serif;max-width:76vw!important;text-shadow:0 1px 3px #000,0 0 9px rgba(0,0,0,.75)}.touch #goal{background:none;padding:0;gap:6px;font-size:14px;top:calc(82px + var(--sat));text-shadow:0 1px 3px #000,0 0 8px rgba(0,0,0,.7)}.touch #goal svg{width:22px;height:22px}.touch.hw #goal>div{display:none}.touch #use{height:44px;font-size:15px;padding:0 18px}@media (max-height:460px){.touch #goal{top:calc(12px + var(--sat))}.touch #how{top:calc(50px + var(--sat));max-width:46vw!important}.touch #bJ{bottom:14px}.touch #bF{bottom:10px}.touch #bS{bottom:84px}}</style>',)
# watch mode
_w=open('watch.js').read()+(open('watchb.js').read() if __import__('os').path.exists('watchb.js') else '')
r("const step=dt=>{if(LX&&LX.ts>0)dt*=LX.ts;",_w+"\nconst step=dt=>{if(LX&&LX.ts>0)dt*=LX.ts;WATCH.up(dt);")
r('<button id="sfG">Play</button>','<button id="sfG">Play</button><button id="sfW">Watch</button>')
r("#sfG:disabled{","#sfW{background:none;color:#e3b64f;border:2px solid #e3b64f;border-radius:10px;font-size:17px;font-weight:700;padding:10px 16px;min-height:48px}#sfW:disabled{display:none}#sfG:disabled{")
s=s.replace('HERO,MS,SV','WATCH,HERO,MS,SV',1)
s=s.replace("titleUp=()=>{","titleUp=()=>{WATCH.off();",1)
r("#sfG{order:4;flex:1 1 100%}","#sfG{order:4;flex:1 1 55%}#sfW{order:5;flex:1 1 30%}")
r("add(()=>'Bookshelf',","add(()=>WATCH.on?'Stop watching':'Watch it play',()=>{if(WATCH.on)WATCH.off();else{const l=LV;closeMenu();WATCH.start(l)}});add(()=>'Bookshelf',")
r("e.preventDefault();save();setTimeout(()=>location.reload(),400)","e.preventDefault();save();if(window.__hd){window.__lost=1;return}setTimeout(()=>location.reload(),400)")
# phones: as little on the glass as possible
r("['bF',()=>inp.fp=1]","['bF',()=>{inp.fp=1;clearTimeout(inp.ht);if(document.body.classList.contains('fplay')&&!(LX&&LX.test&&LX.test().veh))inp.ht=setTimeout(()=>{inp.sp=1},340)},()=>clearTimeout(inp.ht)]")
r("o=Math.hypot(e.clientX-cx,e.clientY-cy)<80?{x:cx,y:cy}:{x:e.clientX,y:e.clientY};","o={x:e.clientX,y:e.clientY};{const q=s.getBoundingClientRect();b.style.left=e.clientX-q.left-58+'px';b.style.top=e.clientY-q.top-58+'px';b.style.bottom='auto';b.classList.add('on','ever')};")
r("id=null;inp.tx=inp.ty=0;n.style.transform=''};s.addEventListener('pointerup',up)","id=null;inp.tx=inp.ty=0;n.style.transform='';b.classList.remove('on')};s.addEventListener('pointerup',up)")
r("if(k!==hwK){hwK=k;hwS=7}","const tc_=document.body.classList.contains('touch');if(k!==hwK){hwK=k;hwS=tc_?4.5:7}")
r("if(hwS<-26)hwS=7;","if(hwS<(tc_?-60:-26))hwS=tc_?4.5:7;")
r("$('goal').style.display=g&&!busy?'flex':'none';","$('goal').style.display=g&&!busy?'flex':'none';if(document.body.classList.contains('touch')){/* the name of the place, then just the arrow */const q=g?g.l.replace(/[0-9]+/g,''):'';if(q!==HUD.q){HUD.q=q;HUD.t=time+4.5}const a=time<HUD.t?'':'none',G0=$('gT');if(G0.style.display!==a)G0.style.display=a;}")
r("const v=s&&hwS>0?1:0;","const v=s&&hwS>0&&!(tc_&&G_&&!busy&&/^(Go |Run to|Get to|Follow)/.test(s))?1:0;")
r("for(const[b,k]of[['bF','fire'],['bS','special']])$(b).style.display=LX[k]?'':'none';","for(const[b,k]of[['bF','fire'],['bS','special']])$(b).style.display=LX[k]&&!(k==='special'&&(!LX.sp||LX.sp===LX.fb&&document.body.classList.contains('touch')))?'':'none';")
r("$('how').style.display=v?'block':'none'","$('how').style.display=v?'block':'none';document.body.classList.toggle('hw',!!v)")
# round bodies slide round corners; slides have sides
r("{if(s.ramp||s.y1<=p.y+1.45||s.y0>=p.y+ht)continue;const[a,c]=loc(s,p.x,p.z),px=s.hx+R1-Math.abs(a),pz=s.hz+R1-Math.abs(c);if(px<=0||pz<=0)continue;let lx=0,lz=0;if(px<pz)lx=px*Math.sign(a||1);else lz=pz*Math.sign(c||1);",
  "{if(s.ramp?!s.sd:(s.y1<=p.y+1.45||s.y0>=p.y+ht))continue;const[a,c]=loc(s,p.x,p.z),R=R1+(s.rr||0),A=Math.abs(a)-s.hx,B=Math.abs(c)-s.hz;if(A>=R||B>=R)continue;if(s.ramp&&!sdOn(s,p.x,p.z,p.y,A,ht))continue;let lx=0,lz=0;if(A>0&&B>0){const d=Math.hypot(A,B);if(d>=R)continue;const k=(R-d)/d;lx=A*k*Math.sign(a);lz=B*k*Math.sign(c)}else if(A>B)lx=(R-A)*Math.sign(a||1);else lz=(R-B)*Math.sign(c||1);")
r("const wall=(x,z,y,r=1,h=5)=>{const lo=y+1.5,hi=y+h;for(const s of near(x,z)){if(s.ramp)continue;if(s.y1<=lo||s.y0>=hi)continue;const[a,c]=loc(s,x,z);if(Math.abs(a)<s.hx+r&&Math.abs(c)<s.hz+r)return s}",
  "const sdOn=(s,x,z,y,A,h)=>{const t=topOf(s,x,z);return t+(A>0?s.rm||0:0)>y+1.5&&t-.3<y+h};const wall=(x,z,y,r=1,h=5)=>{const lo=y+1.5,hi=y+h;for(const s of near(x,z)){if(s.ramp){if(!s.sd)continue}else if(s.y1<=lo||s.y0>=hi)continue;const[a,c]=loc(s,x,z),R=r+(s.rr||0),A=Math.abs(a)-s.hx,B=Math.abs(c)-s.hz;if(A>=R||B>=R||(A>0&&B>0&&A*A+B*B>=R*R))continue;if(s.ramp&&!sdOn(s,x,z,y,A,h))continue;return s}")
r("s:Math.sin(ya+a),...o};SO.push(s);return s}","s:Math.sin(ya+a),...o};if(s.ramp&&s.sd===undefined&&Math.min(hx,hz)<=4)s.sd=1;SO.push(s);return s}")
# grown-ups get bored: the same job never comes twice in a row
r("tick(){spin(L,it=>{n++;burst(it.p.x,it.p.y,it.p.z,14,'#fff0b0');sfx('page')","tick(dt){/* the wind still has some of them. they tire out */if(n>1)L.forEach((it,i)=>{if(it.got||it.via||i%2===(n>4?2:0))return;const dx=it.p.x-h.p.x,dz=it.p.z-h.p.z,d=Math.hypot(dx,dz)||1;it.tr=it.tr===undefined?5:it.tr;if(d<17&&it.tr>0){it.tr-=dt;const a=Math.atan2(dx,dz)+Math.sin(time*2.6+i)*1.1,x=it.p.x+Math.sin(a)*23*dt,z=it.p.z+Math.cos(a)*23*dt;if(openAt(x,z,3)){it.p.x=x;it.p.z=z}it.g.position.x=it.p.x;it.g.position.z=it.p.z}else if(d>40)it.tr=Math.min(5,it.tr+dt)});spin(L,it=>{n++;burst(it.p.x,it.p.y,it.p.z,14,'#fff0b0');sfx('page')")
r("tick(dt){for(const t of L)if(t.on){t.r2=Math.max(0,t.r2-dt);t.g.rotation.z=Math.sin(time*40)*t.r2*.25}}","tick(dt){for(const t of L)if(t.on){t.r2=Math.max(0,t.r2-dt);t.g.rotation.z=Math.sin(time*40)*t.r2*.25;/* after two of them, the rest hop */if(n<2)continue;const D_=Math.hypot(t.p.x-h.p.x,t.p.z-h.p.z);if(t.hp_===undefined){t.hp_=0;t.hw=.8;t.ho=[t.g.position.x,t.g.position.z]}if(t.hp_>0){t.hp_=Math.max(0,t.hp_-dt/.5);const k=1-t.hp_;t.p.x=lerp(t.ha[0],t.hb[0],k);t.p.z=lerp(t.ha[1],t.hb[1],k);t.g.position.set(t.p.x,Math.sin(k*3.14)*5,t.p.z);if(!t.hp_){t.g.position.y=0;t.s.x=t.p.x;t.s.z=t.p.z;ins(t.s);sfx('stomp',.4);puff(t.p.x,.5,t.p.z,6)}}else if(D_<62&&(t.hw-=dt)<0){t.hw=n>3?.75:1.5;for(let q=0;q<8;q++){const a=n>3?Math.atan2(t.p.x-h.p.x,t.p.z-h.p.z)+(Math.random()-.5)*2.6:Math.random()*TAU,x=t.p.x+Math.sin(a)*13,z=t.p.z+Math.cos(a)*13;if(Math.hypot(x-t.ho[0],z-t.ho[1])<44&&Math.hypot(x-h.p.x,z-h.p.z)>9&&openAt(x,z,5)){del(t.s);t.ha=[t.p.x,t.p.z];t.hb=[x,z];t.hp_=1;sfx('jump',.6);break}}}}}")
r("ban(n===4?'Hum no more!':'Smash!','',1.3);","ban(n===4?'Hum no more!':'Smash!',['','The next one moves.','The next one pulls.','The last one does both.',''][n],2);")
r("for(const m of L)if(!m.got){m.g.rotation.y+=dt*.8;m.sp.scale.setScalar(12+Math.sin(time*6)*4)}","for(const m of L)if(!m.got){m.g.rotation.y+=dt*.8;m.sp.scale.setScalar(12+Math.sin(time*6)*4);const dx=m.p.x-h.p.x,dz=m.p.z-h.p.z,d=Math.hypot(dx,dz)||1;if((n===1||n===3)&&d<44){if(!m.h0){m.h0=[m.p.x,m.p.z];m.a=0;m.w=1}m.a+=dt*.55*m.w;const x=m.h0[0]+Math.sin(m.a)*13,z=m.h0[1]+(Math.cos(m.a)-1)*13,l=Math.hypot(x-m.p.x,z-m.p.z)||1,q=Math.min(l,8*dt),X_=m.p.x+(x-m.p.x)/l*q,Z_=m.p.z+(z-m.p.z)/l*q;if(openAt(X_,Z_,3)){del(m.s);m.p.x=m.s.x=X_;m.p.z=m.s.z=Z_;m.g.position.x=X_;m.g.position.z=Z_;ins(m.s)}else{m.w*=-1;m.a+=m.w*.2}}if(n>1&&d<27&&d>5){const k=8*dt,X_=h.p.x+dx/d*k,Z_=h.p.z+dz/d*k;if(!wall(X_,Z_,h.p.y+.2,1.2)){h.p.x=X_;h.p.z=Z_}if(Math.random()<dt*14)SMK.add(h.p.x,h.p.y+3,h.p.z,dx/d*30,0,dz/d*30,.5,[.5,.72,1],0)}}")
r("mk:()=>{let hp=9,t=2,rt=8","mk:()=>{let hp=6,t=2,rt=8")
r("const ph=hp>6?0:hp>3?1:2;SKY_.to.set(-115","const ph=hp>4?0:hp>2?1:2;SKY_.to.set(-115")
r("bar('Skyler',hp/9)","bar('Skyler',hp/6)",2)
r("if(hp===6||hp===3)ban(hp===6?'He is wobbling!':'Almost!',hp===6?","if(hp===4||hp===2)ban(hp===4?'He is wobbling!':'Almost!',hp===4?")
# the sky stays around you, so its far side never gets cut off
r("HUD()}R.render(S,cam);","HUD()}if(LX){dome.position.x=cam.position.x;dome.position.z=cam.position.z}R.render(S,cam);")
None;r("if(typeof t==='object')t=t[hk];","if(typeof t==='object')t=t[hk]||t[BKK(hk)]||t.wither;")
r("const setHero=k=>{hk=k;H=HERO[k];C=HM[k];SV.hero=k;","const setHero=k=>{if(C&&HM[k]!==C&&!Object.keys(HM).some(q=>HM[q]===C)){C.r.visible=false;if(C.sh)C.sh.visible=false}hk=k;H=HERO[k];C=HM[k];if(Object.prototype.propertyIsEnumerable.call(HERO,k))SV.hero=k;C.r.visible=true;")
r("_v.project(cam);if(_v.z>1||Math.abs(_v.x)>1.05)","BND(_v).project(cam);if(_v.z>1||Math.abs(_v.x)>1.05)")
r('for(const s of near(p.x,p.z)){if(s.ramp?!s.sd:','for(const s of near(p.x,p.z)){if(s.thru)continue;if(s.ramp?!s.sd:');r('if(s.ramp||s.y0<oy+3.6||s.y0>h.p.y+5)continue;','if(s.ramp||s.thru||s.y0<oy+3.6||s.y0>h.p.y+5)continue;')
r('<div id="tr"><button id="bM"','<div id="tr"><button id="bX" hidden>✕ <span>Leave</span></button><button id="bM"')
r("</style>","#tr #bX{width:auto!important;min-width:44px;padding:0 14px 0 12px!important;border-radius:22px!important;font-size:15px!important;font-weight:800;background:#fff!important;color:#1b1230!important;white-space:nowrap}#tr #bX[hidden]{display:none}#tr #bX::before{display:none!important}</style>",1)
r("const uses=()=>{use=null;","const quitF=()=>mode==='play'&&!busy&&LX&&LX.quit?LX.quit():null,quitU=()=>{const q=quitF(),b=$('bX'),t=q?q[0]:'';if(b.hidden!==(!q||!!q[2]))b.hidden=!q||!!q[2];if(q&&b.t!==t){b.t=t;b.lastChild.textContent=t}},quitGo=()=>{const q=quitF();if(!q)return 0;for(const k in K)K[k]=0;inp.x=inp.y=0;sfx('step');q[1]();quitU();return 1};$('bX').onclick=()=>{boot();quitGo()};const uses=()=>{quitU();use=null;")
r("if(k==='Escape'&&!busy)menuUp()","if(k==='Escape'&&!busy&&!quitGo())menuUp()")
assert s.count('/*@LIFE@*/')==1;s=s.replace('/*@LIFE@*/',open('lvlife.js').read())
i=s.index("const menuUp=()=>{"); j=s.index("closeMenu=()=>",i); s=s[:i]+open('menu.js').read().rstrip()+s[j:]
r("</style>","#menu{z-index:40;background:rgba(20,13,38,.9)}#menu.on~div{visibility:hidden!important}#card{width:min(420px,100%);box-sizing:border-box}#card h2{line-height:1.1}#card .mb{display:block;width:100%;min-height:54px;margin-top:9px;border-radius:14px;background:#4a3a7a;color:#fff;font-weight:800;font-size:18px}#card .mb.y{background:var(--sun);color:var(--ink)}#card .mr3{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}#card .mr3 .q{flex:1 1 0;min-width:100px;min-height:46px;margin:0;padding:6px 8px;border-radius:12px;font-size:14.5px;background:#352659}#card #ml{margin-top:4px}#card h2:not(:first-child){margin-top:20px;font-size:24px}@media(max-height:460px){#card{width:min(600px,100%);display:grid;grid-template-columns:1fr 1fr;gap:8px}#card h2,#card .mr3,#card #ml{grid-column:1/-1}#card .mb,#card .m,#card .mr3{margin-top:0;min-height:46px}#card h2:not(:first-child){margin-top:6px}}</style>",1)
# the bookshelf controls: left and right beside the title, shelves on a slim rail
i=s.index('<div class="pad">'); j=s.index('<div id="sfX">',i); s=s[:i]+s[j:]
_ch=lambda p:'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+p+'"/></svg>'
r('<button id="sfB">Back</button><div id="sfC">','<button id="sfB">'+_ch('M15 5l-7 7 7 7')+'Back</button><nav id="sfR" aria-label="Bookcases">'+''.join('<button data-c="%d"><span>%s</span><small></small></button>'%(k,t) for k,t in((-1,'Free Play'),(0,'Real Life'),(1,'Simulated Life'),(2,'Fantastical Worlds'),(3,'Would You Rather'),(4,'Puzzles')))+'</nav><button class="sfE" id="sfL" aria-label="Bookcase to the left">'+_ch('M15 5l-7 7 7 7')+'<b></b></button><button class="sfE" id="sfQ" aria-label="Bookcase to the right"><b></b>'+_ch('M9 5l7 7-7 7')+'</button><div id="sfC"><button class="ar" id="sfP" aria-label="Previous story">'+_ch('M15 5l-7 7 7 7')+'</button>')
r('<p id="sfD"></p></div><button id="sfG">','<p id="sfD"></p></div><button class="ar" id="sfN" aria-label="Next story">'+_ch('M9 5l7 7-7 7')+'</button><button id="sfG">')
pass
r("</style>","#shelf #sfB{display:flex;align-items:center;gap:4px;padding:9px 16px 9px 9px}#shelf .ar{width:46px;height:46px;min-height:46px;border-radius:50%;display:grid;place-items:center;color:#f0cf7e;background:rgba(227,182,79,.13);transition:background .15s,transform .1s}#shelf .ar:active{background:rgba(227,182,79,.42);transform:scale(.94)}@media(hover:hover){#shelf .ar:hover{background:rgba(227,182,79,.3)}}#shelf button:focus-visible{outline:3px solid #fff6e0;outline-offset:2px}#sfR{position:absolute;right:calc(10px + env(safe-area-inset-right,0px));top:44%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:7px;padding:4px;border-radius:30px;background:rgba(24,14,8,.82);box-shadow:0 0 0 1px rgba(217,174,82,.4),0 6px 20px rgba(0,0,0,.4)}#sfR .ar{background:none}#sfK{display:flex;flex-direction:column;gap:6px;align-items:center}#sfK i{width:6px;height:6px;border-radius:50%;background:rgba(240,207,126,.34)}#sfK i.on{background:#f0cf7e;height:15px;border-radius:4px}#sfC{gap:12px}#sfX{text-align:center;order:2}#sfP{order:1}#sfN{order:3}#sfG{order:4}#sfW{order:5}#sfD{text-wrap:balance}@media(max-width:640px){#sfC{flex-wrap:wrap;gap:12px 8px;padding:12px}#sfX{flex:1 1 calc(100% - 120px);min-width:0;width:0}#sfG{flex:2 1 0;padding:12px 10px}#sfW{flex:1 1 0}#sfR{top:42%}}@media(max-height:460px){#sfR{top:38%;gap:3px;padding:2px}#sfR .ar{width:42px;height:42px;min-height:42px}#sfK{gap:3px}#sfK i{width:5px;height:5px}#sfK i.on{height:9px}}</style>",1)
r("</style>",".evm #stk,.evm #bJ,.evm #bS{display:none!important}.evm #pad #bF{right:calc(22px + var(--sar))}@media (max-height:460px){.touch #bar{top:calc(98px + var(--sat))}}</style>")
r("b.c=c;b.t=s;b.e.textContent=t;b.e.style.opacity=1}","if(b.c!==c||b.t<=0){b.e.style.transition='none';b.e.style.opacity=0;b.e.style.transform='translate(-999px,0)';b.e.offsetWidth;b.e.style.transition=''}b.c=c;b.t=s;b.e.textContent=t}")
r("inkLod();for(const b of BU){","inkLod();const _pl=[];for(const b of BU){")
r("innerHeight>innerWidth?150:64,innerHeight-90);b.e.style.transform=`translate(${x}px,${y}px)`","innerHeight>innerWidth?150:64,innerHeight-90),bh=b.e.offsetHeight;b.y2=y;for(let k=0;k<3;k++)for(const q of _pl)if(x<q[0]+q[2]+4&&x+w+4>q[0]&&b.y2<q[1]+q[3]+9&&b.y2+bh+9>q[1])b.y2=q[1]-bh-12<(innerHeight>innerWidth?100:44)?q[1]+q[3]+12:q[1]-bh-12;_pl.push([x,b.y2,w,bh]);b.ys=b.ys===undefined||b.t0!==b.c?b.y2:b.ys+(b.y2-b.ys)*Math.min(1,dt*14);b.t0=b.c;b.e.style.transform=`translate(${x}px,${b.ys}px)`")
r('if(TEST)window.__g={LFX','if(TEST)window.__g={get HDM(){return HDM},get HDB(){return HDB},HDsw,HDset,HDX,LIVE,mapSee:()=>0,trimW:()=>trimW(),LFX')
r('R.render(S,cam);if(LX&&LX.after)LX.after()};','{const w=HDOK&&hdFor(LV);if(w!==!!HDM&&!HDsw.x)HDsw(w)}if(HDM){try{HDM.draw(dt)}catch(e){/* never freeze over a pretty picture */console.error(e);HDX[LV]=1;R.setRenderTarget(null)}}else R.render(S,cam);if(LX&&LX.after)LX.after()};')
r('</style>','.mpick #pad{display:none}</style>')
r("const draw=dt=>{if(mode==='shelf')","/* people right up against the lens, or between it and you, are not drawn until they move */const clH=[],clrD=()=>{if(mode!=='play')return;if(!(LX&&LX.cam)&&camera.L<3&&cp.distanceTo(h.p)<6.2)for(const o of[C.r,C.sh])if(o.visible){o.visible=false;clH.push(o)}if(!LX||!LX.clr)return;const q=LX.clr();if(!q)return;const c=cam.position,p=q.p,ux=p.x-c.x,uy=p.y+3.4-c.y,uz=p.z-c.z,D=Math.hypot(ux,uy,uz);if(q.me&&Math.hypot(ux,uy+1,uz)<3.1)for(const o of q.me)if(o&&o.visible){/* the camera is where your head is, so your head is not in the picture */o.visible=false;clH.push(o)}if(D<3||D>40)return;for(const[o,a,sh]of q.L){if(!o||!o.visible)continue;const x=a.x-c.x,y=a.y+3.2-c.y,z=a.z-c.z,t=(x*ux+y*uy+z*uz)/D,l=Math.hypot(x,y,z),w=o.userData.cl_?1.2:1;if(t>0&&(l<Math.min(12,D*.74)*w||t<D*.86&&Math.sqrt(Math.max(0,l*l-t*t))<1.5*w)){o.userData.cl_=1;o.visible=false;clH.push(o);if(sh&&sh.visible){sh.visible=false;clH.push(sh)}}else if(o.userData.cl_)o.userData.cl_=0}},clrR=()=>{for(const o of clH)o.visible=true;clH.length=0};const draw=dt=>{if(mode==='shelf')")
r("{const w=HDOK&&hdFor(LV);","clrD();{const w=HDOK&&hdFor(LV);");r("else R.render(S,cam);if(LX&&LX.after)LX.after()};","else R.render(S,cam);clrR();if(LX&&LX.after)LX.after()};")
r('hudT=.05;HUD()}','hudT=.05;HUD();if(tkH()){/* the meter goes under whatever is being said, not through it */const a=$("how"),b=$("bar"),q=a.offsetParent===null&&getComputedStyle(a).display==="none"?null:a.getBoundingClientRect(),t=q&&q.height&&q.top<innerHeight*.4?Math.round(q.bottom+7)+"px":"";if(HUD.bt!==t){HUD.bt=t;b.style.top=t}}}')
r("const camera=dt=>{","/* a better seat when something is right behind you: over it, or a little to one side */const SK_L=[[0,.28],[0,.55],[.42,.1],[-.42,.1],[.8,.2],[-.8,.2],[0,.85],[.6,.5],[-.6,.5],[1.15,.15],[-1.15,.15],[1.6,.15],[-1.6,.15]],camSeek=(F,ray,yw,pi,D,dt,nd=D*.62)=>{if((F.t-=dt)<0){F.t=.12;let b=ray(yw,pi),by=0,bp=0;if(b<nd)for(const[a,q]of SK_L){const p=Math.min(1.25,pi+q),l=ray(yw+a,p)-Math.abs(a)*1.9-q*1.6+(Math.abs(a-F.ty)<.05&&Math.abs(q-F.tp)<.05?1.1:0);if(l>b+.8){b=l;by=a;bp=q}}F.ty=by;F.tp=bp}const k=Math.min(1,dt*4);F.y+=(F.ty-F.y)*k;F.p+=(F.tp-F.p)*k;F.P=Math.min(1.25,pi+F.p);const l=ray(yw+F.y,F.P);F.l=l<F.l?l:F.l+(l-F.l)*Math.min(1,dt*3);return F},mkSeek=()=>({t:0,y:0,p:0,ty:0,tp:0,l:9,P:0}),camF0=mkSeek();const camera=dt=>{")
r("let L=d;for(let t=1.5;t<=d;t+=.7){const x=h.p.x-F[0]*cx*t,y=ty+Math.sin(cpit)*t,z=h.p.z-F[1]*cx*t;if(blocked(x,y,z)){L=Math.max(3,t-1);break}}camera.L=L<(camera.L||d)?L:lerp(camera.L||d,L,Math.min(1,dt*3));const l=camera.L;","const Q_=camSeek(camF0,(a,p)=>{const c=Math.cos(p),s=Math.sin(p),X_=Math.sin(a)*c,Z_=Math.cos(a)*c;for(let t=1.5;t<=d+1.3;t+=.7)if(blocked(h.p.x-X_*t,ty+s*t,h.p.z-Z_*t))return Math.min(d,Math.max(1.1,t-1.3));return d},cyaw,cpit,d,dt,7),l=camera.L=Q_.l,P_=Q_.P;cx=Math.cos(P_);F[0]=Math.sin(cyaw+Q_.y);F[1]=Math.cos(cyaw+Q_.y);")
r("cx=Math.cos(cpit),F=[Math.sin(cyaw),Math.cos(cyaw)];const Q_=","F=[Math.sin(cyaw),Math.cos(cyaw)];let cx;const Q_=")
r("want.set(h.p.x-F[0]*cx*l,Math.max(1,ty+Math.sin(cpit)*l)","want.set(h.p.x-F[0]*cx*l,Math.max(1,ty+Math.sin(P_)*l)")
r("cam,R,S,wall,gnd,","cam,R,S,camera,wall,gnd,")
r('</style>','.nostk #stk,.nostk #look{display:none!important}#snb{left:50%;transform:translateX(-50%)}@media(max-width:620px){#snb{left:10px;gap:4px!important}#snb{transform:none}}.touch .evx{min-width:42px!important;min-height:42px!important}.touch #how{background:rgba(20,13,36,.5);padding:5px 12px;border-radius:13px}.touch #bar span{width:max-content;max-width:100%;margin:0 auto 4px;padding:2px 10px;border-radius:9px;background:rgba(20,13,36,.5)}.touch #goal{background:rgba(20,13,36,.42);padding:4px 11px 4px 7px;border-radius:12px}.touch #goal small{font-size:12px}.touch.watg #goal{display:none!important}body:has(.pkw) #use,body:has(.pkw) #how,body:has(.pkw) #goal{display:none!important}.pkw h2{margin-top:auto!important;font-size:clamp(20px,min(6vw,8.4vh),44px)!important}.pkw>:last-child{margin-bottom:auto}.touch .pkw button{font-size:11.5px!important;letter-spacing:-.01em}</style>')
r("if(ms>27){slow++;fast=0}","if(n-ldT<3500){slow=fast=0}else if(ms>27){slow++;fast=0}")
r("let rk=1,slow=0,fast=0;","let rk=1,slow=0,fast=0,rkC=1,rkU=-1e9,ldT=0;/* sharp again once it can keep up, and it only tries twice */")
r("if(slow>40&&rk>.55){rk-=.12;slow=0;size()}","if(fast>420&&rk<rkC-.01&&mode==='play'){fast=0;rk=Math.min(rkC,rk+.12);rkU=n;size()}if(slow>40&&(rk>.55||HDM)){const q=HDM&&HDM.less();if(rk>.55&&(!q||rk>.85)){if(n-rkU<20000)rkC=rk-.12;rk-=.12}else if(HDM&&!q&&!HDsw.t){HDsw.t=1;ban('HD is slow on this device','You can turn it off in the Menu',4)}slow=0;size()}")
# every material that has been drawn, so the switch can redraw it the other way
r("const SKY=new T.Color(0x9cc9ea)","const LIVE=new Set();{const P=T.Material.prototype,f=P.addEventListener;P.addEventListener=function(t,g){if(t==='dispose')LIVE.add(this);return f.call(this,t,g)};const q=P.removeEventListener;P.removeEventListener=function(t,g){if(t==='dispose')LIVE.delete(this);return q.call(this,t,g)}}\nconst SKY=new T.Color(0x9cc9ea)")
# ---- speed. the big outdoor maps come as one piece per material. cut them into blocks so only what is in view gets drawn
r("const goLevel=n=>{",r"""const SPL=new Set([26,19,30,3,18,4,14]),splitW=w=>{if(!w||w.cutUp)return;w.cutUp=1;const L=[];w.grp.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&!m.isSkinnedMesh&&m.geometry.index&&m.geometry.index.count>15000&&!m.geometry.groups.length&&!m.children.length&&!m.geometry.drawRange.start&&m.geometry.drawRange.count===Infinity&&m.frustumCulled)L.push(m)});for(const m of L){const G0=m.geometry,P=G0.attributes.position.array,X=G0.index.array,n=X.length/3;if(G0.attributes.position.itemSize!==3)continue;if(!G0.boundingSphere)G0.computeBoundingSphere();if(!(G0.boundingSphere.radius>150))continue;const cx=new Float32Array(n),cz=new Float32Array(n),big=[],T_=new Uint32Array(n);let k=0;for(let i=0;i<n;i++){const a=X[i*3]*3,b=X[i*3+1]*3,c=X[i*3+2]*3;cx[i]=(P[a]+P[b]+P[c])/3;cz[i]=(P[a+2]+P[b+2]+P[c+2])/3;const e=Math.max(Math.abs(P[a]-P[b]),Math.abs(P[b]-P[c]),Math.abs(P[a]-P[c]),Math.abs(P[a+2]-P[b+2]),Math.abs(P[b+2]-P[c+2]),Math.abs(P[a+2]-P[c+2]));if(e>220)big.push(i);else T_[k++]=i}
 const out=[];if(big.length)out.push(Uint32Array.from(big));const cut=(a,b)=>{let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(let i=a;i<b;i++){const t=T_[i];x0=Math.min(x0,cx[t]);x1=Math.max(x1,cx[t]);z0=Math.min(z0,cz[t]);z1=Math.max(z1,cz[t])}const ex=x1-x0,ez=z1-z0;if(b-a<2600||Math.max(ex,ez)<130){if(b>a)out.push(T_.slice(a,b));return}const C_=ex>ez?cx:cz,md=ex>ez?(x0+x1)/2:(z0+z1)/2;let i=a,j=b-1;while(i<=j){if(C_[T_[i]]<md)i++;else{const q=T_[i];T_[i]=T_[j];T_[j]=q;j--}}if(i===a||i===b){out.push(T_.slice(a,b));return}cut(a,i);cut(i,b)};if(k)cut(0,k);if(out.length<2)continue;
 m.userData.ixF=X;const mk=t=>{const I=new(X.BYTES_PER_ELEMENT===2?Uint16Array:Uint32Array)(t.length*3),g=new T.BufferGeometry(),B=new T.Box3(),v=new T.Vector3();for(let i=0;i<t.length;i++)for(let j=0;j<3;j++){const q=X[t[i]*3+j];I[i*3+j]=q;B.expandByPoint(v.set(P[q*3],P[q*3+1],P[q*3+2]))}for(const k in G0.attributes)g.setAttribute(k,G0.attributes[k]);g.setIndex(new T.BufferAttribute(I,1));g.boundingBox=B;g.boundingSphere=B.getBoundingSphere(new T.Sphere());return g};
 out.forEach((t,i)=>{const g=mk(t);if(!i){m.geometry=g;return}const c=new T.Mesh(g,m.material);c.name=m.name;c.castShadow=m.castShadow;c.receiveShadow=m.receiveShadow;c.renderOrder=m.renderOrder;c.layers.mask=m.layers.mask;c.matrixAutoUpdate=false;c.userData.blk=1;m.add(c)});G0.dispose()}};
 /* places you are not in do not need to know where they are */{const u0=S.updateMatrixWorld;S.updateMatrixWorld=function(f){if(this.matrixAutoUpdate)this.updateMatrix();if(this.matrixWorldNeedsUpdate||f){this.matrixWorld.copy(this.matrix);this.matrixWorldNeedsUpdate=false;f=true}for(const c of this.children)if(c.visible)c.updateMatrixWorld(f)}}
 const goLevel=n=>{""")
r("LX=","LX=") if 0 else None
# let go of the graphics memory of worlds you left, keep the last two. three.js uploads them again if you go back
r("const goLevel=n=>{","const LRW=[],trimW=()=>{const w=WD[LV];if(mode!=='play')return;if(w){const i=LRW.indexOf(w);if(i>=0)LRW.splice(i,1);LRW.push(w);w.frd=0}const keep=LRW.slice(-2),tx=new Set();const maps=(o,f)=>{const m=o.material;for(const q of Array.isArray(m)?m:m?[m]:[])if(q.map)f(q.map)};S.traverse(o=>{let p=o,v=1;while(p){if(!p.visible){v=0;break}p=p.parent}if(v||keep.some(k=>k.grp===o))o.traverse?maps(o,t=>tx.add(t)):0});for(const k of keep)k.grp.traverse(o=>maps(o,t=>tx.add(t)));for(const k in WD){const x=WD[k];if(!x||!x.grp||x.frd||keep.includes(x))continue;x.frd=1;x.grp.traverse(o=>{if(o.geometry&&o.geometry.dispose)o.geometry.dispose();maps(o,t=>{if(!tx.has(t))t.dispose()})})}};let trT=0;const goLevel=n=>{clearTimeout(trT);trT=setTimeout(()=>{try{trimW()}catch(e){console.warn('trim',e)}},2500);ldT=performance.now();if(rk<1){rk=1;size()}rkC=1;HDsw(hdFor(n));")
_hs='<button class="hdt" id="sfH" role="switch" aria-checked="false"><span>HD remasters</span><i></i></button>'
r('<nav id="sfR"',_hs+'<p id="sfO"></p><nav id="sfR"')
r("$('sfN').onclick=()=>{boot();step_(1)};","$('sfN').onclick=()=>{boot();step_(1)};document.querySelectorAll('#sfR button,.sfE').forEach(b=>b.onclick=()=>{boot();toCase(+b.dataset.c);b.blur()});")
r("</style>",open('shelf.css').read()+"</style>")
r("</style>",".hdt{display:flex!important;align-items:center;justify-content:space-between;gap:12px;text-align:left}.hdt i{flex:none;width:46px;height:26px;border-radius:13px;background:rgba(255,255,255,.2);position:relative;transition:background .18s}.hdt i:after{content:'';position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .18s}.hdt[aria-checked=true] i{background:#e3b64f}.hdt[aria-checked=true] i:after{transform:translateX(20px)}#card .hdt{padding:0 18px}#shelf #sfH{background:rgba(24,13,8,.86);color:#f6ead0;border:0;border-radius:14px;font:700 16px Georgia,'Times New Roman',serif;position:absolute;right:calc(10px + env(safe-area-inset-right,0px));top:calc(10px + env(safe-area-inset-top,0px));min-height:46px;padding:9px 12px 9px 16px}@media(prefers-reduced-motion:reduce){.hdt i,.hdt i:after{transition:none}}</style>")
r('const pose=(c,p,dt)=>{','const pose=(c,p,dt)=>{if(TEST&&window.__pp)__pp(c,p);')
r("for(let i=0;i<n;i++)move(dt/n);lookT+=dt;","const jp_=LX&&LX.lock?inp.jp:0;for(let i=0;i<n;i++)move(dt/n);if(jp_)inp.jp=1;lookT+=dt;")
r("if(LX){LX.tick(dt);rings(dt)}","if(LX){LX.tick(dt);if(jp_)inp.jp=0;rings(dt)}")
r("boot();save();sfx('page');SHF.open()};","boot();save();sfx('page');const L_=dirL();if(L_){if(dirH()&&HDOK&&!SV.hq){SV.hq=1;save();hdUI()}startLv(L_);return}SHF.open()};/* a link that ends in #east-village opens East Village. with -hd on the end it opens it in HD */const dirH=()=>/-hd$/.test((location.hash||'').toLowerCase()),dirL=()=>{const q=(location.hash||'').slice(1).toLowerCase().replace(/-hd$/,'');if(!/^[a-z0-9-]{3,40}$/.test(q)||q==='test')return 0;const f=t=>t.toLowerCase().replace(/^the /,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');for(const i in LEVELS)if(+i!==1&&LEVELS[i]&&LEVELS[i].n&&f(LEVELS[i].n)===q)return +i;return 0},dirT=()=>{const L_=dirL();let e=document.getElementById('dirT');if(!L_){e&&e.remove();return}if(!e){e=document.createElement('div');e.id='dirT';e.style.cssText='font:900 26px/1.15 \\'Trebuchet MS\\',Arial,sans-serif;color:#ffd84a;text-shadow:0 3px 0 rgba(27,18,48,.6);margin:2px 0 4px;text-align:center';$('go').before(e)}e.textContent=LEVELS[L_].n+(dirH()&&HDOK?' HD':'')};addEventListener('hashchange',dirT);for(const e of['pointerdown','touchend'])addEventListener(e,()=>{if(AC&&AC.state==='suspended')AC.resume()});setTimeout(()=>{dirT();/* a level link goes straight in. no title, no button */if(dirL()&&mode==='title'){$('title').style.display='none';ldB(1);requestAnimationFrame(()=>setTimeout(()=>{ldB(0);if(mode==='title')$('go').onclick()},30))}},0);")
# ---- solid: rooms go by what is drawn, for you and the camera
r("/* ---- camera ---- */",open('tri.js').read()+"\n/* ---- camera ---- */")
r("if(q)LX=q.mk(w)};","if(q){LX=q.mk(w);triOn(n)}};")
r("(()=>{const g0=GR;GR=WD[n].GR;boxUp(n);","(()=>{WD[n].stat=WD[n].grp.children.slice();const g0=GR;GR=WD[n].GR;boxUp(n);")
r("camSeek(camF0,(a,p)=>{const c=Math.cos(p),","camSeek(camF0,(a,p)=>{if(LX&&LX.tri)return LX.tri.ray(h.p.x,ty,h.p.z,a,p,d);const c=Math.cos(p),")
# ---- the pause menu says what is left, and only offers what does something here
r("bt('Pick another story',","{const L_=LX&&LX.todo?LX.todo():[];if(L_.length){const e=document.createElement('ul');e.className='tdo';for(const[t,d]of L_){const l=document.createElement('li');l.className=d?'y':'';l.textContent=t;l.setAttribute('aria-label',t+(d?', done':', not done'));e.appendChild(l)}c.appendChild(e)}}\n bt('Pick another game',")
r("else if(LV!==5&&LV!==25&&LV!==26)bt('Switch to '","else if(!LX||[3,12,13].includes(LV))bt('Switch to '")
r("</style>","#card .tdo{list-style:none;margin:12px 0 4px;padding:0;display:grid;grid-template-columns:1fr;gap:5px;text-align:left;font:700 16px/1.25 inherit}#card .tdo li{position:relative;padding:4px 4px 4px 30px;color:#fff}#card .tdo li:before{content:'';position:absolute;left:3px;top:6px;width:14px;height:14px;border-radius:5px;border:2px solid #b9add6}#card .tdo li.y{color:#b9add6}#card .tdo li.y:before{background:#ffd84a;border-color:#ffd84a}#card .tdo li.y:after{content:'';position:absolute;left:9px;top:8px;width:4px;height:8px;border:solid #1b1230;border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}body:has(.pkw) #pad,body:has(.pkx:not([style*='display: none'])) #pad{display:none!important}</style>")
import jokes; s=jokes.go(s)
open('index.html','w').write(s); print(len(s))
import os; os.makedirs('pub/hd',exist_ok=True); open('pub/hd/free.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Not Club</title></head><body style="background:#120a1c;color:#fff;font:700 18px system-ui;display:grid;place-items:center;height:100vh;margin:0"><a style="color:#ffd84a" href="../index.html">HD is a switch now. Open the game</a><script>try{const s=JSON.parse(localStorage.getItem("skyler1")||"{}");s.hq=1;localStorage.setItem("skyler1",JSON.stringify(s))}catch(e){}location.replace("../index.html")</script></body></html>')
