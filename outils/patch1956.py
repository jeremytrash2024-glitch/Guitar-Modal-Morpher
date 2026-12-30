# python3 outils/patch1956.py [base v1955] — v1956 : La dorien b2, la guitare rythmique écrite mesure par mesure, comme La locrien #2 en v1955 (proposé, « OK »).
# Avant : deux mesures de guitare répétées sous les huit accords de la partie 1 (deux autres un tour sur deux), et deux arpèges en croches pleines sous toute la partie 2. Maintenant : dix mesures pour la partie 1, six pour la partie 2, jamais deux pareilles de suite, trois tours différents.
# Moteur : la force du coup (v1955) vaut aussi pour b, h, n et p ; nouveaux gestes u = coup vers le haut (les trois cordes aiguës), r = accord roulé, d = deux notes voisines pincées (idx = la plus grave).
import sys,json,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html')
M={'A1':'0b.5 .5h1 1.5b.5*.9 2h1 3b.5*.8 3.5h.5*.8','A2':'0b.5 .5h1 1.5b.5*.9 2h1.9','B1':'0b.5 .5h1 1.5n.5@1 2n.5@2*1.1 2.5n1.4@3*1.2',
'B2':'0p1.4 2.5h.4*.7 3h.9*.9','C1':'0b1 1u.4*.8 1.5h.9 2.5b.5*.9 3h.4*.8 3.5u.4*.7','C2':'0p.45*1.1 1.5b.4*.9 2h.4','D1':'0r1.9*.9 2d.5@1*.8 2.5d.5@2*.9 3n.9@1',
'E1':'0b.5*.8 .5h.4*.7 1h.4*.75 1.5b.5*.9 2h.4*.85 2.5h.4*.95 3b.5 3.5h.4*1.1','E2':'0r3.4*1.05','F1':'0b.5 .5h.4*.8 1.5b.5*.9 2h.9 3n.5@3*.9 3.5n.5@2*.9',
'a1':'0n3@0 .5n2@2*.9 1n2@1*.8 1.5n2.4@3 2.5n1.4@2*.8 3n.9@1*.7','a2':'0n2@0 1d1.9@2*.9 2n1@1*.7 2.5n1.4@2*.8 3n1@3*.9','a3':'0r2.9*.9 3n.5@2*.7 3.5n.5@3*.8',
'a4':'0n1.5@0 .5n1.5@1*.8 1n1.5@2*.9 1.5n2.4@3','a5':'.5n1.5@1*.8 1n1.5@3*.9 1.5n1@2*.8 2.5d1.4@2*.85','a6':'0n1@0 .5n1@3*.8 1.5n1@0*.7 2n1@2*.9 2.5n1@3 3n.9@1*.7'}
FORCE2=0.66   # partie 2, réglée à la mesure
def mes(k):
    o=[]
    for x in M[k].split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d))?(?:\*([\d.]+))?',x).groups(); f=float(f or 1)*(FORCE2 if k[0]=='a' else 1)
        o.append([float(b),t,float(d),int(i or 0),round(f,2)])
    return o
T=[('A1 A2|F1 B1|C1 B2|A2 D1|C1 A1|B1 C2|F1 E1|A1 E2','a3 a1|a6 a4|a2 a5|a3 a4|a1 a2|a5 a4|a3 a2|a6 a5'),
   ('B2 A1|C1 D1|A2 B1|C1 C2|D1 F1|A2 C1|B1 E1|F1 E2','a4 a2|a3 a5|a1 a6|a2 a4|a5 a1|a6 a4|a1 a3|a2 a6'),
   ('B2 C2|D1 B2|B1 A2|C2 D1|A1 B1|C1 A2|F1 C1|E1 E2','a3 a4|a2 a1|a6 a4|a1 a2|a4 a5|a3 a6|a2 a4|a1 a6')]
S=[[c.split() for c in (a+'|'+b).split('|')] for a,b in T]; assert all(len(x)==16 for x in S)
for x in S:
    p=[m for c in x for m in c]; assert all(u!=v for u,v in zip(p,p[1:])),p
i=s.index('{id:"metal-echmel-dorien-b2"'); k=fin_grille(s,i); g=s[i:k]
g,n=re.subn(r'riff:\[\[\[.*?\]\]\], riff2:\[\[\[.*?\]\]\], ','',g); assert n==8,n
j=lambda o: json.dumps(o,separators=(',',':'))
c=iter(range(16)); g,n=re.subn(r'basseLigne:',lambda m:(lambda q:'riff:%s,riff2:%s,riff3:%s,basseLigne:'%tuple(j([mes(z) for z in S[t][q]]) for t in range(3)))(next(c)),g); assert n==16,n
g=rep(g,'v1954 : guitare claire partout */','v1954 : guitare claire partout ; v1956 : guitare écrite mesure par mesure */')
s=s[:i]+g+s[k:]
# moteur
s=rep(s,'_rf.forEach(([beat,typ,dur,idx,fo])=>{   /* v1955 : fo = la force du coup */ if(beat>=_barBeats-1e-6) return; const t0=rel(beat);','''_rf.forEach(([beat,typ,dur,idx,_fo])=>{ if(beat>=_barBeats-1e-6) return; const t0=rel(beat), fo=(typeof _fo==="number")?_fo:1;   /* v1955 : 5e valeur = la force du coup */
    if(typ==="u" || typ==="r" || typ==="d"){   /* v1956 — u = coup vers le haut, les trois cordes aiguës, de l'aigu au grave ; r = accord roulé, corde après corde ; d = deux notes voisines pincées ensemble */
      const v=vel(typ==="u"?0.46:0.54,beat)*fo, ns=(typ==="u") ? _asc.slice(-3).reverse() : (typ==="r") ? _asc : _asc.slice(Math.min(_asc.length-2,idx|0), Math.min(_asc.length-2,idx|0)+2), ec=(typ==="r") ? 0.045 : (typ==="u") ? 0.008 : 0.003;
      ns.forEach((m,i)=>playGuitarMidi(m, Math.max(0.12,(dur||1)*beatSec-i*ec), t0+i*ec, v*(typ==="u"?1-i*0.12:1))); return; }''')
s=rep(s,'const v=vel(typ==="b"?0.66:typ==="h"?0.56:0.5,beat); (typ==="b"','const v=vel(typ==="b"?0.66:typ==="h"?0.56:0.5,beat)*fo; (typ==="b"')
s=rep(s,'else { const v=vel(0.62,beat); _asc.forEach((m,i)=>playGuitarMidi(m, Math.max(0.2,(dur||1)*beatSec), t0+i*0.009, v)); } });','else { const v=vel(0.62,beat)*fo; _asc.forEach((m,i)=>playGuitarMidi(m, Math.max(0.2,(dur||1)*beatSec), t0+i*0.009, v)); } });')
s=rep(s,'"v1954 : La dorien b2 réécrite','"v1956 : La dorien b2 réécrite')
s=rep(s,'>v1955 · 30/12</div>','>v1956 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
