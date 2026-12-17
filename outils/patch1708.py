#!/usr/bin/env python3
"""v1708 — le manche de la grille montre un VRAI arpège (Jérémy : « c'est seulement parfois un arpège et les qualités n'influencent pas
l'affichage » ; choix : « les deux » + « Arpège depuis » ne bougeait pas).
 1. Par défaut, l'arpège par tierces de l'accord dans sa gamme (R 3 5 7), et un bouton « Arpège : triade / 7e / 9e / 11e / 13e ».
 2. Un choix « Qualité » à la main (m, m7, m9, m11, m6, maj7, maj9, maj7#11, 6/9, 7, 9, 13, 7sus4, 7alt, m7♭5, dim7), posé sur la
    fondamentale de l'accord en cours ; « auto » = par tierces.
 3. « Arpège depuis : R / 3 / 5 / 7 » marche aussi pendant la lecture et à l'arrêt : l'arpège gardé (_fbArp) est recalculé à chaque dessin."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1707 · 17/12</div>', '>v1708 · 17/12</div>')
# 3. l'arpège gardé se recalcule (réglages pris en compte tout de suite)
rep('''function _fbArpCourant(){   // v1542 : à l'arrêt (Jérémy : « arpège est activé et ça change rien »), l'accord en cours de la grille choisie, sinon l'arpège du mode
if(_fbArp) return _fbArp;''', '''function _fbArpCourant(){   // v1542 : à l'arrêt (Jérémy : « arpège est activé et ça change rien »), l'accord en cours de la grille choisie, sinon l'arpège du mode
if(_fbArp){ if(_fbArp._ch){ try{ const r=_fbArpDepuisAccord(_fbArp._ch); if(r){ r._ch=_fbArp._ch; return r; } }catch(e){} } return _fbArp; }   // v1708 : recalculé (réglages d'arpège pris tout de suite)''')
rep('''if(_fbArpMode>0) _fbArp=_fbArpDepuisAccord(c);''', '''if(_fbArpMode>0){ _fbArp=_fbArpDepuisAccord(c); if(_fbArp) _fbArp._ch=c; }   // v1708''')
rep('''_fbArp=_fbArpDepuisAccord(chord);
        _feelAccordAffiche=chord;''', '''_fbArp=_fbArpDepuisAccord(chord); if(_fbArp) _fbArp._ch=chord;   // v1708
        _feelAccordAffiche=chord;''')
# 1-2. construction de l'arpège
rep('''if(_fbArpDepuis>0 && chord && chord.name){ try{ const sp=_arpSuperpose(chord); if(sp) return sp; }catch(e){} }   // v1705''',
    '''if(chord && chord.name){ try{ const ar=_arpConstruire(chord); if(ar) return ar; }catch(e){} }   // v1708 : un vrai arpège (par tierces, ou qualité choisie)''')
rep('''function _fbArpDepuisAccord(chord){''', '''/* v1708 — l'arpège affiché : par tierces dans la gamme de l'accord (triade → 13e), depuis R/3/5/7, ou une qualité choisie */
var _fbArpExt=4, _fbArpQual="auto";
try{ _fbArpExt=+(localStorage.getItem("gmmArpExt")||4)||4; if(_fbArpExt<3||_fbArpExt>7) _fbArpExt=4; _fbArpQual=localStorage.getItem("gmmArpQual")||"auto"; }catch(e){}
const _ARP_EXT_NOM={3:"triade",4:"7e",5:"9e",6:"11e",7:"13e"};
const _ARP_QUAL={   // demi-tons → degré écrit
 "m":{0:"R",3:"b3",7:"5"}, "m7":{0:"R",3:"b3",7:"5",10:"b7"}, "m9":{0:"R",3:"b3",7:"5",10:"b7",2:"9"}, "m11":{0:"R",3:"b3",7:"5",10:"b7",2:"9",5:"11"},
 "m6":{0:"R",3:"b3",7:"5",9:"6"}, "m(maj7)":{0:"R",3:"b3",7:"5",11:"7"},
 "maj":{0:"R",4:"3",7:"5"}, "maj7":{0:"R",4:"3",7:"5",11:"7"}, "maj9":{0:"R",4:"3",7:"5",11:"7",2:"9"}, "maj7#11":{0:"R",4:"3",7:"5",11:"7",6:"#11"}, "6/9":{0:"R",4:"3",7:"5",9:"6",2:"9"},
 "7":{0:"R",4:"3",7:"5",10:"b7"}, "9":{0:"R",4:"3",7:"5",10:"b7",2:"9"}, "13":{0:"R",4:"3",10:"b7",2:"9",9:"13"}, "7sus4":{0:"R",5:"4",7:"5",10:"b7"},
 "7alt":{0:"R",4:"3",10:"b7",1:"b9",3:"#9",6:"b5",8:"b13"}, "m7b5":{0:"R",3:"b3",6:"b5",10:"b7"}, "dim7":{0:"R",3:"b3",6:"b5",9:"bb7"} };
function _arpConstruire(chord){
 const k=(typeof kvParseChord==="function") ? kvParseChord(chord && chord.name) : null; if(!k) return null;
 const rc=((k.root%12)+12)%12, NN=["C","Db","D","Eb","E","F","F#","G","Ab","A","Bb","B"];
 if(_fbArpQual && _fbArpQual!=="auto" && _ARP_QUAL[_fbArpQual]){   // qualité choisie, sur la fondamentale de l'accord
   const L=_ARP_QUAL[_fbArpQual];
   return {pcs:new Set(Object.keys(L).map(x=>(rc+(+x))%12)), rootPc:rc, labels:L, nom:NN[rc]+(_fbArpQual==="maj"?"":_fbArpQual)+" sur "+chord.name, centre:_arpCentre(chord)};
 }
 const g=(typeof _activeGrid!=="undefined" && _activeGrid) || null;
 const L=[...new Set(_soloScalePcs(chord, g))].map(p=>((p-rc)%12+12)%12).sort((a,b)=>a-b); if(L.length!==7 || L[0]!==0) return null;   // gamme à 7 notes sur la fondamentale
 const d0=[0,2,4,6].includes(_fbArpDepuis)?_fbArpDepuis:0, n=(d0>0)?4:_fbArpExt;   // depuis la 3/5/7 : l'arpège de 4 notes (Gardiner)
 const DEG={0:{0:"R"},1:{1:"b9",2:"9",3:"#9"},2:{3:"b3",4:"3"},3:{5:"11",6:"#11"},4:{6:"b5",7:"5",8:"#5"},5:{8:"b13",9:"13"},6:{9:"bb7",10:"b7",11:"7"}};
 const labels={}, pcs=[]; for(let j=0;j<n;j++){ const deg=(d0+2*j)%7, sm=L[deg]; pcs.push((rc+sm)%12); labels[sm]=(DEG[deg]||{})[sm]||SEMITONE_DEGREE_LABELS[sm]; }
 if(n<=4 && d0===0){ if(labels[9]==="13") labels[9]="6"; }   // 7e : rien au-delà de la 7
 const base=L[d0], iv=[0,2,4,6].map(j=>((L[(d0+j)%7]-base)%12+12)%12).join();
 const Q={"0,4,7,11":"maj7","0,4,7,10":"7","0,3,7,10":"m7","0,3,6,10":"m7b5","0,3,7,11":"m(maj7)","0,4,8,11":"maj7#5","0,3,6,9":"dim7"}[iv]||"";
 const nom = d0>0 ? NN[(rc+base)%12]+Q+" depuis la "+({2:"3",4:"5",6:"7"}[d0]) : chord.name.split("/")[0]+" · "+_ARP_EXT_NOM[n];
 return {pcs:new Set(pcs), rootPc:rc, ordrePc:(rc+base)%12, labels, nom, centre:_arpCentre(chord)};
}
function _fbArpDepuisAccord(chord){''')
# étiquettes : celles de l'arpège construit
rep('''if(_labelMode==="deg") label=(_fbA.gardiner && ({1:"b9",2:"9",5:"11",6:_fbA.b5?"b5":"#11",8:"b13",9:"13"})[_semi]) || ''',
    '''if(_labelMode==="deg") label=(_fbA.labels && _fbA.labels[_semi]) || (_fbA.gardiner && ({1:"b9",2:"9",5:"11",6:_fbA.b5?"b5":"#11",8:"b13",9:"13"})[_semi]) || ''')
# boutons : « Arpège : 7e » et « Qualité »
rep('''        <button class="pill-btn" id="boardDepuisBtn"''', '''        <button class="pill-btn" id="boardExtBtn" type="button" title="Arpège par tierces : triade, 7e, 9e, 11e, 13e" style="display:none">Arpège : 7e</button>
        <select class="pill-btn" id="boardQualSel" title="Qualité de l'arpège, posée sur la fondamentale de l'accord en cours (auto = par tierces dans la gamme)" style="display:none"></select>
        <button class="pill-btn" id="boardDepuisBtn"''')
rep('''  if(!d.dataset.br){ d.dataset.br="1"; d.addEventListener("click",()=>{ _fbArpDepuis=({0:2,2:4,4:6,6:0})[_fbArpDepuis];''',
    '''  { const e=document.getElementById("boardExtBtn"), q=document.getElementById("boardQualSel"), auto=(_fbArpQual==="auto");   // v1708
    if(e){ e.style.display=(_fbArpMode>0 && auto && _fbArpDepuis===0)?"":"none"; e.textContent="Arpège : "+_ARP_EXT_NOM[_fbArpExt]; e.style.border="2px solid #19e0ff"; e.style.color="#19e0ff"; e.style.background="transparent"; e.style.fontWeight="700";
      if(!e.dataset.br){ e.dataset.br="1"; e.addEventListener("click",()=>{ _fbArpExt=_fbArpExt>=7?3:_fbArpExt+1; try{ localStorage.setItem("gmmArpExt",String(_fbArpExt)); }catch(x){} _syncArpBtn(); if(typeof renderFretboard==="function") renderFretboard(); }); } }
    if(q){ q.style.display=_fbArpMode>0?"":"none"; q.style.border="2px solid #19e0ff"; q.style.color="#19e0ff"; q.style.background="#151826"; q.style.fontWeight="700";
      if(!q.dataset.br){ q.dataset.br="1"; [["auto","Qualité : auto"]].concat(Object.keys(_ARP_QUAL).map(x=>[x,"Qualité : "+x.replace("b5","♭5")])).forEach(([v,t])=>q.appendChild(new Option(t,v)));
        q.addEventListener("change",()=>{ _fbArpQual=q.value; try{ localStorage.setItem("gmmArpQual",_fbArpQual); }catch(x){} _syncArpBtn(); if(typeof renderFretboard==="function") renderFretboard(); }); }
      q.value=_fbArpQual; }
    d.style.display=(_fbArpMode>0 && auto)?"":"none"; }
  if(!d.dataset.br){ d.dataset.br="1"; d.addEventListener("click",()=>{ _fbArpDepuis=({0:2,2:4,4:6,6:0})[_fbArpDepuis];''')
rep('''   const deg={0:0,1:1,2:1,3:2,4:2,5:3,6:d6,7:4,8:d8,9:5,10:6,11:6}[s];''', '''   let deg={0:0,1:1,2:1,3:2,4:2,5:3,6:d6,7:4,8:d8,9:5,10:6,11:6}[s];
   if(an.labels && o===an.rootPc && an.labels[s]){ const lb=an.labels[s].replace(/[b#]/g,""); const D={R:0,"9":1,"2":1,"3":2,"4":3,"11":3,"5":4,"6":5,"13":5,"7":6}; if(lb in D) deg=D[lb]; }   // v1708 : le degré écrit''')
rep('const sc=ob*1000+pcs*100+v.length-Math.abs(a+(N-1)/2-ctr);', 'const sc=ob*1000+pcs*100+0.2*v.length-Math.abs(a+(N-1)/2-ctr);   /* v1708 : au plus près de l accord avant le nombre de pastilles */')
open(F, 'w', encoding='utf-8').write(s); print('OK v1708')
