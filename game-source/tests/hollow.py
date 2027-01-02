# drawn from above, and nothing to stand on: roofs you fall through. LV=
src=open('sink.py').read();i=src.index("add=[];rep=[]");exec(src[:i].replace("o.transparent","o.transparent"))
x0,x1,z0,z1=BX;tiles=[(a,c) for a in np.arange(x0,x1,T_) for c in np.arange(z0,z1,T_)]
W_=int(round((x1-x0)/T_+1))*n;H_=int(round((z1-z0)/T_+1))*n;VV=np.zeros((H_,W_),np.float32);GG=np.zeros_like(VV)
for a,c in tiles:
    a=float(a);c=float(c)
    if LVN==16:E("([x,z])=>{const h=__g.h;h.p.set(x,0.3,z);if(LX.veh)LX.getOut();h.v.set(0,0,0);stp(9);h.p.set(x,.3,z);stp(3)}",[a+T_/2,c+T_/2])
    V,G,I=[np.frombuffer(base64.b64decode(q),t).reshape(n,n) for q,t in zip(E(JS,[a,c,T_,n,RES,62]),(np.float32,np.float32,np.int32))]
    ix=int(round((a-x0)/RES));iz=int(round((c-z0)/RES));VV[iz:iz+n,ix:ix+n]=V;GG[iz:iz+n,ix:ix+n]=G
np.savez('/tmp/hol_%d.npz'%LVN,V=VV,G=GG,x0=x0,z0=z0)
m=(VV>5)&(VV-GG>4.2)&(VV<58);m=nd.binary_opening(m,iterations=3);L,k=nd.label(m);o=[]
gz,gx=np.gradient(VV);rough=np.hypot(gz,gx)
for i,s in enumerate(nd.find_objects(L)):
    q=L[s]==i+1;A=q.sum()*RES*RES
    if A<50:continue
    r=np.median(rough[s][q]);o.append((A,round(x0+s[1].start*RES),round(x0+s[1].stop*RES),round(z0+s[0].start*RES),round(z0+s[0].stop*RES),round(float(VV[s][q].min()),1),round(float(VV[s][q].max()),1),round(float(r),2),round(float(nd.laplace(VV)[s][q].std()),2)))
for r in sorted(o,reverse=True)[:70]:print(r)
