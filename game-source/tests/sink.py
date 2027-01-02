# what is drawn, against where your feet go, from the roof down. LV=16 PART=i/n OUT=file : writes the corrections (boxes to add, tops to move)
import base64,os,sys,json,time,numpy as np
from scipy import ndimage as nd
E=pg.evaluate;pg.set_viewport_size({'width':600,'height':400})
RES=.5;T_=96;n=int(T_/RES);LVN=int(os.environ.get('LV','16'));pi,pn=map(int,os.environ.get('PART','0/1').split('/'));YS=[float(v) for v in os.environ.get('YS','200,62,50,40,30,24,18,13,8.5,5').split(',')]
E("(n)=>{document.getElementById('title').style.display='none';__g.startLv(n)}",LVN)
pg.wait_for_function("(n)=>__g.mode==='play'&&LV===n",arg=LVN,timeout=170000)
BX=E("""()=>{window.RR_=__g.R.render;window.NR=()=>{};window.stp=n=>{__g.R.render=NR;for(let i=0;i<n;i++){__g.step(.033);if(LX&&LX.culL&&LX.cam)LX.cam(.033)}__g.R.render=RR_};stp(330);window.DM=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});const X=LX||{};window.DY=new Set();for(const q of Array.isArray(X.B)?X.B:[])if(q.s)DY.add(q.s);for(const q of X.PF_||[])DY.add(q.s);for(const q of (X.grb_?X.grb_():[]))for(const s of q.so||[])DY.add(s);window.SID=new Map();window.SL=[];const a=[];if(X.PLN)return [WXA,WXB,WZA,WZB];let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const L of GR.values())for(const s of L){x0=Math.min(x0,s.x-s.hx);x1=Math.max(x1,s.x+s.hx);z0=Math.min(z0,s.z-s.hz);z1=Math.max(z1,s.z+s.hz)}return[Math.max(x0,-900),Math.min(x1,1500),Math.max(z0,-900),Math.min(z1,1500)]}""")
x0,x1,z0,z1=BX;print('level',LVN,[round(v) for v in BX],flush=True)
JS="""([x,z,T_,n,RES,Y])=>{const own=new Set(),vs=[],X=LX||{};for(const q of Array.isArray(X.N)?X.N:[])own.add((q.id.c||q.id).r);for(const v of Array.isArray(X.VH)?X.VH:[]){own.add(v.m);own.add(v.sh)}for(const k in HM){own.add(HM[k].r);own.add(HM[k].sh)}for(const b of Array.isArray(X.B)?X.B:[])b.m&&b.m.isObject3D&&own.add(b.m);for(const b of Array.isArray(X.BL)?X.BL:[])b.m&&own.add(b.m);if(X.culL)for(const q of X.culL())if(Math.hypot(Math.max(0,Math.abs(q.x-x-T_/2)-T_/2),Math.max(0,Math.abs(q.z-z-T_/2)-T_/2))<q.r+2)q.o.visible=true;const hide=o=>{if(o.visible){vs.push(o);o.visible=false}};S.traverse(o=>{if(own.has(o)||o.isPoints||o.isSprite||o.isLine||o.userData.nc)hide(o);else if(o.isMesh){const m=Array.isArray(o.material)?o.material[0]:o.material;if(!m||m.side===T.BackSide||m.transparent&&m.opacity<.95||m.isShaderMaterial)hide(o)}});
const c=new T.OrthographicCamera(-T_/2,T_/2,T_/2,-T_/2,0,Y+20);c.position.set(x+T_/2,Y,z+T_/2);c.up.set(0,0,-1);c.lookAt(x+T_/2,0,z+T_/2);c.updateMatrixWorld();const k3=BNB[3];BNB[3]=0;const rt=new T.WebGLRenderTarget(n,n),R=__g.R;S.overrideMaterial=DM;const bg=S.background;S.background=null;R.setRenderTarget(rt);R.setClearColor(0xffffff,1);R.clear();R.render(S,c);const A=new Uint8Array(n*n*4);R.readRenderTargetPixels(rt,0,0,n,n,A);R.setRenderTarget(null);rt.dispose();S.overrideMaterial=null;S.background=bg;BNB[3]=k3;for(const o of vs)o.visible=true;
const V=new Float32Array(n*n),G_=new Float32Array(n*n),I=new Int32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(n-1-j)*n+i,d=A[k*4]/255*(255/256)/16777216+A[k*4+1]/255*(255/256)/65536+A[k*4+2]/255*(255/256)/256+A[k*4+3]/255*(255/256),q=j*n+i,X_=x+(i+.5)*RES,Z_=z+(j+.5)*RES;V[q]=Y-d*(Y+20);G_[q]=gnd(X_,Z_,Y,0,.02);const s=onS;let id=-1;if(s){if(DY.has(s)||s.tl||s.ramp)id=-2;else{id=SID.get(s);if(id===undefined){id=SL.length;SL.push(s);SID.set(s,id)}}}if(Y<199&&Y>G_[q]+.6){let in_=0;for(const s of near(X_,Z_)){if(s.ramp||s.y1<=Y||s.y0>=Y)continue;const[a,b]=loc(s,X_,Z_);if(Math.abs(a)<s.hx&&Math.abs(b)<s.hz){in_=1;break}}if(in_)id=-3}I[q]=id}
const b=a=>{const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(0,u.subarray(i,i+8192));return btoa(s)};return[b(V),b(G_),b(I)]}"""
add=[];rep=[];top={}
def rects(m,thin=0):
    m=m.copy();o=[]
    while 1:
        zz,xx=np.nonzero(m)
        if not len(zz):break
        z,x=zz[0],xx[0];w=1
        while x+w<m.shape[1] and m[z,x+w]:w+=1
        h_=1
        while z+h_<m.shape[0] and m[z+h_,x:x+w].all():h_+=1
        m[z:z+h_,x:x+w]=False
        if w>=3 and h_>=3 or thin and max(w,h_)>=4:o.append((x,z,w,h_))
    return o
