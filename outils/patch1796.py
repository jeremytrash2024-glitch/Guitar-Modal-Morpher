# python3 outils/patch1796.py [base] — La dorien : sur Fa# m7b5, la basse prend le La (b3) au lieu du Do (b5, triton sous le Fa# de la mélodie), et arrive sur Mi depuis le La, sans le Fa chromatique
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
i=s.index('{id:"fk-echelle-dorien"'); a=s.index('{name:"F#m7b5"',i); b=s.index('soloEcrit:',a); t=s[a:b]
for x,y in (('[2.5,6,1.25]','[2.5,3,1.25]'),('[6.5,6,1.25]','[6.5,3,1.25]'),('[2.5,6,0.5]','[2.5,3,0.5]'),('[6.5,6,0.5]','[6.5,3,0.5]'),('[7.5,-1,0.5]','[7.5,3,0.5]')):
    assert t.count(x)==1,x; t=t.replace(x,y)
s=s[:a]+t+s[b:]
assert s.count('>v1795 · 22/12</div>')==1; s=s.replace('>v1795 · 22/12</div>','>v1796 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
