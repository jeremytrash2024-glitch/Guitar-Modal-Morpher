import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1756 — Étude modale, retours de Jérémy sur v1755 (« je n'entends pas l'arpège qui bouge », « pas sûr d'entendre les 4 nappes »).
# Choix : la guitare en croches toute la mesure (monte puis redescend) ; nappe +3 dB ; la nappe touchée remplace tout de suite celle qui joue.
rep('>v1755 · 21/12</div>','>v1756 · 21/12</div>')
rep('const EB_DB={basse:-10, nappe:-6.5, guit:16, phrase:11};','const EB_DB={basse:-10, nappe:-3.5, guit:15, phrase:11};   // v1756 : nappe +3 dB (choix de Jérémy), guitare en croches −1 dB — mesuré : guitare −24,0, phrase −24,1, nappe −25,4, basse −27,5 ;')
# 1. la nappe : voix gardées par mesure, pour pouvoir la changer au toucher
rep('''  if(!EB_COUPE.nappe){ _ebVoixNappe(acc).forEach((m,i)=>{ if(nid) playNappeEchNote(nid, m, T+i*0.004, bar*1.02, 0.8*_ebGain("nappe")); else playPadNote(m, T+i*0.004, bar*1.02); }); }''',
'''  _ebBarres=_ebBarres.filter(x=>x.T+x.bar>audioCtx.currentTime-0.5); const rec={T, bar, acc, voix:[]}; _ebBarres.push(rec);
  if(!EB_COUPE.nappe) _ebNappeJouer(rec, T, bar*1.02, nid);''')
# 2. la guitare : croches sur les 4 temps, l'arpège monte puis redescend (La Do# Sol Ré# Sol Do# La Do# sur La 7#11)
rep('''  if(!EB_COUPE.guit){ const g=_ebVoixGuitare(acc); g.forEach((m,i)=>_ebJouerGuitare(m, T+i*beat*0.5, bar-i*beat*0.5+0.4, (i===0?0.95:0.8)*_ebGain("guit"), false)); }''',
'''  if(!EB_COUPE.guit){ const g=_ebVoixGuitare(acc), ord=_ebOrdreArp(g.length);
    ord.forEach((ix,i)=>_ebJouerGuitare(g[ix], T+i*beat*0.5, (i===7 ? 0.9 : 1.25)*beat, (i===0 ? 0.95 : i%2===0 ? 0.85 : 0.7)*_ebGain("guit"), false)); }''')
rep('''function _ebMesure(T, num){''','''let _ebBarres=[];
function _ebOrdreArp(n){   // 8 croches : on monte, on redescend, sans répéter le haut ni le bas
  if(n<=1) return [0,0,0,0,0,0,0,0];
  const aller=[...Array(n).keys()], retour=aller.slice(1,-1).reverse(), cyc=aller.concat(retour), out=[];
  for(let i=0;i<8;i++) out.push(cyc[i%cyc.length]); return out; }
function _ebNappeJouer(rec, t, dur, nid){
  _ebVoixNappe(rec.acc).forEach((m,i)=>{ const v=0.8*_ebGain("nappe");
    if(nid){ const vx=_nappEchVoix(nid, m, t+i*0.004, dur, v); if(vx){ vx.debut=t; rec.voix.push(vx); } else playNappeEchNote(nid, m, t+i*0.004, dur, v); }
    else playPadNote(m, t+i*0.004, dur); });
}
function _ebNappeTouche(){   // v1756 : la nappe touchée remplace tout de suite celle qui joue
  if(!backingOn || !_ebPlanCourant) return;
  const now=audioCtx.currentTime, nid=_ebNappeId();
  _ebBarres.forEach(rec=>{
    rec.voix.forEach(vx=>{ try{ if(vx.debut>now) vx.src.stop(now); else { vx.fin=now+0.02; _nappEchRelacher(vx); } }catch(e){} });
    rec.voix=[];
    if(EB_COUPE.nappe || rec.T+rec.bar<=now+0.05) return;
    if(rec.T>now) _ebNappeJouer(rec, rec.T, rec.bar*1.02, nid);
    else _ebNappeJouer(rec, now+0.03, rec.T+rec.bar*1.02-now-0.03, nid);
  });
}
function _ebMesure(T, num){''')
rep('''v.before(_nappeRacEcran("epb","Chaude","nappeRacEtudeAcc","Nappe")); }   // v1755 : la nappe de l'accompagnement''','''v.before(_nappeRacEcran("epb","Chaude","nappeRacEtudeAcc","Nappe",()=>{ if(typeof _ebNappeTouche==="function") _ebNappeTouche(); })); }   // v1755 : la nappe de l'accompagnement ; v1756 : changée au toucher''')
open(p,'w',encoding='utf-8').write(s); print("ok")
