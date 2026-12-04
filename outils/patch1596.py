# v1596 — Étude modale (Jérémy, 04/12) : 1) « quand j'appuie sur play j'ai aucun son » ; 2) code couleur du morphing :
# bleu = commun, ORANGE = la note qui part, VERT = la note qui arrive.
# 1) Mesuré : les ▶ des modes (playScaleUp, octave 3) sortaient à environ −15 dB des grilles, et le drone (volume 0,1)
#    à environ −25 dB, avec l'essentiel de l'énergie sous 350 Hz, là où un haut-parleur de téléphone ne rend presque rien.
#    Dans le parcours, les gammes jouent une octave plus haut et plus fort, et le drone part à 0,25 au lieu de 0,1.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
EP='(window._epGris&&window._epGris())'
# note du 1er mode seulement (elle part) : orange plein avant le milieu, orange pâle pointillé après
rep('fill=(window._epGris&&window._epGris())?"#7a7f90":"#4d82e8"; stroke="#8a8f9c"; strokeW=2.5; dash=(window._epGris&&window._epGris())?"":"4,3";',
    'fill='+EP+'?"#f0851f":"#4d82e8"; stroke='+EP+'?"#f5a623":"#8a8f9c"; strokeW=2.5; dash='+EP+'?"":"4,3";')
rep('fill="#33384a"; stroke="#6b7180"; strokeW=2; dash="4,3"; textOpacity=0.55;',
    'fill="#33384a"; stroke='+EP+'?"#f0851f":"#6b7180"; strokeW=2; dash="4,3"; textOpacity=0.55;')
# note du 2e mode seulement (elle arrive) : vert pointillé avant le milieu, vert plein après
rep('fill="#33384a"; stroke="#f0851f"; strokeW=2.5; dash="4,3"; textOpacity=0.7;',
    'fill="#33384a"; stroke='+EP+'?"#2fb36a":"#f0851f"; strokeW=2.5; dash="4,3"; textOpacity=0.7;')
rep('fill="#f0851f"; stroke="#f5a623"; strokeW=2;',
    'fill='+EP+'?"#2fb36a":"#f0851f"; stroke='+EP+'?"#5fd08e":"#f5a623"; strokeW=2;')
# légende et texte des cartes
rep('''<span><i style="background:#7a7f90"></i>${nomMode(a)} seulement</span><span><i style="background:#f0851f"></i>${nomMode(b)} seulement</span>''',
    '''<span><i style="background:#f0851f"></i>Part (${nomMode(a)})</span><span><i style="background:#2fb36a"></i>Arrive (${nomMode(b)})</span>''')
rep('.ep-change .o{color:#ff9a3c;font-weight:700;}', '.ep-change .o{color:#4fd18a;font-weight:700;}')
rep('.ep-change .g{color:#9a9fb0;text-decoration:line-through;}', '.ep-change .g{color:#ff9a3c;text-decoration:line-through;}')
rep("Vise la note orange quand le mode change.", "Vise la note verte quand le mode change.")
rep('.ep-mode.a{background:#1e3a8a;border-color:#3d63d4;}', '.ep-mode.a{background:#6b3a12;border-color:#f0851f;}')
rep('.ep-mode.b{background:#6b3a12;border-color:#c2681e;}', '.ep-mode.b{background:#14492c;border-color:#2fb36a;}')
# son : gammes du parcours une octave plus haut et plus fort ; drone plus présent
rep(''' ec.appendChild(bouton("","",()=>clic("playSourceBtn"),"epJoueA"));
 ec.appendChild(bouton("","",()=>clic("playTargetBtn"),"epJoueB"));
 ec.appendChild(bouton("⏯ L'un puis l'autre","",()=>clic("chainScaleBtn")));''',
''' ec.appendChild(bouton("","",()=>gammeEtude(appState.chain[appState.chainStep],0),"epJoueA"));
 ec.appendChild(bouton("","",()=>gammeEtude(appState.chain[appState.chainStep+1],0),"epJoueB"));
 ec.appendChild(bouton("⏯ L'un puis l'autre","",()=>{ const d=gammeEtude(appState.chain[appState.chainStep],0); gammeEtude(appState.chain[appState.chainStep+1],d+0.35); }));''')
rep('''function msg(s){ const m=$("epMsg"); if(m) m.textContent=s||""; }''',
'''function msg(s){ const m=$("epMsg"); if(m) m.textContent=s||""; }
/* v1596 : gamme jouée une octave plus haut et plus fort que playScaleUp (audible sur le haut-parleur du téléphone) */
function gammeEtude(ref, depart){
 initAudio();
 const base=getNoteMidi(rootOf(ref), appState.instrument==="bass4"?3:4), f=[...modeOf(ref).formula,12], pas=0.3;
 f.forEach((s,i)=>playPluck(base+s, (depart||0)+i*pas, 0.9, 3.4));
 return f.length*pas;
}
let _droneRegle=false;''')
rep(''' construire();
 document.body.classList.remove("etude-sousvue");''',''' construire();
 if(!_droneRegle){ _droneRegle=true; const v=$("droneVol"); if(v && parseFloat(v.value)<=0.1){ v.value=0.25; declenche("droneVol"); } }
 document.body.classList.remove("etude-sousvue");''')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1596.json','w'),ensure_ascii=False); print("ok",len(E))
