import json,re
P='./'
s=open(P+'lvhaw1.src.js').read().replace('@@PATH@@',open(P+'hw/path.json').read())
open(P+'lvhaw1.js','w').write(s)
m=open(P+'lvmar2.js').read()
i=m.index('/* the field and the crowd: a flipbook'); j=m.index(' /* ==================== the state of things')
flip=m[i:j]
import os
if os.path.exists(P+'lvhaw2.src.js'):
    t=open(P+'lvhaw2.src.js').read().replace('@@FLIP@@',flip); assert '@@' not in t; open(P+'lvhaw2.js','w').write(t)
