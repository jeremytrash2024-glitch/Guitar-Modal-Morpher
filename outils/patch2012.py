# python3 outils/patch2012.py [base v2011] — v2012 : titre raccourci, il était coupé par le ♡ dans les Préférées : « La tierce absente », et « puis doublée, dans la langue de Mike Stern » dessous.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'name:"La tierce absente, puis doublée — dans la langue de Mike Stern"','name:"La tierce absente — puis doublée, dans la langue de Mike Stern"')
s=rep(s,'>v2011 · 01/01</div>','>v2012 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
