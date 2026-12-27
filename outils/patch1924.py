# python3 outils/patch1924.py [base v1923] — v1924 : 🩺 Tester le son (bas de l'accueil, ou ?testson dans l'adresse). Jérémy, tablette, v1923 : « ça hache toujours ». On arrête de deviner : l'appareil mesure lui-même.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1923 · 27/12<','>v1924 · 27/12<')
J=open('outils/test1924/ts.js',encoding='utf-8').read(); C=open('outils/test1924/ts.css',encoding='utf-8').read()
s=rep(s,'<script>\n// v1875 — clavier (et pédale','<style>'+C+'</style>\n<script>\n'+J+'</script>\n<script>\n// v1875 — clavier (et pédale')
open('essai/complet.html','w',encoding='utf-8').write(s)
