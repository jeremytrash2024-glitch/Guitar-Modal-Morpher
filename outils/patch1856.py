# python3 outils/patch1856.py [base v1855] — Mélodie harmonisée : le son de la mélodie (demande de Jérémy sur v1855)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
a='o.addEventListener("click",()=>voiceFn(fretboardVoice)(midi));'; assert s.count(a)==1
s=s.replace(a,'o.addEventListener("click",()=>{ if(window._melSon&&o.closest("#mhManche")){ _melSon.taire(); _melSon.note(midi); } else voiceFn(fretboardVoice)(midi); });')
# étapes 1 et 2
r('_guitareNette(_cmMelody[i].midi, 0.02, 1.6, NET_NOTE*2.6);   // v1855 : +8 dB, à la hauteur de la nappe (300-3000 Hz)','_melSon.note(_cmMelody[i].midi, 0.02, 1.6, true);   // v1856')
r('_guitareNette(_cmMelody[i].midi, 0.02, 1.1); // pas d\'accord → note seule, au son du manche (v1855)','_melSon.note(_cmMelody[i].midi, 0.02, 1.6); // pas d\'accord → note seule, au son du manche (v1856)')
# étape 3 : la mélodie au même son ; ■ coupe vraiment (tout le tour était déjà programmé)
r('function _rcrSon(m, rel, dur, vel){ try{ initAudio();','function _rcrSon(m, rel, dur, vel, mel){ try{ if(mel){ _melSon.note(m, rel, Math.min(dur,2.4), true); return; } initAudio();')
r('_padEcran("cm")(m, audioCtx.currentTime+Math.max(.02,rel), Math.max(.25,dur)); }catch(e){} }','_padEcran("cm")(m, audioCtx.currentTime+Math.max(.02,rel), Math.max(.25,dur), _cmPadVoices); }catch(e){} }')
r('function _rcrJouerUn(i){ const c=_rcrSeq[i], N=_rcrNotes(c,i); [...N.basse,...N.acc,...N.mel].forEach((m,k)=>_rcrSon(m,.02+k*.025,1.6,.7)); }','function _rcrJouerUn(i){ _cmKillPads(); _melSon.taire(); const c=_rcrSeq[i], N=_rcrNotes(c,i); [...N.basse,...N.acc,...N.mel].forEach((m,k)=>_rcrSon(m,.02+k*.025,1.6,.7,N.mel.includes(m))); }')
r('function _rcrStop(){ _rcrTm.forEach(clearTimeout); _rcrTm=[];','function _rcrStop(){ if(_rcrTm.length){ _cmKillPads(); _melSon.taire(); } _rcrTm.forEach(clearTimeout); _rcrTm=[];')
r('Math.min(d*beat,bar),q==="mel"?.8:.62)); });','Math.min(d*beat,bar),q==="mel"?.8:.62,N.mel.includes(m))); });')
r('_cmHighlight(-1); } if(_cmLoopTimer){','_cmHighlight(-1); if(window._melSon) _melSon.taire(); } if(_cmLoopTimer){')
# l'écran : la guitare se prépare à l'ouverture, la note touchée en bas ou l'accord choisi font chanter la mélodie, le son se choisit derrière ⚙
r('if(o){ tab=0; regl=false; courant=-1; preter(true);','if(o){ _melSon.prete(); tab=0; regl=false; courant=-1; preter(true);')
r('if(c&&c.midis&&c.midis.length) playMidiNotes(c.midis,"block",_voixEcran("cm","pad")); else { initAudio(); _padEcran("cm")(_cmMelody[i].midi,null,1.6); }','const a=!!(c&&c.midis&&c.midis.length); if(a) playMidiNotes(c.midis,"block",_voixEcran("cm","pad")); _melSon.taire(); _melSon.note(_cmMelody[i].midi,.02,1.6,a);')
r('$("mhMain").addEventListener("click",()=>setTimeout(','$("mhAccords").addEventListener("click",e=>{ const c=e.target.closest(".mc-chord"); if(on&&!rev()&&c&&!e.target.closest("button:not(.mc-chord)")&&_cmMelody[_cmSelIdx]){ _melSon.taire(); _melSon.note(_cmMelody[_cmSelIdx].midi,.02,1.6,true); } },true);\n  $("mhMain").addEventListener("click",()=>setTimeout(')
r('z.append(E("p",null,"Vitesse de la mélodie"),V);','const Q=E("div"); Q.className="mh-l mh-son"; _melSon.sons.forEach(([id,t])=>{ const b=bouton(t,()=>{ _melSon.choisir(id); reglages(); }); b.setAttribute("aria-pressed",String(_melSon.son()===id)); Q.append(b); }); z.append(E("p",null,"Son de la mélodie : touche pour l\'entendre"),Q,E("p",null,"Vitesse de la mélodie"),V);')
k=s.rindex('<style>/* v1854'); s=s[:k]+'<script>\n'+open('outils/melson1856/ms.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('#mhRegl>button{width:100%;','#mhPanel .mh-son button{font-size:min(13px,3.4vw);padding:0 2px;} #mhRegl>button{width:100%;')
r('>v1855 · 24/12</div>','>v1856 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
