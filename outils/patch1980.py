# python3 outils/patch1980.py [base v1979] — v1980 : « Blast glacial », Sol m 3-x-5-3-3-x au lieu de Sol m/Si♭ (Jérémy : « l'autre Sol m. Laisse les autres » : Le quatuor sous la pluie et Bach, Toccata ne sont pas touchés).
# Le Ré garde exactement la même hauteur, il passe de la corde de Sol case 7 à la corde de Si case 3. À l'ouverture, la goutte de Ré est donc la note du haut de l'accord : rangs 2 et 3 échangés. Mélodies, basse (Sol) et volumes inchangés.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-black-blast"
i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('chords:['); L=g[a:].split('\n'); n=c=0
for q,l in enumerate(L):
    if '{name:"Gm/Bb",' not in l: continue
    n+=1; l=rep(l,'{name:"Gm/Bb",','{name:"Gm",'); l=rep(l,'voicing:"6-x-8-7-8-x"','voicing:"3-x-5-3-3-x"')
    l=re.sub(r'(basseLigne\d?:)(\[\[.*?\]\])',lambda m:m[1]+j([[x[0],x[1]+3]+x[2:] for x in json.loads(m[2])]),l)
    if 'groove:"metalSilence"' in l:
        c+=1; l=re.sub(r'(riff\d?:)(\[\[\[.*?\]\]\])',lambda m:m[1]+j([[h[:3]+[{2:3,3:2}.get(h[3],h[3])]+h[4:] for h in b] for b in json.loads(m[2])]),l)
    L[q]=l
assert (n,c)==(5,1),(n,c)
g=g[:a]+'\n'.join(L)
g=rep(g,'le Ré de la corde de Sol, case 7, sous Ré m, Si♭, Sol m, Mi♭ maj7 et La sus4.','le Ré de la corde de Sol, case 7, sous Ré m, Si♭, Mi♭ maj7 et La sus4 (sur Sol m, le même Ré est corde de Si, case 3).')
s=s[:i]+g+s[k:]; s=rep(s,'>v1979 · 31/12</div>','>v1980 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',g)[1]))
