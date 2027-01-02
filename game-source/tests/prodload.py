# the real loading path, no test flag. HQ=1/0. FILE=
import sys,os,collections,time
from playwright.sync_api import sync_playwright
js=open('t/node_modules/three/build/three.min.js').read();HQ=int(os.environ.get('HQ','1'));F=os.environ.get('FILE','/home/claude/sky/index.html')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':640,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**/three.min.js',lambda r:r.fulfill(body=js,content_type='text/javascript'));pg.route('**/*google*',lambda r:r.abort())
    t=time.time();pg.goto('file://'+F);pg.wait_for_timeout(4000);E=pg.evaluate
    E("""h=>{SV.hq=h;window.gT={};const P=WebGL2RenderingContext.prototype;for(const k of['compileShader','linkProgram','getProgramParameter','getProgramInfoLog','getShaderInfoLog','getActiveUniform','getActiveAttrib','texImage2D','texSubImage2D','bufferData','generateMipmap','readPixels','drawElements','drawArrays','drawElementsInstanced','clear','checkFramebufferStatus']){const f=P[k];P[k]=function(...a){const t=performance.now(),r=f.apply(this,a),q=gT[k]||(gT[k]=[0,0]);q[0]++;q[1]+=performance.now()-t;return r}}window.FR=[];let l=performance.now();const q=()=>{const n=performance.now();FR.push([n|0,n-l|0,mode,LX&&LX.N?1:0,ldB.on?1:0]);l=n;requestAnimationFrame(q)};requestAnimationFrame(q)}""",HQ)
    c=pg.context.new_cdp_session(pg);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':1000});c.send('Profiler.start')
    E("()=>{window.s0=performance.now();startLv(16)}");pg.wait_for_timeout(1500);pg.wait_for_function("()=>!ldB.on&&mode==='play'&&LX&&LX.N&&!(LX.ldg&&LX.ldg())",timeout=170000);P=c.send('Profiler.stop')['profile'];pg.wait_for_timeout(9000)
    fr=E("()=>FR.filter(f=>f[0]>s0).map(f=>[f[0]-s0|0,f[1]])");print('frames over 250 ms',[f for f in fr if f[1]>250][:14],'n',len(fr));print({k:(v[0],round(v[1])) for k,v in E("()=>gT").items()});print('warm',E("()=>typeof WARM==='undefined'?0:[WARM.miss,WARM.left]"));print('programs',E("()=>[R.info.programs.length,R.info.memory,HDM?1:0]"),er[:3])
    N={n['id']:n for n in P['nodes']};par={k:n['id'] for n in P['nodes'] for k in n.get('children',[])};sf=collections.Counter();tt=collections.Counter();nm=lambda n:(n['callFrame']['functionName'] or '?')+':'+str(n['callFrame']['lineNumber'])+(':'+str(n['callFrame']['columnNumber']) if not n['callFrame']['functionName'] else '')
    for s,dt in zip(P['samples'],P['timeDeltas']):
        sf[nm(N[s])]+=dt;seen=set();j=s
        while j:
            k=nm(N[j])
            if k not in seen:tt[k]+=dt;seen.add(k)
            j=par.get(j)
    print('SELF',[(k,round(v/1000)) for k,v in sf.most_common(26)]);print('TOT',[(k,round(v/1000)) for k,v in tt.most_common(70)]);b.close()