tiles=[(a,c) for a in np.arange(x0,x1,T_) for c in np.arange(z0,z1,T_)]
t0=time.time()
for k,(a,c) in enumerate(tiles):
    if k%pn!=pi:continue
    a=float(a);c=float(c)
    if LVN==16:E("([x,z])=>{const h=__g.h;h.p.set(x,0.3,z);if(LX.veh)LX.getOut();h.v.set(0,0,0);stp(9);h.p.set(x,.3,z);stp(3)}",[a+T_/2,c+T_/2])
    done=[]
    for Y in YS:
        V,G,I=[np.frombuffer(base64.b64decode(q),t).reshape(n,n) for q,t in zip(E(JS,[a,c,T_,n,RES,Y]),(np.float32,np.float32,np.int32))]
        if Y<190 and not ((G>1.5)&(I>=0)).any() and not ((V>.3)&(I!=-3)).any():continue
        D=V-G;ok=(I>=0)&(V<Y-.4)
        sink=ok&(G>1.2)&(D>.25)&(D<4.2)
        for dv,dm in done:sink&=~(dm&(np.abs(dv-V)<.3))
        sink=nd.binary_opening(sink,iterations=1)
        q=np.round(V/.25).astype(int)
        L,kk=nd.label(sink)
        for i in range(1,kk+1):
            m=L==i
            if m.sum()*RES*RES<5:continue
            flt=float(V[m].std())<.15;qq=q if flt else np.round(V*2).astype(int)
            done.append((V.copy(),m)) if len(done)<40 else None
            g=float(np.median(G[m]));zz,xx=np.nonzero(m);ar=0
            for lv in np.unique(qq[m]):
                for X_,Z_,w,h_ in rects(m&(qq==lv),not flt):
                    add.append([round(a+(X_+w/2)*RES,2),round(c+(Z_+h_/2)*RES,2),w*RES/2,h_*RES/2,round(float(G[Z_:Z_+h_,X_:X_+w].min())-.3,2),round(float(np.median(V[Z_:Z_+h_,X_:X_+w])),2)]);ar+=w*h_*RES*RES
            rep.append(('SINK',round(float(np.median(D[m])),2),round(g,1),int(m.sum()*RES*RES),int(ar),[round(a+xx.min()*RES),round(a+xx.max()*RES),round(c+zz.min()*RES),round(c+zz.max()*RES)]))
        fl=(I>=0)&(G>1.2)&(D<-.3)
        for id in np.unique(I[fl]):
            m=I==id;f=m&fl
            t=top.setdefault(int(id),[0,0,[]]);t[0]+=int(m.sum());t[1]+=int(f.sum());t[2]+=D[f][:400].tolist()
S_=E("()=>SL.map(s=>[s.x,s.z,s.hx,s.hz,s.y0,s.y1,s.c,s.s])");cut=[]
for id,(n_,f,d) in top.items():
    s=S_[id]
    if f*RES*RES<5 or f<.3*n_ or min(s[2],s[3])<1.1:continue
    d=np.array(d);md=float(np.median(d));flat=float((np.abs(d-md)<.3).mean());rep.append(('FLOAT' if flat>.8 else 'FLOAT?',round(md,2),round(s[5],1),int(f/4),round(f/n_,2),[round(s[0]-s[2]),round(s[0]+s[2]),round(s[1]-s[3]),round(s[1]+s[3])]))
    if flat>.8 and f>.85*n_:cut.append([round(v,2) for v in s[:4]]+[round(s[5],2),round(s[5]+md,2),round(s[4],2)])
rep.sort(key=lambda r:-r[3]);print('time',round(time.time()-t0),'add',len(add),'cut',len(cut),'reports',len(rep))
for r in rep[:int(os.environ.get('TOP','25'))]:print('  ',*r)
json.dump({'lv':LVN,'add':add,'cut':cut,'rep':rep},open(os.environ.get('OUT','/tmp/snk_%d_%d.json'%(LVN,pi)),'w'))
