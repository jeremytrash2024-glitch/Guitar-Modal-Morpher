# python3 outils/patch1844.py [base v1843] — un seul son de guitare hors des grilles : celui de l'outil Arpèges (Jérémy) ; petits débordements de l'onglet Manche
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# la note nette : la guitare acier de l'outil Arpèges, coupée court, à la même force partout
r('function playSoloTouche(midi, when, durArg, vel){\n','''// v1844 — UN SEUL SON HORS DES GRILLES, celui de l'outil Arpèges (Jérémy : « plusieurs sons différents, le meilleur est celui de l'outil Arpèges »).
// Même échantillon partout, mais il était joué avec quatre forces (−44 à −17 dB) et sonnait près de 3 s : les notes se mélangeaient. Dans une grille, ou avec l'accompagnement : inchangé.
const NET_NOTE=6, NET_ACCORD=3.6;   // force d'une note seule, d'une note d'accord (mesuré : tout entre −22 et −26 dB)
function _netLibre(){ return !(typeof _activeGrid!=="undefined" && _activeGrid) && !(typeof backingOn!=="undefined" && backingOn); }
function _guitareNette(midi, rel, dur, force){ initAudio(); const T=_gridGuitarTone, C=_gridCrunch; try{ _gridGuitarTone="acoustic"; _gridCrunch=false; playGuitarMidi(midi, dur||0.55, rel||0, force||NET_NOTE); }catch(e){} finally{ _gridGuitarTone=T; _gridCrunch=C; } }
function _accordNet(midis, egrene, duree){ const A=[...new Set(midis.filter(m=>typeof m==="number"))].sort((a,b)=>a-b), pas=egrene ? 0.15 : 0.022, d=duree||2.4; A.forEach((m,i)=>_guitareNette(m, 0.02+i*pas, Math.max(0.3,(d-i*pas)/1.8), NET_ACCORD)); }
function playSoloTouche(midi, when, durArg, vel){
  if(durArg===undefined && vel===undefined && _netLibre()){ _guitareNette(midi, Math.max(0,(when||0)-(audioCtx?audioCtx.currentTime:0))); return; }   // une note touchée
''')
# ▶ Forme, Les modes à la suite, ▶ Gamme
r('try{ playSoloTouche(m); }catch(e){} document.querySelectorAll("#board .em-joue")','try{ if(_netLibre()) _guitareNette(m,0,pas/1000*0.95); else playSoloTouche(m); }catch(e){} document.querySelectorAll("#board .em-joue")')
r(' f.forEach((s,i)=>playPluck(base+s, (depart||0)+i*pas, 0.9, 3.4));',' f.forEach((s,i)=>_netLibre() ? _guitareNette(base+s, 0.1+(depart||0)+i*pas, pas*0.95) : playPluck(base+s, (depart||0)+i*pas, 0.9, 3.4));')
r('setTimeout(()=>playPluck(rootMidi+semi, 0, 0.9, 3.4), i*SCALE_STEP_MS);','setTimeout(()=>_netLibre() ? _guitareNette(rootMidi+semi, 0, SCALE_STEP_MS/1000*0.95) : playPluck(rootMidi+semi, 0, 0.9, 3.4), i*SCALE_STEP_MS);')
# les accords de l'onglet Manche et les progressions
r('if(voicing){\nconst tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();\nplayMidiNotes(voicingToMidi(voicing, tun), chordSoundMode==="block"?"block":"sweep", "guitar");\n}','if(voicing){\nconst tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();\nif(_netLibre() && homeMode!=="magic") _accordNet(voicingToMidi(voicing, tun), chordSoundMode!=="block");\nelse playMidiNotes(voicingToMidi(voicing, tun), chordSoundMode==="block"?"block":"sweep", "guitar");\n}')
r('if(vc) playMidiNotes(voicingToMidi(vc, tun), chordSoundMode==="block"?"block":"sweep", "guitar");','if(vc && _netLibre()) _accordNet(voicingToMidi(vc, tun), chordSoundMode!=="block", 1.5);   // coupé avant l\'accord suivant\nelse if(vc) playMidiNotes(voicingToMidi(vc, tun), chordSoundMode==="block"?"block":"sweep", "guitar");')
# l'outil Arpèges : même son, à la force commune (il était 14 à 27 dB sous ses voisins)
r('try{ playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, 0.55); }catch(e){}','try{ if(_netLibre()) _guitareNette(n.midi, 0.1+i*pas, pas*0.95); else playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, 0.55); }catch(e){}')
# Arpège et gammes : la guitare d'abord, la même
r('let pentaMapScaleVoice="piano";','let pentaMapScaleVoice="guitar";   // v1844')
r('<button class="arp-voice-btn" data-pmvoice="scale" data-voice="guitar">','<button class="arp-voice-btn active" data-pmvoice="scale" data-voice="guitar">')
r('<button class="arp-voice-btn active" data-pmvoice="scale" data-voice="piano">','<button class="arp-voice-btn" data-pmvoice="scale" data-voice="piano">')
r('note=(m,d)=>avec(','note=(m,d)=>pentaMapScaleVoice==="guitar" ? _guitareNette(m,0,d/1.8) : avec(')
# la chaîne affichée suit ce qu'on vient d'ouvrir ; mots coupés, boutons décalés
r('if(typeof renderChords==="function") renderChords();\nif(typeof renderNps==="function") renderNps();\n_openAcc("accBoard",true); _openAcc("accNps",true);','if(typeof renderChain==="function") renderChain();   // v1844 : la chaîne gardait les modes d\'avant\nif(typeof renderChords==="function") renderChords();\nif(typeof renderNps==="function") renderNps();\n_openAcc("accBoard",true); _openAcc("accNps",true);')
r('"dominante, tension→résolution"','"dominante, tension → repos"')
r('bandBtn.style.cssText="margin-left:8px;";','bandBtn.style.cssText="margin-left:0;";')
k=s.rindex('</body>'); s=s[:k]+'''<style>/* v1844 — onglet Manche, texte agrandi : rien ne déborde des boutons */
#backingBtn,#perfBtn{padding-left:8px;padding-right:8px;font-size:min(.95rem,15px);white-space:nowrap;} #instrumentSelect{min-width:0;padding-right:30px;text-overflow:ellipsis;font-size:min(.95rem,15px);} .prog-card .prog-play+.prog-play{margin-left:0;} .prog-card .prog-play{margin-right:8px;padding-left:12px;padding-right:12px;font-size:min(.82rem,14.5px);}
</style>
'''+s[k:]
r('>v1843 · 24/12</div>','>v1844 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
