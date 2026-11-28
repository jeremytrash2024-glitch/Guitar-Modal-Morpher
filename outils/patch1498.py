import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read(); orig=src
LV=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rep_in(b,a,c):
    assert b.count(a)==1,(a[:80],b.count(a)); return b.replace(a,c)
def block(gid):
    i0=src.index('{id:"%s"'%gid); m=re.compile(r'\n\s*(//|\{id:)').search(src,src.index('chords:[',i0))
    # end = after the line that closes the grid
    L=src[i0:].split('\n'); n=0; out=[]
    for l in L:
        out.append(l)
        if re.search(r'\}\]\},?\s*(//.*)?$',l) and re.match(r'\s*(chords:\[)?\{name:',l): break
    b='\n'.join(out); return i0,i0+len(b),b
def set_solos(b,S):
    L=b.split('\n'); k=0
    for i,l in enumerate(L):
        if re.match(r'\s*(chords:\[)?\{name:',l):
            s1,s2=S[k]
            l=re.sub(r',soloEcrit2:\[(\[.*?\])?\]',' ',l,count=1).replace(', ,',',') if 'soloEcrit2:' in l else l
            l=re.sub(r',soloEcrit:\[(\[.*?\])?\]','',l,count=1) if 'soloEcrit:' in l else l
            l=l.replace(' }','}').replace(' ,',',')
            j=l.find('}]}') if '}]}' in l else l.rfind('}')
            l=l[:j]+',soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+l[j:]
            L[i]=l; k+=1
    assert k==len(S),(k,len(S)); return '\n'.join(L)
def setp(b,key,P):
    if re.search(r'\n\s*%s:\[\[.*?\]\],\n'%key,b): return re.sub(r'(\n\s*)%s:\[\[.*?\]\],\n'%key,lambda m:m.group(1)+key+':'+J(P)+',\n',b,count=1)
    return b.replace('\nchords:[','\n'+key+':'+J(P)+',\nchords:[',1) if '\nchords:[' in b else re.sub(r'(\n\s*)chords:\[',lambda m:m.group(1)+key+':'+J(P)+','+m.group(1)+'chords:[',b,count=1)
def head(gid,b,add):
    return rep_in(b,'{id:"%s",'%gid,'{id:"%s", %s'%(gid,add))
R='intro:1, phraseSon:"rudess", phraseAuto:true, soloAuto:true, soloGuitare:"electric", echo:true,'
def lv(g,d): return LV.get(g,d)
# ---------- Cinq boîtes ----------
g="rock-cinq-boites-la"; i0,i1,b=block(g)
b=head(g,b,'soloSon:"saturee", rythmeDb:%s, soloDb:%s, phraseDb:%s, guitare:"electric", %s   /* v1498 — sur le modèle « Un seul doigt bouge » : rythmique claire, Solo saturé, un tour de rythmique seule ; la Phrase tenue de Jérémy reste, au synthé */'%(*lv(g,[0,-6,0]),R))
b=b.replace(' soloDb:5,',' ',1)
S=[([[0,"E5",0.5,"glissé"],[0.5,"F#5",0.5],[1,"E5",0.5],[1.5,"C#5",1.5,"vib"]],[[0,"A5",0.5,"glissé"],[0.5,"B5",0.5],[1,"A5",0.5],[1.5,"C#6",1.5,"tiré vib"]]),
   ([[0,"E5",0.5],[0.5,"F#5",0.5],[1,"E5",0.5],[1.5,"D5",1.5,"vib"]],[[0,"E5",0.25],[0.25,"F#5",0.25],[0.5,"A5",0.25],[0.75,"B5",0.25],[1,"D6",2,"vib"],[3,"B5",1]]),
   ([[0,"A5",0.5],[0.5,"B5",0.5],[1,"A5",0.5],[1.5,"G5",1.5,"vib"]],[[0,"B5",0.5],[0.5,"A5",0.5],[1,"G5",0.5],[1.5,"E5",0.5],[2,"G5",1.5,"vib"]]),
   ([[0,"E5",0.5],[0.5,"D5",0.5],[1,"E5",0.5],[1.5,"C5",1.5,"vib"]],[[0,"A5",0.25],[0.25,"G5",0.25],[0.5,"E5",0.25],[0.75,"D5",0.25],[1,"E5",0.25],[1.25,"G5",0.25],[1.5,"A5",0.25],[1.75,"C6",0.25],[2,"D6",0.5],[2.5,"C6",1.5,"vib"]]),
   ([[0,"G5",0.5],[0.5,"A5",0.5],[1,"G5",0.5],[1.5,"F5",1.5,"vib"]],[[0,"D6",0.25],[0.25,"C6",0.25],[0.5,"A5",0.25],[0.75,"G5",0.25],[1,"F5",0.25],[1.25,"G5",0.25],[1.5,"A5",0.25],[1.75,"C6",0.25],[2,"D6",1,"tiré vib"],[3,"C6",1]]),
   ([[0,"C5",0.25],[0.25,"D5",0.25],[0.5,"F5",0.25],[0.75,"G5",0.25],[1,"A5",0.5],[1.5,"G5",0.5],[2,"F5",1,"vib"]],[[0,"A5",1,"vib"],[1,"G5",0.5],[1.5,"F5",0.5],[2,"C5",2,"vib"]]),
   ([[0,"E5",0.5],[0.5,"D5",0.5],[1,"B4",1,"vib"],[2,"A4",1.5,"vib"]],[[0,"D5",0.5,"glissé"],[0.5,"B4",0.5],[1,"A4",2,"vib"]])]
