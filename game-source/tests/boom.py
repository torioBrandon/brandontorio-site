# the first minute of a level, as somebody who has never played: whole screen with the words on it. N, VP
import os
from PIL import Image
n=int(os.environ['N']);vp=os.environ.get('VP','1200x760').split('x');pg.set_viewport_size({'width':int(vp[0]),'height':int(vp[1])});E=pg.evaluate
if int(vp[0])<600:E("()=>document.body.classList.add('touch')")
E("n=>{document.getElementById('title').style.display='none';__g.startLv(n)}",n);pg.wait_for_timeout(1200)
S=[]
def s(k):
    E("()=>{const g=__g;g.LX&&g.LX.cam&&0;g.draw(.03)}");p=f'/tmp/bm{k}.png';pg.screenshot(path=p);S.append(p)
def st(k): E("n=>{for(let i=0;i<n;i++){__g.step(.033);if(i%3==0)__g.draw(.05)}}",k)
st(20);s(0);st(160);s(1);st(260);s(2)
E("n=>{__g.WATCH.start(n)}",n);st(700);E("()=>__g.WATCH.off()");st(30);s(3);E("n=>{__g.WATCH.start(n)}",n);st(1500);E("()=>__g.WATCH.off()");st(30);s(4);st(500);s(5)
im=[Image.open(p).convert('RGB') for p in S];w,h=(800,507) if int(vp[0])>600 else (390,780)
im=[q.resize((w,h)) for q in im];c=2 if w>600 else 6;O=Image.new('RGB',(w*c,h*((len(im)+c-1)//c)));[O.paste(q,(i%c*w,i//c*h)) for i,q in enumerate(im)];O.save(f'/tmp/boom_{n}_{vp[0]}.jpg',quality=85)
print('ok',n)
