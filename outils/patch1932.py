# python3 outils/patch1932.py [base v1931] — v1932 : le dossier provisoire « 🔁 Refaites » ne se montre que dans l'essai (adresse …/essai/…). Jérémy : « passe en stable » ; c'est son atelier, pas à montrer à ceux à qui il partage l'app.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1931 · 28/12</div>','>v1932 · 28/12</div>')
s=rep(s,'function _groupeRefaites(){\n','function _groupeRefaites(){\n  if(!/\\/essai\\//.test(location.pathname)) return null;   // v1932 : l\'atelier reste dans l\'essai\n')
s=rep(s,'"jz-echmel-melodique jz-echmel-altere','"jz-echmel-altere') if '"jz-echmel-melodique jz-' in s else s
open('essai/complet.html','w',encoding='utf-8').write(s)
