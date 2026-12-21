import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1751 — les 4 nappes de Drum vs Party (Nappe chaude, Cordes, Orgue, Rhodes), enregistrées, en tête de la liste des nappes.
#   Choix de Jérémy : les 4 en tête, le reste gardé ; « Auto » choisit parmi les 4 selon la famille ; un raccourci à 4 boutons
#   en haut de la carte de la grille (1re étape ; Couleurs modales, Chord Melody, Étude modale ensuite).
rep('>v1750 · 20/12</div>','>v1751 · 21/12</div>')
# 1. les banques (après le sax) — le découpage de la version GitHub les met dans sons/NAPP_ECH_*.js
banques=open('outils/nappes-ech-1751.txt',encoding='utf-8').read()
i=s.index('<script>/* v1282 — Sax alto'); j=s.index('</script>',i)+len('</script>')
s=s[:j]+'\n'+banques+s[j:]
# 2. crédits
rep('Batterie : FluidR3 Mono © Frank Wen, Michael Cowgill, licence MIT (reprise de Drum vs Party).',
    'Batterie et nappes (Nappe chaude, Cordes, Orgue, Rhodes) : FluidR3 Mono © Frank Wen, Michael Cowgill, licence MIT (reprise de Drum vs Party).')
# 3. la liste des nappes : les 4 en tête
rep('const NAPPE_VOIX=[["auto","Auto"],["pad","Pad doux"],["rhodes","Rhodes"],["wurli","Wurli"],',
    'const NAPPE_VOIX=[["auto","Auto"],["chaudeE","Nappe chaude"],["cordesE","Cordes"],["orgueE","Orgue"],["rhodesE","Rhodes"],   /* v1751 : les 4 de Drum vs Party, enregistrées */\n["pad","Pad doux"],["rhodes","Rhodes (synthé)"],["wurli","Wurli"],')
# 4. voiceFn
rep('if(voice==="pad") return playPadNote;\n',
    'if(typeof NAPP_ECH!=="undefined" && NAPP_ECH[voice]) return (m,t,d,v)=>playNappeEchNote(voice,m,t,d,v);   // v1751\nif(voice==="pad") return playPadNote;\n')
