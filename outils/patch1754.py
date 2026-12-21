import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1754 — le raccourci nappe (Chaude · Cordes · Orgue · Rhodes) sur Couleurs modales, Chord Melody et l'Étude modale.
#   Choix de Jérémy : chaque écran garde son propre son ; par défaut rien ne change (Pad doux ; guitare dans l'Étude) tant qu'il n'a pas
#   écouté (« il faut d'abord que j'écoute ») ; dans l'Étude, les accords à toucher passent dans la nappe choisie.
rep('>v1753 · 21/12</div>','>v1754 · 21/12</div>')
# 1. le lecteur : niveau hors grille (mesuré contre le Pad doux) et « sink » (les nappes tenues du Chord Melody se coupent)
rep('const NAPP_ECH_GAIN=0.45;','const NAPP_ECH_GAIN=0.45;\nconst NAPP_ECH_ECRAN_DB={chaudeE:2.3, cordesE:0.5, orgueE:0.7, rhodesE:0.9};   // v1754 : hors grille (accord joué seul, sans le bus de nappe), calé sur le Pad doux : mesuré −22,5 / −20,7 / −20,9 / −21,1 dB contre −20,2 (RMS 300-3000 Hz, 3 accords, outils/mesure-ecran1754.js)')
rep('function _nappEchVoix(id, midi, when, dur, vel){','function _nappEchVoix(id, midi, when, dur, vel, sink){')
rep('''  const g=audioCtx.createGain(), v=(typeof vel==="number" && vel>0 ? vel : 1)*NAPP_ECH_GAIN;''',
    '''  const g=audioCtx.createGain(), v=(typeof vel==="number" && vel>0 ? vel : 1)*NAPP_ECH_GAIN*(_routeNappe ? 1 : Math.pow(10,(NAPP_ECH_ECRAN_DB[id]||0)/20));''')
rep('''  src.onended=()=>{ try{ src.disconnect(); hp.disconnect(); g.disconnect(); }catch(e){} };
  return vx;''','''  let entree=null; if(sink){ entree={g, o1:src, o2:src, o3:src}; sink.push(entree); }   // v1754 : même forme que playPadNote (_cmKillPads)
  src.onended=()=>{ try{ src.disconnect(); hp.disconnect(); g.disconnect(); }catch(e){} if(sink && entree){ const k=sink.indexOf(entree); if(k>=0) sink.splice(k,1); } };
  return vx;''')
rep('''function playNappeEchNote(id, midi, when, durArg, vel){
  initAudio(); const t=when||audioCtx.currentTime, d=durArg||2.8;
  if(_nappEchVoix(id, midi, t, d, vel)) return;
  try{ voiceFn(NAPP_ECH_SECOURS[id])(midi, t, d); }catch(e){}''','''function playNappeEchNote(id, midi, when, durArg, vel, sink){
  initAudio(); const t=when||audioCtx.currentTime, d=durArg||2.8;
  if(_nappEchVoix(id, midi, t, d, vel, sink)) return;
  try{ if(NAPP_ECH_SECOURS[id]==="pad") playPadNote(midi, when, durArg, sink); else voiceFn(NAPP_ECH_SECOURS[id])(midi, t, d); }catch(e){}''')
# 2. le raccourci accepte un choix à part (écrans) et une étiquette qui dit le son par défaut
rep('''      const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)();
      if(on && eff===id){ (opts.setOn||(v=>{ _gridNappeOn=v; }))(false); }''','''      const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)();
      if(opts.choisir){ opts.choisir((on && eff===id) ? null : id); }   // v1754 : écran à part — retoucher revient au son par défaut
      else if(on && eff===id){ (opts.setOn||(v=>{ _gridNappeOn=v; }))(false); }''')
rep('''  const paint=()=>{ const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)(), auto=_nappeVoixId==="auto";''',
    '''  const paint=()=>{ const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)(), auto=!opts.choisir && _nappeVoixId==="auto"; if(opts.etiquette) lb.textContent=opts.etiquette();''')
