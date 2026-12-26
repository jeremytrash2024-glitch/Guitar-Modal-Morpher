# python3 outils/patch1904.py [base v1903] — v1904 : « Échelle majeure harm. 4/7 · La mixolydien b2 » (Rock), Solo, Phrase et basse montés (Jérémy : « solo, basse et phrase trop faibles »). Elle n'avait aucun réglage : la mesure de v1902 ne regardait que les grilles à soloSon ou à synthé lead.
# Et le dossier Refaites : il a écouté la liste Rock jusqu'à elle, « tous les autres avant ça va » → les 15 grilles validées en sortent, celle-ci y entre en tête.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"rock-echhmaj-mixo-b2"'); z=fin_grille(s,a)
s=s[:a]+rep(s[a:z],'{id:"rock-echhmaj-mixo-b2",','{id:"rock-echhmaj-mixo-b2", soloDb:10, phraseDb:2.5, basseSortieDb:8.5,   /* v1904 : mesurés */')+s[z:]
i=s.index('const REFAITES="')+len('const REFAITES="'); j=s.index('"',i); L=s[i:j].split(' ')
OK='rock-un-doigt-re rock-timmons-lumiere-la rock-cinq-boites-la rock-tierce-hesite-la rock-sans-quinte-la rock-trois-boites-la rock-timmons-triade-glisse rock-timmons-mi-pedale rock-carlton-ii-v-devie rock-loureiro-tierce-qui-bouge rock-thammarat-soulevement rock-thammarat-dernier-refrain rock-fadiese-en-haut rock-re-ombre rock-re-soleil'.split()
assert all(x in L for x in OK)
s=s[:i]+' '.join(['rock-echhmaj-mixo-b2']+[x for x in L if x not in OK])+s[j:]
s=rep(s,'versions[id]="v1902 : Solo plus fort";','versions[id]=id==="rock-echhmaj-mixo-b2"?"v1904 : Solo, Phrase et basse plus forts":"v1902 : Solo plus fort";')
s=rep(s,'>v1903 · 26/12</div>','>v1904 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
