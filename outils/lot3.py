import sys,json,re; sys.path.insert(0,'.')
from lot import build
H=open(sys.argv[1],encoding='utf-8').read(); E=[]
HEAD='phraseDb:4, rythmeDb:1, soloDb:3, intro:1, phraseSon:"rudess", phraseAuto:true, soloAuto:true, soloGuitare:"electric", guitare:"electric", echo:true,   /* v1488 — recette de « Lumière en La » : un tour de rythmique seule, Solo électrique et synthé qui dialoguent (rôles inversés au 2e tour), vitesse qui monte puis se pose ; le synthé garde le fil de la note qui change */'
UD=[('D',dict(As=[(1,'D5:1:g E5:1 F#5:1:v')],Bp=[(1,'D5:1:g E5:1 F#5:1:v')])),
 ('Dsus4',dict(As=[(0,'G5:2:v')],Bp=[(0,'G5:2:v')])),
 ('D',dict(As=[(0,'F#5:2:v')],Bp=[(0,'F#5:2:v')])),
 ('Dsus2',dict(As=[(0,'E5:2:v')],Bp=[(0,'E5:2:v')])),
 ('D',dict(As=[(0,'D5:2:v')],Bp=[(0,'D5:2:v')])),
 ('Daug',dict(Ap=[(0,'A#4:2:v')],Bp=[(0,'A#5:2:v')])),
 ('D6',dict(Ap=[(0,'B4:2:v')],Bp=[(0,'B5:2:v')])),
 ('D7',dict(Ap=[(0,'C5:2:v')],As=[(2,'F#5:.5 A5:.5 C6:1:v')],Bp=[(0,'C6:2:v')],Bs=[(2,'A5:.5 C6:.5 D6:1:t+v')])),
 ('G',dict(As=[(0,'B5:1:t+v A5:.5 G5:.5 D5:.5 E5:.5 G5:1')],Ap=[(4,'G5:.5 F#5:.5 E5:.5 D5:.5 B4:2:v')],Bp=[(0,'D6:.5 B5:.5 G5:.5 A5:.5 B5:2:v')],Bs=[(4,'D6:.25 E6:.25 D6:.25 B5:.25 A5:.25 G5:.25 F#5:.25 G5:.25 A5:1:t+v B5:1')])),
 ('Gm',dict(As=[(0,'D6:.5:t Bb5:.25 A5:.25 G5:.25 E5:.25 D5:.25 E5:.25 G5:.25 A5:.25 Bb5:.5 A5:1:v')],Ap=[(4,'G5:.25 A5:.25 Bb5:.25 D6:.25 Bb5:.25 A5:.25 G5:.25 E5:.25 D5:.5 Bb4:1.5:v')],Bp=[(0,'G5:.25 A5:.25 Bb5:.25 D6:.25 C#6:.25 D6:.25 Bb5:.5 A5:.5 Bb5:1.5:v')],Bs=[(4,'D6:.5:t E6:.25 D6:.25 Bb5:.25 A5:.25 G5:.25 A5:.25 Bb5:.5 D6:1.5:t+v')])),
 ('Asus4',dict(Ap=[(0,'D5:2:v')],Bp=[(0,'D6:2:v')])),
 ('A',dict(Ap=[(0,'C#5:2:v')],Bp=[(0,'C#6:2:v')])),
 ('D',dict(As=[(0,'F#5:1:g+v E5:.5 D5:.5 A4:2:v')],Ap=[(4,'D5:1 B4:1 A4:2:v')],Bp=[(0,'F#5:2:v E5:1 D5:1')],Bs=[(4,'A5:1:g+v F#5:1 D5:2:v')])),
 ('Dsus2',dict(As=[(0,'E5:4:v')],Bp=[(0,'E5:4:v')]))]
o,n=build(H,'rock-un-doigt-re',UD,HEAD.replace('phraseDb:4','phraseDb:6'),
 "la Phrase chante, une octave plus haut, le doigt qui bouge (La, La#, Si, Do, puis Si → Sib) ; le Solo chante les ornements et se tait pendant la montée.",
 "un tour de rythmique seule ; puis la guitare électrique chante les ornements, et le synthé chante le doigt qui bouge (La#, Si, Do, puis Si → Sib) pendant que la guitare se tait ; au tour suivant, le synthé prend les ornements et la guitare s'envole sur le Sol et le Sol mineur.")
