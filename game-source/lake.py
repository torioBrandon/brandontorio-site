# Lakewood as it really was, 2007-2011. Traced from:
#  - Google Earth, Apr 2013 / Jun 2011 / Dec 2009 (plan of the playground, gym, wings, oak)
#  - Street View Sep 2007 and Dec 2011 from the east street
#  - his two 2010 short films (equipment, colours, heights) and the Dec 2006 field photo
i=s.index(" box('#e9e4d8',-38,13,52,76,26,104"); j=s.index(" /* ramp with a handrail",i)
s=s[:i]+r""" const GY='#cdb592',TR='#6b5b48',ST='#e2cda6',FA='#57504b',BD_='#dcc9a6',DR='#4d4138';
 box(GY,-38,13,52,76,26,104,{t:'rib',s:1,top:'#a9a59c'});box(TR,-38,26.3,52,76.8,.7,104.8);
 /* a lighter band holds the row of pale blue windows */
 const band=(x,z,w,d)=>{box(BD_,x,20.4,z,w,3.4,d);for(const y of[18.8,19.9,21,22.05])box('#b9a27c',x,y,z,w+.06,.1,d+.06)};band(-38,52,76.24,104.24);
 for(let i=0;i<5;i++){box('#6d6a62',.2,20.4,10+i*21,.3,3,10.4);box('#a9c3cc',.3,20.4,10+i*21,.3,2.5,9.8);box('#8fa9b2',.36,20.4,10+i*21,.3,2.5,.14)}
 box('#d8cdb8',.2,.5,52,.5,1,104);
 box('#3c332c',.12,4.7,74,.3,9.4,10.6);box(DR,.24,4.6,71.4,.24,8.8,4.9);box(DR,.24,4.6,76.6,.24,8.8,4.9);box('#3c332c',.12,3.9,99,.3,7.8,4);box(DR,.24,3.8,99,.24,7.2,3.4);
 for(const z of[46,88])box('#8c8a84',.4,16.2,z,.9,.8,1.3);ball('#ffe2a0',.9,15.9,46,.3,.25,.45);
 box('#cfb994',-14,13,-.3,1,26,.6);tube('#b8a27e',[[-14,0,-.5],[-14,25.6,-.5]],.4,7);
 /* the low piece tucked behind, between the gym and the classrooms */
 box(ST,-56,6.4,113,36,12.8,20,{t:'stone',s:1,top:'#8f8a80'});box(FA,-56,12.4,113,36.8,2,20.8);box('#4a4f54',-37.9,7.6,116,.25,2.4,3);
 /* the classroom wing that sticks out toward the oak: mixed tan brick under a deep charcoal band */
 const wing=(x,z,w,d,h)=>{box(ST,x,h/2,z,w,h,d,{t:'stone',s:1,top:'#8b8b8a'});box(FA,x,h-1.2,z,w+1.6,3.4,d+1.6,{top:'#8b8b8a'});box('#423c38',x,h+.55,z,w+1.9,.25,d+1.9)};
 wing(-15.5,226,105,88,12);for(let i=0;i<8;i++)box('#5b4d40',37.2,4.6,184+i*12,.5,9.2,.8);for(let i=0;i<9;i++)for(const z of[181.8,270.2])box('#5b4d40',-64+i*12.6,4.6,z,.8,9.2,.5);
 for(const z of[200,244]){box('#3c332c',37.2,3.8,z,.4,7.6,4);box(DR,37.4,3.7,z,.3,7,3.4)}for(const z of[213,226,257]){box('#4a4f54',37.2,5.4,z,.3,4.6,2.2);box('#8fa3ab',37.3,5.4,z,.3,4.1,1.7)}
 for(let i=0;i<4;i++)box('#4a4f54',-50+i*20,5.6,181.8,2.4,4.6,.3);
 /* the big main block behind it, a little taller */
 wing(-132,222,120,228,15);wing(-195,52,90,118,12);
 box(GY,-94,7,54,36,14,94,{t:'rib',s:1,top:'#a9a59c'});box(TR,-94,14.2,54,36.8,.7,94.8);
 box('#cfc7b8',-34,.12,152,76,.24,60);
 for(const[x,z,y,w,d]of[[-44,28,26.6,9,7],[-26,40,26.6,9,7],[-44,58,26.6,9,7],[-28,72,26.6,8,7],[10,200,12.7,9,7],[-8,226,12.7,8,7],[14,250,12.7,9,7],[-30,206,12.7,8,7],[-34,248,12.7,9,7],[-100,190,15.7,12,8],[-96,226,15.7,9,7],[-110,262,15.7,12,8]]){box('#ecebe6',x,y+2,z,w,3.6,d);box('#b9b7b0',x,y+4,z,w*.84,.5,d*.8);for(let k=0;k<4;k++)box('#a9a7a0',x-w/2+1.4+k*(w-2.8)/3,y+1.9,z+d/2+.08,.8,2.4,.12)}
"""+s[j:]
r(" chain:[2.4,mkT(64"," rib:[8,mkT(256,(g,n)=>{g.fillStyle='#fbf6ee';g.fillRect(0,0,n,n);for(let r=0;r<16;r++){for(let x=-rnd()*40;x<n;){const w=18+rnd()*46;g.fillStyle=['#f6ecdc','#e6d6be','#fffaf0','#eee0ca'][(rnd()*4)|0];g.fillRect(x,r*16,w,14);x+=w}g.fillStyle='rgba(92,70,44,.42)';g.fillRect(0,r*16+13,n,3)}})],\n chain:[2.4,mkT(64")
# the oak stands right off the south corner of the playground, low and wide
r("const TREE=[-138,470],HOLES=[];","const TREE=[-97,447],HOLES=[];")
r("blob(x,z,-138,480,36,28)*1.2","blob(x,z,-97,447,40,34)*1.25,blob(x,z,-236,330,16,60),blob(x,z,-176,300,30,44)*.8,blob(x,z,-190,420,34,50)*.8")
r("[-40,290],[-95,450],[-215,400]","[-40,290],[-160,452],[-215,400]")
# the playground
i=s.index("/* ---- 2010 play structure"); j=s.index("/* ---- fitness bars on gravel",i)
s=s[:i]+open('play.js').read()+s[j:]
r("at(PG[0],0,PG[1],.08,()=>p=W(x,y,z))","at(PG[0],0,PG[1],PA,()=>p=W(x,y,z))")
r("const SP=[pgAt(0,5.2,-19.8),pgAt(0,6.6,-13),pgAt(0,6,0),pgAt(0,6.6,13),pgAt(0,8.8,20),pgAt(0,3.6,34),pgAt(-14,2.4,13),pgAt(9.2,10.4,0),pgAt(9.2,10.4,-6),pgAt(30,2,20),pgAt(-34,2,30),","const SP=[pgAt(2.5,3.8,19),pgAt(2.8,4.8,8),pgAt(2.5,5.2,-.5),pgAt(2.5,5,-9),pgAt(13,7.2,5.5),pgAt(13,2.6,19),pgAt(-13,10,-8.6),pgAt(-23,4.6,-7.6),pgAt(-5.7,10.2,-8),pgAt(-5.2,10.2,6.5),pgAt(-11.5,4.6,5.8),pgAt(22,2,-4),pgAt(-26,2,2),")
r("const OB=pgAt(-58,.42,20.2);","const OB=pgAt(-44.5,.42,18);"); r("OP.yaw=Math.PI/2+.08;","OP.yaw=-Math.PI/2+PA;",2)
r("const TOWER=()=>[pgAt(0,0,-34),pgAt(0,3.2,-20),pgAt(0,4.6,-13),pgAt(0,3.8,0),pgAt(0,4.6,13),pgAt(0,6.8,20)]","const TOWER=()=>[pgAt(-13,0,15),pgAt(-11.5,1.3,10.4),pgAt(-11.5,2.6,5.8),pgAt(-13,3.8,1),pgAt(-13.4,5,-3.2),pgAt(-13.4,6.5,-5)]")
r("{p:V3(...pgAt(0,9,20)),via:TOWER()},{p:V3(-70","{p:V3(...pgAt(-13,10.2,-8.6)),via:TOWER()},{p:V3(-70")
r("{p:V3(...pgAt(9.25,10.6,0)),via:[pgAt(14,0,16),pgAt(15,0,0)]},{p:V3(...pgAt(0,9.2,20)),via:TOWER()}","{p:V3(...pgAt(-5.2,10.4,6.5)),via:[pgAt(2.5,0,32),pgAt(2.6,2.8,9)]},{p:V3(...pgAt(-13,10.4,-8.6)),via:TOWER()}")
r("shade(PG[0],PG[1],16,34);shade(-262,250,60,34);shade(-240,330,26,60);","shade(-262,250,60,34);shade(-240,330,26,60);")

# the oval parking loop west of the blacktop
i=s.index("pad('pave','#85847f',-420,-344,30,250,.04);"); j=s.index("/* chain link fence along the streets",i)
s=s[:i]+"""at(-372,0,112,-23.6*Math.PI/180,()=>{const st=(h,R,L,y,cx=0,cz=0)=>{for(let i=0;i<28;i++){const P=k=>{const a=k/28*6.2832;return[cx+Math.sign(Math.cos(a))*L*(Math.abs(Math.cos(a))>.01?1:0)+Math.cos(a)*R,y,cz+Math.sin(a)*R]};quad('pave',h,[cx,y,cz],P(i+1),P(i),P(i),14,14)}};st('#c9c3b5',54,44,.05);st('#beb7a8',52.6,44,.06);st('#87a05c',15,6,.1,66,0);st('#d9d3c6',7,38,.12);for(let i=0;i<13;i++)for(const k of[-1,1])pad('flat','#f1eee4',-40+i*6.6,-39.6+i*6.6,k>0?8:-22,k>0?22:-8,.09)});
"""+s[j:]

