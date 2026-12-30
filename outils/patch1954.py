# python3 outils/patch1954.py [base v1953] — v1954 : La dorien b2, plus de rythmique saturée (Jérémy : « Je n'aime pas le son de la guitare rythmique saturé »). Guitare claire, celle du serpent (v1949, « très bien »), même rythme, mêmes accords, mêmes mélodies.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html')
i=s.index('{id:"metal-echmel-dorien-b2"'); k=fin_grille(s,i); g=s[i:k]
g=rep(g,'son:"crunch",','',8); g=rep(g,'guitare:"electric", nappeAccord','guitare:"electric", echo:true, nappeAccord')
g=rep(g,'Ensuite la saturation se tait : trois doigts','Ensuite la guitare passe en arpèges : trois doigts'); g=rep(g,'/* v1953 : réécrite */','/* v1953 : réécrite ; v1954 : guitare claire partout */')
g=rep(g,'rythmeDb:8,','rythmeDb:7,')
s=s[:i]+g+s[k:]
s=rep(s,'guitar:{mode:"strum",db:-10,hits:[[0,1.4],[1.5,1.4],[3,.9]]}}','guitar:{mode:"strum",db:1,hits:[[0,1.4],[1.5,1.4],[3,.9]]}}')
s=rep(s,'v1953 : La dorien b2 réécrite — un ton, un ton, un demi-ton, saturé puis clair, sax et guitare (Metal)','v1954 : La dorien b2 réécrite — un ton, un ton, un demi-ton, sax et guitare saturée (Metal)')
s=rep(s,'>v1953 · 30/12</div>','>v1954 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
