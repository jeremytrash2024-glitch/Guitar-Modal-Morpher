# python3 outils/patch2026.py — v2026 : Jérémy, « Passe en stable » : « Two of Us, néo-soul » et sa basse de Stern validées, la liste « À écouter » est vide.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(); s=rep(s,'const REFAITES="fus-two-of-us"','const REFAITES=""'); s=rep(s,'>v2025 · 02/01</div>','>v2026 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
