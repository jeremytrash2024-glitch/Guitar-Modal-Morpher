# python3 outils/patch1984.py [base v1983] — v1984 : Sol m x-x-5-7-8-6 au lieu de 3-x-5-3-3-x dans trois grilles où la main est déjà cases 5 à 8 (Jérémy : « Ça me va »).
# Pas touchées : La dorien b2 (la même forme glisse d'un ton), La locrien #6 (la basse saute, Ré/Fa# juste après en case 2), Descente phrygienne et Ceux qui se croisent (escalier sur la corde de Mi grave ; ❤️ Préférées).
# Sans corde grave l'accord sort plus bas : force des coups × 1,35 (1,05 sur la nylon), mesuré au niveau des voisins. Mélodies et basses inchangées.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for ID in ('metal-echelle-phrygien','metal-echelle-locrien','metal-echharm-phrygien-dom'):
    F=1.05 if ID=='metal-echharm-phrygien-dom' else 1.35
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('chords:['); P=re.split(r'(?=\{name:")',g[a:]); n=0
    for q,c in enumerate(P):
        if 'voicing:"3-x-5-3-3-x"' not in c: continue
        n+=1; c=rep(c,'voicing:"3-x-5-3-3-x"','voicing:"x-x-5-7-8-6"')
        def f(m):
            R=json.loads(re.sub(r'(?<![\d])\.(\d)',r'0.\1',m[2])); return m[1]+j([[(h+[0,1])[:3]+[(h+[0])[3]]+[round((h[4] if len(h)>4 else 1)*F,2)] for h in b] for b in R])
        P[q]=re.sub(r'(riff\d?:)(\[\[\[.*?\]\]\])',f,c)
    assert n==1,(ID,n); s=s[:i]+g[:a]+''.join(P)+s[k:]
s=rep(s,'>v1983 · 31/12</div>','>v1984 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
