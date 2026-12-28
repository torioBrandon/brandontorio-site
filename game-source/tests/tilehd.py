from PIL import Image
import sys,os
n=int(sys.argv[1]); c=int(sys.argv[2]); W=int(1800/c); H=int(W*760/1200)
o=Image.new('RGB',(c*W,((n+c-1)//c)*H))
for i in range(n):
    if os.path.exists(f'f{i}.png'): o.paste(Image.open(f'f{i}.png').convert('RGB').resize((W-2,H-2)),(i%c*W,i//c*H))
o.save('zz.jpg',quality=88)
