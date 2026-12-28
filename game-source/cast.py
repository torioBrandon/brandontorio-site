# redraw Skyler and Ophelia, add Baafoot
C_=open('kids.js').read()
i=s.index("const mkSkyler=()=>"); a=s.index("c.cape=cloth(",i)
SK=r'''/* Skyler: pale, gaunt, long black hair that does whatever it wants */
const mkSkyler=()=>{const K='#5a1a34',s='#cfb6ab',H='#17141d',H2='#35303f',A=skullAt({fw:.82,jaw:.3,cheek:-.055,fl:1.17});
 const o={skin:s,nosec:'#bb9e92',iris:'#26303c',iris2:'#6d8ea6',eyes:{a:.4,y:.03,w:21,h:27,lid:9},brows:{c:H,a:.13,l:98,y:.24,arch:4,end:-20,w:13},nose:{w:.8,h:1.1,d:1.3},ear:.9,blush:'rgba(112,82,122,.24)',mouth:{y:-.5,w:40,c:4,line:1,l:7,r:-9}},E_=[],F_=kidFace(A,o,E_);
 const line=a=>{const q=Math.abs(a);return q<.5?.74:q<1?.74-(q-.5)*1.5:q<1.5?-.02-(q-1)*1.1:-.62},hr=[[shell(A,line,(a,e)=>.16+.07*Math.sin(a*9+e*5)*Math.cos(e*3),H,H2),null]],add=(P,w,c)=>hr.push([lock(A,P,w,.4),c||H]);
 for(let i=0;i<20;i++){const a=.95+i/19*(6.2832-1.9),b=a>Math.PI?a-6.2832:a,k=Math.sin(i*5.3)*.5+.5,j=Math.sin(i*2.9);add([[b*.9,.85,.14],[b+j*.05,.25,.3],[b+j*.12,-.4,.36+k*.14],[b+j*.3,-.92-k*.2,.42+k*.5]],.2,i%3===1?H2:H)}
 for(let i=0;i<11;i++){const a=i*.62+.2,k=Math.sin(i*3.7)*.5+.5;add([[a,1.45,.08],[a+.2,1.1,.32],[a+.5,.8+k*.2,.5+k*.35]],.15,i%2?H2:H)}
 [[-.5,.3],[-.28,.2],[-.02,.42],[.2,.12],[.44,.26],[.62,.02]].forEach(([a,e],i)=>add([[a*.4,1.25,.12],[a*.8,.82,.28],[a+.04,.5,.2],[a+(i%2?.12:-.08),e,.1]],.11,i%2?H2:H));
 const c=mk({w:.8,leg:1.1,aw:.8,hw:.84,hs:1.17,hy:2.36,skin:s,top:K,pant:'#26232e',shoe:'#d9a92e',sleeve:K,cuff:'#3f1026',glove:s,belt:'#d9a92e',headg:[[skull(A),s],...E_,hr[0]],headx:F_,headl:hr.slice(1),
 torso:[[CUBE,'#d9a92e',.1,1.2,.36,-.06,0,.7,.1,.5,.07],[CUBE,'#d9a92e',0,.92,.37,-.06,0,-.5,.1,.42,.07],[CUBE,'#d9a92e',.08,.6,.36,-.06,0,.7,.1,.42,.07],...[-1,1].map(k=>[CONE,'#3f1026',k*.38,1.6,-.08,0,0,k*-.5,.17,.8,.26]),[LA([[.86,-1.1],[.76,-.8],[.5,0],[.44,.2]],14),K,0,0,0,0,0,0,1,1,.84]]});c.head.add(kidMouth(A,o));'''
