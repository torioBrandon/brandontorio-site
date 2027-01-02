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
ev=open(P+'lvfev.js').read()
c5=open(P+'lvev5c.js').read();a=c5.index("const SBL=");b_=c5.index(",BUS=add(G())");c=c5.index(" const body=(z0,z1,wz,frt)") if " const body=(z0,z1,wz,frt)" in c5 else c5.index("const body=(z0,z1,wz,frt)");d=c5.index("BUS.add(melt(F,TOON,1));")
ev=ev.replace('//M14//',c5[a:b_]+';'+c5[c:d].strip())
nm=open(P+'lvnim2.js').read();a=nm.index("const NI=(()=>{");b_=nm.index("g.add(NI.r)")
ev=ev.replace('//NIM//','const n='+nm[a+len("const NI="):b_].strip())
f1=f1.replace('LEVELS[16]=',open(P+'lvgym.js').read()+ev+open(P+'lvfbc.js').read()+'LEVELS[16]=',1)
f3=f3.replace('//EVF//',open(P+'lvfev2.js').read()+open(P+'lvhook.js').read()+open(P+'lvsky.js').read()+open(P+'lvarena.js').read()+open(P+'lvbash.js').read()+open(P+'lvair.js').read()+open(P+'lvgate.js').read()+open(P+'lvnst.js').read()+open(P+'lvpow2.js').read())
f3=f3.replace('//MIX//',open(P+'lvmix.js').read())
out=open(P+'farp.js').read()+f1+f2+f3
out=out.replace("!(d.lv===1&&TSO.has&&TSO.has(s))","1").replace("if(o.userData.nofp)return;","if(o===TMPG||TMX.includes(o))return;")
out=re.sub(r'\bISL\b','FISL',out)
out=out.replace("const sandbox=","const NANF=(X_,Y_,Z_)=>{const x=X_/NKF,z=Z_/NKF,y=Y_/NKF;const inn=(x>-29&&x<36.2&&z>-.2&&z<19.1)||(x>-29&&x<-13.6&&z>-7.4&&z<1)||(x>-16.2&&x<0&&z>18.8&&z<39.9)||(x>10.9&&x<36.2&&z>18.8&&z<29)||(x>-36.4&&x<-16&&z>14&&z<38)||(y>8&&x>-37&&x<36&&z>-7&&z<40);return!inn?0:y>5.6?2:1};\nconst sandbox=",1).replace("const F=NAN_F,x=h.p.x","const x=h.p.x")
open(P+'lvfree.js','w').write(out)
