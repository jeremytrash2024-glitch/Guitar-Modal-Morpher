import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read(); orig=src
LV=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rep(a,c):
    global src; assert src.count(a)==1,(a[:80],src.count(a)); src=src.replace(a,c)
# ---- basse : +6 dB sur les 7 (Jérémy : « basse trop faible ») ; valeurs finales passées en argument si mesurées
B0={"cin-echhong-lydien-2-6":-9,"cin-echhong-locrien-bb3-bb7":-10,"prog-echhong-ionien-5-2":-12.5,"cla-echhong-hongrois":-6,"rock-echhong-double-harm":-13,"fus-echhong-oriental":-11.5,"metal-echhong-ultraphrygien":-14}
for g,b in B0.items():
    i=src.index('{id:"%s"'%g); j=src.index('\n',i); line=src[i:j]
    nb=LV.get(g,{}).get('basse',b+6)
    l2=line.replace('basseDb:%s,'%(int(b) if b==int(b) else b),'basseDb:%s,'%(int(nb) if nb==int(nb) else nb),1)
    assert l2!=line,g; src=src[:i]+l2+src[j:]
G={
"prog-echhong-ionien-5-2":dict(son="saturee",ph="rudess",held=["C#4","C4","C#4","C4"],
 bass=[[[0,12,3],[3,16,1],[4,20,2],[6,23,1],[7,24,1]],[[0,12,3],[3,16,1],[4,18,2],[6,22,1],[7,12,1]],[[0,12,3],[3,15,1],[4,19,2],[6,23,1],[7,12,1]],[[0,12,3],[3,15,1],[4,19,2],[6,21,1],[7,16,1]]],
 A=[[[0,"A4",0.5,"glissé"],[0.5,"C5",0.5],[1,"A4",0.5],[1.5,"C#5",2.5,"vib"],[5,"F5",0.5],[5.5,"D5",0.5],[6,"C#5",1.5,"vib"]],
    [[0,"G#4",0.5],[0.5,"D5",0.5],[1,"G#4",0.5],[1.5,"C5",2.5,"vib"],[5,"F#5",0.5],[5.5,"D5",0.5],[6,"C5",1.5,"vib"]],
    [[0,"A4",0.5],[0.5,"C5",0.5],[1,"A4",0.5],[1.5,"C#5",2.5,"vib"],[5,"F5",0.5],[5.5,"F#5",0.5],[6,"C#5",1.5,"vib"]],
    [[0,"G#4",0.5],[0.5,"D5",0.5],[1,"F5",0.5],[1.5,"C5",2.5,"vib"],[5,"D5",0.5],[5.5,"G#4",0.5],[6,"F4",1.5,"vib"]]],
 B=[[[0,"C#5",0.5,"glissé"],[0.5,"F5",0.5],[1,"G#5",0.5],[1.5,"C#6",2,"vib"],[4,"C6",0.5],[4.5,"G#5",0.5],[5,"F5",0.5],[5.5,"C#5",2,"vib"]],
    [[0,"D5",0.5],[0.5,"F#5",0.5],[1,"G#5",0.5],[1.5,"C6",2,"tiré½ vib"],[4,"D6",0.5],[4.5,"C6",0.5],[5,"G#5",0.5],[5.5,"F#5",2,"vib"]],
    [[0,"F#5",0.25],[0.25,"G#5",0.25],[0.5,"A5",0.25],[0.75,"C6",0.25],[1,"C#6",1.5,"vib"],[2.5,"A5",0.25],[2.75,"G#5",0.25],[3,"F5",0.25],[3.25,"F#5",0.25],[3.5,"A5",0.5],[4,"C#6",2,"tiré½ vib"]],
    [[0,"D6",0.25],[0.25,"C6",0.25],[0.5,"G#5",0.25],[0.75,"F5",0.25],[1,"D5",0.5],[1.5,"C5",2,"vib"],[4,"G#4",0.5,"glissé"],[4.5,"C5",2.5,"vib"]]],
 txt="Un tour de rythmique seule ; puis la basse marche, le synthé tient la note qui fait le mode : Do# sur La maj7#5 et Fa# m(maj7), Do sur Sol#7b5 et Fa m6 — les deux tierces collées. La guitare saturée chante au-dessus une petite phrase qui retombe chaque fois sur cette note, une octave plus haut. Au tour suivant, elle monte et s'emballe sur Fa# m(maj7), puis se pose sur Fa m6."),
"cla-echhong-hongrois":dict(son="claire",ph="shakuhachi",held=["E4","D#4","E4","D#4"],
 bass=[[[0,12,3],[3,15,1],[4,19,2],[6,23,1],[7,12,1]],[[0,12,3],[3,15,1],[4,19,2],[6,21,1],[7,12,1]],[[0,12,3],[3,15,1],[4,19,2],[6,23,1],[7,11,1]],[[0,12,3],[3,16,1],[4,19,2],[6,23,1],[7,17,1]]],
 A=[[[0,"C5",0.5,"glissé"],[0.5,"D#5",0.5],[1,"C5",0.5],[1.5,"E5",2.5,"vib"],[5,"G#5",0.5],[5.5,"F5",0.5],[6,"E5",1.5,"vib"]],
    [[0,"B4",0.5],[0.5,"F5",0.5],[1,"B4",0.5],[1.5,"D#5",2.5,"vib"],[5,"G#5",0.5],[5.5,"F5",0.5],[6,"D#5",1.5,"vib"]],
    [[0,"C5",0.5],[0.5,"F5",0.5],[1,"C5",0.5],[1.5,"E5",2.5,"vib"],[5,"G#5",0.5],[5.5,"F5",0.5],[6,"C5",1.5,"vib"]],
    [[0,"B4",0.5],[0.5,"E5",0.5],[1,"G#4",0.5],[1.5,"D#5",2.5,"vib"],[5,"E5",0.5],[5.5,"B4",0.5],[6,"G#4",1.5,"vib"]]],
 B=[[[0,"E5",0.5,"glissé"],[0.5,"G#5",0.5],[1,"A5",0.5],[1.5,"C6",2,"vib"],[4,"B5",0.5],[4.5,"A5",0.5],[5,"G#5",0.5],[5.5,"E5",2,"vib"]],
    [[0,"D#5",0.5],[0.5,"F5",0.5],[1,"G#5",0.5],[1.5,"B5",2,"vib"],[4,"G#5",0.5],[4.5,"F5",0.5],[5,"D#5",0.5],[5.5,"B4",2,"vib"]],
    [[0,"C5",0.25],[0.25,"D#5",0.25],[0.5,"E5",0.25],[0.75,"F5",0.25],[1,"G#5",1.5,"vib"],[2.5,"F5",0.25],[2.75,"E5",0.25],[3,"D#5",0.25],[3.25,"E5",0.25],[3.5,"G#5",0.5],[4,"C6",2,"vib"]],
    [[0,"B5",0.25],[0.25,"G#5",0.25],[0.5,"E5",0.25],[0.75,"D#5",0.25],[1,"E5",0.5],[1.5,"B4",2,"vib"],[4,"B4",0.5],[4.5,"D#5",2.5,"vib"]]],
 txt="Un tour seul ; puis la basse marche, le shakuhachi tient la note qui tire : Mi sur La m(maj7) et Fa m(maj7), Ré# sur Sol# m6 et Mi maj7 — la deuxième sensible qui hésite. La guitare claire chante au-dessus une petite phrase qui retombe chaque fois sur cette note, une octave plus haut. Au tour suivant, elle monte et s'emballe sur Fa m(maj7), puis se pose sur Ré#."),
"rock-echhong-double-harm":dict(son="saturee",ph="rudess",held=["A4","A#4","A4","A#4"],
 bass=[[[0,12,3],[3,16,1],[4,19,2],[6,23,1],[7,12,1]],[[0,12,3],[3,14,1],[4,18,1],[5,14,1],[6,18,1],[7,21,1]],[[0,12,3],[3,16,1],[4,20,2],[6,23,1],[7,11,1]],[[0,12,3],[3,16,1],[4,18,2],[6,22,1],[7,17,1]]],
 A=[[[0,"E5",0.5,"glissé"],[0.5,"G#5",0.5],[1,"E5",0.5],[1.5,"A5",2.5,"vib"],[5,"C#6",0.5],[5.5,"G#5",0.5],[6,"A5",1.5,"vib"]],
    [[0,"D5",0.5],[0.5,"F5",0.5],[1,"D5",0.5],[1.5,"A#5",2.5,"tiré½ vib"],[5,"F5",0.5],[5.5,"G#5",0.5],[6,"A#5",1.5,"vib"]],
    [[0,"C#5",0.5],[0.5,"E5",0.5],[1,"C#5",0.5],[1.5,"A5",2.5,"vib"],[5,"F5",0.5],[5.5,"E5",0.5],[6,"C#5",1.5,"vib"]],
    [[0,"D5",0.5],[0.5,"E5",0.5],[1,"G#5",0.5],[1.5,"A#5",2.5,"vib"],[5,"G#5",0.5],[5.5,"E5",0.5],[6,"D5",1.5,"vib"]]],
 B=[[[0,"A5",0.5,"glissé"],[0.5,"C#6",0.5],[1,"G#5",0.5],[1.5,"C#6",2,"vib"],[4,"A#5",0.5],[4.5,"A5",0.5],[5,"G#5",0.5],[5.5,"E5",2,"vib"]],
    [[0,"F5",0.5],[0.5,"G#5",0.5],[1,"A#5",0.5],[1.5,"D6",2,"vib"],[4,"C#6",0.5],[4.5,"A#5",0.5],[5,"G#5",0.5],[5.5,"F5",2,"vib"]],
    [[0,"E5",0.25],[0.25,"F5",0.25],[0.5,"A5",0.25],[0.75,"C#6",0.25],[1,"C#6",1.5,"tiré vib"],[2.5,"A5",0.25],[2.75,"F5",0.25],[3,"E5",0.25],[3.25,"C#5",0.25],[3.5,"F5",0.5],[4,"A5",2,"vib"]],
    [[0,"D6",0.25],[0.25,"A#5",0.25],[0.5,"G#5",0.25],[0.75,"E5",0.25],[1,"D5",0.5],[1.5,"A#5",2,"vib"],[4,"D5",0.5],[4.5,"E5",2.5,"vib"]]],
 txt="Un tour de rythmique seule ; puis la basse marche, le synthé tient la note qui fait le mode : La sur La maj7 et Fa maj7#5, Sib sur Sib7/Sol# et Mi7b5 — le demi-ton qui s'enroule autour de la fondamentale. La guitare saturée chante au-dessus une petite phrase qui retombe chaque fois sur cette note, une octave plus haut. Au tour suivant, elle monte et s'emballe sur Fa maj7#5, puis se pose."),
"fus-echhong-oriental":dict(son="legere",ph="sax",held=["D#4","D4","D#4","D4"],
 bass=[[[0,12,3],[3,16,1],[4,18,2],[6,22,1],[7,13,1]],[[0,12,3],[3,15,1],[4,19,2],[6,23,1],[7,12,1]],[[0,12,3],[3,15,1],[4,19,2],[6,21,1],[7,12,1]],[[0,12,3],[3,16,1],[4,19,2],[6,23,1],[7,18,1]]],
 A=[[[0,"A4",0.5,"glissé"],[0.5,"C#5",0.5],[1,"A4",0.5],[1.5,"D#5",2.5,"vib"],[5,"G5",0.5],[5.5,"C#5",0.5],[6,"D#5",1.5,"vib"]],
    [[0,"G4",0.5],[0.5,"A#4",0.5],[1,"G4",0.5],[1.5,"D5",2.5,"vib"],[5,"F#5",0.5],[5.5,"G5",0.5],[6,"D5",1.5,"vib"]],
    [[0,"F#4",0.5],[0.5,"A4",0.5],[1,"F#4",0.5],[1.5,"D#5",2.5,"vib"],[5,"F#5",0.5],[5.5,"C#5",0.5],[6,"D#5",1.5,"vib"]],
    [[0,"G4",0.5],[0.5,"A#4",0.5],[1,"G4",0.5],[1.5,"D5",2.5,"vib"],[5,"A#4",0.5],[5.5,"G4",0.5],[6,"D5",1.5,"vib"]]],
 B=[[[0,"D#5",0.5,"glissé"],[0.5,"G5",0.5],[1,"A5",0.5],[1.5,"C#6",2,"vib"],[4,"A#5",0.5],[4.5,"A5",0.5],[5,"G5",0.5],[5.5,"D#5",2,"vib"]],
    [[0,"D5",0.5],[0.5,"F#5",0.5],[1,"G5",0.5],[1.5,"A#5",2,"vib"],[4,"A5",0.5],[4.5,"G5",0.5],[5,"F#5",0.5],[5.5,"D5",2,"vib"]],
    [[0,"C#5",0.25],[0.25,"D#5",0.25],[0.5,"F#5",0.25],[0.75,"A5",0.25],[1,"C#6",1.5,"vib"],[2.5,"A5",0.25],[2.75,"F#5",0.25],[3,"D#5",0.25],[3.25,"F#5",0.25],[3.5,"A5",0.5],[4,"D#5",2,"vib"]],
    [[0,"D6",0.25],[0.25,"A#5",0.25],[0.5,"G5",0.25],[0.75,"D#5",0.25],[1,"D5",0.5],[1.5,"A#4",2,"vib"],[4,"G4",0.5,"glissé"],[4.5,"D5",2.5,"vib"]]],
 txt="Un tour de rythmique seule ; puis la basse marche, le sax tient la note qui fait le mode : Mib sur La7b5 et Fa# m6, Ré sur Sol m(maj7) et Mib maj7 — le demi-ton du triton partagé. La guitare, légèrement saturée, chante au-dessus une petite phrase qui retombe chaque fois sur cette note, une octave plus haut. Au tour suivant, elle monte et s'emballe sur Fa# m6, puis se pose."),
}
for g,d in G.items():
    i0=src.index('{id:"%s"'%g); i1=src.index('}]}',src.index('chords:[',i0))+3; b=src[i0:i1]
    so,ph,ry=LV.get(g,{}).get('solo',-10),LV.get(g,{}).get('phrase',0),None
    b=b.replace('{id:"%s", nappeAccord:true, accordsSecs:true,'%g,
      '{id:"%s", nappeAccord:true, accordsSecs:true, effacer:true, intro:1, soloSon:"%s", soloDb:%s, phraseDb:%s, phraseSon:"%s", phraseAuto:true, soloAuto:true, soloGuitare:"electric", echo:true,   /* v1506 — sur le modèle « Cinq boîtes » (Jérémy) : basse écrite qui marche, voix tenue sur la note qui fait le mode, Solo en petite phrase qui retombe sur elle */'%(g,d['son'],so,ph,d['ph']),1)
    assert 'v1506' in b
    P=[[n,8*k,7] for k,n in enumerate(d['held'])]
    b=re.sub(r'(\n\s*)chords:\[',lambda m:m.group(1)+'phrase:'+J(P)+','+m.group(1)+'chords:[',b,count=1)
    L=b.split('\n'); k=0
    for i,l in enumerate(L):
        if re.search(r'\{name:"[^"]+",beats:8,voicing:',l):
            l=re.sub(r'(\{name:"[^"]+",beats:8,)(voicing:"[^"]+",scale:"[^"]+")\}',lambda m:m.group(1)+'basseLigne:'+J(d['bass'][k])+','+m.group(2)+',soloEcrit:'+J(d['A'][k])+',soloEcrit2:'+J(d['B'][k])+'}',l)
            assert 'soloEcrit2' in l,(g,k); L[i]=l; k+=1
    assert k==4; b='\n'.join(L)
    m=re.search(r'Pour improviser : [^"]*\.(?=")',b); assert m,g
    b=b[:m.end()]+' '+d['txt']+b[m.end():]
    src=src[:i0]+b+src[i1:]
# Nouveautés
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","remix v1506 (basse, %s, Solo)"],%s\n'%(g,{"rudess":"synthé","sax":"sax","shakuhachi":"shakuhachi"}[G[g]['ph']],'   // v1506 — Échelle hongroise 2 à 5 sur le modèle « Cinq boîtes »' if k==0 else '') for k,g in enumerate(["prog-echhong-ionien-5-2","cla-echhong-hongrois","rock-echhong-double-harm","fus-echhong-oriental"])))
open(sys.argv[2],'w',encoding='utf-8').write(src)
