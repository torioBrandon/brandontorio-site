E=pg.evaluate
from PIL import Image
import os
o=Image.new('RGB',(1800,2000))
def go(n,k=90): E("([n,k])=>{const g=__g;if(!g.SHF.on)g.SHF.open();if(n>=0)g.SHF.set(n,1);const q=g.R.render;g.R.render=()=>{};for(let i=0;i<k;i++)g.SHF.up(.05);g.R.render=q;g.SHF.K.fr=4;g.SHF.up(.01)}",[n,k]); pg.wait_for_timeout(150); pg.screenshot(path='q.png'); return Image.open('q.png').convert('RGB')
pg.set_viewport_size({'width':1280,'height':760})
E("()=>__g.titleUp()")
for k,n in enumerate((-1,1,25,0,8,23,16,33)): o.paste(go(n,3 if n<0 else 90).resize((600,356)),(k%3*600,k//3*360))
pg.set_viewport_size({'width':390,'height':844})
for k,n in enumerate((16,1,26,25,20,8)): o.paste(go(n).resize((295,638)),(k*300,1080))
pg.set_viewport_size({'width':844,'height':390})
for k,n in enumerate((14,28)): o.paste(go(n).resize((600,277)),(k*610,1722))
o.save('zz.jpg')
