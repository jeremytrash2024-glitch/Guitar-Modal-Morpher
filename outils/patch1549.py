# v1549 — grille Jazz « Chaque arpège cache le suivant » : Do maj7 → La m7 → Fa maj7 → Ré m7 → Si m7b5 → Sol 7 → Mi m7, par tierces descendantes.
# D'un accord à l'autre, trois notes restent, une seule descend d'un ton ou d'un demi-ton (dans le doigté ET dans le Solo, qui finit sur la note qui va bouger).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
js=lambda l: json.dumps(l, ensure_ascii=False, separators=(",",":"))
C=[ # nom, doigté, gamme, basse (12 = fondamentale), Solo écrit
 ("Cmaj7","x-3-5-4-5-x","C:0",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]],[[0,"C5",1.5,"vib"],[1.5,"G4",.5],[2,"E4",1],[3,"B4",1]]),
 ("Am7","x-3-5-2-5-x","A:5",[[0,12,1],[1,15,1],[2,19,1],[3,9,1]],[[0,"A4",1.5,"vib"],[1.5,"C5",.5],[2,"E5",1],[3,"G5",1]]),
 ("Fmaj7","x-3-3-2-5-x","F:3",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]],[[0,"F5",1.5,"vib"],[1.5,"C5",.5],[2,"A4",1],[3,"E4",1]]),
 ("Dm7","x-3-3-2-3-x","D:1",[[0,12,1],[1,15,1],[2,19,1],[3,10,1]],[[0,"D4",1.5,"vib"],[1.5,"F4",.5],[2,"A4",1],[3,"C5",1]]),
 ("Bm7b5","x-2-3-2-3-x","B:6",[[0,12,1],[1,15,1],[2,18,1],[3,9,1]],[[0,"B4",1.5,"vib"],[1.5,"D5",.5],[2,"F5",1],[3,"A5",1]]),
 ("G7","x-2-3-0-3-x","G:4",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]],[[0,"G5",1.5,"vib"],[1.5,"D5",.5],[2,"B4",1],[3,"F4",1]]),
 ("Em7","x-2-2-0-3-x","E:2",[[0,12,1],[1,15,1],[2,19,1],[3,9,1]],[[0,"E4",1.5,"vib"],[1.5,"G4",.5],[2,"B4",1],[3,"D5",1]]),
]
ch=",\n".join('{name:"%s",beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(n,v,s,js(b),js(so)) for n,v,s,b,so in C)
g=('{id:"jz-arpege-cache-suivant", fondamentale:"nom", soloAuto:true, soloDb:8.5, basseDb:-2, rythmeDb:12, root:"C", scale:"C:0", lecons:{voicings:3, harmonique:2, immobile:2},   // v1549 — Jérémy (30/11), leçon 1 sur les arpèges : trois notes restent, une seule descend d\'un cran\n'
 'name:"Chaque arpège cache le suivant",\ntempo:76, groove:"jazz",\n'
 'desc:"Le geste : sept arpèges qui descendent par tierces. D\'un accord au suivant, trois notes restent et une seule descend d\'un ton ou d\'un demi-ton : regarde quel doigt bouge. Pour improviser : finis chaque accord sur la note qui va bouger, commence le suivant sur la note où elle arrive.",\n'
 'chords:['+ch+']},\n')
anc='{id:"jz-deux-noms-un-accord"'; assert t.count(anc)==1; t=t.replace(anc,g+anc)
a2='const NOUVEAUTES=[\n'; assert t.count(a2)==1; t=t.replace(a2,a2+'["jz-arpege-cache-suivant","nouvelle v1549 : chaque arpège cache le suivant"],   // v1549\n')
open(sys.argv[2],'w',encoding='utf-8').write(t); print('ok')
