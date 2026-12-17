#!/usr/bin/env python3
"""v1699 — Rafales d'arpège (Chris Brooks, choix de Jérémy : triade ou 7e au choix ; sweep sur 5 cordes + hammer en haut ;
l'interrupteur ⚡ Rafales des grilles suit la carte)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1698 · 17/12</div>', '>v1699 · 17/12</div>')
rep('const RF={ton:"A", mode:1, corde:1, pos:0, palier:1, tempo:80, sens:1, clic:true};',
    'const RF={ton:"A", mode:1, corde:1, pos:0, palier:1, tempo:80, sens:1, clic:true, matiere:"gamme"};   // v1699 : matiere = gamme | triade | 7e')
rep('''function bloc(o){
 o=Object.assign({}, RF, o||{});
 const tonPc''', '''/* v1699 — l'arpège de l'accord bâti sur le degré « pos » du mode : fondamentale sur la corde de La (case 3 à 14),
   une note par corde jusqu'au Mi aigu (R 5 R|7 3 5), puis un hammer sur le Mi aigu (R|7 à l'octave) */
function arpIntervalles(o){
 const iv=modeIv(o.mode), at=k=>((iv[(o.pos+k)%7]-iv[o.pos])%12+12)%12;
 return {tierce:at(2), quinte:at(4), septieme:at(6)};
}
function nomAccord(o){
 const {tierce:t, quinte:q, septieme:s7}=arpIntervalles(o), base=NOMS[(NOTES.indexOf(o.ton)+modeIv(o.mode)[o.pos])%12];
 if(o.matiere==="7e") return base+({"4,7,11":" maj7","4,7,10":" 7","3,7,10":" m7","3,6,10":" m7♭5","3,7,11":" m(maj7)","4,8,11":" maj7♯5","3,6,9":" dim7"}[[t,q,s7].join()]||"");
 return base+({"4,7":"","3,7":" m","3,6":" dim","4,8":" aug"}[[t,q].join()]||"");
}
function arpBloc(o){
 const tonPc=NOTES.indexOf(o.ton), iv=modeIv(o.mode), r=(tonPc+iv[o.pos])%12;
 const {tierce:t, quinte:q, septieme:s7}=arpIntervalles(o), sept=o.matiere==="7e";
 let f=((r-OUV[1])%12+12)%12; if(f<2) f+=12;
 const racine=OUV[1]+f;
 const pas=[[1,0,0],[2,q,4],[3,sept?s7:12,sept?6:0],[4,12+t,2],[5,12+q,4],[5,sept?12+s7:24,sept?6:0]];   // [corde, intervalle, décalage de degré]
 return pas.map(([c,i,dk])=>{ const midi=racine+i, k=(o.pos+dk)%7, rel=((i%12)+12)%12;
   return {midi, corde:c, fret:midi-OUV[c], deg:k, iv:rel, nom:epeler(midi%12, k, o), lab:degNom(rel, rel===6&&q===6?6:-1).replace("#4","b5")}; });
}
function bloc(o){
 o=Object.assign({}, RF, o||{});
 if(o.matiere==="triade" || o.matiere==="7e") return arpBloc(o);
 const tonPc''')
rep('''function rafale(o){
 o=Object.assign({}, RF, o||{});
 const B=bloc(o), n=PALIERS[o.palier-1]||3;
 return''', '''function rafale(o){
 o=Object.assign({}, RF, o||{});
 const B=bloc(o), n=PALIERS[o.palier-1]||3;
 if(B.length===6){   // v1699 : arpège — 6 notes à l'aller ; au palier 3, on redescend de deux (pull-off, puis la corde de Si)
   const al=o.sens>0 ? B : B.slice().reverse(); return n+1<=6 ? al.slice(0,n+1) : al.concat([al[4],al[3]]); }
 return''')
rep('''const p=document.querySelector('#rfManche .rf-pt[data-i="'+x.i+'"]'); if(p) p.classList.add("rf-joue");''',
    '''const p=document.querySelector('#rfManche .rf-pt[data-m="'+x.midi+'"]'); if(p) p.classList.add("rf-joue");''')
rep('''g+=`<circle class="rf-pt" data-i="${i}" cx''', '''g+=`<circle class="rf-pt" data-i="${i}" data-m="${x.midi}" cx''')
rep('''document.querySelectorAll("#rfCordes .rf-choix").forEach(b=>b.classList.toggle("on", +b.dataset.c===RF.corde));''',
    '''document.querySelectorAll("#rfCordes .rf-choix").forEach(b=>b.classList.toggle("on", +b.dataset.c===RF.corde));
 const arp=RF.matiere==="triade"||RF.matiere==="7e";
 document.querySelectorAll("#rfMat .rf-choix").forEach(b=>b.classList.toggle("on", b.dataset.x===RF.matiere)); $("rfCordes").style.display=arp?"none":"";''')
rep('''$("rfPos").textContent="Départ sur le "''', '''$("rfPos").textContent=arp ? "Arpège du "+degNom(modeIv(RF.mode)[RF.pos], RF.mode)+" · "+nomAccord(RF) : "Départ sur le "''')
rep('''const parC=[RF.corde,RF.corde+1,RF.corde+2].map(''', '''const parC=[...new Set(B.map(x=>x.corde))].map(''')
rep('''$("rfRafale").innerHTML=`${NOMS[tonPc]} ${MODES[RF.mode]} · <b>''', '''$("rfRafale").innerHTML=`${NOMS[tonPc]} ${MODES[RF.mode]}${arp?" · arpège de "+nomAccord(RF):""} · <b>''')
rep(''' <div class="rf-ligne" id="rfCordes"></div>''', ''' <div class="rf-ligne" id="rfMat"></div>
 <div class="rf-ligne" id="rfCordes"></div>''')
rep(''' $("rfPosM").addEventListener("click",''', ''' [["gamme","Gamme"],["triade","Arpège · triade"],["7e","Arpège · 7e"]].forEach(([x,t])=>{ const b=document.createElement("button"); b.className="rf-choix"; b.dataset.x=x; b.textContent=t; b.addEventListener("click",()=>{ RF.matiere=x; sauver(); rendre(); }); $("rfMat").appendChild(b); });   // v1699
 $("rfPosM").addEventListener("click",''')
rep('''window._raf={ouvrir, fermer, rendre, etat:RF, bloc, rafale, calendrier, modeIv, PALIERS, arreter};''',
    '''window._raf={ouvrir, fermer, rendre, etat:RF, bloc, rafale, calendrier, modeIv, PALIERS, arreter, nomAccord};''')
# grilles : l'interrupteur suit la carte (arpège = notes de l'accord en cours)
rep('''if(dernier){ const c=_rafCible(nx); if(c!==null) _rafApproche(c, _soloScalePcs(ch,gr), n, RF.sens||1)''',
    '''const _arp=(RF.matiere==="triade"||RF.matiere==="7e"), _k=_arp && typeof kvParseChord==="function" ? kvParseChord(ch.name) : null;   // v1699 : en arpège, les notes de l'accord en cours
  const _pcs=_k ? [...new Set(_k.iv.map(x=>((x%12)+12)%12).filter(x=>x===0||x===3||x===4||x===6||x===7||x===8||(RF.matiere==="7e"&&(x===9||x===10||x===11))))].map(x=>(_k.root+x)%12) : _soloScalePcs(ch,gr);
  if(dernier){ const c=_rafCible(nx); if(c!==null) _rafApproche(c, _pcs, n, RF.sens||1)''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1699')
