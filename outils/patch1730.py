import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1730 — nouvelle grille Fusion dans le son de « So What en quartes » : l'arpège bâti sur la 6 (Jérémy)
B1='basseLigne:[[0,0,0.75],[1.75,0,0.5],[2.5,7,1.25]]'
def b2(sept,app): return 'basseLigne2:[[0,0,0.5],[0.75,12,0.25],[1.75,0,0.5],[2.5,7,0.5],[3,%d,0.5],[3.5,%d,0.5]]'%(sept,app)
def ev(L): return '['+','.join('[%s,"%s",%s%s]'%(t,n,d,(',"vib"' if v else '')) for t,n,d,v in L)+']'
CH=[ # nom, doigté, gamme, arpJoue, 7e ou 6 de la basse, approche, Solo tour 1, Solo tour 2
 ("Am7","5-x-5-5-5-x","A:1","F#m7b5",10,-1,
  [(0,"F#3",.5,0),(.5,"A3",.5,0),(1,"C4",.5,0),(1.5,"E4",.5,0),(2,"A4",2,1)],
  [(0,"F#3",.5,0),(.5,"C4",.5,0),(1,"A3",.5,0),(1.5,"E4",.5,0),(2,"F#4",.5,0),(2.5,"C5",.5,0),(3,"A4",1,0)]),
 ("Am6","5-x-4-5-5-x","A:1","F#m7b5",9,1,
  [(0,"F#4",.5,0),(.5,"A4",.5,0),(1,"C5",.5,0),(1.5,"A4",.5,0),(2,"F#4",2,1)],
  [(0,"C5",.5,0),(.5,"F#4",.5,0),(1,"A4",.5,0),(1.5,"E4",.5,0),(2,"F#4",2,1)]),
 ("Am7","5-x-5-5-5-x","A:1","F#m7b5",10,-1,
  [(0,"E4",.5,0),(.5,"C4",.5,0),(1,"A3",.5,0),(1.5,"F#3",.5,0),(2,"A3",2,0)],
  [(0,"E4",.5,0),(.5,"A3",.5,0),(1,"C4",.5,0),(1.5,"F#3",.5,0),(2,"A3",.5,0),(2.5,"C4",.5,0),(3,"E4",1,0)]),
 ("Am6","5-x-4-5-5-x","A:1","F#m7b5",9,4,
  [(0,"F#3",.5,0),(.5,"A3",.5,0),(1,"C4",.5,0),(1.5,"E4",.5,0),(2,"F#4",2,1)],
  [(0,"F#3",.5,0),(.5,"C4",.5,0),(1,"A3",.5,0),(1.5,"E4",.5,0),(2,"F#4",2,1)]),
 ("Dm7","10-x-10-10-10-x","D:1","Bm7b5",10,-1,
  [(0,"B3",.5,0),(.5,"D4",.5,0),(1,"F4",.5,0),(1.5,"A4",.5,0),(2,"D5",2,1)],
  [(0,"B3",.5,0),(.5,"F4",.5,0),(1,"D4",.5,0),(1.5,"A4",.5,0),(2,"B4",.5,0),(2.5,"F5",.5,0),(3,"D5",1,0)]),
 ("Dm6","10-x-9-10-10-x","D:1","Bm7b5",9,1,
  [(0,"B4",.5,0),(.5,"D5",.5,0),(1,"F5",.5,0),(1.5,"D5",.5,0),(2,"B4",2,1)],
  [(0,"F5",.5,0),(.5,"B4",.5,0),(1,"D5",.5,0),(1.5,"A4",.5,0),(2,"B4",2,1)]),
 ("Dm7","10-x-10-10-10-x","D:1","Bm7b5",10,-1,
  [(0,"A4",.5,0),(.5,"F4",.5,0),(1,"D4",.5,0),(1.5,"B3",.5,0),(2,"D4",2,0)],
  [(0,"A4",.5,0),(.5,"D4",.5,0),(1,"F4",.5,0),(1.5,"B3",.5,0),(2,"D4",.5,0),(2.5,"F4",.5,0),(3,"A4",1,0)]),
 ("Dm6","10-x-9-10-10-x","D:1","Bm7b5",9,6,
  [(0,"B3",.5,0),(.5,"D4",.5,0),(1,"F4",.5,0),(1.5,"A4",.5,0),(2,"B4",2,1)],
  [(0,"B3",.5,0),(.5,"F4",.5,0),(1,"D4",.5,0),(1.5,"A4",.5,0),(2,"B4",2,1)]),
]
chords=',\n                '.join('{name:"%s",arpJoue:"%s",beats:4,voicing:"%s",scale:"%s",%s,%s,soloEcrit:%s,soloEcrit2:%s}'%(n,a,v,sc,B1,b2(se,ap),ev(s1),ev(s2)) for n,v,sc,a,se,ap,s1,s2 in CH)
PH='[["G4",0,3.5,"vib"],["F#4",4,3.5,"vib"],["G4",8,3.5],["F#4",12,3.5,"vib"],["C5",16,3.5],["B4",20,3.5,"vib"],["C5",24,3.5],["B4",28,3.5,"vib"]]'
PH2='[["C5",0,1],["A4",1,1],["G4",2,2],["F#4",4,3.5,"vib"],["E4",8,1],["A4",9,1],["G4",10,2],["F#4",12,3.5,"vib"],["F5",16,1],["D5",17,1],["C5",18,2],["B4",20,3.5,"vib"],["A4",24,1],["D5",25,1],["C5",26,2],["B4",28,3.5,"vib"]]'
G=('{id:"fus-sixte-doigt", root:"A", scale:"A:1", feel:"droit", fondamentale:"nom", voix:"nylon", phraseAuto:true, soloAuto:true, rythmeDb:12, basseDbSynth:9.4, soloDb:3, phraseDb:-1, nappe:"sho",   /* v1730 : Solo +2 dB pour être au niveau du sax (mesuré) — dans le son de So What en quartes : l\'arpège bâti sur la 6 (Jérémy) */\n'
   '        name:"Le doigt qui descend — l\'arpège de la 6, La dorien puis une quarte plus haut", tempo:96, groove:"funkFusion",\n'
   '        desc:"Le geste : ta forme de m7 ; un seul doigt descend d\'une case et la 7e devient la 6 (m6). Puis pareil une quarte plus haut (case 5 → case 10). Pour improviser : l\'arpège bâti sur la 6 — Fa# m7♭5 en La dorien, Si m7♭5 en Ré dorien. Sur le m7 la 6 passe, sur le m6 elle se pose.",\n'
   '        phrase:'+PH+',\n        phrase2:'+PH2+',\n        chords:['+chords+']}')
END='soloEcrit2:[[1,"C6",0.5],[1.5,"A5",0.5],[2,"E5",2]]}]}\n    ]},'
rep(END, END[:-len('\n    ]},')]+',\n'+G+'\n    ]},')
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-sixte-doigt","nouvelle v1730 : le doigt qui descend — l\'arpège de la 6, La dorien puis Ré dorien (Fusion)"],   // v1730\n')
rep('>v1729 · 18/12</div>','>v1730 · 19/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
