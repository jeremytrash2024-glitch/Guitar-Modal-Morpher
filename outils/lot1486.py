import sys,json; sys.path.insert(0,'.')
from lot import build
H=open(sys.argv[1],encoding='utf-8').read(); E=[]
HEAD='phraseDb:4, rythmeDb:1, soloDb:3, intro:1, phraseSon:"rudess", phraseAuto:true, soloAuto:true, soloGuitare:"electric", guitare:"electric", echo:true,   /* v1486 — recette de « Lumière en La » : un tour de rythmique seule, Solo électrique et synthé qui dialoguent (rôles inversés au 2e tour), vitesse qui monte jusqu\'au sommet puis se pose */'
MI=[('Dadd9',dict(As=[(0,'F#5:1.5:g+v E5:.5 F#5:1 A5:1:v')],Ap=[(4.5,'E5:1 D5:.5 E5:.5 B4:1.5:v')],Bp=[(0,'A4:1.5:g D5:.5 E5:1 F#5:1:v')],Bs=[(4,'A5:1:t F#5:.5 E5:.5 D5:2:v')])),
 ('Aadd9/C#',dict(As=[(0,'E5:1 C#5:1:v')],Ap=[(2,'B4:.5 C#5:.5 E5:1:v')],Bp=[(0,'C#5:1 B4:1:v')],Bs=[(2,'E5:.5 A5:.5 E5:1:v')])),
 ('Bm7(11)',dict(As=[(0,'D5:.5 E5:.5 F#5:1 A5:.5 F#5:.5 E5:1:v')],Ap=[(4,'B4:.5 D5:.5 E5:.5 F#5:.5 A5:1 F#5:1:v')],Bp=[(0,'F#5:1 E5:.5 D5:.5 B4:.5 D5:.5 E5:1:v')],Bs=[(4,'D5:.5 F#5:.5 A5:.5 B5:.5 A5:1:v F#5:1')])),
 ('G6',dict(As=[(0,'B4:.5:g D5:.5 E5:.5 F#5:.5 A5:.5 B5:.5 A5:1:v')],Ap=[(4,'G5:.5 F#5:.5 E5:.5 D5:.5 E5:.25 F#5:.25 A5:.5 B5:1:v')],Bp=[(0,'D5:.5 E5:.5 G5:.5 A5:.5 B5:.5 A5:.5 G5:1')],Bs=[(4,'B5:1:t+v A5:.25 G5:.25 F#5:.25 E5:.25 D5:.5 E5:.5 B4:1:v')])),
 ('F#m7',dict(As=[(0,'A5:.25 F#5:.25 E5:.25 C#5:.25 E5:1:v')],Ap=[(2,'C#5:.25 E5:.25 F#5:.25 A5:.25 C#6:1:v')],Bp=[(0,'C#6:.25 A5:.25 F#5:.25 E5:.25 C#5:1:v')],Bs=[(2,'E5:.25 F#5:.25 A5:.25 C#6:.25 B5:1:v')])),
 ('Em7',dict(As=[(0,'B5:1:t+v A5:.25 G5:.25 F#5:.25 E5:.25 D5:.25 E5:.25 F#5:.25 A5:.25 B5:1:v')],Ap=[(4,'E5:.25 F#5:.25 G5:.25 A5:.25 B5:.25 A5:.25 G5:.25 F#5:.25 E5:2:v')],Bp=[(0,'G5:.25 F#5:.25 E5:.25 D5:.25 B4:.25 D5:.25 E5:.25 G5:.25 B5:2:v')],Bs=[(4,'A5:.25 B5:.25 A5:.25 G5:.25 F#5:.25 E5:.25 D5:.25 E5:.25 B4:2:v')])),
 ('Asus4',dict(As=[(0,'A5:.5:t B5:.25 C#6:.25 B5:.25 A5:.25 F#5:.25 E5:.25 D5:.25 E5:.25 F#5:.25 A5:.25 B5:2:t+v'),(9,'D5:.5:g E5:.5 F#5:.5 A5:.5 E5:1:v')],Ap=[(5,'A5:.25 B5:.25 A5:.25 F#5:.25 E5:.25 D5:.25 B4:.25 D5:.25 E5:.25 F#5:.25 A5:.25 B5:.25 A5:1:v')],
   Bp=[(0,'E5:.25 F#5:.25 A5:.25 B5:.25 C#6:.5 B5:.25 A5:.25 F#5:.25 E5:.25 D5:.25 E5:.25 A5:2:v'),(9,'D5:.5:g E5:.5 A5:2:v')],Bs=[(5,'B5:.5:t C#6:.25 B5:.25 A5:.25 F#5:.25 E5:.25 D5:.25 E5:.25 F#5:.25 A5:.5 B5:1:v')])),
 ('Dadd9',dict(As=[(0,'F#5:2:v E5:1 D5:1'),(9,'E5:3:v')],Ap=[(5,'A4:1 B4:1 D5:2:v')],Bp=[(0,'F#5:2:v A5:1 F#5:1'),(9,'D5:3:v')],Bs=[(5,'E5:1:g D5:1 A4:2:v')]))]
