"""the way out of every part: LX.part() gives what "Skip this part" does right now, LX.film() says there is only something to watch"""
import re
P={
0:"""part(){if(ph==='dog'&&hi)return()=>{rubs=6;bang()};if(ph==='sky')return()=>{solved=1;node('snow');snow()};if(ph==='snow')return()=>{for(const q of GN){q.st='off';q.r.visible=false}kills=NEED;redTo=1;won()};if(ph==='blue')return zoom;if(ph==='snake')return()=>{cur=8;place(0,61,540,0);arena()};if(ph==='leash')return gotLeash;if(ph==='walk')return()=>{si=4;P.gw=null;P.s=16;bolt()};if(ph==='drag')return()=>{sizeT=Math.max(sizeT,35.9)};if(ph==='drop'||ph==='ball')return()=>{U.att=0;U.visible=false;home()};return null},film:()=>ph==='dog'&&!hi||ph==='zoom'||ph==='bang'||ph==='coda',""",
24:"""film:()=>ph==='sleep'||ph==='photo',""",
3:"""part(){if(ph==='go')return()=>{const q=P2.at(150);h.p.set(q.x,0,q.z)};if(ph==='chase')return nice;if(ph==='run')return()=>{const q=P2.at(fin-3);ps=gs=fin-6;h.p.set(q.x,0,q.z);h.v.set(0,0,0)};return null},""",
4:"""part(){if(!role)return null;if(ph==='lunch')return()=>{sit=0;hang=0;enter()};if(ph==='boss')return beaten;if(ph==='finish')return dunk;return null},film:()=>!!role&&(ph==='class'||ph==='rage'||ph==='dunk'||ph==='after'),""",
5:"""part(){if(ph==='train')return s1b;if(ph==='fight1')return()=>{B.hp=0;s3b()};if(ph==='fuse')return fused;if(ph==='fight2')return()=>{B.hp=0;s5b()};if(ph==='push')return s5c;if(ph==='rain')return()=>{nT=22};return null},film:()=>['open','x','town','wrap'].includes(ph),""",
6:"""quit(){return gm&&!busy?['Leave',()=>endG(0)]:null},part(){if(ph==='city'&&!gm)return()=>{got=Math.max(got,BKEY.length);chaosOn()};if(ph==='find')return()=>{h.p.set(0,.1,22);h.v.set(0,0,0)};if(ph==='chaos')return won;return null},film:()=>ph==='won',""",
7:"""part(){if(ov.style.display!=='none')return pend;return ph==='fight'?qdrop:null},film:()=>ph==='lost'||ph==='exam'||ph==='x',""",
19:"""part(){if(ph==='count'&&!gm)return()=>{if(ride)hopOff();ph='call';toFight();argue()};if(ph==='call')return argue;if(ph==='race')return own5;if(ph==='five')return finish_;return null},film:()=>ph==='set',""",
10:"""part(){if(ph==='brawl')return()=>{P.forEach(f=>{if(f!==me){f.out=1;f.hp=0}});won()};if(ph==='boss')return push;if(ph==='push'&&U)return()=>{U.k=1};return null},film:()=>!!me&&(ph==='talk'||ph==='won'||ph==='end'),""",
11:"""part(){return ph==='go'?()=>{ch=100;stage=4;hudUp();invert()}:null},film:()=>ph==='inv',""",
12:"""part(){if(ride||over)return null;if(ph==='eat')return()=>{cal=Math.max(cal,6e6);hudUp();turn_()};if(ph==='swim')return()=>{swum=1;ph='eat';turn_()};if(ph==='pool')return()=>{cal=Math.max(cal,1e7);hudUp();win_()};return null},film:()=>ph==='turn',""",
14:"""part(){if(ph==='cuts')return cutsDone;if(ph==='go')return enter;if(ph==='rack')return under;if((ph==='field'||ph==='room')&&K&&!cs)return()=>{K.hp=0;beat()};if(ph==='squat'&&!go_)return()=>{rn=12;sq=0;push()};return null},film:()=>ph==='talk'||ph==='coda',""",
15:"""part(){if(X.box&&X.box.isConnected||X.ask||fin)return null;if(['deal','pick','show','dodge'].includes(ph))return()=>{if(X.lock)X.lock=0;n=ST.length;after(rk?'tiles':'cards')};if(ph==='tiles')return()=>{if(car)car=null;rt=4;after('tiles')};return null},""",
18:"""part(){const c=()=>{fly=0;st=0;bub_=0;X.lock=0;X.ts=0};if(ph==='get')return()=>{c();for(const u of UN){u.got=1;u.m.visible=false}got=UN.length;bossUp()};if(ph==='boss')return()=>{c();hp=1;bs='eat';bt=1.6;hudUp()};if(ph==='wedge'&&!fin)return()=>{wd=1};return null},film:()=>ph==='cut'||ph==='wedge'&&fin>0||ph==='in',""",
17:"""part(){return CH_&&!over?()=>{ct=179.95}:null},""",
20:"""part(){if(lock_&&ph!=='swing')return null;const nx=done.mouth?done.chip?'hand':'chip':'mouth';if(ph==='mouth'||ph==='r'&&nx==='mouth')return()=>back('mouth',0,Z-40);if(ph==='chip'||ph==='r'&&nx==='chip')return()=>{ph='x';bar('');CF.visible=true;back('chip',-60,Z+4)};if(ph==='hand'||ph==='five'||ph==='r'&&!done.hand)return()=>{ph='x';HF.r.visible=SHD.visible=RG.visible=false;back('hand',60,Z+10)};if(ph==='rope')return()=>{ph='x';for(const m of RP)m.visible=false;lair()};if(ph==='swing')return()=>{ck=0;fell()};return null},film:()=>['c','x','x2','cry','duo','doc0','end'].includes(ph),""",
30:"""part(){if(fin||dr||!said.go||!['run','zom','hunt','ghost','gz','lure'].includes(ph))return null;if(P===B)return()=>{s=Math.max(s,B.len-60)};const m=M(),t=[3,6,9,12,14.5,16.5,18.2,22.7,24.5,26].find(x=>x>m+.25);return t?()=>{s=Math.max(s,A.s(t));bonk=0;ls=1}:null},film:()=>ph==='count'||ph==='dead',""",
32:"""part(){if(ph==='arg'&&AR&&!AR.done&&!X.fd)return argOk;return null},film:()=>ph==='fin'&&!end_,""",
33:"""part(){if(X.fd||X.cs)return null;if(ph==='walk')return()=>{if(cl_)callEnd();fade(()=>{h.p.set(0,.1,-236);h.v.set(0,0,0);gangIn()})};if(ph==='gang')return()=>{X.nx=0;X.ris=0;fade(floodIn)};if(ph==='flood')return()=>{fl=1650};return null},""",
26:"""film:()=>ph==='cine'||ph==='end',""",
40:"""film:()=>ph==='deco',""",
}
DU="""quit(){return ph==='fight'?['Leave',back]:null},part(){return ph==='fight'?won:null},film:()=>ph==='won'||ph==='bow',"""
def go(s):
    def ins(n,t,s):
        i=s.index('LEVELS[%d]={'%n); k='test:()=>(' if n==19 else 'test:()=>({ph'
        j=s.index(k,i); return s[:j]+t.replace('\n','')+s[j:]
    def r(a,b,c=1):
        nonlocal s
        assert s.count(a)==c,(a[:80],s.count(a)); s=s.replace(a,b)
    # Clock of Villainy: the last hit, on its own so it can be asked for
    a="if(ck<=0){ph='x2';"; i=s.index(a); d=1; j=i+len("if(ck<=0){")
    while d: d+={'{':1,'}':-1}.get(s[j],0); j+=1
    body=s[i+len("if(ck<=0){"):j-1]; s=s[:i]+"if(ck<=0)fell()"+s[j:]
    r("const duo=()=>{ph='duo'","const fell=()=>{"+body+"};const duo=()=>{ph='duo'")
    # the house: getting up, stopping the game, leaving the pizza alone, leaving the meteors
    r("const nx=()=>{if(sl>1){eat([A,B_]","const nx=()=>{if(ph!=='pizza2')return;if(sl>1){eat([A,B_]")
    r("quit(){if(sit||X.pk||X.blk||busy)return null;","quit(){if(X.pk||X.blk||busy)return null;if(fight)return['Stop playing',quitG];if(sit)return null;if(ph==='sit')return['Get up',upS,cN()<4&&me_.id==='couch'?0:1];if(ph==='pizza2'&&!(duel&&duel.st==='done'))return['Leave it',()=>{duel=null;ph='';X.lock=0;playSong('field');freeP(A);freeP(B_);sl=8;SL.forEach(m=>m.visible=true)}];if(ph==='meteor'&&MT&&!MT.done)return['Leave',()=>{MT.done=1.61;MT.out=1;X.lock=0;dayTo=X.d0;playSong('field')}];")
    r("if(q.done>3){MT=null;","if(q.done>3){const q_=q.pet;MT=null;"); r("need_('u',40);done_('pogi');return}","if(q_>0||q.big){need_('u',40);done_('pogi')}return}")
    r("test:()=>({ph,hp:F.hp,b:[B.hp|0,B.st,B.a]})",DU+"test:()=>({ph,hp:F.hp,b:[B.hp|0,B.st,B.a]})")
    for n,t in P.items(): s=ins(n,t,s)
    r("/* paper you can read as long as you like */const env_=(hd,t,then)=>{busy=1;const e=el(","/* paper you can read as long as you like */const env_=(hd,t,then)=>{busy=1;const e=X.env=el(")
    r("const ask3=(O,f)=>{const e=el('position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:13;width:min(520px,calc(100vw - 24px));box-sizing:border-box;display:grid;gap:8px;font:800 18px/1.25 '+FF);","const ask3=(O,f)=>{const e=el('position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:13;width:min(520px,calc(100vw - 24px));box-sizing:border-box;display:grid;gap:8px;font:800 18px/1.25 '+FF);e.classList.add('ask3');")
    # the menu opens whenever you ask, whatever is going on, and holds everything still
    r("$('bM').onclick=()=>{boot();if(mode==='play'&&!busy)menuUp()};","$('bM').onclick=()=>{boot();if(mode==='play'&&!FFW)menuUp()};")
    r("boot();if(Q){if(['Space'","boot();if(Q&&mode==='play'){if(k==='Escape'){menuUp();return}if(['Space'")
    r("if(k==='Escape'&&!busy&&!quitGo())menuUp()","if(k==='Escape'&&!(LX&&LX.env&&LX.env.isConnected)&&!quitGo())menuUp()")
    r("const step=dt=>{if(LX&&LX.ts>0)dt*=LX.ts;","const step=dt=>{if(mode==='menu')return;if(LX&&LX.ts>0)dt*=LX.ts;SKP.up(dt);")
    r("bt('Keep playing',()=>closeMenu(),'mb y');","bt('Keep playing',()=>closeMenu(),'mb y');{const k_=SKP.now();if(k_)bt(k_[0],()=>{closeMenu();SKP.go()},'mb')}")
    q0=s[s.index("const quitF=()=>") if "const quitF=()=>" in s else s.index("quitF=()=>"):]
    r("quitF=()=>mode==='play'&&!busy&&LX&&LX.quit?LX.quit():null,quitU=()=>{const q=quitF(),b=$('bX'),t=q?q[0]:'';","quitF=()=>mode!=='play'||busy||FFW?null:LX?LX.quit?LX.quit():null:M&&!M.over?['Leave the mission',()=>{const t=TP;M.end&&M.end();M=null;wipe();if(t)leaveT();homeAll();song();hudUp()}]:TP&&!TP.q.circ?['Leave the temple',()=>leaveT()]:null,quitU=()=>{const q=quitF()||SKP.show(),b=$('bX'),t=q?q[0]:'';")
    r("$('bX').onclick=()=>{boot();quitGo()};","$('bX').onclick=()=>{boot();if(!quitGo()&&SKP.show())SKP.go()};")
    r('#menu.on~div{','body:has(.pkw) #hud{z-index:31}body:has(.pkw) #hud>:not(#tr){visibility:hidden}#menu.on~div{')
    # the skipper
    r("let use=null;const quitF","""let FFW=0;/* "Skip this part". Something to watch is run through to its end; something to do is finished for you. it only shows by itself after you have been in one part for a while */const SKP={t:0,k:'',
 film:()=>!!(Q||busy&&![16,17,25].includes(LV)||LX&&LX.film&&LX.film()),box:()=>!!(LX&&(LX.box&&LX.box.isConnected!==false||LX.pk||LX.ask)||document.querySelector('.pkw')),
 part(){if(LX)return LX.part?LX.part():null;if(M&&!M.over)return finish;if(TP&&!TP.q.circ&&!TP.out&&TP.i<5&&!has(TP.i))return()=>takeMed(TP.i);return null},
 now(){if(SKP.box()||WATCH.on)return null;if(SKP.film())return['Skip this part',1];return !busy&&SKP.part()?['Skip this part',0]:null},
 show(){return SKP.t>30&&mode==='play'&&!FFW?SKP.now():null},
 key(){let p='';try{p=LX?LX.test?LX.test().ph:'':M?'m'+M.i:TP?'t'+TP.i:''}catch(e){}return LV+'|'+p+'|'+(LX&&LX.pk_||'')},
 up(dt){if(FFW)return;SKP.w=(SKP.w||0)-dt;if(SKP.w<0){SKP.w=.5;const k=SKP.key();if(k!==SKP.k){SKP.k=k;SKP.t=0}}SKP.t+=dt},
 hush(){Q=null;spk='';full='';typ=0;document.body.classList.remove('talking');$('say').style.display='none';cut=null},
 go(){const n=SKP.now();if(!n)return 0;SKP.t=0;for(const k in K)K[k]=0;inp.x=inp.y=0;$('ban').classList.remove('on');banT=0;if(!n[1]){const f=SKP.part();TM.length=0;SKP.hush();busy=0;sfx('swish');f();hudUp();return 1}
  /* run it through, quietly */FFW=1;const s0=snd,t0=performance.now(),lv=LX;snd=0;try{for(let i=0;i<4200&&performance.now()-t0<2600;i++){if(mode!=='play'||LX!==lv||!SKP.film()||SKP.box())break;if(Q){typ=full.length;nextLine()}if(LX&&LX.env&&LX.env.isConnected)LX.env.click();if(busy&&!Q){const c=document.querySelector('.ask3 button');if(c)c.click()}step(.033);LX&&LX.cam&&LX.cam(.033)}}finally{snd=s0;FFW=0;inp.jp=inp.fp=inp.sp=0;shake=0}sfx('swish');return 1}};
let use=null;const quitF""")
    return s
