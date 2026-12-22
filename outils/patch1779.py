import sys,json
# appel : python3 outils/patch1779.py -7 12.6 4 0 0  (rythmeDb, basseDbSynth, basseSortieDb, soloDb, phraseDb mesurés)
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1779 — « Trois notes suffisent » (Stern) refaite sur la recette de v1775, dernière des quatre (blues v1778 : « c'est validé »)
rep('>v1778 · 22/12</div>','>v1779 · 22/12</div>')
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-stern-trois-notes-lam","v1779 : trois notes suffisent refaite — nylon qui coupe net, basse, sax et Solo écrits (Fusion)"],   // v1779\n')
V="vib"; h=.5
AM,D,G,C=("Am7","5-x-5-5-x-x","A:1",2),("D7","x-5-4-5-x-x","D:4",2),("Gmaj7","3-x-4-4-x-x","G:0",8),("Cmaj7","x-3-2-4-x-x","C:0",4)
ph=[["E5",.5,h],["G5",1,h],["E5",1.5,h],["F#5",2,h],["A5",2.5,h],["F#5",3,h],["E5",3.5,h],["D5",4,2,V],["B4",6.5,h],["A4",7,1],
    ["C5",16,h],["E5",16.5,h],["A5",17,1],["F#5",18,h],["E5",18.5,h],["D5",19,h],["C5",19.5,h],["B4",20,2,V],["D5",22.5,h],["E5",23,1]]
ph2=[["B4",8.5,h],["D5",9,h],["F#5",9.5,1.5,V],["E5",11,h],["D5",11.5,h],["B4",12,1],["D5",13,h],["E5",13.5,h],["G5",14,1.5,V],
     ["E5",24.5,h],["F#5",25,h],["A5",25.5,1,V],["F#5",26.5,h],["D5",27,1],["E5",28,h],["G5",28.5,h],["E5",29,h],["D5",29.5,h],["B4",30,1.5,V]]
S1={2:[[4.5,"D5",h],[5,"F#5",h],[5.5,"A5",1,V],[6.5,"F#5",h],[7,"E5",h],[7.5,"D5",h]],3:[[0,"E5",1.5,V],[1.5,"G5",h],[2,"F5",h],[2.5,"E5",h],[3,"D5",h],[3.5,"B4",h]],
    6:[[4.5,"F#5",h],[5,"A5",h],[5.5,"B5",1,V],[6.5,"A5",h],[7,"F#5",h],[7.5,"D5",h]],7:[[0,"E5",h],[.5,"G5",h],[1,"B5",1.5,V],[2.5,"A5",h],[3,"G5",1]]}
S2={0:[[0,"E5",.25],[.25,"G5",.25],[.5,"A5",h],[1,"G5",h],[1.5,"E5",h]],1:[[0,"F#5",h],[.5,"A5",h],[1,"F#5",h],[1.5,"D#5",h]],2:[[0,"D5",1.5,V],[1.5,"E5",h],[2,"F#5",1.5,V]],
    4:[[0,"A5",h],[.5,"G5",h],[1,"E5",h],[1.5,"C5",h]],5:[[0,"D5",h],[.5,"F#5",h],[1,"A5",h],[1.5,"C6",h]],6:[[0,"B5",2,V],[2.5,"A5",h],[3,"F#5",h],[3.5,"D5",h]]}
APP={"Am7":4,"D7":4,"Gmaj7":4,"Cmaj7":-4}
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
out=[]
for i,(nom,v,sc,b) in enumerate([AM,D,G,C]*2):
    app=APP[nom]
    if b==2: b1=[[0,0,.75],[1.75,0,.25]]; b2=[[0,0,h],[.75,12,.25],[1.5,app,h]]
    else:
        b1=[[0,0,.75],[1.75,0,h],[2.5,7,1.25]]; b2=[[0,0,h],[.75,12,.25],[1.75,0,h],[2.5,7,h],[3,9,h]]
        if b==8: b1+=[[4,0,.75],[5.75,0,h],[6.5,7,1.25]]; b2+=[[4,0,h],[4.75,12,.25],[5.75,0,h],[6.5,7,h],[7,9,h]]
        b2+=[[b-.5,app,h]]
    out.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(nom,b,v,sc,j(b1),j(b2),j(S1.get(i,[])),j(S2.get(i,[]))))
a=s.index('{id:"fus-stern-trois-notes-lam"'); b=s.index('// v888 remix : le ii-V bebop dans une mesure')
s=s[:a]+'''{id:"fus-stern-trois-notes-lam", coupsNets:{sec:0.11, tient:2.25, temps:0.64}, lecons:{voicings:2, cadences:2, basses:1}, feel:"droit", fondamentale:"nom", root:"A", scale:"A:1", voix:"nylon", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:%s, basseDbSynth:%s, basseSortieDb:%s, soloDb:%s, phraseDb:%s,   /* v1779 : refaite sur la recette de « La forme à deux noms » (v1775) ; les quatre mesures écrites deux fois, pour que les mélodies changent */
name:"Trois notes suffisent — dans la langue de Mike Stern", tempo:112, groove:"funkFusion",
desc:"Le geste : trois notes par accord, fondamentale, tierce et septième, entre les cases 2 et 5 ; d'un accord au suivant, une note reste et les autres descendent d'une ou deux cases. La m7 et Ré 7 se partagent la première mesure. Pour improviser : Sol majeur partout, sauf le Fa# qui devient Fa sur le Do maj7.",
phrase:%s,
phrase2:%s,
chords:['''%(*sys.argv[1:6],j(ph),j(ph2))+',\n'.join(out)+']},   '+s[b:]
open(p,'w',encoding='utf-8').write(s); print("ok")
