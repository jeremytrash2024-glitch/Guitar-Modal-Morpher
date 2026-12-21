import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1771 — « So What en quartes » : la guitare coupe net (Jérémy : « que la guitare se coupe plus net pour compléter le rythme
# plutôt que faire sonner longtemps les accords » ; choix : coups secs, un seul par mesure qui sonne, cette grille d'abord).
# Mesuré en v1770 : 0,24 s par corde (plancher 0,18 de la nylon + 0,06 d'extinction) alors que le groove écrit 0,14-0,16 s, et les
# cordes étalées sur ~0,1 s (balayage + flottement tiré corde par corde) : le coup de 0,75 débordait sur celui du temps 2.
# Champ de grille coupsNets:{sec, tient, temps} : sec = durée totale d'un coup en s, tient = la frappe qui sonne, temps = sa durée en temps.
rep('>v1770 · 21/12</div>','>v1771 · 21/12</div>')
rep('soloTour1Muet:true, nappe:"sho",   /* v1729 : basse +4,9 dB','soloTour1Muet:true, nappe:"sho", coupsNets:{sec:0.13, tient:2.25, temps:0.64},   /* v1771 : la guitare coupe net, un seul coup par mesure sonne */   /* v1729 : basse +4,9 dB')
rep('function playNylonMidi(midi, dur, relStart, vel){','let _coupNet=false;   // v1771 : pendant un coup net, la note dure exactement ce qu\'on demande\nfunction playNylonMidi(midi, dur, relStart, vel){')
rep('const d=Math.max(0.18, Math.min(1.8, dur||0.6));   // durée pilotée par le pattern','const d=_coupNet ? Math.max(0.04, dur) : Math.max(0.18, Math.min(1.8, dur||0.6));   // durée pilotée par le pattern')
rep('function _tenueGuitare(){ return (','function _tenueGuitare(){ return (typeof _coupNet!=="undefined" && _coupNet) ? 1.0 : (')
rep('''} else { // strum
g.hits.forEach(([beat,dur,sens])=>{
if(beat>=_barBeats-1e-6) return;
''','''} else { // strum
const _cn=(_isGrid && g===G.guitar && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.coupsNets) || null;
g.hits.forEach(([beat,dur,sens])=>{
if(beat>=_barBeats-1e-6) return;
if(_cn){   // v1771 — coup net : les cordes partent presque ensemble et s'arrêtent toutes au même instant (la main gauche se relève)
  const haut=(sens==="u"), tient=(beat===_cn.tient), total=tient ? _cn.temps*beatSec : Math.min(_cn.sec, 0.24*beatSec);
  const cordes=haut ? voicingMidi.slice(-4).reverse() : voicingMidi, sw=tient ? 0.008 : 0.004;
  const t0=Math.max(0.08, (barStartTime-now)+beat*beatSec+_gl(beat)+(Math.random()*2-1)*0.004), v=vel(0.5,beat)*(haut?0.72:1);
  _coupNet=true;
  try{ cordes.forEach((m,i)=>playGuitarMidi(m, Math.max(0.04, total-0.06-i*sw), t0+i*sw, v*(1-i*(haut?0.05:0.04)))); } finally{ _coupNet=false; }   // 0,06 s = l'extinction de l'échantillon
  return; }
''')
open(p,'w',encoding='utf-8').write(s); print("ok")
