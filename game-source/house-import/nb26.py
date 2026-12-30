# turns the exported Nanny's house into a light mesh pack for the game
import json,base64,zlib,numpy as np
from collections import defaultdict
D=json.load(open('ref26/raw.json')); 
from PIL import Image
LM=np.asarray(Image.open('ref26/l/index_d.webp').convert('RGB')).astype(float)/255; LH_,LW_=LM.shape[:2]
def light(l):
    # the picture of the light, the way the other game reads it, squeezed into this game's flat colours
    x=np.clip(l[:,0]*LW_-.5,0,LW_-1.001);y=np.clip(l[:,1]*LH_-.5,0,LH_-1.001);x0=x.astype(int);y0=y.astype(int);fx=(x-x0)[:,None];fy=(y-y0)[:,None]
    e=(LM[y0,x0]*(1-fx)+LM[y0,x0+1]*fx)*(1-fy)+(LM[y0+1,x0]*(1-fx)+LM[y0+1,x0+1]*fx)*fy
    e=e*e*4; e=e*(1+1.15*np.exp(-e.mean(1,keepdims=True)*4.5)); return e
def tone(e,inn):
    g=e.mean(1,keepdims=True)+1e-6; t=e/g; t=1+(t-1)*.2
    v=(g/(g+ (.38 if inn else .55)))**.62*(1.32 if inn else 1.18)
    if inn: v=.36+.47*v
    else: v=.28+.6*v
    return np.clip(v*t,0,1.35)
def tess(P,U,L,V,T,inn):
    # more corners only where the light changes along an edge
    for _ in range(4 if inn else 3):
        E=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); d=P[E[:,0]]-P[E[:,1]]; ln=np.linalg.norm(d,axis=1)
        cand=ln>(1.1 if inn else 5)
        if not cand.any(): break
        A,B=E[:,0],E[:,1]; f=np.zeros(len(E),bool); c=np.flatnonzero(cand)
        la,lb=tone(light(L[A[c]]),inn),tone(light(L[B[c]]),inn); worst=np.zeros(len(c))
        for q in(.25,.5,.75): worst=np.maximum(worst,np.abs(tone(light(L[A[c]]*(1-q)+L[B[c]]*q),inn)-(la*(1-q)+lb*q)).max(1))
        f[c]=worst>(.062 if inn else .16)
        if not f.any(): break
        key=np.minimum(A,B).astype(np.int64)*(len(P)+1)+np.maximum(A,B); uq,ix,inv=np.unique(key[f],return_index=True,return_inverse=True); fi=np.flatnonzero(f)[ix]
        mid=np.full(len(E),-1); mid[f]=len(P)+inv.ravel()
        P=np.concatenate([P,(P[A[fi]]+P[B[fi]])/2]);U=np.concatenate([U,(U[A[fi]]+U[B[fi]])/2]);L=np.concatenate([L,(L[A[fi]]+L[B[fi]])/2]);V=np.concatenate([V,V[A[fi]]])
        n=len(T); m0,m1,m2=mid[:n],mid[n:2*n],mid[2*n:]; out=[]
        a,b,c_=T.T
        k=(m0>=0)*1+(m1>=0)*2+(m2>=0)*4
        def add(mask,*tr):
            for t in tr: out.append(np.stack([x[mask] for x in t],1))
        add(k==0,(a,b,c_)); add(k==1,(a,m0,c_),(m0,b,c_)); add(k==2,(b,m1,a),(m1,c_,a)); add(k==4,(c_,m2,b),(m2,a,b))
        add(k==3,(m0,b,m1),(a,m0,m1),(a,m1,c_)); add(k==6,(m1,c_,m2),(b,m1,m2),(b,m2,a)); add(k==5,(m2,a,m0),(c_,m2,m0),(c_,m0,b)); add(k==7,(a,m0,m2),(m0,b,m1),(m2,m1,c_),(m0,m1,m2))
        T=np.concatenate(out)
    return P,U,L,V,T

