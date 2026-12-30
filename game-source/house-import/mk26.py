# the house of Family Houses, as a function this game can call. Same feet, same coordinates.
import re
n=open('/home/claude/fam26/poco.html').read().split('\n')
o=open('bk_pg/house18_dec29.js').read()
def at(t,a=0):
    for i in range(a,len(n)):
        if n[i].startswith(t):return i
    raise SystemExit(t)
a=at('let sd=7;const rnd');xm=at('/* ---- Christmas, as filmed');hid=at('/* ===== hidden rooms');mats=at('/* ---- turn the batches');flat=at('/* flat pieces that share a plane')
body=n[a+1:xm]+["lay='x';yo=0;"]
s='\n'.join(body)
# pieces of ours the page around it used to give
head=o[:o.index('\nconst X={}')].replace('const HOUSE=CLP=>','const HOUSE=CLP=>')
def r(a,b,k=1):
    global s
    assert s.count(a)==k,(s.count(a),a[:90]);s=s.replace(a,b)
r("const k=lay+'|'+m,b=B[k]||(B[k]={p:[],n:[],u:[],c:[]}),q=P.map(tr);","const q=P.map(tr);let l_=lay;if(lay==='x'||lay==='r'){let a=0,y=0,c=0;for(const v of q){a+=v[0];y=Math.max(y,v[1]);c+=v[2]}a/=q.length;c/=q.length;if(c>52||a<-16||a>92||c<-70||y<4.6&&(c>25||a<-3||a>77||c<-36||c>18.2&&y<3.4))l_='g'}const k=l_+'|'+m,b=B[k]||(B[k]={p:[],n:[],u:[],c:[]});")
r("if(q[i].L===undefined)q[i].L=lit(q[i],n,two);const v=q[i].L;","if(q[i].L===undefined)q[i].L=lit(q[i],M9?M9[i]:n,two);const v=q[i].L;")

