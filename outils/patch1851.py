# python3 outils/patch1851.py [base v1850] — Magic demande avant de remplacer une progression à soi (oui de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('  // Idées : les progressions toutes faites du mode, la cadence, le rondo\n','''  // v1851 — demander avant de remplacer (Jérémy : « oui ») : seulement si la suite n'est pas un tirage tout frais, laissé tel quel
  let frais="", laisser=false; const signe=()=>_magicProg.map(x=>x.symbol+chaine(x.voicing||[])).join(), aMoi=()=>_magicProg.length>0&&signe()!==frais, D1=E("div","mgDemande",null,'<div role="dialog" aria-label="Remplacer Ma progression ?"><strong></strong><button type="button" class="mg-plus">Remplacer</button><button type="button">Garder la mienne</button></div>'); D1.hidden=true; D1.setAttribute("data-nofr",""); P.append(D1); let suite=null;
  function demander(f){ if(!aMoi()){ f(); return; } const n=_magicProg.length; suite=f; D1.querySelector("strong").textContent="Ma progression a "+n+(n>1?" accords":" accord")+". La remplacer ?"; D1.hidden=false; }
  const fermer=()=>{ D1.hidden=true; suite=null; };
  D1.addEventListener("click",e=>{ e.stopPropagation(); const b=e.target.closest("button"), f=suite; if(!b&&e.target!==D1) return; fermer(); if(b&&b.classList.contains("mg-plus")&&f) f(); });
  const TIRE="#iiviGenerer,#rondoGenerer,#rondoRejouer", noter=()=>{ const a=signe(); return ()=>{ if(signe()!==a) frais=signe(); }; };
  P.addEventListener("click",e=>{ const b=e.target.closest(TIRE); if(!b) return; if(laisser||!aMoi()){ setTimeout(noter(),0); return; } e.stopPropagation(); e.preventDefault(); demander(()=>{ laisser=true; b.click(); laisser=false; }); },true);
  $("rondoCodeIn").addEventListener("keydown",e=>{ if(e.key==="Enter"){ e.preventDefault(); e.stopPropagation(); $("rondoRejouer").click(); } });
  // 🚫 : on retire ce doigté-là, le reste de la suite ne bouge pas
  function injouable(v){ const it=v.it; _iiviBannirItem(it); _iiviSyncBannis(); if(it.alts.length<2){ enlever(); return; } const k=v.k; it.alts.splice(k,1); poser(Math.min(k,it.alts.length-1)); }
  // un arrangement envoyé depuis Chord Melody : il trouve la progression gardée, et il est gardé à son tour
  document.addEventListener("click",e=>{ if(e.target.closest&&e.target.closest("#cmRcrEnvoyer")&&!_magicProg.length) _magicProg=reprendre(); },true);
  { const a=_rcrVersMagic; _rcrVersMagic=function(){ const n=a.apply(this,arguments); garder(true); return n; }; }
  // Idées : les progressions toutes faites du mode, la cadence, le rondo\n''')
i=s.index('b=bouton("🚫 Injouable","",()=>{'); j=s.index('},"Injouable : ne plus proposer ce doigté");',i); s=s[:i]+'b=bouton("🚫 Injouable","",()=>{ injouable(vise()); '+s[j:]
r('mien=_magicProg; bande(); }; if(_gridPlayOn){ jouer(); setTimeout(f,60); } else f(); },','mien=_magicProg; frais=signe(); garder(); bande(); }; demander(()=>{ if(_gridPlayOn){ jouer(); setTimeout(f,60); } else f(); }); },')
r('function garder(){ if(homeMode!=="magic") return;','function garder(tout){ if(homeMode!=="magic"&&!tout) return;')
r('  function voir(v){ tairesuite();','  function voir(v){ fermer(); tairesuite();')
r('$("mgDos").addEventListener("click",()=>{ if(C.contains("land-bar"))','$("mgDos").addEventListener("click",()=>{ if(!D1.hidden) fermer(); else if(C.contains("land-bar"))')
r('if(!o){ tairesuite(); tairelire(); bcl=null;','if(!o){ fermer(); tairesuite(); tairelire(); bcl=null;')
r('>v1850 · 24/12</div>','>v1851 · 24/12</div>')
r('/* 🎚 par-dessus */','''/* v1851 : remplacer Ma progression ? */
#mgDemande{position:absolute;inset:0;z-index:5;display:flex;align-items:flex-end;background:#000a;} #mgDemande[hidden]{display:none;} #mgDemande>div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;width:100%;padding:18px 14px 20px;border-top:1.5px solid #a56bf0;border-radius:16px 16px 0 0;background:#171026;box-shadow:0 -8px 30px #000c;} #mgDemande strong{grid-column:1/-1;font-size:17px;line-height:1.3;text-align:center;} #mgPanel #mgDemande button{min-height:48px;}
/* 🎚 par-dessus */''')
open(P,'w',encoding='utf-8').write(s); print('ok')
