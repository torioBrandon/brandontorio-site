# daylight through a building, and buildings that do not reach the ground. LV=16,26.. each tall solid, looked at flat from two sides
import base64,io,os,numpy as np
from PIL import Image
E=pg.evaluate;pg.set_viewport_size({'width':1000,'height':700})
for LVN in map(int,os.environ.get('LV','16').split(',')):
    E("(n)=>{document.getElementById('title').style.display='none';__g.startLv(n)}",LVN)
    try:pg.wait_for_function("(n)=>__g.mode==='play'&&LV===n",arg=LVN,timeout=90000)
    except Exception as x:print(LVN,'no start',str(x)[:100]);continue
    n=E("""()=>{const r=__g.R.render;__g.R.render=()=>{};for(let i=0;i<200;i++)__g.step(.033);__g.R.render=r;const L=[];const SS=new Set();for(const a of GR.values())for(const q of a)SS.add(q);for(const q of SS){const s={x:q.x,z:q.z,y0:q.y0,y1:q.y1,ramp:q.ramp,hx:Math.abs(q.c)*q.hx+Math.abs(q.s)*q.hz,hz:Math.abs(q.s)*q.hx+Math.abs(q.c)*q.hz};if(s.y1-s.y0<7||s.hx<3.4||s.hz<3.4||s.y0>200||s.ramp)continue;L.push([s.x-s.hx,s.x+s.hx,s.z-s.hz,s.z+s.hz,s.y0,s.y1])}
    let ch=1;while(ch){ch=0;for(let i=0;i<L.length;i++)for(let j=L.length-1;j>i;j--){const a=L[i],b=L[j];if(a[0]<b[1]+.5&&b[0]<a[1]+.5&&a[2]<b[3]+.5&&b[2]<a[3]+.5){L[i]=[Math.min(a[0],b[0]),Math.max(a[1],b[1]),Math.min(a[2],b[2]),Math.max(a[3],b[3]),Math.min(a[4],b[4]),Math.max(a[5],b[5])];L.splice(j,1);ch=1}}}
    window.SB=L.filter(b=>b[1]-b[0]<200&&b[3]-b[2]<200);window.sc0=S.background;return SB.length}""")
    print('level',LVN,'buildings',n,flush=True);O=[]
    for i in range(n):
        for d in (0,1):
            u=E("""([i,d])=>{const b=SB[i],cx=(b[0]+b[1])/2,cz=(b[2]+b[3])/2,hw=(d?b[3]-b[2]:b[1]-b[0])/2+2,dp=(d?b[1]-b[0]:b[3]-b[2])/2,H=Math.min(90,b[5]-Math.min(0,b[4]))+3,W=Math.min(1400,Math.ceil(hw*2*8)),HH=Math.ceil(H*8);const c=new T.OrthographicCamera(-hw,hw,H-1,-1,.01,dp*2+1.2);const y0=Math.min(0,b[4]);c.position.set(cx+(d?dp+.6:0),y0,cz+(d?0:dp+.6));c.up.set(0,1,0);c.lookAt(cx,y0,cz);c.updateMatrixWorld();const k3=BNB[3],vs=[];BNB[3]=0;const fg=S.fog;S.fog=null;S.traverse(o=>{if((o.isMesh||o.isPoints)&&(o.userData.nc||o.renderOrder<0||/sky/i.test(o.name||''))&&o.visible){vs.push(o);o.visible=false}});window.SKS&&SKS();if(window.LX&&LX.culL)for(const q of LX.culL())if(Math.hypot(q.x-cx,q.z-cz)<q.r+hw+dp)q.o.visible=true;const bg=S.background;S.background=new T.Color(1,0,1);const rt=new T.WebGLRenderTarget(W,HH);const R=__g.R;const oc=R.getClearColor?R.getClearColor(new T.Color()):0;R.setRenderTarget(rt);R.setClearColor(0xff00ff,1);R.clear();R.render(S,c);const A=new Uint8Array(W*HH*4);R.readRenderTargetPixels(rt,0,0,W,HH,A);R.setRenderTarget(null);rt.dispose();S.background=bg;S.fog=fg;BNB[3]=k3;for(const o of vs)o.visible=true;const M=new Uint8Array(W*HH);for(let i=0;i<W*HH;i++)M[i]=A[i*4]>230&&A[i*4+1]<25&&A[i*4+2]>230?1:0;let s='';for(let i=0;i<M.length;i+=8192)s+=String.fromCharCode.apply(0,M.subarray(i,i+8192));return[W,HH,btoa(s),b,d]}""",[i,d])
            W,H,m,b_,_=u;M=np.frombuffer(base64.b64decode(m),np.uint8).reshape(H,W)[::-1]
            if M.mean()>.97:continue
            # thin horizontal see-through runs: sky with something within 1.2 units both above and below, at least 4 units long
            bad=[];K=10
            up=np.zeros_like(M);dn=np.zeros_like(M)
            for t in range(1,K+1):
                up[t:]|=1-M[:-t];dn[:-t]|=1-M[t:]
            S_=(M&up&dn)
            for y in range(H):
                r=S_[y];run=0
                for x in range(W+1):
                    if x<W and r[x]:run+=1
                    else:
                        if run>=40:bad.append((y,x-run,run))
                        run=0
            g=[]
            for y,x,r in bad:
                if g and y-g[-1][1]<=2 and abs(x-g[-1][2])<r+40:g[-1][1]=y;g[-1][3]=max(g[-1][3],r)
                else:g.append([y,y,x,r])
            g=[q for q in g if (q[1]-q[0])<=K]
            y0=min(0,b_[4]);row0=H-8;low=[];
            for x in range(16,W-16):
                c=np.where(M[:,x]==0)[0]
                if len(c):low.append((H-1-c[-1])/8-1)
            fl=[v for v in low if .35<v<12]
            if low and len(fl)>.3*len(low):print('  ',LVN,'b',i,[round(v) for v in b_],'from','xz'[1-d],'FLOATS',round(len(fl)/len(low),2),'by',round(float(np.median(fl)),2),flush=True)
            if g:print('  ',LVN,'b',i,[round(v) for v in b_],'from','xz'[1-d],[('y',round((H-q[1])/8-1+min(0,b_[4]),1),'thick',round((q[1]-q[0]+1)/8,2),'long',round(q[3]/8)) for q in g[:6]],flush=True)
