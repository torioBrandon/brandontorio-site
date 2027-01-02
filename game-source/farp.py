import json
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=90000)
L=E("()=>{const r=__g.R.render;for(let i=0;i<330;i++){if(i>45)__g.R.render=()=>{};__g.step(.033)}__g.R.render=r;return LX.PLN.map(q=>q.pic)}")
print(len(L),[len(x) for x in L]);open('/home/claude/sky/farp.js','w').write('/* each place from straight above. taken by farp.py, so nobody has to wait while it happens */const FARP='+json.dumps(L)+';\n')
