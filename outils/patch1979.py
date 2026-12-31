# python3 outils/patch1979.py [base v1978] — v1979 : « Blast glacial — le Ré gelé », le Sol m x-10-8-7-8-x supprimé (Jérémy : « supprime moi ce Sol min parce que ce doigté je le déteste »).
# À la place : Sol m/Si♭ 6-x-8-7-8-x. On garde la main du Si♭, un doigt avance de deux cases (corde de Si, 6 → 8), et le Ré gelé ne bouge pas. La basse joue toujours Sol : mêmes notes, mélodies et volumes inchangés.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-black-blast"
i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('chords:['); L=g[a:].split('\n'); n=0
for q,l in enumerate(L):
    if '{name:"Gm",' not in l: continue
    n+=1; l=rep(l,'{name:"Gm",','{name:"Gm/Bb",'); l=rep(l,'voicing:"x-10-8-7-8-x"','voicing:"6-x-8-7-8-x"')
    # les lignes de basse se comptent depuis la note après la barre : trois demi-tons plus bas pour retrouver Sol
    L[q]=re.sub(r'(basseLigne\d?:)(\[\[.*?\]\])',lambda m:m[1]+j([[x[0],x[1]-3]+x[2:] for x in json.loads(m[2])]),l)
assert n==5,n
s=s[:i]+g[:a]+'\n'.join(L)+s[k:]
s=rep(s,'>v1978 · 31/12</div>','>v1979 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',n)