F1=lambda v,t:sum((np.clip(v,a,b)-a)*k for a,b,k in t)+np.maximum(0,v-t[-1][1])
XP=[[0,20,.8],[20,33,1],[33,46,.55]];XN=[[0,11,1],[11,27,.9375],[27,37,1]];ZT=[[0,16,.875],[16,22,.85],[22,45,.9]]
FX=lambda x:np.where(x>=0,F1(np.maximum(x,0),XP),-F1(np.maximum(-x,0),XN)); FZ=lambda z:np.where(z>=0,F1(np.maximum(z,0),ZT),z)
SPECIAL={'cry1':'#f6f8fa','cry2':'#c9d6e0','bluebulb':'#4aa8ff','greenshade':'#2f9e62','lamp':'#ffe6ae'}
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float) if len(h)==7 else np.array([int(c*2,16) for c in h[1:]],float)
arr=lambda s,t:np.frombuffer(base64.b64decode(s),t)
def comps(q,I):
    # weld by position, then label connected pieces
    _,w=np.unique(np.round(q*200).astype(np.int64),axis=0,return_inverse=True); w=w.ravel(); T=w[I.reshape(-1,3)]
    n=w.max()+1; lab=np.arange(n)
    while True:
        m=lab[T].min(1); new=lab.copy()
        for k in range(3): np.minimum.at(new,T[:,k],m)
        new=new[new]
        if (new==lab).all(): break
        lab=new
    return lab[T[:,0]]
def cluster(P,U,C,I,cell):
    k=np.floor(P/cell).astype(np.int64); _,w=np.unique(k,axis=0,return_inverse=True); w=w.ravel(); n=w.max()+1; c=np.bincount(w,minlength=n)[:,None]
    f=lambda A:np.stack([np.bincount(w,A[:,j],n) for j in range(A.shape[1])],1)/c
    T=w[I.reshape(-1,3)]; ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]); T=T[ok]
    if len(T): _,u=np.unique(np.sort(T,1),axis=0,return_index=True) if False else (0,np.arange(len(T)))
    return f(P),f(U),f(C),T.ravel()
G=defaultdict(lambda:[[],[],[],[],0]); st=defaultdict(int)
WOODFAR=0;LK=0
for b in D['b']:
    P=arr(b['p'],'f4').reshape(-1,3).astype(float);U=arr(b['t'],'f4').reshape(-1,2).astype(float);LL=arr(b['l'],'u2').reshape(-1,2).astype(float)/65535;I=np.concatenate([arr(q,'u4') for q in b['i']]).astype(np.int64)
    g,vv=(b['g'].split('~')+[''])[:2]
    if vv.startswith('xm') or (vv and not vv.endswith(':0')): continue
    b['g']=g; inn=g in('g0','g1')
    if g=='yard': continue
    VC=arr(b['v'],'u1').reshape(-1,4)[:,:3].astype(float) if b['v'] else np.zeros((len(P),3))
    T=I.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    if not len(T): continue
    P,U,LL,VC,T=tess(P,U,LL,VC,T,inn) if not(g=='yard' and b['v']) else (P,U,LL,VC,T); C=tone(light(LL),inn)*128*(1.0)
    VC=255*((VC/255)**2)**(1/2.2)
    if not inn:
        gr=(VC[:,1]>VC[:,0]*1.02)&(VC[:,1]>VC[:,2]*1.1); VC[gr]*=1.6
    m,g=b['m'],b['g']; flat=bool(b['v']) or m in SPECIAL; lab=comps(P,T.ravel()); 
    order=np.argsort(lab,kind='stable'); T=T[order]; lab=lab[order]; cut=np.flatnonzero(np.diff(lab))+1
    grp=g
    if g in('g0','g1') and m=='ceil': grp=g+'c'
    ext=g=='ext'
    for t in np.split(T,cut):
        v,inv=np.unique(t,return_inverse=True); p,u,c=P[v],U[v],(np.minimum(255,VC[v]*C[v]/128) if b['v'] else C[v]); I2=inv.ravel(); d=np.linalg.norm(p.max(0)-p.min(0)); n=len(t); cen=p.mean(0)
        inn=g in('g0','g1')
        if d<(.55 if inn else 1.5 if flat else .8) or (g=='yard' and flat and d<2.6 and (cen[2]>100 or cen[2]<-40 or abs(cen[0])>60)): st['small '+g]+=n; continue
        if g=='yard' and (cen[2]>135 or cen[2]<-90 or abs(cen[0])>110) and m not in('grass','woodsA','woodsB','concrete','asphalt'): st['far']+=n; continue
        if g=='yard' and flat and n<=2:
            LK+=1
            if LK%3: st['thinned']+=n; continue
            p=cen+(p-cen)*1.55
        if flat and n>24:
            for tgt in (14,10,7,5,4):
                q=cluster(p,u,c,I2,max(.05,d/tgt))
                if len(q[3])/3<=max(24,min(n*.45,(70 if inn else 26)+d*(5 if inn else 3.4))): break
            if len(q[3])>=12: st['clus']+=n-len(q[3])//3; p,u,c,I2=q
        if ext: grp='ext1' if cen[1]>9.7 else 'ext'
        X=np.stack([-FX(p[:,0]),p[:,1],FZ(p[:,2])],1); I2=I2.reshape(-1,3)[:,::-1].ravel()
        if m in SPECIAL: col=np.tile(hexc(SPECIAL[m]),(len(p),1)); key=(grp,'flat')
        elif flat: col=np.minimum(255,c); key=(grp,'flat')
        else: col=c; key=(grp,m)
        a=G[key]; a[0].append(X);a[1].append(u);a[2].append(col);a[3].append(I2+a[4]);a[4]+=len(p); st['kept '+grp]+=len(I2)//3
