/* keeps the whole game on the device, says when it is safe to go underground, and brings in new versions by itself */
(()=>{if(!('serviceWorker'in navigator)||!/^https?:$/.test(location.protocol))return;const SW=navigator.serviceWorker;let b,t;const say=(m,ms)=>{if(!b){b=document.createElement('div');b.setAttribute('role','status');b.style.cssText='position:fixed;left:50%;transform:translateX(-50%);top:calc(108px + env(safe-area-inset-top,0px));z-index:60;background:rgba(27,18,48,.92);color:#fff;border-radius:999px;padding:11px 20px;font:700 16px/1.2 "Trebuchet MS",system-ui,sans-serif;white-space:nowrap;pointer-events:none'}clearTimeout(t);b.textContent=m;if(!b.isConnected)document.body.appendChild(b);if(ms)t=setTimeout(()=>b.remove(),ms)};
/* window.OFF is what the menu says: 1 is saved, anything less is how far along it is */
let had=!!SW.controller,first=!had,touched=0;window.OFF=had?1:0;const T0=performance.now();
for(const e of['pointerdown','touchstart','keydown'])addEventListener(e,()=>{touched=1},{capture:true,passive:true});
SW.addEventListener('message',e=>{const d=e.data||{};if(!first)return;if(d.got!==undefined){OFF=Math.min(.99,d.got);say('Saving for offline play… '+Math.round(OFF*100)+'%')}if(d.ready){first=false;OFF=1;say('Ready to play offline',7000)}});
/* a new version takes over once every file of it is here. if nobody has touched anything yet it shows right away. otherwise it is there the next time the page opens, and nobody has to be asked */
SW.addEventListener('controllerchange',()=>{if(had&&!touched&&performance.now()-T0<20000&&!document.hidden)location.reload();had=true});
const go=()=>SW.register('sw.js',{updateViaCache:'none'}).then(r=>{r.addEventListener('updatefound',()=>{const w=r.installing;w&&w.addEventListener('statechange',()=>{if(w.state==='redundant'&&first){OFF=0;say('Lost the connection. Open this again on Wi-Fi to finish saving.',9000)}})});r.update().catch(()=>{});document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{})})}).catch(()=>{});
/* the first time, the game gets the connection to itself before the rest starts coming down */
if(had)go();else setTimeout(go,4000);
try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}})();
