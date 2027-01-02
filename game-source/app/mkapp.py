import os,re,shutil,hashlib,json,glob
SKY='../pub'; X='dl/x'; D='../../play'
shutil.rmtree(D,ignore_errors=True); shutil.copytree(SKY,D); 
# the puzzle games: claude.ai page, folder here, name
PZ=[('UFFKTEiHKxCajXabmRvAMY','four','Ten Past Four'),('HHCKbEoGtBCS72cQCotLmJ','nine','Ten Past Nine'),('VLNbEN5UuFg77KWZ6SR8BR','water','Water First'),('75aTtg4eN5pK7eGvnkaqvQ','onfoot','Ten Past Four, on foot'),('T6Qrnhi86f5MUYSD9NXtx4','master','Master House Puzzle'),('NGUanxYVhxvZ3UKoppxdgv','everything','Ten Past Everything'),('ATasyRUxReccG8EewvKibq','morning','Ten Past Morning')]
for _,g,_ in PZ: shutil.copytree('pz/'+g,D+'/'+g)
L=D+'/lib'; os.makedirs(L)
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
shutil.copy(X+'/three-0.128.0/package/build/three.min.js',L+'/three128.min.js')
T=X+'/three-0.170.0/package'
for f in os.listdir(T+'/build'):
    if f in('three.module.js','three.core.js','three.module.min.js'): pass
shutil.copy(T+'/build/three.module.js',L+'/three.module.js')
shutil.copy(X+'/postprocessing-6.36.4/package/build/index.js',L+'/postprocessing.js'); shutil.copy(X+'/n8ao-1.9.4/package/dist/N8AO.js',L+'/N8AO.js')
# only the three.js extras that get used
seen=set()
def crawl(p):
    if p in seen: return
    seen.add(p); s=rd(T+'/examples/jsm/'+p); wr(L+'/jsm/'+p,s)
    for m in re.findall(r"""(?:from|import)\s*\(?['"]([^'"]+)['"]""",s):
        if m.startswith('.'): crawl(os.path.normpath(os.path.dirname(p)+'/'+m))
        elif m.startswith('three/'): crawl(re.sub(r'^three/(addons|examples/jsm)/','',m))
for f in glob.glob(D+'/skyler/*.js')+glob.glob(D+'/skyler/*.html')+[L+'/N8AO.js',L+'/postprocessing.js']:
    for m in re.findall(r"""['"]three/(?:addons|examples/jsm)/([^'"]+)['"]""",rd(f)):
        if m.endswith('.js'): crawl(m)
print('extras',sorted(seen))
# fonts
css=''
for pk,fam,W in(('saira-condensed-6.0.1','Saira Condensed',[('500','normal'),('700','normal'),('900','normal')]),('eb-garamond-6.0.1','EB Garamond',[('400','normal'),('400','italic'),('600','normal')]),('im-fell-english-6.0.0','IM Fell English',[('400','normal'),('400','italic')])):
    n=pk.rsplit('-',1)[0]
    for w,st in W:
        f=f'{n}-latin-{w}-{st}.woff2'; os.makedirs(L+'/fonts',exist_ok=True); shutil.copy(f'{X}/fontsource-{pk}/package/files/{f}',L+'/fonts/'+f)
        css+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};font-display:swap;src:url(fonts/{f}) format('woff2')}}\n"
