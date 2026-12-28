import re
P='./'
b=open(P+'lvbob.js').read()
i=b.index(" /* the wheel */const[WX,WY_"); j=b.index(" /* lift and hanging girder")
r=b[i:j]
f1,f2,f3=[open(P+f'lvfree{n}.js').read() for n in(1,2,3)]
f3=f3.replace('//RIDES//',r.rstrip())
f3=f3.replace('//CLIMB//',open(P+'lvclimb.js').read())
f3=f3.replace('//GEMS//',open(P+'lvgems.js').read())
f3=f3.replace('//SIMS//',open(P+'lvfree4.js').read())
f1=f1.replace('LEVELS[16]=',open(P+'lvgym.js').read()+'LEVELS[16]=',1)
out=f1+f2+f3
out=out.replace("TSO.has&&TSO.has(s)","TSO.includes(s)").replace("if(o.userData.nofp)return;","if(o===TMPG||TMX.includes(o))return;")
out=re.sub(r'\bISL\b','FISL',out)
out=out.replace("const sandbox=","const NANF=(X_,Y_,Z_)=>{const x=X_/NK,z=Z_/NK,y=Y_/NK;const inn=(x>-29&&x<36.2&&z>-.2&&z<19.1)||(x>-29&&x<-13.6&&z>-7.4&&z<1)||(x>-16.2&&x<0&&z>18.8&&z<39.9)||(x>10.9&&x<36.2&&z>18.8&&z<29)||(x>-36.4&&x<-16&&z>14&&z<38)||(y>8&&x>-37&&x<36&&z>-7&&z<40);return!inn?0:y>5.6?2:1};\nconst sandbox=",1).replace("const F=NAN_F,x=h.p.x","const x=h.p.x")
open(P+'lvfree.js','w').write(out)
