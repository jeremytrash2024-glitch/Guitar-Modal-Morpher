# python3 outils/patch1797.py [base] — « La basse qui monte » : basse aux doigts enregistrée au lieu de la Höfner calculée (« un son bizarre »)
import sys,re
SORTIE=float(sys.argv[2]) if len(sys.argv)>2 else 9
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
i=s.index('{id:"fus-nitti-basse-monte"'); e=s.index('chords:[',i); t=s[i:e]
assert 'basseSon' not in t
t=t.replace('{id:"fus-nitti-basse-monte", ','{id:"fus-nitti-basse-monte", basseSon:"fingerReel", basseHauteurReelle:true, ',1)
t,n=re.subn(r'basseSortieDb:[-\d.]+','basseSortieDb:%g'%SORTIE,t); assert n==1
s=s[:i]+t+s[e:]
assert s.count('>v1796 · 23/12</div>')==1; s=s.replace('>v1796 · 23/12</div>','>v1797 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
