// v1872 — sans réseau : garde l'app et tous les sons dans le téléphone (sw.js). Seulement sur la version en ligne ; jamais dans complet.html ni dans la fenêtre Claude.
window._hors=(function(){
  let fait=0, tout=0, etat="";
  const n=document.getElementById("acVersion"), e=document.createElement("small"); e.id="horsEtat"; e.setAttribute("data-nofr",""); if(n){ const w=document.createElement("div"); w.className="ac-vh"; n.after(w); w.append(n,e); }
  const dire=t=>{ if(etat===t) return; etat=t; e.textContent=t; };
  if(!("serviceWorker" in navigator)||!("caches" in window)||!window._SONS||!isSecureContext) return {etat:()=>etat};
  const BASE=new URL("./",location.href).href, dors=ms=>new Promise(r=>setTimeout(r,ms)); let court=false;
  async function garder(){ if(court) return; court=true; try{
      const c=await caches.open("gmm-sons:"+BASE), L=Object.values(window._SONS).map(u=>new URL(u,location.href).href); tout=L.length; fait=0; const manque=[]; for(const u of L){ if(await c.match(u)) fait++; else manque.push(u); }
      const eco=navigator.connection&&navigator.connection.saveData; if(manque.length&&eco){ dire(""); return; }
      for(const u of manque){ if(!navigator.onLine){ dire(""); return; } while((typeof _sonsVol!=="undefined"&&_sonsVol.size)||(typeof _gridPlayOn!=="undefined"&&_gridPlayOn)) await dors(400); dire("⬇ "+fait+"/"+tout); const r=await fetch(u); if(!r.ok) throw new Error(r.status); await c.put(u,r); fait++; await dors(250); }
      const p=typeof FICHE_JSPDF==="string"?FICHE_JSPDF:""; if(p&&!(await c.match(p))&&navigator.onLine) try{ const r=await fetch(p,{mode:"cors"}); if(r.ok) await c.put(p,r); }catch(x){}   // pour 📄 PDF
      for(const k of await c.keys()) if(k.url.startsWith(BASE)&&!L.includes(k.url)) await c.delete(k);   // les anciens sons, une fois les nouveaux là
      const la=await (await caches.open("gmm-page:"+BASE)).match(BASE); dire(la?"✓ sans réseau":""); if(la&&navigator.storage&&navigator.storage.persist) navigator.storage.persist().catch(()=>{});
    }catch(x){ dire(""); }finally{ court=false; } }
  navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(()=>navigator.serviceWorker.ready).then(()=>dors(5000)).then(garder).catch(()=>{});
  addEventListener("online",()=>setTimeout(garder,2000));
  return {etat:()=>etat, garder, compte:()=>[fait,tout]};
})();