wr(L+'/fonts.css',css)
HEAD='<link rel="manifest" href="%smanifest.webmanifest"><link rel="apple-touch-icon" href="%sicon-180.png"><link rel="icon" href="%sicon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="The Not Club"><meta name="robots" content="noindex"><meta name="theme-color" content="#1b1230">'
# the Shelf button sits where some of them show the room name, and where a big title lands on a phone held sideways
SHELF='<style>#pl.tl{left:calc(max(14px,env(safe-area-inset-left)) + 78px)!important}@media(min-width:561px){#pl{left:calc(max(14px,env(safe-area-inset-left)) + 78px)!important}}@media(max-height:500px){#st h1{font-size:40px!important}}</style><a href="../index.html" style="position:fixed;left:max(12px,env(safe-area-inset-left));top:max(12px,env(safe-area-inset-top));z-index:25;background:#1b140eeb;border:1px solid #7a5c32;border-radius:8px;padding:9px 14px;color:#f1e4c8;text-decoration:none;font:18px/1.2 \'EB Garamond\',Georgia,serif">Shelf</a>'
for f in glob.glob(D+'/**/*.html',recursive=True):
    s=rd(f); up='../'*os.path.relpath(f,D).count('/')
    s=s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js',up+'lib/three128.min.js')
    s=s.replace('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js',up+'lib/three.module.js').replace('https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/',up+'lib/jsm/').replace('https://cdn.jsdelivr.net/npm/postprocessing@6.36.4/build/index.js',up+'lib/postprocessing.js').replace('https://cdn.jsdelivr.net/npm/n8ao@1.9.4/dist/N8AO.js',up+'lib/N8AO.js')
    s=re.sub(r'<link rel="preconnect" href="https://fonts[^>]*>','',s); s=re.sub(r'<link href="https://fonts.googleapis[^>]*>',f'<link rel="stylesheet" href="{up}lib/fonts.css">',s)
    i=s.index('<title>'); s=s[:i]+HEAD.replace('%s',up)+s[i:]
    if f==D+'/index.html':
        for u,g,_ in PZ:
            a='https://claude.ai/artifact/'+u; a=a if a in s else u; assert s.count(a)==1,g; s=s.replace(a,g+'/index.html')
        a="'https://claude.ai/artifact/'+PUZ[i]"; assert s.count(a)==1; s=s.replace(a,'PUZ[i]')
        assert 'claude.ai/artifact' not in s,'a shelf game still opens on claude.ai: add it to PZ'
        a="const a=document.createElement('a');a.href=o.u;a.target='_blank';a.rel='noopener';document.body.append(a);a.click();a.remove()"
        if a not in s:
            k=s.index("a.href=o.u"); print('LINK:',s[k-60:k+160]); 
        s=s.replace("a.href=o.u;a.target='_blank';a.rel='noopener';","a.href=o.u;",1)
        s=s.replace('</body>','<script src="offline.js"></script></body>') if '</body>' in s else s+'<script src="offline.js"></script>'
    if f.split('/')[-2] in [g for _,g,_ in PZ]: s=s.replace('</body>',SHELF+'</body>')
    wr(f,s)
    assert not re.search(r'(?:src|href)="https?://',s),f
# every level has its own address: play/eastvillage opens The East Village, and so does play/east-village. they are not linked from anywhere
NM=dict(re.findall(r"LEVELS\[(\d+)\]=\{[^}]{0,40}?n:'([^']+)'",rd(D+'/index.html'))); assert len(NM)>=30,len(NM)
GO={}
def link(name,to):
    n=re.sub(r'^the ','',name.lower()).replace('\u2019','').replace("'",'')
    for s in {re.sub(r'[^a-z0-9]+','',n),re.sub(r'[^a-z0-9]+','-',n).strip('-')}:
        assert s not in GO,(s,name); GO[s]=to
for i,n in NM.items():
    if i!='1': link(n,'../index.html#'+re.sub(r'[^a-z0-9]+','-',re.sub(r'^the ','',n.lower()).replace('\u2019','')).strip('-'))
link('The Treacherous Skyler','../index.html#treacherous-skyler')
for n,p in (('The Not Farm','farm'),('Not Club Online','old'),('The Five Temples','temples'),*((n,g) for _,g,n in PZ)): link(n,'../'+p+'/index.html')
for s,to in GO.items():
    assert not os.path.exists(D+'/'+s),s
    wr(f'{D}/{s}/index.html',f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><meta name="theme-color" content="#1b1230"><title>The Not Club</title><style>body{{margin:0;background:#1b1230}}a{{color:#fff}}</style><script>location.replace("{to}")</script></head><body><noscript><a href="{to}">Play</a></noscript></body></html>')
print(len(GO),'level addresses:',' '.join(sorted(GO)))
wr(D+'/manifest.webmanifest',json.dumps({'name':'The Not Club','short_name':'The Not Club','id':'./','start_url':'./index.html','scope':'./','display':'fullscreen','display_override':['fullscreen','standalone'],'orientation':'any','background_color':'#1b1230','theme_color':'#1b1230','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icon-512.png','sizes':'512x512','type':'image/png'},{'src':'icon-512.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]}))
wr(D+'/offline.js',rd('offline.js'))
for f in glob.glob('icon-*.png'): shutil.copy(f,D)
F={}
for r,_,fs in os.walk(D):
    for f in fs:
        p=os.path.join(r,f); F[os.path.relpath(p,D)]=hashlib.sha256(open(p,'rb').read()).hexdigest()[:12]
# the game itself first, then small things, then the big side games, the heaviest puzzle games last
Z={f:os.path.getsize(D+'/'+f) for f in F}; FIRST=['index.html','lib/three128.min.js','offline.js','nanny.js','boohoo.mp3']
O=FIRST+sorted((f for f in F if f not in FIRST),key=lambda f:(Z[f]>20000,f.split('/')[0] in('water','onfoot','master','everything','morning'),f))
wr(D+'/sw.js','const FILES='+json.dumps({f:F[f] for f in O})+',SIZES='+json.dumps({f:Z[f] for f in O},separators=(',',':'))+';\n'+rd('sw_body.js'))
wr(D+'/.nojekyll','')
print(len(F),'files',round(sum(os.path.getsize(D+'/'+f) for f in F)/1e6,1),'MB')
