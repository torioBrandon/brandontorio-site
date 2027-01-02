# boxes in xs.json that phantom.py says have nothing drawn in them. python3 mkdrop.py 16=/tmp/ph_16.txt 6=...
import json,sys
P='/home/claude/sky/'
X=json.load(open(P+'xs.json'))
try:D=json.load(open(P+'xdrop.json'))
except Exception:D={}
for a in sys.argv[1:]:
    l,f=a.split('=');A=X[l];I={}
    for i in range(0,len(A),6):I.setdefault(tuple(round(v,1) for v in A[i:i+2]),[]).append(i)
    o=set(D.get(l,[]));m=0
    for q in open(f).read().split('\n')[1:]:
        w=q.split()
        if len(w)<6:continue
        v=list(map(float,w[:6]));hit=0
        for dx in(-.1,0,.1):
            for dz in(-.1,0,.1):
                for i in I.get((round(v[0]+dx,1),round(v[1]+dz,1)),[]):
                    if all(abs(A[i+k]-v[k])<.011 for k in range(6)):o.add(i//6);hit=1
        m+=1-hit
    D[l]=sorted(o);print(l,'drop',len(o),'of',len(A)//6,'not ours',m)
json.dump(D,open(P+'xdrop.json','w'),separators=(',',':'))