E.append([o,n]); H=H.replace(o,n,1)
FH=[('Em(add9)',dict(As=[(0,'E3:1:g+v G3:1 B3:1 D4:1:v')],Ap=[(4,'B3:1 A3:.5 G3:.5 F#3:2:v')],Bp=[(0,'G4:1:g B4:1 D5:1 E5:1:v')],Bs=[(4,'B5:1:l½ A5:.5 G5:.5 E5:2:v')])),
 ('F#m7',dict(As=[(0,'A3:.5 C#4:.5 E4:1:v')],Ap=[(2,'E4:.5 D4:.5 C#4:1:v')],Bp=[(0,'E5:.5 D5:.5 C#5:1:v')],Bs=[(2,'A5:.5 C#6:.5 B5:1:v')])),
 ('Gmaj7#11',dict(As=[(0,'D4:.5 B3:.5 G3:.5 B3:.5')],Ap=[(2,'D4:.5 E4:.5 C#4:1:v')],Bp=[(0,'D5:.5 E5:.5 C#5:1:v')],Bs=[(2,'B5:.5 A5:.5 G5:1:v')])),
 ('Cmaj7#11',dict(As=[(0,'C4:.5 E4:.5 D4:.25 C4:.25 B3:.25 G3:.25 E3:.25 G3:.25 B3:.25 D4:.25 E4:1:v')],Ap=[(4,'G3:.25 B3:.25 D4:.25 E4:.25 D4:.25 B3:.25 G3:.25 B3:.25 C4:2:v')],Bp=[(0,'G4:.25 B4:.25 D5:.25 E5:.25 G5:.25 E5:.25 D5:.25 B4:.25 C5:2:v')],Bs=[(4,'E5:.25 G5:.25 B5:.25 C6:.25 B5:.25 G5:.25 F#5:.25 E5:.25 G5:1:t+v B5:1')])),
 ('Am9',dict(As=[(0,'A3:.25 C4:.25 E4:.25 C4:.25 A3:.25 C4:.25 E4:.5')],Ap=[(2,'E4:.25 D4:.25 C4:.25 B3:.25 C4:1:v')],Bp=[(0,'E5:.25 D5:.25 C5:.25 B4:.25 C5:1:v')],Bs=[(2,'A5:.25 C6:.25 E6:.25 C6:.25 B5:1:v')])),
 ('Bm7(b9)',dict(As=[(0,'D4:.5:t C4:.25 B3:.25 A3:.25 G3:.25 F#3:.25 G3:.25 A3:.25 B3:.25 C4:.25 D4:.25 E4:1:t+v')],Ap=[(4,'E4:.25 D4:.25 C4:.25 B3:.25 A3:.25 B3:.25 C4:.25 D4:.25 C4:1:v B3:1')],Bp=[(0,'D5:.25 C5:.25 B4:.25 A4:.25 B4:.25 C5:.25 D5:.25 E5:.25 C5:2:v')],Bs=[(4,'D6:.5:t C6:.25 B5:.25 A5:.25 G5:.25 F#5:.25 G5:.25 A5:.25 B5:.25 C6:.25 D6:.25 E6:1:t+v')])),
 ('Em(add9)',dict(As=[(0,'B3:2:v A3:1 G3:1'),(9,'E3:3:v')],Ap=[(5,'E4:1 D4:1 B3:2:v')],Bp=[(0,'B5:2:v A5:1 G5:1'),(9,'E5:3:v')],Bs=[(5,'G5:1:g E5:1 D5:1 B4:1:v')]))]
o,n=build(H,'rock-fadiese-en-haut',FH,HEAD.replace('phraseDb:4','phraseDb:6').replace('rythmeDb:1','rythmeDb:-4').replace('soloDb:3','soloDb:-12'),
 "Phrase, Solo et basse écrits, tous sous le Fa# : la Phrase pose Do# puis Do juste en dessous, et le Solo joue le même arpège sur Fa# m7 (La, Do#, Mi) puis sur La m9 (La, Do, Mi).",
 "Un tour de rythmique seule ; puis, au premier tour, Solo (guitare en crunch) et synthé restent sous le Fa# : le Solo joue le même arpège sur Fa# m7 (La, Do#, Mi) puis sur La m9 (La, Do, Mi), le synthé se pose sur Do# puis sur Do. Au tour suivant, ils passent au-dessus du Fa# et le Solo s'envole sur le Si m7 b9.")
