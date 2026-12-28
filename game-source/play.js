/* ---- the real play structure: maroon posts, mustard rails, navy decks, red slides, wood chips ---- */
const MR='#84424c',CM='#e8ae35',RD='#e02a30',BL='#2f4a76',CR='#e9dcae',PG=[-117,362],PA=-26.5*Math.PI/180,WEL=[];
at(PG[0],0,PG[1],PA,()=>{/* local x: toward the street, local z: toward the oak */
 /* the pit, traced from above, with a pale concrete curb */
 const E=[[-42.9,-12.8],[-36.9,-12.8],[-24.7,-25.6],[8.5,-26.3],[27.2,-8.5],[28.4,24.8],[8,24.9],[-3,25],[-12.5,25.2],[-28.2,10.3],[-36.7,1.6],[-42.4,1.9]];
 for(let i=0;i<12;i++){const a=E[(i+1)%12],b=E[i],c=[-7,.07,0];quad('gravel','#ffdcb8',c,[a[0],.07,a[1]],[b[0],.07,b[1]],[b[0],.07,b[1]],20,20,i*9,0);if(i===6)continue;const l=Math.hypot(b[0]-a[0],b[1]-a[1]);box('#d5cec0',(a[0]+b[0])/2,.32,(a[1]+b[1])/2,l+.5,.7,.8,{ry:-Math.atan2(b[1]-a[1],b[0]-a[0]),s:1})}
 const SL=(x,z,hx,hz,y0,y1,o)=>solid(x,z,hx,hz,y0,y1,0,o);
 /* round-topped post with a collar under the cap */
 const pst=(x,z,h)=>{tube(MR,[[x,0,z],[x,h,z]],.27,8);tube('#6e343e',[[x,h-.55,z],[x,h-.35,z]],.33,8);ball(MR,x,h,z,.3,.34,.3,8,4);solid(x,z,.24,.24,0,h)};
 const deck=(x0,x1,z0,z1,y,s=1)=>{box(BL,(x0+x1)/2,y-.2,(z0+z1)/2,x1-x0,.4,z1-z0,{b:1,s:s,top:'#34507f'});box('#22365a',(x0+x1)/2,y-.42,(z0+z1)/2,x1-x0+.16,.24,z1-z0+.16)};
 /* pickets: two rails and thin uprights, following a slope if asked */
 const rail=(x0,z0,x1,z1,y,h=3.3,y2=y)=>{for(const k of[.3,h])tube(CM,[[x0,y+k,z0],[x1,y2+k,z1]],.12,6);const l=Math.hypot(x1-x0,z1-z0),n=Math.max(2,Math.round(l/.62));for(let i=1;i<n;i++){const t=i/n,q=y+(y2-y)*t;tube(CM,[[x0+(x1-x0)*t,q+.3,z0+(z1-z0)*t],[x0+(x1-x0)*t,q+h,z0+(z1-z0)*t]],.065,4)}solid((x0+x1)/2,(z0+z1)/2,Math.abs(x1-x0)/2+.1,Math.abs(z1-z0)/2+.1,Math.min(y,y2),Math.max(y,y2)+h)};
 /* square panel with a round hole; ax says which way it faces */
 const ring=(h,x,y,z,w,q,ax,rr=.33)=>{const F=(t,k)=>{const c=Math.cos(t),s=Math.sin(t),m=k?1/Math.max(Math.abs(c),Math.abs(s))*.5:rr;return[c*m*w,s*m*q]},P=(u,o)=>ax==='x'?[x+o,y+u[1],z+u[0]]:[x+u[0],y+u[1],z+o];for(let i=0;i<24;i++){const a=(i/24)*6.2832+.785,b=((i+1)/24)*6.2832+.785;for(const o of[-.11,.11])both('flat',h,P(F(a,1),o),P(F(b,1),o),P(F(b,0),o),P(F(a,0),o));both('flat','#a81c22',P(F(a,0),-.11),P(F(b,0),-.11),P(F(b,0),.11),P(F(a,0),.11))}};
 const hoop=(x,z,y,h,w,ax='z',r=.13)=>{const L=[];for(let i=0;i<=12;i++){const a=i/12*Math.PI,k=-w*Math.cos(a);L.push(ax==='z'?[x,y+h-w+Math.sin(a)*w,z+k]:[x+k,y+h-w+Math.sin(a)*w,z])}const e=k=>ax==='z'?[x,y,z+k]:[x+k,y,z];tube(CM,[e(-w),...L,e(w)],r,6)};
 /* pale pad and the long ramp up from the oak side */
 {const Q=[[-6.6,27.2],[-.3,39.7],[3.4,39.5],[9,26.9],[7.3,24.6],[-3,24.8]],h=z=>Math.max(.1,Math.min(1.1,(39.6-z)/13*1.1));for(let i=1;i<5;i++)quad('pave','#e3dccb',[Q[0][0],h(Q[0][1]),Q[0][1]],[Q[i][0],h(Q[i][1]),Q[i][1]],[Q[i+1][0],h(Q[i+1][1]),Q[i+1][1]],[Q[i+1][0],h(Q[i+1][1]),Q[i+1][1]],14,14);for(let i=0;i<6;i++){const a=Q[i],b=Q[(i+1)%6];both('flat','#b9b1a0',[a[0],0,a[1]],[b[0],0,b[1]],[b[0],h(b[1]),b[1]],[a[0],h(a[1]),a[1]])}for(let i=0;i<10;i++){const z0=24.7+i*1.48,z1=z0+1.48,z=(z0+z1)/2,xl=z<27.2?-3-(z-24.8)*1.5:-6.6+(z-27.2)*.504,xr=z<26.9?7.3+(z-24.6)*.74:9-(z-26.9)*.4444;SL((xl+xr)/2,z,(xr-xl)/2,.74,0,1.1,{ramp:t=>h(z0+t*1.48),ax:'z',sg:1})}}
 const rp=t=>2.8-1.7*t;for(let i=0;i<13;i++){const z=12+i,a=rp(i/13),b=rp((i+1)/13);both('flat',i%2?'#34507f':'#2f4a78',[0,b,z+1],[5,b,z+1],[5,a,z],[0,a,z]);for(const x of[0,5])both('flat',BL,[x,a-.5,z],[x,b-.5,z+1],[x,b,z+1],[x,a,z])}SL(2.5,18.5,2.5,6.5,0,2.8,{ramp:rp,ax:'z',sg:1});
 for(const x of[0,5]){for(const k of[1.3,2.9])tube(CM,[[x,2.8+k,12],[x,1.1+k,25]],.13,6);for(const t of[0,.25,.5,.75,1])tube(CM,[[x,rp(t),12+13*t],[x,rp(t)+2.9,12+13*t]],.1,5);for(let i=0;i<5;i++){const a=rp(i/5),b=rp((i+1)/5);solid(x,13.3+i*2.6,.13,1.3,b-.5,a+2.95)}pst(x,25,4.6);pst(x,18.5,5.4)}
 /* first deck, with the cream game panel on its field side */
 deck(-1.2,6.8,4,12,2.8);for(const[x,z,h]of[[-1.2,4,9],[-1.2,12,9],[6.8,12,10.6],[6.8,4,10.6]])pst(x,z,h);
 box(CR,-1.2,4.6,10,.24,3.4,3.5,{s:1});for(let k=0;k<3;k++)tube(['#d9752f','#e8ae35','#b5533a'][k],[[-1.34,3.7+k*.85,8.7],[-1.34,3.7+k*.85,11.3]],.42,8);rail(5,12,6.8,12,2.8);rail(-1.2,12,0,12,2.8);
 deck(6.8,10,4,9,4);
 /* the lookout tower by the street */
 deck(10,16,2.5,8.5,5.2);for(const x of[10,16])for(const z of[2.5,8.5])pst(x,z,x===16?12.8:12.2);
 rail(16,2.5,16,8.5,5.2,4);rail(10,2.5,12.6,2.5,5.2,4);ring(RD,16,2.6,5.5,5.2,4.6,'x');SL(16,5.5,.12,2.6,2.9,7.5);
 deck(10,16,8.5,13.5,4);for(const x of[10,16])pst(x,13.5,x===16?10.4:11);rail(10,9,10,13.5,4,3.6);
 /* molded steps up from the street side */
 for(let i=0;i<4;i++){const y=3.2-i*.85;box(BL,16.9+i*1.5,y-.3,11,1.7,.62,4.4,{b:1,s:1,top:'#3a5789'});for(const k of[-1.2,0,1.2])box('#22365a',16.9+i*1.5+.86,y-.3,11+k,.05,.2,.4)}box(BL,22.9,.6,11,1.4,.5,3.4,{b:1,s:1,top:'#3a5789'});tube(BL,[[21.6,0,11],[21.6,.6,11]],.3,7);
 for(const z of[8.7,13.3]){tube(CM,[[16,7.4,z],[19,5.4,z],[21.4,4.2,z],[21.4,0,z]],.14,6);tube(CM,[[16,5.8,z],[19,3.9,z],[21.4,2.7,z]],.1,5);const q=x=>x<19?7.4-(x-16)*.667:5.4-(x-19)*.5;for(let i=0;i<4;i++){const a=16.1+i*1.32;solid(a+.66,z,.66,.12,q(a+1.32)-1.75,q(a)+.1)}solid(21.4,z,.14,.14,0,4.3)}
 /* corkscrew pole with its arch, on the bridge side of the tower */
 {const L=[];for(let i=0;i<=80;i++){const a=i*.62;L.push([14.4+Math.cos(a)*1.15,.3+i*.085,-.2+Math.sin(a)*1.15])}tube(CM,L,.13,5);tube(CM,[[14.4,0,-.2],[14.4,11.4,-.2],[14.4,12.2,.4],[14.4,12.4,1.4],[14.4,12.2,2.2],[14.4,11.6,2.5],[14.4,10.5,2.5]],.15,7);solid(14.4,-.2,.86,.86,0,7,0,{rr:.38})}
 /* the short curling red slide, with its hood */
 const chute=(P,w)=>{const N=P.length;for(let i=0;i<N-1;i++){const a=P[i],b=P[i+1],d=(p,q)=>{const x=q[0]-p[0],z=q[2]-p[2],l=Math.hypot(x,z)||1;return[-z/l,x/l]},na=d(P[Math.max(0,i-1)],P[i+1]),nb=d(P[i],P[Math.min(N-1,i+2)]),A=(p,n,k,h)=>[p[0]+n[0]*k,p[1]+h,p[2]+n[1]*k];both('flat',RD,A(a,na,-w,0),A(a,na,w,0),A(b,nb,w,0),A(b,nb,-w,0));for(const k of[-w,w]){both('flat','#c41f27',A(a,na,k,-.3),A(b,nb,k,-.3),A(b,nb,k,1.05),A(a,na,k,1.05));}for(const k of[-w,w])tube('#f0464a',[A(a,na,k,1.05),A(b,nb,k,1.05)],.13,5);const X=b[0]-a[0],Z=b[2]-a[2],l=Math.hypot(X,Z);solid((a[0]+b[0])/2,(a[2]+b[2])/2,w+.08,l/2+.06,0,Math.max(a[1],b[1]),Math.atan2(X,Z),{ramp:t=>a[1]+(b[1]-a[1])*t,ax:'z',sg:1,sl:1,rm:1.05})}};
 {const L=[];for(let i=0;i<=12;i++){const t=i/12,a=t*1.75;L.push([13+Math.sin(a)*3.4-t*4.6,4-3.35*Math.pow(t,.85)+(t>.85?.0:0),13.5+t*5.2+Math.sin(t*3.1)*1.2])}chute(L,1.25);}
 ring(RD,13,7.7,13.6,5.4,7.2,'z',.34);for(const k of[-1,1])solid(13+k*2.28,13.6,.42,.12,4,11.3);solid(13,13.6,1.84,.12,4,5.2);
 /* arched bridge with pickets, chain net hanging beside it */
 const by=t=>2.8+.2*t+Math.sin(t*Math.PI)*.75;for(let i=0;i<9;i++){const t=(i+.5)/9,z=4-t*9;box(BL,2.5,by(t)-.16,z,4.8,.32,.94,{b:1,s:1,top:i%2?'#34507f':'#2f4a78'})}
 for(const x of[0,5]){for(const k of[.3,3.3]){const L=[];for(let i=0;i<=8;i++)L.push([x,by(i/8)+k,4-i/8*9]);tube(CM,L,.12,6)}for(let i=1;i<14;i++){const t=i/14;tube(CM,[[x,by(t)+.3,4-t*9],[x,by(t)+3.3,4-t*9]],.065,4)}solid(x,-.5,.12,4.4,2.6,7)}
 for(let k=0;k<4;k++){const L=[],M_=[];for(let i=0;i<=6;i++){const t=i/6;L.push([5.6+t*3.2,3.1-k*.75-Math.sin(t*3.14)*.5,-4.6+t*3.4]);M_.push([5.6+k*1.05,3.3-t*3,-4.6+k*1.1])}tube('#2b3b63',L,.09,4);tube('#2b3b63',M_,.09,4)}solid(7.2,-2.95,.1,2.3,0,3.15,Math.atan2(3.2,3.3));pst(9.4,-1,4.6);box(CR,9.4,2.4,-2.2,.22,3,1.9,{s:1});pst(9.4,-3.4,4.6);
 /* second deck: arches, a ladder, a curved climber off the far end */
 deck(-1.5,6.5,-13,-5,3);for(const[x,z,h]of[[-1.5,-5,9.4],[-1.5,-13,10.4],[6.5,-5,9.6],[6.5,-13,9.2]])pst(x,z,h);
 rail(6.5,-5.2,6.5,-8,3);hoop(6.5,-9.6,3,6,1.1);for(const k of[-1,1])solid(6.5,-9.6+k*1.14,.1,.08,3,7.9);hoop(7.6,-11.8,0,8,1);solid(7.6,-11.8,.12,1.1,0,8);for(let k=0;k<4;k++)tube(CM,[[7.6,.8+k*.85,-12.8],[7.6,.8+k*.85,-10.8]],.1,5);box(CM,6.5,5.2,-11.8,.2,2.2,1.9,{s:1});rail(-1.5,-13,1,-13,3);rail(-1.5,-5,-1.5,-6.4,3);
 for(const x of[1.6,5.2]){const L=[];for(let i=0;i<=8;i++){const a=i/8*1.5708;L.push([x,Math.cos(a)*7,-13-Math.sin(a)*6.2])}tube(CM,L,.14,6)}for(let i=0;i<8;i++){const a=(i+.3)/8*1.5708;tube(CM,[[1.6,Math.cos(a)*7,-13-Math.sin(a)*6.2],[5.2,Math.cos(a)*7,-13-Math.sin(a)*6.2]],.1,5);const p=i/8*1.5708,q=(i+1)/8*1.5708,za=-13-Math.sin(p)*6.2,zb=-13-Math.sin(q)*6.2;solid(3.4,(za+zb)/2,1.93,(za-zb)/2+.08,Math.max(0,Math.cos(q)*7),Math.cos(p)*7+.1)}
 /* two overhead ladders with trapeze loops, like the ones everybody's hands hurt from */
 const over=(x0,x1,z,y)=>{for(const k of[-1.5,1.5])tube(CM,[[x0,y,z+k],[x1,y,z+k]],.15,6);const n=Math.round(Math.abs(x1-x0)/1.25);for(let i=1;i<n;i++){const x=x0+(x1-x0)*i/n;tube(CM,[[x,y,z-1.5],[x,y,z+1.5]],.09,5);tube(CM,[[x,y,z-.7],[x-.0,y-1,z-.55],[x,y-1.25,z],[x,y-1,z+.55],[x,y,z+.7]],.08,5)}solid((x0+x1)/2,z,Math.abs(x1-x0)/2,1.6,y-.2,y+.2)};
 over(-1.5,-10,-8,8.4);over(-1.2,-9,6.5,8.4);
 /* low corner platforms and a chain climber on the school side */
 deck(-14,-9,3.3,8.3,2.6);for(const[x,z,h]of[[-14,3.3,8],[-9,3.3,9.6],[-14,8.3,7],[-9,8.3,9.6]])pst(x,z,h);box(BL,-11.5,1.1,10.4,3.4,.4,3,{b:1,s:1,top:'#34507f'});tube(MR,[[-11.5,0,10.4],[-11.5,1,10.4]],.3,7);rail(-14,3.4,-14,8.2,2.6,3);
 box(BL,-13,3.6,1.2,3,.4,3.4,{b:1,s:1,top:'#34507f'});tube(MR,[[-13,0,1.2],[-13,3.5,1.2]],.28,7);
 deck(-16,-11,-5.6,-.6,5);for(const[x,z,h]of[[-16,-.6,9.4],[-11,-.6,9.4]])pst(x,z,h);rail(-16,-.7,-16,-5.5,5,3);box(CM,-11,3,-3.1,.2,3.2,4.4,{s:1});box('#c98a24',-11.14,3,-3.1,.1,1.4,2.6);box(BL,-13.4,6.3,-5,4.4,.4,1.5,{b:1,s:1,top:'#34507f'});
 /* the tall tower and the long wavy red slide */
 deck(-16,-10,-11.6,-5.6,8);for(const x of[-16,-10])for(const z of[-11.6,-5.6])pst(x,z,13.4);rail(-16,-11.6,-10,-11.6,8,4);rail(-10,-11.6,-10,-5.6,8,4);rail(-16,-11.6,-16,-9.8,8,4);rail(-11.2,-5.6,-10,-5.6,8,4);hoop(-13,-11.6,8,6.6,1.1,'x');
 box(CM,-10,6.2,-8.6,.2,2.8,5.4);box(CM,-13,6.2,-11.6,5.4,2.8,.2);box('#c98a24',-10.1,6.2,-8.6,.1,1.2,3);
 {const L=[];for(let i=0;i<=14;i++){const t=i/14;L.push([-16-t*14.4,Math.max(1.15,8-6.9*t+Math.sin(t*9.2)*.42*(1-t*.4)),-7.6+t*1.4])}chute(L,1.3);for(const[x,y]of[[-22.4,4.4],[-29.4,1]]){tube(CM,[[x,0,-6.9],[x,y,-6.9]],.17,6);solid(x,-6.9,.15,.15,0,y)}
  const H=[];for(let i=0;i<=8;i++){const a=i/8*Math.PI;H.push([-7.6-Math.cos(a)*1.5,12+Math.sin(a)*1.5])}for(let i=0;i<8;i++)both('flat',RD,[-16.2,H[i][1],H[i][0]],[-18.6,H[i][1]-.3,H[i][0]],[-18.6,H[i+1][1]-.3,H[i+1][0]],[-16.2,H[i+1][1],H[i+1][0]]);for(const k of[0,8])solid(-17.4,H[k][0],1.2,.06,7,12);for(const k of[0,8])both('flat','#c41f27',[-16.2,8,H[k][0]],[-18.6,6.9,H[k][0]],[-18.6,11.7,H[k][0]],[-16.2,12,H[k][0]])}
 /* wiggle poles down both corners of the tower */
 for(const[x,z]of[[-16.9,-12.2],[-9.4,-12.6]]){const L=[];for(let i=0;i<=40;i++){const t=i/40,q=Math.sin(t*28);L.push([x,.2+t*9,z+(q>0?1:-1)*Math.min(.62,Math.abs(q)*1.1)])}tube(CM,[...L,[x,9.8,z+.4],[x+.3,10,-11.6]],.13,5);solid(x,z,.35,.5,0,9)}
 for(const k of[-1.3,1.3])tube(CM,[[-12.4+k,0,-13.4],[-12.4+k,5.6,-12.2],[-12.4+k,8,-11.7]],.14,6);for(let i=0;i<5;i++){const y=.8+i*1.15,z=-13.3+i*.28;tube('#c9a63e',[[-13.7,y+.3,z],[-12.9,y,z],[-11.9,y,z],[-11.1,y+.3,z]],.1,5);solid(-12.4,z+.05,1.42,.2,Math.max(0,y-1),y+.4)}
 /* the WELCOME board on two posts */
 for(const k of[-2.9,2.9])pst(-11.8+k,28,7.6);box('#d9d3bd',-11.8,4.6,28,4.9,4.4,.24,{s:1});box('#c3bba0',-11.8,4.6,28,5.2,4.7,.12);WEL.push([W(-11.8,4.6,28.14),0],[W(-11.8,4.6,27.86),Math.PI]);
 /* green benches, a blue barrel, a concrete drain lump in the grass */
 for(const[x,z,a]of[[-44.6,17.8,1.57],[-39.5,27.4,1.35],[2,-33.6,0]])at(x,0,z,a,()=>{for(let i=0;i<4;i++)box('#2c5a45',0,1.6,-.75+i*.5,6.4,.14,.4);for(let i=0;i<3;i++)box('#2c5a45',0,2.2+i*.48,.95+i*.1,6.4,.38,.12);for(const k of[-2.5,2.5]){box('#22262a',k,.8,0,.2,1.6,1.8);tube('#22262a',[[k,1.6,1],[k,3.5,1.25]],.1,5)}solid(0,0,3.2,.95,0,1.7);solid(0,1.08,3.2,.14,1.7,3.35)});
 at(31,0,29,0,()=>{tube('#2a5a94',[[0,0,0],[0,3.3,0]],1.05,12);for(let i=0;i<12;i++){const a=i/12*6.2832;tube('#1d4270',[[Math.cos(a)*1.07,.2,Math.sin(a)*1.07],[Math.cos(a)*1.07,3.1,Math.sin(a)*1.07]],.07,4)}tube('#1d4270',[[0,3.2,0],[0,3.45,0]],1.15,12);quad('flat','#14263c',[-.75,3.47,.75],[.75,3.47,.75],[.75,3.47,-.75],[-.75,3.47,-.75]);solid(0,0,.8,.8,0,3.45,0,{rr:.33})});
 at(-10,0,-44,.4,()=>{box('#a8a294',0,.5,0,3.6,1,3,{s:1,b:1});box('#8f8a7d',0,1.1,0,2.2,.5,1.9);ball('#1b1713',0,.55,1.52,.7,.42,.06)});
 shade(-13,-7,8,8);shade(13,7,9,9);shade(2.6,-4,9,16);shade(-12,4,6,8)});
