/* indoors, holding forward is enough: when the way ahead closes the camera swings to the way that is open, and a shoulder caught on a door frame slides past it. Turn the view or push the stick aside and it lets go */
const TURN=(()=>{const o={n:0,th:null,v:0,sd:0,bl:0,f:9,keep:0,hold:0,jam:0,sg:0,x:0,z:0,off:0};
 const free=o.free=(a,m,q=.55)=>{const s=Math.sin(a),c=Math.cos(a);let y=h.p.y;for(let k=.6;k<=m;k+=.6){const x=h.p.x+s*k,z=h.p.z+c*k,g=gnd(x,z,y+.1);if(g<y-4||g>y+1.5)return k-.6;if(wall(x,z,Math.max(g,y-1),R1*(k<1.5?q:.92),5))return k-.6;y=g}return m};
 o.up=(dt,on)=>{const mv=Math.hypot(h.p.x-o.x,h.p.z-o.z)/Math.max(dt,.001);o.x=h.p.x;o.z=h.p.z;const ix=inp.x,iy=inp.y,sp=Math.hypot(ix,iy);if(lookT<.5)o.off=.7;o.off=Math.max(0,o.off-dt);
  if(!on||mv>80||sp<.4||iy<.35||Math.abs(ix)>.45*iy||!h.gr||busy||inp.bot){o.th=null;o.hold=0;o.v+=(0-o.v)*Math.min(1,dt*10);if(on&&!inp.bot)cyaw+=o.v*dt;o.bl=o.jam=0;o.sg=0;return}
  const w=cyaw-Math.atan2(ix,iy);o.bl=mv<3?Math.min(.8,o.bl+dt):Math.max(0,o.bl-dt*3);
  /* a shoulder on the frame of a door: if just beside you the way is clear, step over to it */
  if(o.sg&&o.bl>.1){o.sj=(o.sj||0)+dt;o.jx=h.p.x;o.jz=h.p.z}else if(o.sj&&Math.hypot(h.p.x-o.jx,h.p.z-o.jz)>3)o.sj=0;if(o.bl>.1&&o.sj<.45){const fx=Math.sin(w),fz=Math.cos(w),ok=(x,z)=>Math.abs(gnd(x,z,h.p.y+.1)-h.p.y)<1.6&&!wall(x,z,h.p.y,R1*.98,5),go=g=>{for(let q=.2;q<=2;q+=.2){const x=h.p.x+fz*g*q,z=h.p.z-fx*g*q;if(!ok(x,z))return 9;if(ok(x+fx*.7,z+fz*.7)&&ok(x+fx*1.6,z+fz*1.6)&&ok(x+fx*2.4,z+fz*2.4))return q}return 9};if(!o.sg){const a=go(1),b=go(-1);if(a<9||b<9)o.sg=a<=b?1:-1}
   if(o.sg){const m=Math.min(.22,11*dt),x=h.p.x+fz*o.sg*m,z=h.p.z-fx*o.sg*m;if(ok(x,z)){h.p.x=x;h.p.z=z}else o.sg=0}}else o.sg=0;const uz=use&&!/^(Hang out|Play hide)/.test(use[0]);const hd=!uz&&o.bl>.55&&mv<3;
  if(o.off){o.th=null;o.hold=0;o.v+=(0-o.v)*Math.min(1,dt*10);return}
  if(o.hold>0){o.hold-=dt;if(mv>5&&Math.abs(aw(o.th-w))<.15)o.hold=0}else if((o.n-=dt)<=0){o.n=.07;const f=o.f=hd?0:free(w,12);let th=null;if(!o.sg&&!uz&&(f<5.6||o.bl>.2&&f<8)){let bs=0,ba=0;for(const q of hd?[.35,.7,1.1,1.57,2,2.5,3.1]:[.35,.7,1.1,1.57,2,2.5])for(const s of[1,-1]){const l=free(w+q*s,12,hd?.98:.55),r=l-f-(hd?.9:2.6)-q*(hd?.7:1.5)+(s===o.sd?1.6:0);if(r>bs){bs=r;ba=q*s}}if(ba){th=w+ba;o.sd=Math.sign(ba);o.keep=hd?.9:.5;if(hd)o.hold=.9}}o.th=th;if((o.keep-=.07)<0)o.sd=0}
  let t=0;if(o.th!==null){const d=aw(o.th-w);t=Math.sign(d)*Math.min(3.2,Math.abs(d)*4.5,1.2+Math.max(0,5.6-o.f)*.55)}o.v+=(t-o.v)*Math.min(1,dt*(Math.abs(t)>Math.abs(o.v)?6:9));cyaw+=o.v*dt};
 return o})();
