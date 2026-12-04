# v1599 — (Jérémy, 04/12) « Son faible ailleurs : pareil partout » + « Garder ma chaîne ».
# 1) playScaleUp (▶ Gamme du haut, Magic, ▶ des anciens écrans, bandeau de gamme) : une octave plus haut et plus fort,
#    comme les gammes de l'Étude modale en v1596 (mesuré : environ −15 dB sous les grilles, l'énergie sous 350 Hz).
# 2) L'Étude modale garde la chaîne de modes d'une fois sur l'autre (localStorage « gmmEtudeChaine ») ; la tonique,
#    elle, était déjà gardée par saveConfig.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('const rootMidi=getNoteMidi(rootName || appState.root, appState.instrument==="bass4"?2:3);',
    'const rootMidi=getNoteMidi(rootName || appState.root, appState.instrument==="bass4"?3:4);   // v1599 : une octave plus haut (audible sur le haut-parleur du téléphone)')
rep('setTimeout(()=>playPluck(rootMidi+semi), i*SCALE_STEP_MS);',
    'setTimeout(()=>playPluck(rootMidi+semi, 0, 0.9, 3.4), i*SCALE_STEP_MS);   // v1599 : plus fort')
rep(''' if(sig!==_sig){ _sig=sig; ''',''' if(sig!==_sig){ _sig=sig; try{ localStorage.setItem("gmmEtudeChaine", JSON.stringify(appState.chain)); }catch(e){} ''')
rep(''' construire();
 if(!_droneRegle){''',''' construire();
 if(!_chaineRendue){ _chaineRendue=true; try{   /* v1599 : la chaîne de la dernière fois */
   const c=JSON.parse(localStorage.getItem("gmmEtudeChaine")||"null");
   if(Array.isArray(c) && c.length>=2 && c.every(r=>r && SCALES[r.family] && SCALES[r.family].modes[r.idx] && (!r.root || NOTES.includes(r.root)))){
     appState.chain=c.map(r=>({family:r.family, idx:r.idx, ...(r.root?{root:r.root}:{})})); appState.chainStep=0; onChainChanged({resetMorph:true}); }
 }catch(e){} }
 if(!_droneRegle){''')
rep('''let _droneRegle=false;''','''let _droneRegle=false, _chaineRendue=false;''')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1599.json','w'),ensure_ascii=False); print("ok",len(E))