b=set_solos(b,S)
b=rep_in(b,"Pour improviser : la même forme de penta mineure posée case 2, 7, 0, 5, puis 10 — elle saute d'une quarte à chaque fois.",
 "Pour improviser : la même forme de penta mineure posée case 2, 7, 0, 5, puis 10 — elle saute d'une quarte à chaque fois. Un tour de rythmique seule ; puis le synthé tient la note qui change, et la guitare saturée chante au-dessus une petite phrase qui retombe chaque fois sur elle, une octave plus haut : Do#, Ré, Sol, Do, Fa. Au tour suivant, la guitare monte et s'emballe sur La m 7 et Ré m 7, puis se pose.")
src=src[:i0]+b+src[i1:]
# ---------- La tierce qui hésite ----------
g="rock-tierce-hesite-la"; i0,i1,b=block(g)
b=head(g,b,'soloSon:"saturee", rythmeDb:%s, soloDb:%s, phraseDb:%s, %s   /* v1498 — sur le modèle « Un seul doigt bouge » : rythmique claire, Solo saturé, un tour de rythmique seule ; la Phrase tenue de Jérémy reste, au synthé */'%(*lv(g,[0,-6,0]),R))
b=b.replace(' soloDb:5,',' ',1)
S=[([[0,"C#5",1,"tiré½"],[1,"A4",0.5],[1.5,"C#5",0.5],[2,"E5",1.5,"vib"]],[[0,"E5",0.5,"glissé"],[0.5,"G5",0.5],[1,"A5",0.5],[1.5,"C#6",1.5,"tiré½ vib"],[3,"A5",1]]),
   ([[0,"F#5",1,"tiré½"],[1,"E5",0.5],[1.5,"D5",1.5,"vib"]],[[0,"D5",0.5],[0.5,"E5",0.5],[1,"F#5",1,"tiré½ vib"],[2,"A5",1],[3,"F#5",1]]),
   ([[0,"A4",0.5],[0.5,"C#5",1.5,"tiré½ vib"],[2,"B4",0.5],[2.5,"A4",1]],[[0,"A5",0.25],[0.25,"G5",0.25],[0.5,"E5",0.25],[0.75,"C5",0.25],[1,"C#5",1,"tiré½"],[2,"E5",1.5,"vib"]]),
   ([[0,"A4",0.5],[0.5,"C#5",0.5],[1,"E5",0.5],[1.5,"F#5",1.5,"vib"]],[[0,"C#5",0.5],[0.5,"E5",0.5],[1,"F#5",0.5],[1.5,"A5",1.5,"vib"],[3,"F#5",1]]),
   ([[0,"F#5",1,"tiré½"],[1,"A5",0.5],[1.5,"F#5",0.5],[2,"E5",0.5],[2.5,"D5",1,"vib"]],[[0,"A5",0.25],[0.25,"B5",0.25],[0.5,"A5",0.25],[0.75,"F5",0.25],[1,"F#5",1,"tiré½"],[2,"A5",0.25],[2.25,"B5",0.25],[2.5,"D6",1.5,"vib"]]),
   ([[0,"F5",1.5,"vib"],[1.5,"D5",0.5],[2,"B4",0.5],[2.5,"A4",1]],[[0,"D6",0.25],[0.25,"B5",0.25],[0.5,"A5",0.25],[0.75,"F5",0.25],[1,"D5",0.25],[1.25,"F5",0.25],[1.5,"A5",0.5],[2,"F5",2,"vib"]]),
   ([[0,"A4",0.5],[0.5,"B4",0.5],[1,"D5",1]],[[0,"E5",0.5],[0.5,"D5",0.5],[1,"B4",1]]),
   ([[0,"G#4",1,"tiré½"],[1,"B4",1]],[[0,"G#4",1,"tiré½"],[1,"B4",0.5],[1.5,"D5",0.5]]),
   ([[0,"C#5",2,"tiré½ vib"],[2,"A4",1.5,"vib"]],[[0,"C#5",2,"tiré½ vib"],[2,"E5",0.5,"glissé"],[2.5,"A4",1.5,"vib"]])]
