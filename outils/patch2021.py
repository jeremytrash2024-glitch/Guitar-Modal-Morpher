# python3 outils/patch2021.py — v2021 : Jérémy, « Passe en stable » : les six de la v2020 et les cinq Funk au nouveau son de basse sont validées, la liste « À écouter » est vide (elle ne s'affiche plus).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(); a=s.index('const REFAITES="')+16; b=s.index('"',a); print('sorties :',len(s[a:b].split())); s=s[:a]+s[b:]
s=rep(s,'>v2020 · 02/01</div>','>v2021 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s)
