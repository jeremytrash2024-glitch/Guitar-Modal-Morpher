# python3 outils/patch1955.py [base v1954] — v1955 : La locrien #2 (metal-echmel-locrien-2), la guitare rythmique écrite mesure par mesure. Jérémy : « J'aime beaucoup celle-ci aussi mais la guitare rythmique peut être améliorée pour que ça sonne moins répétitif » (« C'était la locrien bécare 2 »).
# Avant : la même mesure de huit croches (folk) du début à la fin. Maintenant : trois tours différents, qui laissent parler le Solo et bougent quand il tient sa note : arpèges qui respirent, accords roulés, deux notes pincées, quelques doubles croches au 2e tour, grandes résonances au 3e. Accords, doigtés, Solo, basse, batterie, tempo et son : inchangés.
# Moteur : riff3 (trois tours de guitare quand un accord l'écrit) ; dans un riff, 5e valeur = la force du coup (note de folk « f »).
import sys,json,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html')
# par accord : mesure de 4 temps / reste de l'accord ; note = temps@rang durée ; D = deux notes pincées ; R = accord roulé ; rang 4 = la note du mode, tout en haut
T1=['0@0 3|.5@1 2|1@2 2|1.5@4 2.5|2.5@2 1.5|3@3 1 / 0@1 1.5|.5@2 1.5|1@4 1','0@0 2|.5@2 1.5|1@3 1','0R 2.5|2@1 1|2.5@2 1|3@3 1 / 0D1 1|1@3 1|1.5@2 .5','0@0 2|.5@1 1.5|1@2 1',
    '0@0 3|.5@1 2|1@2 2|1.5@3 1|2@4 2|3@3 1 / 0D2 1.5|1.5@1 1|2@2 1|2.5@3 1|3@4 1','0@0 3|1@1 1.5|1.5@2 1.5|2@3 2|3@2 1 / 0@4 1.5|1@2 1','0@0 2|.5@1 1.5|1@2 1|1.5@4 .5']
T2=['0R 2|1.5@4 1.5|2.5@3 .5|3@2 1 / 0@1 .5|.25@2 .5|.5@3 1|1@4 1|1.5@3 .5','0@0 2|.5D2 1.5','0@0 2|.5@2 1.5|1@3 1.5|2D1 1.5|3@3 1 / 0@1 .5|.5@2 .5|1D2 1','0R 2',
    '0@0 2|.5@2 1|1@3 1|1.5@4 2|3@1 1 / 0@2 1|.5@3 1|1@4 1.5|2@0 2|2.5@2 1|3@3 .5|3.25@4 .75','0R 3|2.5@2 1|3@4 1 / 0@3 .5|.25@2 .5|.5@1 1|1@0 1','0@0 2|1@2 1|1.5@3 .5']
T3=['0@0 4|.5D2 3|2@4 2 / 0@3 1|1@2 1','0@0 2|1@4 1','0R 3.5|3@2 1 / 0@3 .5|.5@2 .5|1@1 .5|1.5@2 .5','0@0 2|.5@2 1.5|1.5@1 .5',
    '0R 3.5|2@4 2 / 0@1 1.5|1@2 1|1.5@3 1|2@4 2|3@2 1','0@0 2|.5@1 1.5|1@2 1.5|1.5@3 2|2.5@4 1.5 / 0D1 2','0@0 2|.5@3 1|1@4 1']
FO={0:1.05,1:.82,2:.86,3:1.0,4:1.1}; NOTES=[4,4,4,3,4,4,4]
def mes(txt,n):
    o=[]
    for x in txt.strip().split('|'):
        a,d=x.split(); d=float(d); m=re.fullmatch(r'([\d.]+)(?:@(\d)|D(\d)|(R))',a); b=float(m[1])
        if m[4]: ids=[(i,.07*i) for i in range(n)]
        elif m[3]: ids=[(int(m[3]),0),(int(m[3])+1,.01)]
        else: ids=[(int(m[2]),0)]
        for i,e in ids: o.append([round(b+e,2),'f',round(d-e,2),i,round(FO[i]*(.9 if b%1 else 1)*(.85 if b%.5 else 1)*(.85 if m[3] else 1),2)])
    return o
i=s.index('{id:"metal-echmel-locrien-2"'); k=fin_grille(s,i); g=s[i:k]
j=lambda o: json.dumps(o,separators=(',',':'))
parts=g.split('{name:"'); assert len(parts)==8
for q in range(7):
    r=[j([mes(m,NOTES[q]) for m in T[q].split('/')]) for T in (T1,T2,T3)]
    parts[q+1]=re.sub(r'(,beats:\d+,)',lambda m:m[1]+'riff:%s,riff2:%s,riff3:%s,'%tuple(r),parts[q+1],count=1)
g='{name:"'.join(parts); assert g.count('riff3:')==7
g=rep(g,'/* v1526 —','/* v1955 : la guitare folk écrite mesure par mesure, trois tours (riff, riff2, riff3 de chaque accord). v1526 —')
s=s[:i]+g+s[k:]
s=rep(s,'const t=Math.floor(idx/gr.chords.length)-(gr.intro|0); return t%2===1 ?','const T=Math.floor(idx/gr.chords.length), t=T-(gr.intro|0); if(Array.isArray(chord.riff3)) return T%3 ? Object.assign({},chord,{riff:T%3===2?chord.riff3:chord.riff2}) : chord;   /* v1955 : trois tours de guitare, comptés depuis le lancement */ return t%2===1 ?')
s=rep(s,'_rf.forEach(([beat,typ,dur,idx])=>{','_rf.forEach(([beat,typ,dur,idx,fo])=>{   /* v1955 : fo = la force du coup */')
s=rep(s,'Math.max(0.3,(dur||1.5)*beatSec), vel(0.5,beat)*rv,','Math.max(0.3,(dur||1.5)*beatSec), vel(0.5,beat)*rv*(typeof fo==="number"?fo:1),')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["metal-echmel-locrien-2","v1955 : La locrien #2 — la guitare folk réécrite, trois tours différents (Metal)"],   // v1955\n')
s,n=re.subn(r'\n\["metal-echmel-locrien-2","v(?!1955)\d+[^\n]*\],[^\n]*','',s); print('anciennes lignes retirées :',n)
s=rep(s,'>v1954 · 30/12</div>','>v1955 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
