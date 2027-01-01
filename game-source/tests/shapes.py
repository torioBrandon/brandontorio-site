# after Free Play has loaded, the basic shapes must still be whole (things made later are cut from them)
E=pg.evaluate
E("()=>{document.getElementById('title').style.display='none';__g.startLv(16)}");pg.wait_for_function("()=>__g.mode==='play'",timeout=80000)
print(E("()=>{for(let i=0;i<60;i++)__g.step(.033);return 'shapes '+[BALL,BL2,CUBE,CYL,CONE,TOR].map(g=>Object.values(g.attributes).every(a=>a.array instanceof Float32Array))}"))