print(dict(st)); print(len(G),'meshes')
# pack: positions 1/64 ft, uv 1/128, colour bytes, delta-coded for zip
meta=[];buf=[]
def delta(a): return np.diff(a,axis=0,prepend=np.zeros((1,)+a.shape[1:],a.dtype))
for (g,m),a in sorted(G.items()):
    X=np.round(np.concatenate(a[0])*64).astype(np.int32); U=np.round(np.concatenate(a[1])*128).astype(np.int32); C=(np.minimum(255,np.round(np.concatenate(a[2])/5)*5)).astype(np.uint8); I=np.concatenate(a[3]).astype(np.int32)
    # weld exact duplicates
    K=np.concatenate([X,U if m!='flat' else U*0,(C//((14 if g=='yard' else 7) if m=='flat' else 5)).astype(np.int32)],1); _,ix,w=np.unique(K,axis=0,return_index=True,return_inverse=True); w=w.ravel()
    od=np.argsort(ix); rk=np.empty_like(od); rk[od]=np.arange(len(od)); ix=ix[od]; I=rk[w[I]]; X,U,C=X[ix],U[ix],C[ix]
    T=I.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; I=T.ravel(); n=len(X)
    f=lambda z:np.clip(z,-32768,32767).astype('<i2').T.tobytes()
    tx=m!='flat'; meta.append([g,m,n,len(I)])
    parts=[delta(X)]+([delta(U)] if tx else []); 
    for q in parts:
        q=q.astype('<i2').T.ravel(); by=q.view('u1').reshape(-1,2); buf.append(by[:,0].tobytes()+by[:,1].tobytes())
    buf.append(delta(C.astype(np.int16)).astype(np.uint8).T.tobytes())
    q=delta(I[:,None]).astype('<i4').ravel(); by=q.view('u1').reshape(-1,4); buf.append(b''.join(by[:,k].tobytes() for k in range(3)))
# the garden: the one this game already has (its trees are solid shapes, which read better here than loose leaves)
O=json.load(open('refnan/pack.json')); R0=zlib.decompress(base64.b64decode(O['z']),-15); o=0
for g,m,n,ni in O['meta']:
    L=n*6+(0 if m=='flat' else n*4)+n*3+ni*3
    if g=='yard': meta.append([g,m,n,ni]); buf.append(R0[o:o+L])
    o+=L
assert o==len(R0)
raw=b''.join(buf); z=zlib.compressobj(9,zlib.DEFLATED,-15); Z=z.compress(raw)+z.flush()
print('tris',sum(q[3] for q in meta)//3,'verts',sum(q[2] for q in meta),'raw',len(raw),'zip',len(Z)); 
SOL=[]
for s in D['sol']:
    v=s[6]
    if v.startswith('xm') or (v and not v.endswith(':0')): continue
    x0,x1=float(FX(np.array(s[0]))),float(FX(np.array(s[1]))); z0,z1=float(FZ(np.array(s[4]))),float(FZ(np.array(s[5])))
    w_,h_,d_=x1-x0,s[3]-s[2],z1-z0
    if max(w_,d_)<.7 and h_<2.2 and not s[7]: continue
    if min(w_,d_)<.16 and max(w_,d_)<1.6 and h_<2.6 and not s[7]: continue
    SOL.append([round(-x1,2),round(-x0,2),round(s[2],2),round(s[3],2),round(z0,2),round(z1,2),s[7]])
SOL=[a for i,a in enumerate(SOL)]
print('solids',len(SOL))
json.dump({'meta':meta,'n':len(raw),'sol':SOL,'z':base64.b64encode(Z).decode()},open('ref26/pack.json','w'),separators=(',',':'))
print(sorted({q[1] for q in meta}))
c=defaultdict(int)
for q in meta:c[q[0]]+=q[3]//3
print(dict(c))
