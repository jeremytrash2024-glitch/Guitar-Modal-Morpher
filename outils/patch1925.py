# python3 outils/patch1925.py [base v1924] — v1925 : test long du son (2 min 30, manche visible). Jérémy : « ça met environ une minute avant de hacher ». Code dans outils/test1924/ (le patch 1924 lit donc aussi cette version).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1924 · 27/12<','>v1925 · 27/12<')
J=open('outils/test1924/ts.js',encoding='utf-8').read(); C=open('outils/test1924/ts.css',encoding='utf-8').read()
a=s.index('<style>/* v1924 — 🩺 Tester le son */'); b=s.index('<script>\n// v1875 — clavier (et pédale',a)
s=s[:a]+'<style>'+C+'</style>\n<script>\n'+J+'</script>\n'+s[b:]
open('essai/complet.html','w',encoding='utf-8').write(s)
