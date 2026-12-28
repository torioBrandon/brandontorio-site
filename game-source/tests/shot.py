import sys,base64,json
from playwright.sync_api import sync_playwright
js=open('app/dl/x/three-0.128.0/package/build/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':1200,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print(m.text[:300]))
    pg.add_init_script('window.__hold=1')
    pg.route('**/three.min.js',lambda r:r.fulfill(body=js,content_type='text/javascript'))
    pg.goto('file://'+__import__('os').path.abspath('index.html')+'#test'); pg.wait_for_timeout(500)
    exec(open(sys.argv[1]).read())
    b.close()
