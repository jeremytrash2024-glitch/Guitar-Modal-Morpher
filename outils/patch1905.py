# python3 outils/patch1905.py [base v1904] — v1905 : les 18 Échelles qui n'avaient aucun réglage de volume (oui de Jérémy), même défaut que l'Échelle majeure harm. 4/7 (v1904).
# Avant (40 % les plus forts, 300-3000 Hz) : Solo −27 à −29, Phrase −29 à −33, basse jusqu'à −33, rythmique à −28 sur quatre grilles Cinéma. Cibles : rythmique au moins à −20 (jamais baissée), Solo 1,5 à 2,5 dB dessous, Phrase 2 dB sous le Solo, basse 1 à 3 dB sous la rythmique. Réglé grille par grille en remesurant. Que des volumes.
import sys,re; sys.path.insert(0,'outils')
from recette import *
#   (rythmeDb, basseSortieDb, soloDb, phraseDb), None = inchangé
N={'cin-echharm-ultralocrien':(8,4,6,-1),'cin-echharm-lydien-2':(7,4,6.5,0),'cin-echmel-lydien-aug':(8,4,6,0),'cin-echhmaj-lydien-aug-2':(7.5,4,6,0),'cin-echhong-lydien-2-6':(None,6.5,8,0),'cin-echhong-locrien-bb3-bb7':(None,4.5,6,-1),
 'man-echharm-dorien-4':(None,8,6,0),'prog-echharm-locrien-6':(None,None,7.5,0),'prog-echmel-mixo-b6':(3,4,7,0),'prog-echhmaj-locrien-bb7':(None,1,8,0),'jz-echmel-melodique':(None,8.5,8.5,4.5),'jz-echmel-altere':(None,7,8.5,3.5),'jz-echhmaj-dorien-b5':(None,6.5,7.5,3),
 'bea-echharm-ionien-5':(None,16.5,7.5,0),'bea-echhmaj-majeur-harm':(None,17.5,7.5,1.5),'fus-echhmaj-lydien-b3':(6.5,4,4.5,0),'fus-echmel-lydien-dom':(6,5.5,5,0),'cla-echharm-mineur':(1.5,11.5,6.5,0)}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for id,v in N.items():
    m=re.search(r'\{\s*id:"%s",'%re.escape(id),s); z=fin_grille(s,m.start()); h=s[m.start():z]; h=h[:h.index('chords:')]
    t=[]
    for k,x in zip(('rythmeDb','basseSortieDb','soloDb','phraseDb'),v):
        if x is None: continue
        if re.search(r'\b'+k+':',h): raise SystemExit(id+' a déjà '+k)
        t.append('%s:%s'%(k,x))
    s=s[:m.end()]+' '+', '.join(t)+',   /* v1905 : mesurés */'+s[m.end():]
s=rep(s,'const REFAITES="rock-echhmaj-mixo-b2 ','const REFAITES="rock-echhmaj-mixo-b2 '+' '.join(N)+' ')
s=rep(s,'versions[id]=id==="rock-echhmaj-mixo-b2"?"v1904 : Solo, Phrase et basse plus forts"','versions[id]=id==="rock-echhmaj-mixo-b2"?"v1904 : Solo, Phrase et basse plus forts":f.id!=="metal"&&f.id!=="rock"&&id!=="prog-echhong-ionien-5-2"?"v1905 : Solo, Phrase et basse plus forts"')
s=rep(s,'>v1904 · 26/12</div>','>v1905 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(N))