b=set_solos(b,S)
b=rep_in(b,"tire la tierce mineure, ne la laisse pas tomber.",
 "tire la tierce mineure, ne la laisse pas tomber. Un tour de rythmique seule ; puis le synthé tient la note qui change, et la guitare saturée tire chaque tierce mineure jusqu'à la majeure. Au tour suivant, elle monte d'une octave et s'emballe sur Ré et Ré m 6, puis se pose sur le La.")
src=src[:i0]+b+src[i1:]
# ---------- Carlton ----------
g="rock-carlton-ii-v-devie"; i0,i1,b=block(g)
b=rep_in(b,' rythmeDb:5,',' ')
b=head(g,b,'soloSon:"legere", rythmeDb:%s, soloDb:%s, phraseDb:%s, guitare:"electric", %s   /* v1498 — sur le modèle « Un seul doigt bouge » : rythmique claire, Solo légèrement saturé (Jérémy), synthé qui dialogue, rôles inversés au 2e tour ; le synthé garde le fil Fa# → Fa */'%(*lv(g,[5,-6,4]),R))
PA=[["A4",8.5,0.5],["C#5",9,0.5],["E5",9.5,0.5],["F#5",10,2.5,"vib"],
    ["D5",25,0.5],["F5",25.5,0.5],["A5",26,2,"vib"],["G5",29,0.5],["F5",29.5,2.5,"vib"]]
PB=[["B4",0.5,0.5,"glissé"],["D5",1,0.5],["E5",1.5,0.5],["F#5",2,1,"vib"],["G5",4,0.5],["F#5",4.5,0.5],["E5",5,0.5],["C#5",5.5,1.5,"vib"],
    ["G5",16,0.5],["F#5",16.5,0.5],["E5",17,0.5],["D5",17.5,0.5],["B4",18,1,"vib"],
    ["E5",20,0.25],["F#5",20.25,0.25],["G5",20.5,0.25],["A5",20.75,0.25],["C#6",21,0.5],["A5",21.5,0.5],["G5",22,1,"vib"],
    ["F5",34,1.5,"vib"]]
b=setp(b,'phrase',PA); b=setp(b,'phrase2',PB)
S=[([[0.5,"B4",0.5,"glissé"],[1,"D5",0.5],[1.5,"E5",0.5],[2,"F#5",1,"vib"]],[]),
   ([[0,"G5",0.5],[0.5,"F#5",0.5],[1,"E5",0.5],[1.5,"C#5",1.5,"vib"]],[]),
   ([],[[0,"F#5",0.5,"glissé"],[0.5,"A5",0.5],[1,"C#6",1,"vib"],[2,"B5",0.5],[2.5,"A5",0.5],[3,"F#5",2,"vib"]]),
   ([[0,"G5",0.5],[0.5,"F#5",0.5],[1,"E5",0.5],[1.5,"D5",0.5],[2,"B4",1,"vib"]],[]),
   ([[0,"E5",0.25],[0.25,"F#5",0.25],[0.5,"G5",0.25],[0.75,"A5",0.25],[1,"C#6",0.5],[1.5,"A5",0.5],[2,"G5",1,"vib"]],[]),
   ([[9,"C5",0.5],[9.5,"A4",1.5,"vib"]],[[0,"D6",0.25],[0.25,"C6",0.25],[0.5,"A5",0.25],[0.75,"F5",0.25],[1,"G5",0.25],[1.25,"A5",0.25],[1.5,"C6",0.25],[1.75,"D6",0.25],[2,"C6",0.5],[2.5,"D6",1.5,"tiré vib"],[5,"A5",1],[6,"F5",1],[7,"E5",2,"vib"]])]
