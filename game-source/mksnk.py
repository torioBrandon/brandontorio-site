# turns what sink.py found into snk.json : caps to stand on, and tops that were too high. python3 mksnk.py 1 3 4 ...
import json,sys,glob
P='/home/claude/sky/'
try:S=json.load(open(P+'snk.json'))
except Exception:S={}
for l in sys.argv[1:]:
    A=[];C=[]
    for f in sorted(glob.glob('/tmp/snk_%s_*.json'%l)):
        d=json.load(open(f));A+=d['add'];C+=[c for c in d['cut'] if 0<c[4]-c[5]<3]
    # join neighbours of the same height
    R=[[a[0]-a[2],a[0]+a[2],a[1]-a[3],a[1]+a[3],a[4],a[5]] for a in A];ch=1
    while ch:
        ch=0
        for ax in(0,1):
            R.sort(key=lambda r:(r[5],r[2-2*ax+0],r[3-2*ax+0],r[2*ax]) if ax==0 else (r[5],r[0],r[1],r[2]))
            o=[]
            for r in R:
                q=o[-1] if o else None
                if q and q[5]==r[5]:
                    if ax==0 and abs(q[2]-r[2])<.01 and abs(q[3]-r[3])<.01 and r[0]<=q[1]+.01:q[1]=max(q[1],r[1]);q[4]=min(q[4],r[4]);ch=1;continue
                    if ax==1 and abs(q[0]-r[0])<.01 and abs(q[1]-r[1])<.01 and r[2]<=q[3]+.01:q[3]=max(q[3],r[3]);q[4]=min(q[4],r[4]);ch=1;continue
                o.append(r)
            R=o
    old=S.get(l,{'a':[],'c':[]}) if '+' in sys.argv else {'a':[],'c':[]}
    S[l]={'a':old['a']+[v for r in R for v in(round(r[0]*4),round(r[1]*4),round(r[2]*4),round(r[3]*4),round(r[4]*20),round(r[5]*20))],'c':old['c']+[v for c in C for v in(c[0],c[1],c[4],c[5])]}
    print(l,len(A),'->',len(R),'cut',len(C))
json.dump(S,open(P+'snk.json','w'),separators=(',',':'))