o,n=build(H,'rock-timmons-mi-pedale',MI,HEAD,
 "Basse et Phrase écrites : la basse descend d'accord en accord par des notes de passage ; la Phrase glisse de courtes réponses sous les notes tenues du Solo, et pose le Mi là où il change de rôle.",
 "La basse descend d'accord en accord par des notes de passage. Un tour de rythmique seule, puis le Solo (guitare électrique claire) et le synthé se répondent ; au tour suivant, c'est le synthé qui lance. Ça commence calme et ça accélère jusqu'au La sus4, puis ça se pose sur le Ré.")
E.append([o,n]); H=H.replace(o,n,1)
TR=[('D',dict(As=[(0,'F#5:1.5:g+v A5:.5')],Ap=[(2,'E5:.5 D5:1.5:v')],Bp=[(0,'A4:1.5:g D5:.5')],Bs=[(2,'F#5:.5 E5:.5 D5:1:v')])),
 ('E/D',dict(As=[(0,'G#5:2:t+v')],Ap=[(2,'E5:.5 F#5:.5 B4:1:v')],Bp=[(0,'B4:1 E5:1:v')],Bs=[(2,'G#5:.5 F#5:.5 E5:1:v')])),
 ('G/D',dict(As=[(0,'G5:.5 B5:.5 A5:.5 G5:.5')],Ap=[(2,'D5:.5 E5:.5 G5:1:v')],Bp=[(0,'B4:.5 D5:.5 G5:.5 B5:.5')],Bs=[(2,'A5:1:t G5:1:v')])),
 ('A/D',dict(As=[(0,'A5:.5 C#6:.5 B5:.5 A5:.5')],Ap=[(2,'E5:.5 F#5:.5 E5:1:v')],Bp=[(0,'C#5:.5 E5:.5 A5:1:v')],Bs=[(2,'B5:.5 A5:.5 E5:1:v')])),
 ('Bm',dict(As=[(0,'F#5:.25 A5:.25 B5:.25 A5:.25 F#5:.5 D5:.5')],Ap=[(2,'B4:.25 D5:.25 E5:.25 F#5:.25 D5:1:v')],Bp=[(0,'D5:.25 F#5:.25 B5:.25 F#5:.25 D5:.5 B4:.5')],Bs=[(2,'F#5:.25 E5:.25 D5:.25 B4:.25 D5:1:g+v')])),
 ('G',dict(As=[(0,'B4:.25:g D5:.25 G5:.25 A5:.25 B5:1:v')],Ap=[(2,'A5:.25 G5:.25 F#5:.25 D5:.25 B4:1:v')],Bp=[(0,'G5:.25 A5:.25 B5:.25 D6:.25 B5:1:v')],Bs=[(2,'A5:.25 G5:.25 F#5:.25 E5:.25 D5:1:v')])),
 ('Asus4',dict(As=[(0,'E5:.25 G5:.25 A5:.25 B5:.25 A5:1:v')],Ap=[(2,'A5:.25 G5:.25 E5:.25 D5:.25 E5:1:v')],Bp=[(0,'E5:.25 D5:.25 E5:.25 G5:.25 A5:1:v')],Bs=[(2,'B5:.25 A5:.25 G5:.25 E5:.25 D5:1:v')])),
 ('A',dict(As=[(0,'E5:1 C#5:1:v')],Ap=[(2,'A4:.5 B4:.5 C#5:1')],Bp=[(0,'C#5:1 E5:1:v')],Bs=[(2,'C#6:1:t+v A5:1')]))]
o,n=build(H,'rock-timmons-triade-glisse',TR,HEAD.replace('rythmeDb:1','rythmeDb:6'),
 "la Phrase répond sous chaque note tenue du Solo, avec le Sol# lydien sur le Mi/Ré.",
 "un tour de rythmique seule, puis le Solo (guitare électrique claire) et le synthé se répondent, le Sol# tiré sur le Mi/Ré ; au tour suivant, c'est le synthé qui lance.")
