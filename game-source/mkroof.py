# roofs nobody could stand on, from hollow.py's picture of the map: python3 mkroof.py  -> roofs.json (x0 x1 z0 z1 in quarters, top in twentieths)
import numpy as np,json,sys
from scipy import ndimage as nd
RES=.5;d=np.load('/tmp/hol_16.npz');V=d['V'];G=d['G'];x0=float(d['x0']);z0=float(d['z0'])
B=[(190,316,-70,42),(-312,-204,-38,38),(-220,-150,-432,-327),(66,101,743,811),(114,148,10,38),(-33,-4,802,824)]
gz,gx=np.gradient(V);sl=np.hypot(gz,gx)
lz=np.abs(np.gradient(gz,axis=0));lx=np.abs(np.gradient(gx,axis=1))
out=[]
for a,b,c,e in B:
    ix,jx,iz,jz=[int(round(v)) for v in((a-x0)/RES,(b-x0)/RES,(c-z0)/RES,(e-z0)/RES)]
    v=V[iz:jz,ix:jx];g=G[iz:jz,ix:jx]
    m=(v>5)&(v<58)&(v-g>.7)
    # flat or evenly sloped: a plane fits the 5x5 around it
    mu=nd.uniform_filter(v,5);res=np.abs(v-mu);flat=(res<.22)&(sl[iz:jz,ix:jx]<1.1)
    k=nd.binary_closing(flat&m,iterations=2)&m;k=nd.binary_opening(k,iterations=2);L,n=nd.label(k);sz=nd.sum(k,L,range(1,n+1))
    for i,s in enumerate(sz):
        if s*RES*RES<12:k[L==i+1]=0
    q=np.round(v*2)/2;cnt=0
    for lv in np.unique(q[k]):
        t=k&(q==lv);t=t.copy()
        while 1:
            zz,xx=np.nonzero(t)
            if not len(zz):break
            z,x=zz[0],xx[0];w=1
            while x+w<t.shape[1] and t[z,x+w]:w+=1
            h=1
            while z+h<t.shape[0] and t[z+h,x:x+w].all():h+=1
            # or the tall way
            h2=1
            while z+h2<t.shape[0] and t[z+h2,x]:h2+=1
            w2=1
            while x+w2<t.shape[1] and t[z:z+h2,x+w2].all():w2+=1
            if w2*h2>w*h:w,h=w2,h2
            t[z:z+h,x:x+w]=0
            out+=[round((a+x*RES)*4),round((a+(x+w)*RES)*4),round((c+z*RES)*4),round((c+(z+h)*RES)*4),round(float(np.median(v[z:z+h,x:x+w]))*20)];cnt+=1
    print((a,b,c,e),'area',int(k.sum()/4),'boxes',cnt,'height',v[k].min() if k.any() else 0,v[k].max() if k.any() else 0)
json.dump(out,open('roofs.json','w'),separators=(',',':'));print(len(out)//5)
