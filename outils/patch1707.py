#!/usr/bin/env python3
"""v1707 — le nom de l'arpège sous le manche écrit ses notes comme une gamme : une lettre par degré depuis la fondamentale
(Sol m11 : Sol · Si♭ · Do · Ré · Fa, et plus « La# ») — vu par Jérémy sur « So What en quartes »."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1706 · 17/12</div>', '>v1707 · 17/12</div>')
rep('''    const _o=(typeof _an.ordrePc==="number")?_an.ordrePc:_an.rootPc, ordre=[..._an.pcs].map(pc=>((pc-_o)%12+12)%12).sort((a,b)=>a-b).map(s=>fr((_o+s)%12));   // v1553''',
'''    const _o=(typeof _an.ordrePc==="number")?_an.ordrePc:_an.rootPc, ordre=[..._an.pcs].map(pc=>((pc-_o)%12+12)%12).sort((a,b)=>a-b).map(s=>_arpEpeler(_an, _o, s) || fr((_o+s)%12));   // v1553 ; v1707 : une lettre par degré''')
rep('''function renderFretboard(){''', '''/* v1707 — une lettre par degré depuis la fondamentale de l'arpège (Sol m11 : Si♭, pas La#) */
function _arpEpeler(an, o, s){
 try{ const m=/^([A-G])([b#]?)/.exec(String(an.nom||"")); if(!m) return null;
   const LET="CDEFGAB", NAT=[0,2,4,5,7,9,11], FR={C:"Do",D:"Ré",E:"Mi",F:"Fa",G:"Sol",A:"La",B:"Si"};
   const r0=(NAT[LET.indexOf(m[1])]+(m[2]==="#"?1:m[2]==="b"?-1:0)+12)%12; if(r0!==o) return null;   // le nom doit bien nommer la note de départ
   const S=new Set([...an.pcs].map(pc=>((pc-o)%12+12)%12));
   const nm=String(an.nom||""), d6=/#11|♯11/.test(nm)?3:/b5|dim|°|ø/.test(nm)?4:(S.has(7)?3:4), d8=/#5|aug|[+]/.test(nm)?4:/b13|b6/.test(nm)?5:(S.has(7)?5:4);
   const deg={0:0,1:1,2:1,3:2,4:2,5:3,6:d6,7:4,8:d8,9:5,10:6,11:6}[s];
   const L=(LET.indexOf(m[1])+deg)%7, d=((((o+s)%12)-NAT[L])%12+12)%12, acc=d===0?"":d===1?"#":d===11?"♭":d===2?"##":d===10?"♭♭":null;
   return acc===null ? null : FR[LET[L]]+acc;
 }catch(e){ return null; }
}
function renderFretboard(){''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1707')
