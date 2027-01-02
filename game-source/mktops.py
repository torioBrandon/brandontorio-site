# tops.json: fitted boxes that are taller than what is drawn (new height) or have nothing drawn in them (-1). Made from tops.py's lists in /tmp
import json,glob,re
O={}
for f in glob.glob('/tmp/tops_*.txt'):
    l=re.search(r'_(\d+)[bc]?\.txt',f)[1]
    if l not in('2','24','3','4','5','6','12','14','16','18','33'):continue
    for q in open(f).read().split('\n')[1:]:
        w=q.split()
        if len(w)<8:continue
        x,z,hx,hz,y0,y1,t=map(float,w[:7]);X=w[7]=='X';fp=l in('16','12')
        if y1>89 or y0<-18:continue
        if not X and not fp and not(hx<.5 and hz<.5):continue
        n=t if t>-50 else -1
        if n<0 and l in('3','4','5','6','14','33','2','24'):continue
        if n>=0 and n-max(y0,0)<.35:n=-1
        O.setdefault(l,[]).extend([round(x,2),round(z,2),round(y1,2),round(n,2)])
json.dump(O,open('tops.json','w'),separators=(',',':'));print({k:(len(v)//4,sum(1 for i in v[3::4] if i<0)) for k,v in O.items()})
# long rails that were walls up to the sky
O=json.load(open('tops.json'));O['16']+=[167,-373,30,5.3,-59.85,1114.5,9.2,6.8,59.85,1114.5,9.2,6.8];json.dump(O,open('tops.json','w'),separators=(',',':'))