# 5. le lecteur des nappes enregistrées
lecteur = r'''// v1751 — NAPPES ENREGISTRÉES, reprises de Drum vs Party (Jérémy : « j'aime beaucoup les quatre choix de sons »).
// 5 notes par son (Sol2 Ré3 La3 Mi4 Si4), chaque note jouée depuis la plus proche (± 3,5 demi-tons) ; Nappe chaude, Cordes
// et Orgue bouclent de 2,6 à 4,6 s (points de boucle de Drum vs Party), le Rhodes s'éteint comme un Rhodes.
// Tant qu'une banque n'est pas décodée (version GitHub : elle arrive à la demande), le son calculé le plus proche joue.
const NAPP_ECH={chaudeE:"NAPP_ECH_CHAUDE", cordesE:"NAPP_ECH_CORDES", orgueE:"NAPP_ECH_ORGUE", rhodesE:"NAPP_ECH_RHODES"};
const NAPP_ECH_BOUCLE={chaudeE:[2.6,4.6], cordesE:[2.6,4.6], orgueE:[2.6,4.6], rhodesE:null};
const NAPP_ECH_SECOURS={chaudeE:"pad", cordesE:"synthpad", orgueE:"hammond", rhodesE:"rhodes"};
const NAPP_ECH_GAIN=0.45;   // 0,9/√4 comme Drum vs Party ; l'écart entre les sons est dans NAPPE_CORR_DB
const _nappEch={};
function _nappEchPrepare(id){
  if(!NAPP_ECH[id]) return null; initAudio(); const st0=_nappEch[id]; if(st0 && st0.ctx===audioCtx) return st0.pret;
  const D=_sonsBanque(NAPP_ECH[id],()=>_nappEchPrepare(id)); if(!D) return null;
  const st={ctx:audioCtx, bufs:{}}; _nappEch[id]=st;
  st.pret=Promise.all(Object.keys(D).map(k=>{ try{ const bin=atob(D[k]), u=new Uint8Array(bin.length); for(let i=0;i<bin.length;i++) u[i]=bin.charCodeAt(i);
    return audioCtx.decodeAudioData(u.buffer).then(b=>{ st.bufs[+k]=b; }).catch(()=>{}); }catch(e){ return Promise.resolve(); } })).then(()=>{ st.fini=Object.keys(st.bufs).length>0; });
  return st.pret;
}
function _nappEchPret(id){ const st=_nappEch[id]; if(!st || st.ctx!==audioCtx){ _nappEchPrepare(id); return null; } return st.fini ? st : null; }
// Une voix : {src, g, fin}. fin = moment où le relâché commence ; _nappEchProlonger le repousse (accord tenu d'une mesure à l'autre).
function _nappEchVoix(id, midi, when, dur, vel){
  const st=_nappEchPret(id); if(!st) return null;
  let best=null; for(const k in st.bufs){ if(best===null || Math.abs(+k-midi)<Math.abs(best-midi)) best=+k; }
  if(best===null) return null;
  const b=st.bufs[best], src=audioCtx.createBufferSource(); src.buffer=b; src.playbackRate.value=Math.pow(2,(midi-best)/12);
  const L=NAPP_ECH_BOUCLE[id]; if(L){ src.loop=true; src.loopStart=L[0]; src.loopEnd=Math.min(L[1], b.duration); }
  const hp=audioCtx.createBiquadFilter(); hp.type="highpass"; hp.frequency.value=110;   // comme Drum vs Party (130 Hz) : la nappe laisse le grave à la basse
  const g=audioCtx.createGain(), v=(typeof vel==="number" && vel>0 ? vel : 1)*NAPP_ECH_GAIN;
  g.gain.setValueAtTime(0,when); g.gain.linearRampToValueAtTime(v,when+0.006);
  src.connect(hp); hp.connect(g); g.connect(_keysOut()); src.start(when);
  const vx={src, g, fin:when+dur, boucle:!!L};
  _nappEchRelacher(vx);
  src.onended=()=>{ try{ src.disconnect(); hp.disconnect(); g.disconnect(); }catch(e){} };
  return vx;
}
function _nappEchRelacher(vx){ const R=0.3;   // relâché doux, comme Drum vs Party (0,35)
  try{ vx.g.gain.cancelScheduledValues(vx.fin); vx.g.gain.setTargetAtTime(0, vx.fin, R); vx.src.stop(vx.fin+R*7); }catch(e){} }
function playNappeEchNote(id, midi, when, durArg, vel){
  initAudio(); const t=when||audioCtx.currentTime, d=durArg||2.8;
  if(_nappEchVoix(id, midi, t, d, vel)) return;
  try{ voiceFn(NAPP_ECH_SECOURS[id])(midi, t, d); }catch(e){}   // banque pas encore prête : le son calculé le plus proche
}
// Mesure par mesure : un accord qui ne change pas (mêmes notes, même son) est tenu au lieu d'être rejoué —
// sinon la Nappe chaude (attaque ~0,3 s) repartirait à chaque barre de mesure.
let _nappEchTenue=null;
function _nappEchMesure(id, notes, t, dur, mesure){
  const cle=id+":"+notes.join(",");
  const T=_nappEchTenue;
  if(T && T.cle===cle && T.ctx===audioCtx && t>=T.debut && t<=T.finMesure+0.05 && T.voix.every(v=>v.boucle)){
    T.voix.forEach(v=>{ v.fin=t+dur; _nappEchRelacher(v); }); T.fin=t+dur; T.finMesure=t+(mesure||dur); return true; }
  if(!_nappEchPret(id)) return false;
  _routeNappe=true; const voix=[];
  try{ notes.forEach((m,i)=>{ const v=_nappEchVoix(id, m, t+i*0.004, dur); if(v) voix.push(v); }); } finally{ _routeNappe=false; }
  _nappEchTenue={cle, ctx:audioCtx, debut:t, fin:t+dur, finMesure:t+(mesure||dur), voix};
  return voix.length>0;
}
'''
rep('const NAPPE_NIVEAUX=[["muette",0,"Muette"],["discrete",0.14,"Discrète"],', lecteur+'const NAPPE_NIVEAUX=[["muette",0,"Muette"],["discrete",0.14,"Discrète"],')
# 6. niveaux (mesurés : voir le journal de la v1751) — NAPPE_CORR_DB est en dB sur le bus de nappe
rep('const NAPPE_CORR_DB={sho:3, pad:-0.7, rhodes:0,', 'const NAPPE_CORR_DB={chaudeE:2.4, cordesE:0.5, orgueE:0, rhodesE:2, /* v1751 : nappes enregistrées, mesurées seules (RMS 300-3000 Hz, 2 grilles) et calées sur le son remplacé : Nappe chaude et Cordes sur le Pad doux, Orgue sur le Hammond, Rhodes sur le Rhodes (synthé) */ sho:3, pad:-0.7, rhodes:0,')
# 7. Auto : parmi les 4
rep('''function _nappeVoixEffective(gr, famId){
const manuel=(_nappeVoixId && _nappeVoixId!=="auto") ? _nappeVoixId : null;
let v=_nappeSansDoublon(manuel || _nappePour(gr, famId) || "pad");   // v1013 : repli sur le pad doux''','''// v1751 — en « Auto », la nappe est prise parmi les 4 enregistrées : Rhodes en Fusion, Funk, Jazz, Bossa ; Orgue en Rock, Progressif,
// Beatles, Rockabilly ; Cordes en Cinéma, Voyages, Classique ; Nappe chaude ailleurs. Une grille qui demande le Rhodes, l'orgue Hammond
// ou le pad prend son équivalent enregistré ; le shō (grilles japonaises) et une nappe éteinte restent comme avant.
const FAMILY_NAPPE_ECH={fusion:"rhodesE", funk:"rhodesE", jazz:"rhodesE", bossa:"rhodesE", rock:"orgueE", prog:"orgueE", beatles:"orgueE", rockabilly:"orgueE", cinema:"cordesE", voyage:"cordesE", classique:"cordesE"};
const NAPP_ECH_EQUIV={rhodes:"rhodesE", hammond:"orgueE"};
const NAPP_ECH_PAREIL={rhodesE:"rhodes", orgueE:"hammond"};   // la rythmique jouée au Rhodes ou au Hammond : la nappe ne double pas le même son
function _nappeAutoEch(v, famId){
  if(!v || v==="pad") return FAMILY_NAPPE_ECH[famId] || "chaudeE";
  return NAPP_ECH_EQUIV[v] || v;
}
function _nappeVoixEffective(gr, famId){
const manuel=(_nappeVoixId && _nappeVoixId!=="auto") ? _nappeVoixId : null;
let v=manuel || _nappeAutoEch(_nappePour(gr, famId), famId);   // v1751
if(NAPP_ECH[v]){ const ry=(typeof _gridRhythmVoice!=="undefined") ? _gridRhythmVoice : null; return (NAPP_ECH_PAREIL[v] && NAPP_ECH_PAREIL[v]===ry) ? "chaudeE" : v; }
v=_nappeSansDoublon(v);   // v1013 : repli sur le pad doux''')
# 8. dans la mesure : les nappes enregistrées passent par _nappEchMesure (tenue d'une mesure à l'autre, pas de voile à l'octave)
rep('''const t=barStart, dur=barBeats*beatSec*((gr && (gr.nappeAccord || _nn))?0.97:1.1);   // v1503''','''const t=barStart, dur=barBeats*beatSec*((gr && (gr.nappeAccord || _nn))?0.97:1.1);
if(NAPP_ECH[id]){ if(_nappEchMesure(id, notes, t, dur, barBeats*beatSec)) return; }   // v1751 : sinon (banque en route), le son calculé, voile compris
else _nappEchTenue=null;   // v1503''')
rep('const voice=voiceFn(id);\nconst kv=(gr && gr.nappeAccord)', 'const voice=voiceFn(NAPP_ECH[id] ? NAPP_ECH_SECOURS[id] : id);   // v1751\nconst kv=(gr && gr.nappeAccord)')
# 9. au ▶ : attendre la banque de la nappe si la nappe est allumée
rep('''try{ Object.keys(_guitEch).forEach(id=>{ const s=_guitEch[id]; if(s && s.ctx===audioCtx && !s.fini && s.pret) _attente.push(s.pret); }); }catch(e){}''',
    '''try{ Object.keys(_guitEch).forEach(id=>{ const s=_guitEch[id]; if(s && s.ctx===audioCtx && !s.fini && s.pret) _attente.push(s.pret); }); }catch(e){}
try{ if(_gridNappeOn){ const nid=_nappeVoixEffective(gr, (typeof _currentFamily!=="undefined" && _currentFamily) ? _currentFamily.id : null); if(NAPP_ECH[nid]){ const p=_nappEchPrepare(nid), s=_nappEch[nid]; if(p && !(s && s.fini)) _attente.push(p); } } }catch(e){}   // v1751
_nappEchTenue=null;''')
# 10. le raccourci : 4 boutons en haut de la carte de la grille
rac = r'''// v1751 — RACCOURCI NAPPE : les 4 sons de Drum vs Party en haut d'une carte. Toucher un son l'allume (et la nappe avec) ;
// toucher le son allumé éteint la nappe. En « Auto », le son choisi par la famille est allumé, en pointillés.
const NAPPE_RAC=[["chaudeE","Chaude"],["cordesE","Cordes"],["orgueE","Orgue"],["rhodesE","Rhodes"]];
function _nappeRacEffectif(){ try{ return _nappeVoixEffective((typeof _activeGrid!=="undefined" && _activeGrid)||null, (typeof _currentFamily!=="undefined" && _currentFamily) ? _currentFamily.id : null); }catch(e){ return null; } }
function _nappeRaccourci(opts){
  opts=opts||{}; const row=document.createElement("div"); row.className="nappe-rac"; if(opts.id) row.id=opts.id;
  const lb=document.createElement("span"); lb.className="nappe-rac-lb"; lb.textContent="🎹 Nappe"; row.appendChild(lb);
  const bs=NAPPE_RAC.map(([id,nom])=>{ const b=document.createElement("button"); b.type="button"; b.className="grid-toggle nappe-rac-b"; b.dataset.nappe=id; b.textContent=nom; b.title="Nappe : "+nom;
    b.addEventListener("click",e=>{ e.stopPropagation();
      const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)();
      if(on && eff===id){ (opts.setOn||(v=>{ _gridNappeOn=v; }))(false); }
      else { _nappeVoixId=id; (opts.setOn||(v=>{ _gridNappeOn=v; }))(true); try{ initAudio(); _nappEchPrepare(id); }catch(err){} }
      if(typeof saveConfig==="function") saveConfig(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); paint(); if(opts.apres) opts.apres(); });
    row.appendChild(b); return b; });
  const paint=()=>{ const on=(opts.estOn||(()=>_gridNappeOn))(), eff=(opts.effectif||_nappeRacEffectif)(), auto=_nappeVoixId==="auto";
    bs.forEach(b=>{ const sel=on && b.dataset.nappe===eff; b.classList.toggle("on", sel); b.classList.toggle("auto", sel && auto); b.setAttribute("aria-pressed", sel?"true":"false"); }); };
  paint(); if(typeof _gridToggleSync!=="undefined") _gridToggleSync.push({b:row, paint:paint});
  row._paint=paint; return row;
}
// Carte « Progression » : puces, Jouer / Stop, gamme en cours'''
rep('// Carte « Progression » : puces, Jouer / Stop, gamme en cours', rac)
rep('''        `<div class="prog-chips">`+_pucesHTML(gr,_paquets,_tona)+`</div>`;
_pucesCtx={gr, paquets:_paquets, tona:_tona};''','''        `<div class="prog-chips">`+_pucesHTML(gr,_paquets,_tona)+`</div>`;
card.insertBefore(_nappeRaccourci({id:"nappeRacGrille"}), card.firstChild);   // v1751
_pucesCtx={gr, paquets:_paquets, tona:_tona};''')
# 11. style
rep('.prog-card {', '''.nappe-rac{display:flex;align-items:center;gap:5px;margin:0 0 12px;flex-wrap:wrap;}
.nappe-rac-lb{flex:0 0 100%;font-size:.78rem;color:var(--text-dim);margin-bottom:1px;}
.nappe-rac-b{flex:1 1 0;min-width:0;padding:7px 2px !important;font-size:.82rem !important;white-space:nowrap;}
.nappe-rac-b.auto{border-style:dashed !important;}
.prog-card {''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