E.append([o,n]); H=H.replace(o,n,1)
HI=[('E9',dict(As=[(0,'E3:.5:g G#3:.5 B3:1:v')],Ap=[(2,'D4:.5 E4:.5 B3:1:v')],Bp=[(0,'E5:.5 D5:.5 B4:1:v')],Bs=[(2,'G#5:1:t+v B5:1')])),
 ('E9(b13)',dict(As=[(0,'G#3:.5 B3:.5 D4:1')],Ap=[(2,'B3:1 C4:1:v')],Bp=[(0,'B4:1 C5:1:v')],Bs=[(2,'C6:1:t½+v B5:1')])),
 ('Cmaj9#11',dict(As=[(0,'E3:.5 G3:.5 B3:.5 C4:.5 D4:1 B3:1:v')],Ap=[(4,'C4:.5 D4:.5 E4:.5 D4:.5 B3:.5 G3:.5 A3:1:v')],Bp=[(0,'E5:.5 G5:.5 B5:.5 A5:.5 F#5:1 G5:1:v')],Bs=[(4,'C6:.5 B5:.5 A5:.25 G5:.25 F#5:.25 E5:.25 D5:.5 E5:.5 G5:1:v')])),
 ('D7',dict(As=[(0,'F#3:.25 A3:.25 C4:.25 D4:.25 E4:1:v')],Ap=[(2,'D4:.25 C4:.25 A3:.25 F#3:.25 G#3:1')],Bp=[(0,'F#5:.25 A5:.25 C6:.25 D6:.25 C6:1:v')],Bs=[(2,'D6:.25 C6:.25 A5:.25 F#5:.25 G#5:1:v')])),
 ('Am6',dict(As=[(0,'E4:.25 C4:.25 A3:.25 C4:.25 E4:1:v')],Ap=[(2,'F#3:.25 A3:.25 C4:.25 E4:.25 D4:1')],Bp=[(0,'E5:.25 F#5:.25 A5:.25 C6:.25 B5:1')],Bs=[(2,'A5:.25 G#5:.25 F#5:.25 E5:.25 F#5:1:v')])),
 ('Bm7(b9)',dict(As=[(0,'D4:.5:t C4:.25 B3:.25 A3:.25 G#3:.25 F#3:.25 G#3:.25 A3:.25 B3:.25 C4:.25 D4:.25 E4:1:t+v')],Ap=[(4,'E4:.25 D4:.25 C4:.25 B3:.25 A3:.25 G#3:.25 A3:.25 B3:.25 C4:2:v')],Bp=[(0,'D6:.25 C6:.25 B5:.25 A5:.25 G#5:.25 A5:.25 B5:.25 D6:.25 C6:2:v')],Bs=[(4,'D6:.5:t E6:.25 D6:.25 C6:.25 B5:.25 A5:.25 G#5:.25 A5:.25 B5:.25 C6:.25 D6:.25 E6:1:t+v')])),
 ('E9',dict(As=[(0,'B3:2:v G#3:1 E3:1')],Ap=[(4,'B3:1 C4:3:v')],Bp=[(0,'B5:2:v G#5:1 E5:1'),(6,'B4:.5 C5:1.5:v')],Bs=[(4,'G#5:1:g B5:1')]))]
o,n=build(H,'rock-fadiese-hindou',HI,HEAD.replace('phraseDb:4','phraseDb:6').replace('rythmeDb:1','rythmeDb:-4').replace('soloDb:3','soloDb:-12'),
 "Phrase, Solo et basse écrits, tous sous le Fa# : la Phrase fait entendre le Si qui monte à Do, et finit suspendue sur ce Do au-dessus du Mi 9.",
 "Un tour de rythmique seule ; puis, au premier tour, Solo (guitare en crunch) et synthé restent sous le Fa#, et le synthé fait entendre le Si qui monte à Do, jusqu'à finir suspendu sur ce Do au-dessus du Mi 9. Au tour suivant, ils passent au-dessus du Fa# : la guitare tire le Si jusqu'au Do sur le Mi 9 b13.")
E.append([o,n]); H=H.replace(o,n,1)
o='const NOUVEAUTES=[\n'
n='const NOUVEAUTES=[\n["rock-fadiese-hindou","remix v1488 (crunch + synthé)"],   // v1488 — lot 3 sur le modèle de Lumière en La\n["rock-fadiese-en-haut","remix v1488 (crunch + synthé)"],\n["rock-un-doigt-re","remix v1488 (électrique + synthé)"],\n'
assert H.count(o)==1; E.append([o,n]); H=H.replace(o,n,1)
open(sys.argv[2],'w',encoding='utf-8').write(H)
json.dump([{"old_text":a,"new_text":b} for a,b in E],open('e1488.json','w'),ensure_ascii=False); print("ok",[len(a) for a,b in E])
