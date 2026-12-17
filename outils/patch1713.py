#!/usr/bin/env python3
"""v1713 — « gamme + arpège » : les pastilles pâles (le reste de la gamme) comptées depuis la fondamentale de l'accord, comme l'arpège
(Jérémy : « comment c'est possible qu'il y ait plusieurs 5 et plusieurs b7 ? » — les pâles étaient comptées depuis la tonique du mode ;
choix : tout compter depuis l'accord). Sur La m7 en Sol dorien : Ré = 11, Si♭ = b9, Fa = b13."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1712 · 17/12</div>', '>v1713 · 17/12</div>')
rep('''} else {
_arpFade=true;                        // gamme + arpège : le fond recule
}''', '''} else {
_arpFade=true;                        // gamme + arpège : le fond recule
if(_labelMode==="deg"){   // v1713 : comptée depuis la fondamentale de l'accord, comme l'arpège (tensions : b9 9 #9 11 #11 b13 13)
  const _sp=((_pc-_fbA.rootPc)%12+12)%12, _a=x=>_fbA.pcs.has((_fbA.rootPc+x)%12), _maj=_a(4), _q=_a(7);
  label=({0:"R",1:"b9",2:"9",3:(_maj?"#9":"b3"),4:"3",5:"11",6:(_q?"#11":"b5"),7:"5",8:(_q?"b13":"#5"),9:"13",10:"b7",11:"7"})[_sp]; }
}''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1713')
