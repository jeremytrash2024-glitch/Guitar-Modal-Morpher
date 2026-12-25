# python3 outils/patch1889.py [base v1888] — v1889 : « La mineur harmonique » dans le son de sa jumelle (oui de Jérémy sur v1887). Tout est repris de « La majeure harmonique » :
# mêmes instruments, même mélodie, même basse, mêmes niveaux ; seul le Do# devient Do. Une note raccourcie : le Si sur Fa maj7 (tenu, il frottait contre le Do de l'accord).
import sys,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"cin-la-majeur-harmonique"'); g=s[a:fin_grille(s,a)]
g=rep(g,'cin-la-majeur-harmonique','cin-la-mineur-harmonique'); g=g.replace('A:harmonicMajor:0','A:harmonicMinor:0').replace('"C#5"','"C5"').replace('"C#6"','"C6"'); assert '"C#' not in g
g=rep(g,'{name:"Amaj7",beats:8,voicing:"5-x-6-6-5-x"','{name:"Am(maj7)",beats:8,voicing:"5-x-6-5-5-x"'); g=rep(g,'{name:"Fmaj7#5",beats:8,voicing:"x-x-3-6-5-5"','{name:"Fmaj7",beats:8,voicing:"x-x-3-5-5-5"')
# basse : la tierce de La (4 → 3) et la quinte de Fa (8 → 7) deviennent Do
i=g.index('{name:"Am(maj7)"'); k=g.index('{name:"E7b9/G#"'); m=g.index('{name:"Fmaj7"'); n=g.index('{name:"E7",')
def basse_(t,x,y): return re.sub(r'basseLigne2?:\[\[.*?\]\]',lambda q:re.sub(r'(\[[\d.]+,)%d(,)'%x,r'\g<1>%d\2'%y,q.group(0)),t)
g=g[:i]+basse_(g[i:k],4,3)+g[k:m]+basse_(g[m:n],8,7)+g[n:]
g=rep(g,'["B4",17.0,1.0],["E5",18.0,1.0]','["B4",17.0,0.5],["E5",17.5,1.5]')
g=re.sub(r'name:"La majeure harmonique[^"]*"','name:"La mineur harmonique — le Mi ne bouge pas, la basse saute la seconde augmentée"',g,count=1)
g=re.sub(r'desc:"[^"]*"','desc:"Le geste : la main reste entre les cases 3 et 7, et le Mi, case 5 sur la corde de Si, ne bouge jamais. La basse descend La, Sol#, saute à Fa, puis Mi. Au premier tour, la mélodie suit le doigt de la corde de Sol : Do, Si, Do, Ré ; au deuxième, elle revient toujours au Mi. Pour improviser : La mineur harmonique partout. Sa jumelle, « La majeure harmonique », joue la même chose avec Do# : écoute-les l\'une après l\'autre."',g,count=1)
g=re.sub(r'/\* v1887 :.*?\*/','/* v1889 : la jumelle de cin-la-majeur-harmonique, Do# → Do */',g,count=1)
b=s.index('{id:"cin-la-mineur-harmonique"'); s=s[:b]+g+s[fin_grille(s,b):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-la-mineur-harmonique","v1889 : la mineur harmonique — la jumelle : même mélodie, même basse, le Do# devient Do (Cinéma)"],   // v1889\n')
s=rep(s,'>v1888 · 25/12</div>','>v1889 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
