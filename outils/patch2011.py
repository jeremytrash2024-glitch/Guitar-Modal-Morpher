# python3 outils/patch2011.py [base v2010] — v2011 : le son de basse de « La tierce absente, puis doublée » (Stern) copié sur la famille Funk (Jérémy : « il faut absolument copier le son de basse parce que c'est de loin le meilleur pour quand ça groove »).
# Ce son : la Höfner calculée, poussée dans son compresseur (basseDbSynth 12.6), remontée après (basseSortieDb, réglé grille par grille pour garder l'équilibre basse / guitare de Stern). Onze grilles ; La basse qui file l'avait déjà. Notes et rythmes inchangés.
# La liste « À écouter » : les trois validées sortent (Greg Howe, Stern, La tierce qui mord), les Funk entrent après les cinq qui restent.
import sys,json,os; sys.path.insert(0,'outils')
from recette import *
BS=json.load(open('outils/basses2011.json')) if os.path.exists('outils/basses2011.json') else {}
L="fk-hendrix fk-rock-e fk-fusion-alt fk-col-dim7 fk-trois-mixolydiens fk-col-mmaj7 fk-paspalj-funk-lam fk-echelle-dorien fk-echelle-phrygien fk-echelle-locrien fk-tierce-qui-mord".split()
RESTE="fus-carlton-dominante-sombre fus-mineur-tiroirs-la fus-mi-mixob6-harmonique rock-thammarat-soulevement cin-japon-cinq-gammes".split()
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for x in L:
    i=s.index('{id:"%s"'%x); k=s.index('chords:',i); h=s[i:k]; assert 'id:"' not in h[5:],x
    for c in ('basseSon:"[^"]*"','basseDbSynth:[-\\d.]+','basseSortieDb:[-\\d.]+'): h=re.sub(r'(?<![\w])%s,? ?'%c,'',h)
    h=h.replace('{id:"%s",'%x,'{id:"%s", basseSon:"hofner", basseDbSynth:12.6, basseSortieDb:%g,'%(x,BS.get(x,5)),1); assert h.count('basseSortieDb')==1,x; s=s[:i]+h+s[k:]
a=s.index('const REFAITES="')+16; b=s.index('"',a); s=s[:a]+' '.join(RESTE+L)+s[b:]
s=rep(s,'versions[id]="v2009 : la basse jouée comme elle est écrite"','versions[id]=/^fk-/.test(id)?"v2011 : le son de basse de Stern":"v2009 : la basse jouée comme elle est écrite"')
s=rep(s,'const PREFEREES="cin-berceuse-chateau metal-megadeth-mi ','const PREFEREES="cin-berceuse-chateau fus-stern-sans-tierce-mi metal-megadeth-mi ')   # « dans les préférées »
s=rep(s,'>v2010 · 01/01</div>','>v2011 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
