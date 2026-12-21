import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1772 — la guitare qui coupe net (v1771, « ça groove, exactement ce que je recherchais ») sur 5 autres grilles : Le doigt qui descend
# (même rythme que So What en quartes), 2 Fusion droite et 2 Jazz à écouter. Le coup long se tait juste avant la caisse (Fusion) ou le 2 (Jazz).
rep('>v1771 · 21/12</div>','>v1772 · 21/12</div>')
A='''  const haut=(sens==="u"), tient=(beat===_cn.tient), total=tient ? _cn.temps*beatSec : Math.min(_cn.sec, 0.24*beatSec);
  const cordes=haut ? voicingMidi.slice(-4).reverse() : voicingMidi, sw=tient ? 0.008 : 0.004;
  const t0=Math.max(0.08, (barStartTime-now)+beat*beatSec+_gl(beat)+(Math.random()*2-1)*0.004), v=vel(0.5,beat)*(haut?0.72:1);
  _coupNet=true;
  try{ cordes.forEach((m,i)=>playGuitarMidi(m, Math.max(0.04, total-0.06-i*sw), t0+i*sw, v*(1-i*(haut?0.05:0.04)))); } finally{ _coupNet=false; }   // 0,06 s = l'extinction de l'échantillon
'''
rep('''if(_cn){   // v1771 — coup net : les cordes partent presque ensemble et s'arrêtent toutes au même instant (la main gauche se relève)
'''+A+'  return; }\n','if(_cn){ _frapperNet(beat, sens, 0.5); return; }\n')
rep('''const _cn=(_isGrid && g===G.guitar && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.coupsNets) || null;
g.hits.forEach''','g.hits.forEach')
rep('if(g.mode==="djent"){\ng.hits.forEach','''const _cn=(_isGrid && g===G.guitar && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.coupsNets) || null;
const _frapperNet=(beat,sens,base)=>{   // v1771 — coup net : les cordes partent presque ensemble et s'arrêtent toutes au même instant (la main gauche se relève) ; v1772 : partagé par strum et comp
'''+A.replace('vel(0.5,beat)','vel(base,beat)')+'''};
if(g.mode==="djent"){
g.hits.forEach''')
rep('''_ch.forEach(([beat,dur])=>{
const v=vel(0.60,beat);''','''_ch.forEach(([beat,dur])=>{
if(_cn){ if(beat<_barBeats-1e-6) _frapperNet(beat, "", 0.60); return; }   // v1772
const v=vel(0.60,beat);''')
def champ(id,c): rep('{id:"%s",'%id,'{id:"%s", coupsNets:%s,'%(id,c))
champ('fus-sixte-doigt','{sec:0.13, tient:2.25, temps:0.64}')
for i in ('fus-just-two-of-us','fus-quartes-basse'): champ(i,'{sec:0.14, tient:0, temps:0.85}')
for i in ('jz-so-what-deplace','jz-basse-marche'): champ(i,'{sec:0.16, tient:0, temps:0.8}')
# Quatre notes, quatre basses : jamais mesurée, la rythmique était à −42 dB (basse −27,6) : presque inaudible au téléphone
rep('{id:"fus-quartes-basse", coupsNets','{id:"fus-quartes-basse", rythmeDb:20, coupsNets')
open(p,'w',encoding='utf-8').write(s); print("ok")