# ---- what this game needs different: room for people, and things in the way of what you do here
o18=open('bk_pg/house18_dec29.js').read()
r("Hpost=[6,12.8","Hpost=[7.5,12.8")
r("'x',x0,.07,z0,5.8]","'x',x0,.07,z0,7.3]")
r("casing('x',x0-.3,x0,6,12.8","casing('x',x0-.3,x0,7.5,12.8")
r("of[[6,7.6],[10.4,12.8]]","of[[7.5,8.4],[11,12.8]]")
r("of[6.25,7.4,10.6,12.55]","of[7.74,8.18,11.22,12.55]")
r("put(45.4,-.35,3.5,()=>{ball('yellow'","put(33.95,-13.25,2.2,()=>{ball('yellow'")
r("ch(x-2,z+k,1.571)","ch(x-2.3,z+k,1.571)");r("ch(x+2,z+k,-1.571)","ch(x+2.3,z+k,-1.571)");r("ch(x,z-3.2,0)","ch(x,z-3.6,0)");r("ch(x,z+3.15,3.1416);","")
r("box('char',28.7,30.9,2.35,2.47,-11,-8.55);for(const x of[28.8,30.8])","box('char',29.5,30.9,2.35,2.47,-11,-8.55);for(const x of[29.6,30.8])")
r("sol(28.7,30.9,0,2.47,-11,-8.55)","sol(29.5,30.9,0,2.47,-11,-8.55)")
# the patio table stands by the pool: it is what you jump off in the cannonball contest
_t="cush('white2',43.2,49.4,2.4,2.55,-33.1,-30.75,.05);";_e="sol(43.2,49.4,0,2.5,-33.1,-30.75);";_i=s.index(_t);_j=s.index(_e,_i)+len(_e);s=s[:_i]+"{const X9=ox,Z9=oz;OFF(ox-8.2,oz+1.75);"+s[_i:_j]+"OFF(X9,Z9)}"+s[_j:]
r("cush('beige',56,63.2,.5,1.62,-2.2,1.6,.12,.02)","OFF(0,4.5);cush('beige',56,63.2,.5,1.62,-2.2,1.6,.12,.02)")
# the landing stays clear: people walk here
i=s.index("/* blue bins, plants, low bookcase; pendant with petal glass */");j=s.index("\n",i);print('LANDING',s[i:j][-700:])
s=s[:i]+s[j:]
i=o18.index("sol(31.9,33.9,0,2.2,12.75");j=o18.index("sol(38.5,42.3,0,2.2,17.75",i);extra="yo=.3;OFF(0,0);/* coats */sol(51.4,52.7,0,6.8,-.8,1.1);sol(36.7,44.4,0,7,15.45,15.8);"+o18[i:j]+"sol(38.5,42.3,0,2.2,17.75,21.6);OFF(0,3.3);sol(38.05,39.15,0,1.9,.4,.75);sol(40.4,40.8,0,1.9,-1.15,0);sol(37.35,37.8,0,1.9,-2.1,-1);sol(38.9,40.1,0,1.9,-2.8,-2.4);OFF(0,0);yo=0;"
s+="\n"+extra
fl=n[flat]
import json,subprocess
L=json.loads(re.search(r"of(\[\[.*?\]\])\)\{const",fl).group(1))
tail=o18[o18.index('\nconst MATS={},LG={}')+1:]
_l="let verts=0;for(const[k,b]of Object.entries(B)){";assert tail.count(_l)==1
tail=tail.replace(_l,"""/* the inside in pieces, so that what is behind you is not drawn */const CUT9=function*(B){for(const[k,b]of Object.entries(B)){const n=b.p.length/9;if(!/^(i|c|iU)\\|/.test(k)||n<900){yield[k,b];continue}const M=new Map();for(let t=0;t<n;t++){const q=t*9,c=Math.floor((b.p[q]+b.p[q+3]+b.p[q+6])/3/18)*64+Math.floor((b.p[q+2]+b.p[q+5]+b.p[q+8])/3/18);let o=M.get(c);if(!o)M.set(c,o={p:[],n:[],u:[],c:[]});for(let i=0;i<9;i++){o.p.push(b.p[q+i]);o.n.push(b.n[q+i]);if(b.c.length)o.c.push(b.c[q+i])}for(let i=0;i<6;i++)o.u.push(b.u[t*6+i])}for(const o of M.values())yield[k,o]}};
let verts=0;for(const[k,b]of CUT9(B)){""",1)
END="\nif(window.__q9){const Z=QP9.map(e=>{const[b,o,c]=e,n=c===4?18:9;let x=0,y=0,z=0;for(let i=0;i<n;i+=3){x+=b.p[o+i];y+=b.p[o+i+1];z+=b.p[o+i+2]}return e[4].split('|')[1]+[x,y,z].map(v=>(v/n*3).toFixed(2))});return Z}\n"
A=head+'\n'+'\n'.join(body)+END+tail;B_=head+'\n'+s+END+tail
open('/tmp/A.js','w').write(A);open('/tmp/B.js','w').write(B_);json.dump(L,open('/tmp/L.json','w'))
open('/tmp/q9.py','w').write("""
Z=[pg.evaluate("src=>{window.__q9=1;const T=window.THREE;const r=new Function('T','THREE',src+';return HOUSE')(T,T)({});window.__q9=0;return r}",open(f).read()) for f in('/tmp/A.js','/tmp/B.js')]
import json
L=json.load(open('/tmp/L.json'));M={}
for i,k in enumerate(Z[1]):M.setdefault(k,[]).append(i)
out={};miss=0
for i,e in L:
    if i>=len(Z[0]):continue
    q=M.get(Z[0][i])
    if not q:miss+=1;continue
    out.setdefault(e,[]).append(q.pop(0))
print(len(Z[0]),len(Z[1]),'kept',sum(map(len,out.values())),'miss',miss)
json.dump(out,open('/tmp/out.json','w'))
""")
print(subprocess.run('timeout 110 python3 shot.py /tmp/q9.py',shell=True,capture_output=True,text=True).stdout)
out=json.load(open('/tmp/out.json'));D='0123456789abcdefghijklmnopqrstuvwxyz'
def b36(v):
    r=''
    while True:
        r=D[v%36]+r;v//=36
        if not v:return r
enc=[]
for e,v in out.items():
    v.sort();p=0;w=[]
    for q in v:w.append(b36(q-p));p=q
    enc.append(e+':'+' '.join(w))
fl="/* flat pieces that share a plane are lifted apart by a hair */for(const L of'"+'|'.join(enc)+"'.split('|')){const[e,a]=L.split(':');let id=0;for(const d of a.split(' ')){id+=parseInt(d,36);const[b,o,c,n]=QP9[id];for(let i=0;i<(c===4?18:9);i++)b.p[o+i]+=n[i%3]*e*.001}}QP9.length=0;"
out=head+'\n'+s+'\n'+fl+'\n'+tail
open('house26.js','w').write(out);print(len(out),len(o))
