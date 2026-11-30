# v1557 — le sax dans les 6 grilles d'arpèges : un tour chacun (Jérémy). Tours pairs : la guitare joue l'arpège écrit ; tours impairs : la guitare se tait
# (soloEcrit2:[]) et le sax rejoue les mêmes arpèges autrement (phrase2) : il part de la même note que la guitare, dans son registre, avec un autre rythme.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0); nom=lambda m:N[m%12]+str(m//12-1)
Q={"maj7":[0,4,7,11],"m7":[0,3,7,10],"7":[0,4,7,10],"m7b5":[0,3,6,10],"dim7":[0,3,6,9]}
def pcs(n):
    m=re.match(r'([A-G])([#b]?)(.*)',n); r=(NO[m.group(1)]+(1 if m.group(2)=='#' else -1 if m.group(2)=='b' else 0))%12
    return [(r+i)%12 for i in Q[m.group(3)]]
RY=[[(0,1.5),(1.5,0.5),(2,1),(3,1)], [(0,0.5),(0.5,0.5),(1,0.5),(1.5,2.5)], [(0,1),(1,1),(2,2)]]   # trois rythmes qui tournent
LO,HI=57,79   # registre du sax alto (La3 à Sol5)
GRILLES=["jz-arpege-cache-suivant","jz-une-position","jz-arpege-tierce","jz-tierce-trois-positions","jz-saut-quarte","jz-couleur-mineure"]
for gid in GRILLES:
    i=t.index('{id:"%s"'%gid); j=t.index('\n{id:"',i+5); bloc=t[i:j]; nb=bloc
    chs=re.findall(r'\{name:"([^"]+)",(?:arpJoue:"([^"]+)",)?(?:position:\d+,)?beats:(\d+).*?soloEcrit:(\[\[.*?\]\])\}',bloc)
    temps=0; prev=67; ph=[]; up=False
    for k,(n,a,b,so) in enumerate(chs):
        P=pcs(a or n); first=mid(json.loads(so)[0][1])%12
        T=[m for m in range(LO,HI+1) if m%12 in P]
        start=min([m for m in T if m%12==first], key=lambda m:abs(m-prev))
        idx=T.index(start); up=not up if (start>LO+4 and start<HI-4) else (start<=LO+4)
        ry=RY[k%3] if k<len(chs)-1 else [(0,1),(1,3)]   # dernier accord : une note longue pour finir
        for (st,du) in ry:
            ph.append([nom(T[idx]),temps+st,du]+(["vib"] if du>=2 else []))
            j2=idx+(1 if up else -1)
            if j2<0 or j2>=len(T): up=not up; j2=idx+(1 if up else -1)
            idx=j2
        prev=mid(ph[-1][0]); temps+=int(b)
    # vérif : notes du sax dans l'arpège de chaque accord
    tt=0
    for (n,a,b,so) in chs:
        for e in ph:
            if tt<=e[1]<tt+int(b): assert mid(e[0])%12 in pcs(a or n), (gid,n,e)
        tt+=int(b)
    # en-tête : sax, Phrase vide aux tours pairs, phrase2 aux tours impairs
    l0=bloc.split('\n')[0]; l0n=l0.replace('soloAuto:true,','soloAuto:true, soloTour2Muet:true, phraseAuto:true, phraseSon:"sax", phraseDb:5,',1); assert l0n!=l0
    l0n=l0n+'   // v1557 : sax au 2e tour'
    nb=nb.replace(l0,l0n,1)
    nb=nb.replace('\nchords:[','\nphrase:[], phrase2:'+json.dumps(ph,ensure_ascii=False,separators=(",",":"))+',\nchords:[',1)
    nb=re.sub(r'(desc:"[^"]*?)\.",', lambda m: m.group(1)+'. Au 2e tour, la guitare se tait et le sax rejoue les arpèges autrement : réponds-lui.",', nb, count=1)
    t=t.replace(bloc,nb,1)
    E.append({'old_text':l0,'new_text':l0n})
    d0=re.search(r'desc:"[^\n]*\nchords:\[',bloc).group(0); d1=re.search(r'desc:"[^\n]*\nphrase:\[\][^\n]*\nchords:\[',nb).group(0); E.append({'old_text':d0,'new_text':d1})
    print(gid, len(chs), 'accords,', len(ph), 'notes de sax')
o='const _tour2=!!(gr && gr.chords && gr.chords.length && _tourI%2===1 && Array.isArray(ch.soloEcrit2));'
n='const _tour2=!!(gr && gr.chords && gr.chords.length && _tourI%2===1 && (Array.isArray(ch.soloEcrit2) || gr.soloTour2Muet));   // v1557 : soloTour2Muet = la guitare se tait aux tours impairs (le sax y joue)'
assert t.count(o)==1; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
o2='if(_soloMode==="ecrit" && _tour2) evs=_soloEcritBar(Object.assign({},ch,{soloEcrit:ch.soloEcrit2}),barBeats,barDansAccord,debutDansAccord);'
n2='if(_soloMode==="ecrit" && _tour2) evs=_soloEcritBar(Object.assign({},ch,{soloEcrit:ch.soloEcrit2||[]}),barBeats,barDansAccord,debutDansAccord);'
assert t.count(o2)==1; t=t.replace(o2,n2); E.append({'old_text':o2,'new_text':n2})
a2='const NOUVEAUTES=[\n'; ln='["jz-arpege-cache-suivant","corrigée v1557 : le sax au 2e tour (les 6 grilles d\'arpèges)"],   // v1557\n'; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1557.json','w'),ensure_ascii=False)
