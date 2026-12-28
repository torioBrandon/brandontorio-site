E=pg.evaluate
T=lambda:E("()=>[__g.SHF.sel,document.getElementById('sfT').textContent]")
up=lambda n=40:E("n=>{const g=__g,q=g.R.render;g.R.render=()=>{};for(let i=0;i<n;i++)g.SHF.up(.05);g.R.render=q}",n)
pg.set_viewport_size({'width':390,'height':844}); E("()=>{__g.titleUp();__g.SHF.open()}");up();print('open',T())
def swipe(x0,x1,y0=450,y1=450):
    E("""([a,b,c,d])=>{const v=document.getElementById('c');const f=(t,x,y)=>v.dispatchEvent(new PointerEvent(t,{clientX:x,clientY:y,pointerType:'touch',pointerId:3,bubbles:true}));f('pointerdown',a,c);f('pointermove',(a+b)/2,(c+d)/2);f('pointerup',b,d)}""",[x0,x1,y0,y1]);up()
for i in range(7): swipe(300,90);print('swipe left',T())
for i in range(6): swipe(90,300);print('swipe right',T())
swipe(200,200,300,500);print('down swipe',T()); swipe(200,200,500,300);print('up swipe',T())
for k in(2,-1,4,1): pg.click(f'#sfR button[data-c="{k}"]');up();print('tab',k,T())
swipe(120,120,560,560);print('tap an item',T())
pg.set_viewport_size({'width':1280,'height':760});up()
pg.click('#sfR button[data-c="0"]');up();seq=[]
for k in ['ArrowRight']*6+['ArrowDown','ArrowDown','ArrowDown','ArrowRight','ArrowRight','ArrowUp','ArrowUp','ArrowLeft','ArrowLeft','ArrowUp','ArrowUp','ArrowUp','ArrowDown']: pg.keyboard.press(k);up(10);seq.append(k[5]+':'+T()[1])
print(seq)
pg.click('#sfQ');up();print('edge',T());pg.click('#sfL');up();print('edge',T())
E("()=>{for(let i=0;i<5;i++)document.getElementById('c').dispatchEvent(new WheelEvent('wheel',{deltaY:60,bubbles:true}))}");up();print('wheel',T())
pg.mouse.click(1240,250);up();print('click neighbor',T())
