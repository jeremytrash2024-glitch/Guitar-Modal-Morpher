#!/usr/bin/env python3
"""v1646 — sons à la demande (version GitHub). complet.html garde ses sons : là, rien ne change."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'complet.html'
s = open(F, encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('ERREUR : %d occurrence(s) au lieu de %d pour : %s' % (c, n, a[:90]))
    s = s.replace(a, b)

rep('>v1645 · 07/12</div>', '>v1646 · 08/12</div>')

AIDE = ('// v1646 — SONS À LA DEMANDE (version GitHub : index.html + sons/). La page fabriquée par outils/build-sons-separes.py\n'
 '// ne charge plus les banques à l\'ouverture : elle pose window._sonsCharger(nom). Une banque absente est demandée ici,\n'
 '// le synthé joue en attendant ; une fois arrivée, elle est décodée tout de suite. Dans complet.html les banques sont\n'
 '// déjà là et _sonsCharger n\'existe pas : rien ne change.\n'
 'const _sonsVol=new Map();   // banque -> promesse « chargée puis décodée »\n'
 'let _sonsSilence=false;     // _prechaufferVoix : ne rien télécharger pendant le préchauffage muet\n'
 'function _sonsBanque(nom, apres){ const D=window[nom]; if(D || typeof window._sonsCharger!=="function" || _sonsSilence) return D||null;\n'
 '  if(!_sonsVol.has(nom)){ const p=window._sonsCharger(nom).then(ok=>(ok && apres) ? apres() : null).catch(()=>{}).then(()=>{ _sonsVol.delete(nom); }); _sonsVol.set(nom,p); }\n'
 '  return null; }\n'
 '// Après la 1re grille lancée : les autres banques arrivent une par une en arrière-plan (choix de Jérémy), sans décodage.\n'
 'let _sonsPrechargeLance=false;\n'
 'function _sonsPrecharger(){ if(_sonsPrechargeLance || typeof window._sonsCharger!=="function" || !window._SONS) return; _sonsPrechargeLance=true;\n'
 '  const noms=Object.keys(window._SONS); let i=0;\n'
 '  const suivant=()=>{ while(i<noms.length && window[noms[i]]) i++; if(i>=noms.length) return; window._sonsCharger(noms[i++]).then(()=>setTimeout(suivant,1500)); };\n'
 '  setTimeout(suivant,6000); }\n'
 '// Le message d\'attente au ▶, visible en portrait comme en paysage.\n'
 'function _sonsMessage(on){ let el=document.getElementById("sonsAttente");\n'
 '  if(!on){ if(el) el.remove(); return; }\n'
 '  if(!el){ el=document.createElement("div"); el.id="sonsAttente"; el.textContent="⏳ Chargement des sons…";\n'
 '    el.style.cssText="position:fixed;left:50%;top:40%;transform:translate(-50%,-50%);z-index:99999;background:rgba(10,14,24,.92);color:#e8eefc;border:1px solid #4d82e8;border-radius:12px;padding:12px 18px;font-size:.95rem;font-weight:600;pointer-events:none;";\n'
 '    document.body.appendChild(el); } }\n')

rep('const GUIT_ECH={acier:()=>window.GUIT_ECH_ACIER, claire:()=>window.GUIT_ECH_CLAIRE, saturee:()=>window.GUIT_ECH_SATUREE, nylon:()=>window.GUIT_ECH_NYLON,',
    AIDE + 'const GUIT_ECH={acier:()=>_sonsBanque("GUIT_ECH_ACIER",()=>_guitEchPrepare("acier")), claire:()=>_sonsBanque("GUIT_ECH_CLAIRE",()=>_guitEchPrepare("claire")), saturee:()=>_sonsBanque("GUIT_ECH_SATUREE",()=>_guitEchPrepare("saturee")), nylon:()=>_sonsBanque("GUIT_ECH_NYLON",()=>_guitEchPrepare("nylon")),')
rep('piano:()=>window.CLAV_ECH_PIANO,', 'piano:()=>_sonsBanque("CLAV_ECH_PIANO",()=>_guitEchPrepare("piano")),')
rep('saxAlto:()=>window.SOUF_ECH_SAX}', 'saxAlto:()=>_sonsBanque("SOUF_ECH_SAX",()=>_guitEchPrepare("saxAlto"))}')
for idt, nom in [('pickReel', 'BASS_ECH_PICK'), ('fingerReel', 'BASS_ECH_FINGER'), ('fretlessReel', 'BASS_ECH_FRETLESS'), ('uprightReel', 'BASS_ECH_UPRIGHT')]:
    rep('donnees:()=>window.%s,' % nom, 'donnees:()=>_sonsBanque("%s",()=>_bassEchPrepare("%s")),' % (nom, idt))

# préchauffage muet : pas de téléchargement
rep('GRID_VOICES.forEach(([id],i)=>{\ntry{ voiceFn(id)(48, t0+i*PAS, DUREE); }catch(e){}\n});',
    '_sonsSilence=true;   // v1646\nGRID_VOICES.forEach(([id],i)=>{\ntry{ voiceFn(id)(48, t0+i*PAS, DUREE); }catch(e){}\n});\n_sonsSilence=false;')

# lancement : attendre aussi les banques en route, message, puis préchargement
rep('const _lancer=()=>{ if(!_gridPlayOn || _jeton!==_gridLanceJeton) return;\n',
    'const _lancer=()=>{ _sonsMessage(false); if(!_gridPlayOn || _jeton!==_gridLanceJeton) return;\n  try{ _sonsPrecharger(); }catch(e){}   // v1646\n')
rep('if(!_attente.length) _lancer();\nelse Promise.race([Promise.all(_attente), new Promise(r=>setTimeout(r,2000))]).then(_lancer);',
    '// v1646 : version GitHub — les banques encore en route (téléchargement puis décodage) ; jusqu\'à 15 s, message à l\'écran.\n'
    'const _enRoute=Array.from(_sonsVol.values()); _enRoute.forEach(p=>_attente.push(p));\n'
    'if(!_attente.length) _lancer();\n'
    'else { if(_enRoute.length) _sonsMessage(true); Promise.race([Promise.all(_attente), new Promise(r=>setTimeout(r,_enRoute.length?15000:2000))]).then(_lancer); }')

open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
# (2e passe) arrêter pendant l'attente efface le message
s = open(F, encoding='utf-8').read()
if 'try{ _sonsMessage(false); }catch(e){}   // v1646' not in s:
    rep('function stopGridPlay(pause){\n', 'function stopGridPlay(pause){\ntry{ _sonsMessage(false); }catch(e){}   // v1646\n')
    open(F, 'w', encoding='utf-8', newline='').write(s)
    print('OK stop')