E.append([o,n]); H=H.replace(o,n,1)
SO=[('E',dict(As=[(0,'G#4:.5 B4:.5 E5:2:g+v B4:1')],Ap=[(4,'E5:1 F#5:.5 G#5:.5 B5:2:v')],Bp=[(0,'B4:.5 E5:.5 G#5:2:v B5:1')],Bs=[(4,'E5:.5:g F#5:.5 G#5:1 B4:2:v')])),
 ('Aadd9/C#',dict(As=[(0,'C#5:1.5 E5:.5 F#5:1 E5:1:v')],Ap=[(4,'A4:.5 B4:.5 C#5:1 E5:2:g+v')],Bp=[(0,'E5:1.5 F#5:.5 G#5:1 E5:1')],Bs=[(4,'C#5:.5 E5:.5 F#5:1 G#5:2:t+v')])),
 ('B',dict(As=[(0,'D#5:.5 E5:.5 F#5:.5 A5:.5 G#5:1 F#5:1:v')],Ap=[(4,'B4:.5 D#5:.5 F#5:.5 G#5:.5 A5:1 F#5:1:v')],Bp=[(0,'F#5:.5 A5:.5 B5:.5 A5:.5 F#5:1 D#5:1')],Bs=[(4,'E5:.5 F#5:.5 A5:.5 B5:.5 C#6:1:t B5:1:v')])),
 ('C#m7',dict(As=[(0,'E5:.5 G#5:.5 B5:.5 G#5:.5 F#5:.25 E5:.25 C#5:.25 E5:.25 G#5:1:v')],Ap=[(4,'C#5:.25 E5:.25 F#5:.25 G#5:.25 B5:.5 G#5:.5 E5:2:v')],Bp=[(0,'G#5:.25 B5:.25 C#6:.25 B5:.25 G#5:.5 E5:.5 F#5:.25 G#5:.25 B5:.5 G#5:1:v')],Bs=[(4,'E5:.25 F#5:.25 G#5:.25 B5:.25 C#6:.5 B5:.5 G#5:2:v')])),
 ('A',dict(As=[(0,'A5:.25 G#5:.25 F#5:.25 E5:.25 C#5:.25 E5:.25 F#5:.25 G#5:.25 A5:1:v')],Ap=[(3,'E5:.25 F#5:.25 G#5:.25 B5:.25 C#6:.25 B5:.25 G#5:.25 E5:.25 B4:.5')],Bp=[(0,'C#6:.25 B5:.25 A5:.25 G#5:.25 E5:.25 C#5:.25 E5:.25 F#5:.25 G#5:1')],Bs=[(3,'A5:.25 B5:.25 C#6:.25 B5:.25 A5:.25 G#5:.25 E5:.25 F#5:.25 E5:.5:v')])),
 ('C',dict(As=[(0,'G5:.25 A5:.25 B5:.25 C6:.25 B5:1:t+v')],Ap=[(2,'E5:.25 G5:.25 A5:.25 B5:.25 C6:.5')],Bp=[(0,'G5:.25 B5:.25 C6:.25 E6:.25 D6:1')],Bs=[(2,'C6:.25 B5:.25 A5:.25 G5:.25 A5:.5')])),
 ('D',dict(As=[(0,'A5:.25 B5:.25 C6:.25 B5:.25 A5:.5 B5:.5')],Bp=[(0,'F#5:.25 A5:.25 C6:.25 B5:.25 A5:.5 B5:.5')])),
 ('E',dict(As=[(0,'E6:4:t+v'),(8,'G#5:1 E5:3:v')],Ap=[(4,'B5:.5 G#5:.5 E5:.5 F#5:.5 G#5:1 B5:1:v')],Bp=[(0,'G#5:.25 B5:.25 C#6:.25 D#6:.25 E6:3:v'),(8,'B4:1 E5:3:v')],Bs=[(4,'C#6:1:l½ B5:.5 G#5:.5 E5:2:v')]))]
o,n=build(H,'rock-thammarat-soulevement',SO,HEAD.replace('rythmeDb:1','rythmeDb:-1').replace('phraseDb:4','phraseDb:1'),
 "Solo, basse et Phrase écrits : le même petit motif remonte d'un cran à chaque accord, le Sol# est martelé sur le Do# m7, le Sol naturel tombe pile sur le Do, et le thème culmine sur le Mi aigu tenu quatre temps ;",
 "Un tour de rythmique seule, puis le Solo (guitare électrique claire) et le synthé se répondent ; au tour suivant, c'est le synthé qui lance. La vitesse monte d'accord en accord, le Sol naturel tombe sur le Do, et tout culmine sur le Mi aigu tenu ;")
E.append([o,n]); H=H.replace(o,n,1)
# Nouveautés
o='const NOUVEAUTES=[\n["rock-timmons-lumiere-la",'
n='const NOUVEAUTES=[\n["rock-thammarat-soulevement","remix v1486 (électrique + synthé)"],   // v1486 — lot 1 sur le modèle de Lumière en La\n["rock-timmons-triade-glisse","remix v1486 (électrique + synthé)"],\n["rock-timmons-mi-pedale","remix v1486 (électrique + synthé)"],\n["rock-timmons-lumiere-la",'
assert H.count(o)==1; E.append([o,n]); H=H.replace(o,n,1)
open(sys.argv[2],'w',encoding='utf-8').write(H)
json.dump([{"old_text":a,"new_text":b} for a,b in E],open('e1486.json','w'),ensure_ascii=False); print("ok",[len(a) for a,b in E])