b=set_solos(b,S)
src=src[:i0]+b+src[i1:]
# ---------- Échelle hongroise ----------
g="rock-echhong-double-harm"; i0,i1,b=block(g)
b=head(g,b,'soloSon:"saturee", rythmeDb:%s, soloDb:%s, phraseDb:%s, guitare:"electric", %s   /* v1498 — sur le modèle « Un seul doigt bouge » (Jérémy) : rythmique claire, Solo saturé, synthé qui dialogue et garde le fil du Sib */'%(*lv(g,[0,-11.5,6]),R))
PA=[["G#4",8,0.5],["A4",8.5,0.5],["Bb4",9,2.5,"vib"],["D5",12,0.5],["C#5",12.5,0.5],["Bb4",13,2,"vib"],
    ["G#4",24,0.25],["A4",24.25,0.25],["Bb4",24.5,0.25],["D5",24.75,0.25],["E5",25,0.5],["D5",25.5,0.5],["Bb4",26,2,"vib"],["G#4",28.5,0.5],["E4",29,2,"vib"]]
PB=[["E5",0,0.5,"glissé"],["G#5",0.5,0.5],["A5",1,2,"vib"],["C#6",4,0.5],["Bb5",4.5,0.5],["A5",5,2,"vib"],
    ["A5",16,0.5],["G#5",16.5,0.5],["F5",17,0.5],["E5",17.5,0.5],["C#5",18,2,"vib"],["F5",21,0.5],["E5",21.5,1.5,"vib"]]
b=setp(b,'phrase',PA); b=setp(b,'phrase2',PB)
S=[([[0,"E5",0.5,"glissé"],[0.5,"G#5",0.5],[1,"A5",2,"vib"],[4,"C#5",0.5],[4.5,"E5",0.5],[5,"G#4",2,"vib"]],[]),
   ([],[[0,"D5",0.5],[0.5,"F5",0.5],[1,"G#5",0.5],[1.5,"Bb5",1.5,"tiré½ vib"],[4,"D6",0.5],[4.5,"C#6",0.5],[5,"Bb5",2,"vib"]]),
   ([[0,"A4",0.5],[0.5,"C#5",0.5],[1,"E5",1.5,"vib"],[3,"F5",0.5],[3.5,"E5",0.5],[4,"C#5",0.25],[4.25,"Bb4",0.25],[4.5,"A4",0.25],[4.75,"G#4",0.25],[5,"A4",2,"vib"]],[]),
   ([],[[0,"E5",0.25],[0.25,"G#5",0.25],[0.5,"Bb5",0.25],[0.75,"D6",0.25],[1,"C#6",0.25],[1.25,"Bb5",0.25],[1.5,"A5",0.25],[1.75,"G#5",0.25],[2,"Bb5",1,"tiré½ vib"],[3,"G#5",0.5],[3.5,"E5",0.5],[4,"D5",0.25],[4.25,"Bb4",0.25],[4.5,"G#4",0.25],[4.75,"Bb4",0.25],[5,"E5",2,"glissé vib"]])]
b=set_solos(b,S)
src=src[:i0]+b+src[i1:]
# ---------- moteur : soloSon "legere" ----------
a='else playGuitarMidi(e.midi,e.dur*beatSec,rel,e.vel*_soloGain()*((ch&&ch.wah)?1.41:1)); _effaceNote('
assert src.count(a)==1
src=src.replace(a,'else { playGuitarMidi(e.midi,e.dur*beatSec,rel,e.vel*_soloGain()*((ch&&ch.wah)?1.41:1)); if(gr && gr.soloSon==="legere"){ _gridCrunch=true; playGuitarMidi(e.midi,e.dur*beatSec,rel,e.vel*_soloGain()*0.45); } }   /* v1498 : soloSon:"legere" = son clair + un peu de son saturé dessous (Jérémy : « saturé léger ») */ _effaceNote(')
a='if(gr && gr.soloSon) _gridCrunch=(gr.soloSon==="saturee");'
assert src.count(a)==1
open(sys.argv[2],'w',encoding='utf-8').write(src)