rac_ecran = r'''// v1754 — LA NAPPE DES ÉCRANS. Couleurs modales (mc), Chord Melody (cm) et l'Étude modale (ep) ont chacun leur son (choix de Jérémy) ;
// rien de choisi = le son d'avant (Pad doux ; guitare dans l'Étude). Gardé sur le téléphone (gmmEcranNappe).
let _ecranNappe=(()=>{ try{ const o=JSON.parse(localStorage.getItem("gmmEcranNappe")||"{}"); return (o && typeof o==="object") ? o : {}; }catch(e){ return {}; } })();
function _ecranNappeSet(k, id){ if(id && NAPP_ECH[id]) _ecranNappe[k]=id; else delete _ecranNappe[k];
  try{ localStorage.setItem("gmmEcranNappe", JSON.stringify(_ecranNappe)); }catch(e){}
  if(_ecranNappe[k]){ try{ initAudio(); _nappEchPrepare(_ecranNappe[k]); }catch(e){} } }
function _voixEcran(k, def){ const id=_ecranNappe[k]; if(id && NAPP_ECH[id]){ try{ _nappEchPrepare(id); }catch(e){} return id; } return def; }
function _padEcran(k){ const id=_voixEcran(k, null); return id ? (m,t,d,sink)=>playNappeEchNote(id, m, t, d, 1, sink) : playPadNote; }
// v1754 — Couleurs modales : le dernier accord joué, pour l'entendre tout de suite dans le son touché (Jérémy : « mettre le changement au toucher »)
let _mcDernier=null;
function _mcJouerAccord(m, mode, voice, lv, d){ _mcDernier={m:m.slice(), lv}; return playMidiNotes(m, mode, voice, lv, d); }
function _mcRejouer(){ try{ if(!_mcDernier) return; initAudio(); const id=_ecranNappe.mc; const go=()=>playMidiNotes(_mcDernier.m, "block", _voixEcran("mc","pad"), _mcDernier.lv);
  const st=id ? _nappEch[id] : null;
  if(id && st && !st.fini && st.pret) st.pret.then(go);
  else if(id && !st && typeof _sonsVol!=="undefined" && _sonsVol.has(NAPP_ECH[id])) _sonsVol.get(NAPP_ECH[id]).then(()=>{ const q=_nappEchPrepare(id); (q||Promise.resolve()).then(go); });   // version GitHub : la banque arrive
  else go(); }catch(e){} }
function _nappeRacEcran(k, defNom, domId, titre, apres){
  const row=_nappeRaccourci({id:domId, apres, estOn:()=>!!_ecranNappe[k], effectif:()=>_ecranNappe[k]||null, choisir:v=>_ecranNappeSet(k, v),
    etiquette:()=>"🎹 "+(titre||"Nappe")+(_ecranNappe[k] ? "" : " : "+defNom)});
  row.classList.add("nappe-rac-ecran"); return row; }
// Carte « Progression » : puces, Jouer / Stop, gamme en cours'''
rep('// Carte « Progression » : puces, Jouer / Stop, gamme en cours', rac_ecran)
# 3. Chord Melody : tout ce qui sonnait au Pad doux passe par la nappe de l'écran
a=s.index('function _rcrSon(m, rel, dur, vel)'); b=s.index('function renderModalColor(')
cm=s[a:b]; n1=cm.count('"block","pad"'); n2=cm.count('playPadNote(')
cm=cm.replace('"block","pad"','"block",_voixEcran("cm","pad")').replace('playPadNote(','_padEcran("cm")(')
s=s[:a]+cm+s[b:]
print("Chord Melody :", n1, "accords,", n2, "notes de nappe")
# 4. Couleurs modales
a=s.index('function renderModalColor('); b=s.index('function _mcJoueJouer(')
b=s.index('\n', b)
mc=s[a:b]; n3=mc.count('"block","pad"')
mc=mc.replace('playMidiNotes(voicingToMidi(voicing, tuningLowToHigh),"block","pad"','_mcJouerAccord(voicingToMidi(voicing, tuningLowToHigh),"block","pad"')
mc=mc.replace('playMidiNotes(spreadChordVoicing(c.iv.map(iv=>60+chRootIdx+iv)),"block","pad"','_mcJouerAccord(spreadChordVoicing(c.iv.map(iv=>60+chRootIdx+iv)),"block","pad"')
mc=mc.replace('playMidiNotes(voicingToMidi(f.voicing, f.tun),"block","pad"','_mcJouerAccord(voicingToMidi(f.voicing, f.tun),"block","pad"')
assert mc.count('_mcJouerAccord(')==3, mc.count('_mcJouerAccord(')
mc=mc.replace('"block","pad"','"block",_voixEcran("mc","pad")'); s=s[:a]+mc+s[b:]
print("Couleurs modales :", n3, "accords")
# 5. Étude modale : les accords qui font entendre la note
rep('c.addEventListener("click",()=>{ initAudio(); playMidiNotes(voicingToMidi(v,tun),"block","guitar"); }); }',
    'c.addEventListener("click",()=>{ initAudio(); playMidiNotes(voicingToMidi(v,tun),"block",_voixEcran("ep","guitar")); }); }   // v1754 : la nappe choisie, sinon la guitare')
# 6. les rangées en haut des écrans
rep(''' const ancre=$("accBoard"); ancre.parentNode.insertBefore(box, ancre);''',''' const ancre=$("accBoard"); ancre.parentNode.insertBefore(box, ancre);
 { const c3=$("epC3"), t3=c3 && c3.querySelector(".ep-titre"); if(t3 && typeof _nappeRacEcran==="function") t3.after(_nappeRacEcran("ep","guitare","nappeRacEtude","Accords")); }   // v1754''')
pose = r'''<script>/* v1754 — raccourci nappe en haut de Couleurs modales et de Chord Melody */
(function(){ function poser(){ try{
  const mc=document.getElementById("modalColorPanel"); if(mc && !document.getElementById("nappeRacCouleurs")) mc.insertBefore(_nappeRacEcran("mc","Pad doux","nappeRacCouleurs",null,_mcRejouer), mc.firstElementChild);
  const cm=document.getElementById("chordMelodyPanel"), t=cm && cm.querySelector(".home-sub"); if(t && !document.getElementById("nappeRacChordMelody")) t.after(_nappeRacEcran("cm","Pad doux","nappeRacChordMelody"));
 }catch(e){} }
 if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",poser); else poser(); })();
</script>
'''
i=s.rindex('</body>'); s=s[:i]+pose+s[i:]
rep('.nappe-rac-b.auto{border-style:dashed !important;}','.nappe-rac-b.auto{border-style:dashed !important;}\n.nappe-rac-ecran{margin:0 0 12px;}\n.nappe-rac-ecran .nappe-rac-lb{flex-basis:100%;}')
open(p,'w',encoding='utf-8').write(s)
print("ok")
