# python3 outils/patch1983.py [base v1982] — v1983 : Fa# m et Sol m plus confortables, sans barré (Jérémy : « pour ces accords, si tu trouves un autre doigté plus confortable je suis preneur »).
# Forme x-x-N-(N+2)-(N+3)-(N+1), celle qu'il a validée dans « La ronde des six ». Le quatuor : Fa# m x-x-4-6-7-5 (Do# corde de Sol case 6 commun avec La aug/Fa). Blast glacial : Sol m x-x-5-7-8-6 (le Ré gelé revient corde de Sol case 7).
# À l'ouverture de Blast, le Ré est maintenant le rang 1 : rangs 3→1, 1→2, 2→3. Mélodies, basses et volumes inchangés.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"bea-quatuor-pluie"'); k=fin_grille(s,i); g=s[i:k]
g=rep(g,'voicing:"2-x-4-2-2-x"','voicing:"x-x-4-6-7-5"')
g=rep(g,"la main monte de la case 2 à la case 6 ; La et Do# gardent la même hauteur, le Fa# descend sur le Fa.","le Do# (corde de Sol, case 6) reste, et sur la corde de Si le Fa# descend d'une case sur le Fa.")
s=s[:i]+g+s[k:]
i=s.index('{id:"metal-black-blast"'); k=fin_grille(s,i); g=s[i:k]; a=g.index('chords:['); L=g[a:].split('\n'); n=c=0
for q,l in enumerate(L):
    if '{name:"Gm",' not in l: continue
    n+=1; l=rep(l,'voicing:"3-x-5-3-3-x"','voicing:"x-x-5-7-8-6"')
    if 'groove:"metalSilence"' in l:
        c+=1; l=re.sub(r'(riff\d?:)(\[\[\[.*?\]\]\])',lambda m:m[1]+j([[h[:3]+[{3:1,1:2,2:3}.get(h[3],h[3])]+h[4:] for h in b] for b in json.loads(m[2])]),l)
    # sans corde grave, l'accord sort 3 dB plus bas que ses voisins : force des coups × 1,35
    l=re.sub(r'(riff\d?:)(\[\[\[.*?\]\]\])',lambda m:m[1]+j([[h[:4]+[round((h[4] if len(h)>4 else 1)*1.35,2)] for h in b] for b in json.loads(m[2])]),l)
    L[q]=l
assert (n,c)==(5,1),(n,c)
g=g[:a]+'\n'.join(L); g=rep(g,'sous Ré m, Si♭, Mi♭ maj7 et La sus4 (sur Sol m, le même Ré est corde de Si, case 3).','sous Ré m, Si♭, Sol m, Mi♭ maj7 et La sus4.')
s=s[:i]+g+s[k:]; s=rep(s,'>v1982 · 31/12</div>','>v1983 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
