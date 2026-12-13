#!/usr/bin/env python3
"""v1659 — « Montée jazz » : justesse avec basse, nappe et chœurs (demande de Jérémy). Mesuré (justesse-symbolique.py, spectre-couches.py) :
1. Sous Sol 7, la basse jouait Ré – La – La♭ : sans fondamentale:"nom", elle part de la note la plus grave du doigté (10-x-9-10-8-x : le Ré).
   → fondamentale:"nom" : Sol – Ré – Ré♭ comme écrit.
2. La nappe ajoutait ses tensions : La sur Do m(maj7) (le La arrivait avant le geste Si → La), Ré + Mi♭ collés sur Do m6.
   → nappeAccord:true : la nappe joue les notes du doigté.
3. basseHarmoniques:-4 : la copie saturée de la contrebasse faisait sonner un Mi (3e harmonique du La, 5e du Do) contre le Mi♭ des accords mineurs.
   → basseHarmoniques:-24 (règle v1591).
4. Niveaux (couches.py, bande téléphone) : rythmique −34,4 dB sous une basse à −22,9 : la rythmique repasse devant (repère v1630).
Arguments : rythmeDb basseDb phraseDb soloDb (retenus : 16 13 2 9.5 → rythmique −23,7, sax −25,4, Solo ≈ −25,4, basse ≈ −28)."""
import sys
F = sys.argv[1]; RY, BA, PH, SO = sys.argv[2:6]
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1658 · 13/12</div>', '>v1659 · 13/12</div>')
rep('{id:"jz-montee-jazz", soloAuto:true, phraseAuto:true, phraseDb:-1, soloDb:7, basseSon:"uprightReel", basseDb:12, basseHarmoniques:-4, rythmeDb:6,',
    '{id:"jz-montee-jazz", fondamentale:"nom", nappeAccord:true, soloAuto:true, phraseAuto:true, phraseDb:%s, soloDb:%s, basseSon:"uprightReel", basseDb:%s, basseHarmoniques:-24, rythmeDb:%s,   /* v1659 : justesse (basse de Sol 7, nappe sans tensions, harmoniques de basse) ; niveaux mesurés : rythmique devant, Solo et sax juste dessous, basse en dessous */' % (PH, SO, BA, RY))
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F, RY, BA, PH, SO)
