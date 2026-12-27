# python3 outils/patch1926.py [base v1925] — v1926 : plus rien ne se charge pendant qu'une grille joue. Tablette de Jérémy (4 cœurs, 4 Go), test long : vitesse stable, mais 4 trous et l'écran bloqué 238 ms entre 45 et 60 s.
# Cause : depuis v1646, la première grille lancée faisait venir EN MÉMOIRE les 18 banques de sons (environ 12 Mo), une par une ; Chrome finissait par un grand ménage de mémoire sur plusieurs cœurs (trace : 4 en 100 s, 0 sans).
# Depuis v1872 les sons sont gardés dans l'appareil par sw.js : ce chargement ne sert plus. Une grille ne prend que ses banques, à l'ouverture ; et la mise en réserve (hors.js) attend l'arrêt.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1925 · 27/12<','>v1926 · 27/12<')
a=s.index("// Après la 1re grille lancée : les autres banques arrivent une par une"); b=s.index("window._sonsCharger(noms[i++]).then(()=>setTimeout(suivant,1500)); };",a); c=s.index('\n',s.index('suivant',b+80)); fin=s[a:c+1]
print(fin)
s=s[:a]+"// v1926 — plus de préchargement des autres banques pendant la lecture (v1646) : 12 Mo en mémoire, puis un grand ménage de Chrome qui trouait le son vers une minute sur une tablette modeste. sw.js les garde dans l'appareil (v1872).\n"+s[c+1:]
s=rep(s,"  try{ _sonsPrecharger(); }catch(e){}   // v1646\n","")
s=rep(s,'while(typeof _sonsVol!=="undefined"&&_sonsVol.size) await dors(400);','while((typeof _sonsVol!=="undefined"&&_sonsVol.size)||(typeof _gridPlayOn!=="undefined"&&_gridPlayOn)) await dors(400);   /* v1926 : jamais pendant qu\'une grille joue */ ')
open('essai/complet.html','w',encoding='utf-8').write(s)
