// v1649 — l'accueil défile avec la page, y compris dans un cadre qui prend la hauteur de son contenu (aperçu de l'app Claude).
// Servir la racine en http://127.0.0.1:8766/ (cadre-test.html à la racine) puis node outils/accueil1649-test.js essai/
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const U=process.argv[2]||'essai/'; let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
fs.writeFileSync(__dirname+'/../cadre-test.html','<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width"><style>body{margin:0}iframe{border:0;width:100%;display:block}</style></head><body><iframe id="f" src="/'+U+'"></iframe><script>const f=document.getElementById("f");f.style.height=innerHeight+"px";setInterval(()=>{try{const d=f.contentDocument;f.style.height=Math.max(d.documentElement.scrollHeight,d.body.scrollHeight)+"px";}catch(e){}},300);</script></body></html>');
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const vp={viewport:{width:412,height:820},deviceScaleFactor:2,isMobile:true,hasTouch:true};
  async function glisse(p){ const c=await p.context().newCDPSession(p); await c.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:200,y:700}]});
    for(let y=690;y>=200;y-=20){ await c.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:200,y}]}); await p.waitForTimeout(8);} await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]}); await p.waitForTimeout(700); }
  // 1. cadre à hauteur de contenu (aperçu de l'app Claude)
  const c=await b.newPage(vp); await c.goto('http://127.0.0.1:8766/cadre-test.html',{waitUntil:'load'}); await c.waitForTimeout(4000);
  await c.frames()[1].evaluate(()=>{const a=document.getElementById('acAide');if(a)a.click();}); await c.waitForTimeout(1500);   // v1833 : l'accueil tient en un écran, on ouvre ? pour avoir de quoi défiler
  const h0=await c.evaluate(()=>document.getElementById('f').style.height); await glisse(c); await c.waitForTimeout(1200);
  const rc=await c.evaluate(()=>({y:scrollY, h:document.getElementById('f').style.height}));
  ok(rc.y>300,'cadre de l\'app Claude : le doigt fait descendre l\'accueil ('+rc.y+' px)');
  ok(rc.h===h0,'cadre : la hauteur ne s\'emballe pas ('+h0+' → '+rc.h+')'); await c.close();
  // 2. page normale
  const p=await b.newPage(vp); const err=[]; p.on('pageerror',e=>err.push(String(e)));
  await p.goto('http://127.0.0.1:8766/'+U,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  await p.evaluate(()=>{const a=document.getElementById('acAide');if(a)a.click();}); await p.waitForTimeout(300);   // v1833
  await glisse(p); const y1=await p.evaluate(()=>scrollY); ok(y1>300,'page normale : l\'accueil défile ('+y1+' px)');
  const dessous=await p.evaluate(()=>{ const hs=document.getElementById('homeScreen'); const pts=[[20,100],[206,400],[390,780],[206,810],[30,790]]; return pts.filter(([x,y])=>{const e=document.elementFromPoint(x,y); return !(e && (e===hs||hs.contains(e)));}).map(([x,y])=>x+','+y+':'+(document.elementFromPoint(x,y)||{}).id); });
  ok(dessous.length===0,'rien de l\'app ne passe par-dessus l\'accueil '+dessous);
  await p.evaluate(()=>document.getElementById('homeModalColor').scrollIntoView({block:'center'})); await p.waitForTimeout(300);
  await p.tap('#homeModalColor'); await p.waitForTimeout(800); const y2=await p.evaluate(()=>scrollY);
  ok(y2===0,'une carte ouverte en bas de l\'accueil s\'affiche depuis le haut ('+y2+')');
  await p.evaluate(()=>document.getElementById('modalColorBackBtn')?document.getElementById('modalColorBackBtn').click():null); await p.waitForTimeout(500);
  // 3. l'app derrière, puis retour : position gardée
  await p.evaluate(()=>{ scrollTo(0,0); document.getElementById('homeStyle').click(); }); await p.waitForTimeout(800);
  await p.evaluate(()=>{ const e=document.getElementById('enterPlayBtn'); e && e.click(); }); await p.waitForTimeout(1200);
  const app=await p.evaluate(()=>({home:!document.getElementById('homeScreen').classList.contains('hidden'), wrapVis:getComputedStyle(document.querySelector('.wrap')).visibility}));
  ok(!app.home && app.wrapVis==='visible','entrée dans l\'app : l\'app est visible');
  await p.evaluate(()=>scrollTo(0,900)); await p.waitForTimeout(400); const ya=await p.evaluate(()=>scrollY);
  await p.evaluate(()=>document.getElementById('homeBtn').click()); await p.waitForTimeout(700); const yh=await p.evaluate(()=>scrollY);
  ok(yh===0,'🏠 : l\'accueil s\'ouvre en haut ('+yh+')');
  await p.tap('#homeStyle'); await p.waitForTimeout(700); await p.evaluate(()=>{ const e=document.getElementById('enterPlayBtn'); e && e.click(); }); await p.waitForTimeout(900);
  const yr=await p.evaluate(()=>scrollY); ok(Math.abs(yr-ya)<=2,'retour dans l\'app : elle retrouve sa position ('+ya+' → '+yr+')');
  const bw=await p.evaluate(()=>document.getElementById('board') ? Math.round(document.getElementById('board').getBoundingClientRect().width) : -1);
  ok(bw>300,'le manche a sa largeur normale ('+bw+' px)');
  ok(!err.length,'aucune erreur JS '+err.slice(0,2));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0); })();