s=s[:i]+SK+s[a:]
i=s.index("const mkOphelia=()=>"); a=s.index(" const b=c.book=",i)
OP=r'''/* Ophelia: fair, long pale blonde hair, a star clip, a soft blue sweater */
const mkOphelia=()=>{const s='#dcb299',H='#d9c27c',H2='#ecd9a2',A=skullAt({fw:.92,jaw:.24,cheek:.03,fl:1.02});
 const o={skin:s,nosec:'#cb9c83',iris:'#23466b',iris2:'#6fb0dc',eyes:{a:.41,y:.03,w:25,h:35,lid:9},brows:{c:'#a88a4c',a:.2,l:82,y:.35,arch:17,end:4,w:8},nose:{w:.8,h:.9,d:.9},ear:.85,blush:'rgba(240,120,124,.34)',mouth:{y:-.48,w:32,c:17,line:1,l:-4,r:-4,col:'#b8505a'}},E_=[],F_=kidFace(A,o,E_);
 const line=a=>{const q=Math.abs(a);return q<.5?.72:q<1.05?.72-(q-.5)*1.5:q<1.5?-.1-(q-1.05)*1.1:-.62},hr=[[shell(A,line,(a,e)=>.12+.03*Math.sin(a*5),H,H2),null]],add=(P,w,c)=>hr.push([lock(A,P,w,.45),c||H]);
 [[.05,.72,.15],[.24,.6,.16],[.44,.46,.16]].forEach(([a,e,w],i)=>add([[.12,1.25,.1],[a+.08,e+.12,.18],[a+.36,e-.14,.17],[a+.62,e-.42,.13]],w,i%2?H2:H));[[-.3,.7],[-.52,.55],[-.72,.35]].forEach(([a,e],i)=>add([[.05,1.25,.1],[a,e+.2,.18],[a-.24,e-.2,.17],[a-.36,e-.6,.14]],.15,i%2?H2:H));
 /* waves down past the shoulders */for(let i=0;i<17;i++){const a=1.12+i/16*(6.2832-2.24),b=a>Math.PI?a-6.2832:a,k=Math.sin(i*2.3)*.5+.5,sd=Math.sign(b);add([[b*.94,.8,.12],[b,.1,.2],[b+.05,-.5,.2],[b-.05,-.95,.42+k*.1],[b+sd*.12,-1.18,.95+k*.22]],.19,i%3===1?H2:H)}
 const c=mk({w:.8,leg:1,aw:.82,hw:.8,hs:1.17,hy:2.3,skin:s,top:'#86b4e4',belt:0,pant:'#54628c',shoe:'#f3efe4',sleeve:'#86b4e4',cuff:'#86b4e4',glove:s,prof:[[.5,-.24],[.57,-.2],[.55,.2],[.52,.7],[.55,1.08],[.47,1.4],[.22,1.58],[.01,1.6]],headg:[[skull(A),s],...E_,hr[0]],headx:F_,headl:hr.slice(1),torso:[[TOR,'#fdf8ea',0,1.5,.01,1.57,0,0,.3,.25,.6]]});c.head.add(kidMouth(A,o));
 {const q=A(-.62,.62,.3),m=new T.Shape();for(let i=0;i<10;i++){const a=i/10*6.2832+1.57,r=i%2?.075:.17;m[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}const e=melt([[new T.ExtrudeGeometry(m,{depth:.05,bevelEnabled:false}),'#ffd24a']],TOON,2);e.position.copy(q);e.lookAt(q.clone().multiplyScalar(3));c.head.add(e)}
 c.tor.add(chest([[.45,-.24],[.46,.2],[.42,.7],[.44,1.08],[.38,1.4]],.76,.35,1.15,.7,200,200,g=>{g.translate(100,100);g.fillStyle='#fdf8ea';g.beginPath();g.arc(0,0,48,.6,5.7);g.arc(20,0,38,5.3,1,true);g.closePath();g.fill();for(const[x,y,r]of[[46,-34,9],[58,10,6],[34,44,7]]){g.beginPath();for(let i=0;i<10;i++){const a=i/10*6.283-1.57,q=i%2?r*.42:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.fill()}}));
'''
s=s[:i]+OP+s[a:]
