src=open('/tmp/fly4.py').read().split("F=")[0];exec(src)
F="""([i,a,b])=>{if(i>=0){__g.h.v.set(0,0,0);LX.launch(i)}let m=[];for(let f=a;f<b;f++){const t=performance.now();__g.step(.033);__g.draw(.033);m.push(performance.now()-t|0)}const q=m.slice().sort((a,b)=>a-b);return['median',q[q.length>>1],'worst',q.slice(-6)]}"""
for i in(5,1,0,3):prof(F,[i,0,110])
