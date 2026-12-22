import sys,re
# appel : python3 outils/patch1775.py -9 12.6 2.5 0  (rythmeDb, basseDbSynth, soloDb, phraseDb mesurés)
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1775 — Jérémy sur v1774 : « à part celles en Fa et Sol, je n'aime pas du tout le son de guitare, le reste n'est pas terrible non plus » (folk acier coupée
# court ; sax, Solo et basse improvisés). Choix : nylon ; refaire une grille puis juger ; les trois autres reviennent comme avant.
rep('>v1774 · 22/12</div>','>v1775 · 22/12</div>')
for i,c in (("fus-stern-trois-notes-lam","{sec:0.16, part:0.3, tient:0, temps:0.8}"),("fus-carlton-blues","{sec:0.14, tient:0, temps:0.85}"),("fus-side-slip-la","{sec:0.16, part:0.3, tient:0, temps:0.8}")):
    rep('{id:"%s", coupsNets:%s,'%(i,c),'{id:"%s",'%i)
for i in ("fus-stern-trois-notes-lam","fus-carlton-blues","fus-carlton-triton","fus-side-slip-la"):
    rep('["%s","v1774 : la guitare coupe net, seul le premier temps de l\'accord sonne (Fusion)"],   // v1774\n'%i,'')
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-carlton-triton","v1775 : la forme à deux noms refaite — nylon qui coupe net, basse, sax et Solo écrits (Fusion)"],   // v1775\n')
a=s.index('{id:"fus-carlton-triton"'); b=s.index('{id:"fus-nitti-basse-monte"')
def ch(nom,v,sc,q,app,h3,s1,s2):
    # basse : sur la grosse caisse (0, 1¾, 2½) ; au 2e tour l'octave, une note de couleur sur le 3, puis l'approche d'un demi-ton
    return '{name:"%s",beats:4,voicing:"%s",scale:"%s",basseLigne:[[0,0,0.75],[1.75,0,0.5],[2.5,%d,1.25]],basseLigne2:[[0,0,0.5],[0.75,12,0.25],[1.75,0,0.5],[2.5,%d,0.5],[3,%d,0.5],[3.5,%d,0.5]],soloEcrit:%s,soloEcrit2:%s}'%(nom,v,sc,q,q,h3,app,s1,s2)
D,G,C,B="x-x-3-5-5-x","x-x-3-4-5-x","x-x-2-4-3-x","x-x-3-4-5-x"
ALT="C#:melodicMinor:6"
CH=[ch("Dm9",D,"C:0",7,4,10,'[]','[[0.5,"E5",0.5],[1,"D5",0.5],[1.5,"C5",0.25],[1.75,"D5",0.25],[2,"E5",1.5,"vib"],[3.5,"G5",0.5]]'),
 ch("G13",G,"C:0",7,4,10,'[]','[[0,"A5",1.5],[1.5,"G5",0.5],[2,"E5",2,"vib"]]'),
 ch("Cmaj9",C,"C:0",7,-1,9,'[[0.5,"G5",0.5],[1,"E5",0.5],[1.5,"D5",1.5,"vib"],[3,"B4",0.5],[3.5,"A4",0.5]]','[]'),
 ch("Cmaj9",C,"C:0",7,1,9,'[[0,"G4",1],[1.5,"A4",0.5],[2,"B4",2,"vib"]]','[]'),
 ch("Dm9",D,"C:0",7,-2,10,'[]','[[0,"C5",0.5],[0.5,"E5",0.5],[1,"A5",1.5,"vib"],[2.5,"G5",0.5],[3,"E5",0.5],[3.5,"D5",0.5]]'),
 ch("Db7#9",B,ALT,10,-2,12,'[]','[[0,"C#5",0.5],[0.5,"E5",0.5],[1,"A5",1],[2,"G5",0.5],[2.5,"F5",0.5],[3,"E5",1,"vib"]]'),
 ch("Cmaj9",C,"C:0",7,-1,9,'[[0.5,"D5",0.5],[1,"E5",0.5],[1.5,"G5",1],[2.5,"B5",1.5,"vib"]]','[]'),
 ch("Cmaj9",C,"C:0",7,1,9,'[[0.5,"A5",0.5],[1,"G5",0.5],[1.5,"E5",1],[2.5,"D5",1.5,"vib"]]','[]')]
s=s[:a]+'''{id:"fus-carlton-triton", coupsNets:{sec:0.13, tient:2.25, temps:0.64}, lecons:{dominantes:2, voicings:2}, feel:"droit", fondamentale:"nom", root:"C", scale:"C:0", voix:"nylon", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:RYT, basseDbSynth:BAS, soloDb:SOL, phraseDb:PHR,   /* v1775 : refaite dans le son de So What en quartes (nylon qui coupe net, funk « The One » au kit fusion) ; sax et guitare se répondent toutes les deux mesures, places échangées au 2e tour ; le Mi en haut des accords ne bouge pas, chaque phrase s'y appuie */
name:"La forme à deux noms — dans la langue de Larry Carlton", tempo:96, groove:"funkFusion",
desc:"Le geste : Ré m9, Sol 13, Do maj9 sur les cordes de Ré, Sol et Si. La deuxième fois, la main joue le même Sol 13, mais la basse met un Réb dessous : il devient Réb 7#9, et la basse glisse Ré, Réb, Do. Pour improviser : Do majeur, et Réb altéré sur le Réb 7#9 ; le Mi va avec tous les accords.",
phrase:[["A4",0.5,0.5],["C5",1,0.5],["E5",1.5,2,"vib"],["D5",3.5,0.5],["B4",4,1],["D5",5,0.5],["E5",5.5,2,"vib"],
        ["C5",16.5,0.5],["E5",17,0.5],["G5",17.5,1.5,"vib"],["E5",19,0.5],["D5",19.5,0.5],["C#5",20,0.5],["E5",20.5,0.5],["G5",21,1],["F5",22,0.5],["E5",22.5,1.5,"vib"]],
phrase2:[["D5",8.5,0.5],["E5",9,0.5],["G5",9.5,1.5,"vib"],["E5",11,0.5],["D5",11.5,0.5],["B4",12,1],["A4",13.5,0.5],["G4",14,1.5],
         ["G5",24.5,0.5],["E5",25,0.5],["D5",25.5,1],["B4",26.5,1.5,"vib"],["D5",28.5,0.5],["E5",29,2.5,"vib"]],
chords:['''.replace('RYT',sys.argv[1]).replace('BAS',sys.argv[2]).replace('SOL,',sys.argv[3]+',').replace('PHR',sys.argv[4])+',\n'.join(CH)+']},\n        '+s[b:]
open(p,'w',encoding='utf-8').write(s); print("ok")
