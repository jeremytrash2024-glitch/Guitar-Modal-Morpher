# v1643 — « La tierce en dessous » : guitare et sax se répondent, un accord chacun, mêmes arpèges que la leçon (choix de Jérémy)
# Tour 1 : guitare sur les accords 1,3,5… (index pairs), sax sur les autres ; tour 2 : rôles inversés -> chaque arpège passe une fois à la guitare.
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf8').read()
i0=s.index('{id:"jz-tierce-dessous"'); i1=s.index('{id:"jz-basse-immobile"',i0); b=s[i0:i1]
P1='[["D5",8.5,0.5],["E5",9,1],["G5",10,2,"vib"],["F#5",12.5,0.5],["G5",13,0.5],["E5",13.5,0.5],["D5",14,1.5,"vib"],["B4",15.5,0.5],' \
   '["D5",24,1],["A#4",25,0.5],["G4",25.5,0.5],["E4",26,1,"vib"],["G4",27.5,0.5],["A#4",28,1],["D5",29,0.5],["C#5",29.5,0.5],["D5",30,2,"vib"],' \
   '["C5",40,2,"vib"],["A4",42.5,0.5],["D5",43,0.5],["F5",43.5,0.5],["A5",44,1.5,"vib"],["F5",45.5,0.5],["D5",46,1],["C5",47,0.5],["B4",47.5,0.5],' \
   '["B4",56,1],["F5",57,0.5],["D5",57.5,0.5],["A5",58,2,"vib"],["F5",60.5,0.5],["D5",61,0.5],["F5",61.5,0.5],["D5",62,1],["B4",63,1,"vib"],' \
   '["D4",72,0.5],["F4",72.5,0.5],["A4",73,0.5],["A#4",73.5,0.5],["D5",74,2,"vib"],["F5",76,1],["A5",77,1.5,"vib"],["F5",78.5,0.5],["D5",79,1],' \
   '["A4",88,2,"vib"],["C5",90.5,0.5],["E5",91,1],["G5",92,1.5,"vib"],["F5",93.5,0.5],["E5",94,2,"vib"]]'
P2='[["A4",0,1],["B4",1,0.5],["D5",1.5,0.5],["F5",2,2,"vib"],["E5",4.5,0.5],["F5",5,0.5],["D5",5.5,0.5],["B4",6,1.5,"vib"],["A4",7.5,0.5],' \
   '["G5",16,1],["E5",17,0.5],["A5",17.5,0.5],["C5",18,1.5,"vib"],["E5",19.5,0.5],["G5",20,1],["A5",21,1,"vib"],' \
   '["G#4",32.5,0.5],["A4",33,0.5],["C5",33.5,0.5],["E5",34,1],["G5",35,1.5,"vib"],["F#5",36.5,0.5],["G5",37,0.5],["E5",37.5,0.5],["C5",38,1],["A4",39,1,"vib"],' \
   '["E5",48,3,"vib"],["C5",51,0.5],["A4",51.5,0.5],["F4",52,1],["A4",53,0.5],["C5",53.5,0.5],["E5",54,1],["C5",55,1],' \
   '["B4",64,0.5],["D5",64.5,0.5],["G5",65,1.5,"vib"],["E5",66.5,0.5],["D5",67,1],["B4",68,0.5],["A#4",68.5,0.5],["B4",69,1],["G4",70,1],["E4",71,0.5],["C#4",71.5,0.5],' \
   '["E4",80,0.5],["G4",80.5,0.5],["A#4",81,0.5],["D5",81.5,0.5],["E5",82,2,"vib"],["D5",84.5,0.5],["A#4",85,1],["G4",86,1],["A#4",87,0.5],["G#4",87.5,0.5]]'
b=b.replace(' soloTour2Muet:true,','',1)
m=re.search(r'phrase:\[\], phrase2:\[.*?\]\],\n',b,re.S); assert m
b=b[:m.start()]+'phrase:'+P1+', phrase2:'+P2+',   /* v1643 : dialogue, un accord chacun ; tour 1 sax sur les accords 2,4,6…, tour 2 rôles inversés */\n'+b[m.end():]
L=re.findall(r'\{name:"[^"]+",arpJoue:[^\n]*',b); assert len(L)==12
for k,l in enumerate(L):
    m=re.search(r'soloEcrit:(\[.*?\]),soloEcrit2:\[\]',l); assert m,k
    se=m.group(1)
    nl=l[:m.start()]+('soloEcrit:'+se+',soloEcrit2:[]' if k%2==0 else 'soloEcrit:[],soloEcrit2:'+se)+l[m.end():]
    b=b.replace(l,nl,1)
b=b.replace("— Jérémy : « les derniers accords ont le même schéma d'arpège »","— Jérémy : « les derniers accords ont le même schéma d'arpège » ; v1643 : guitare et sax se répondent, un accord chacun, rôles inversés au 2e tour (choix de Jérémy)",1)
old="joués deux fois. 1re fois"
assert b.count(old)==1
d0=re.search(r'desc:"(.*?)",\n',b).group(1)
d1=("Le geste : Ré m7, Sol 7, Do 6/9, puis Sol m7, Do 7, Fa maj7 (la même cadence une quarte au-dessus), deux mesures chacun, joués deux fois. "
 "1re moitié, on part une tierce sous la fondamentale (6-R-3-5) : Si m7♭5, Mi m7, La m7, Mi m7♭5, La m7, Ré m7. 2e moitié, une tierce au-dessus (3-5-7-9) : Fa maj7, Si m7♭5, Mi m7, Si♭ maj7, Mi m7♭5, La m7. "
 "La guitare et le sax se répondent, un accord chacun, jamais ensemble, et jouent le même arpège : au 1er tour, la guitare commence (Ré m7, Do 6/9, Do 7…), le sax prend Sol 7, Sol m7, Fa maj7… ; au 2e tour, les rôles s'inversent, et chaque arpège est passé une fois par la guitare. "
 "Souvent, l'un finit sur une note voisine d'un demi-ton et l'autre entre sur la note visée. À la 2e moitié, le dessin change à chaque accord : arpège qui descend, arpège brisé en zigzag, une note voisine juste avant la note visée, des silences. "
 "Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir ; et ne joue jamais deux fois l'arpège dans le même sens.")
b=b.replace(d0,d1,1)
b=b.replace('phraseDb:4, soloDb:7','phraseDb:5 /* v1643 : mesuré à 1 dB sous le Solo, remonté */, soloDb:7',1)
s=s[:i0]+b+s[i1:]
assert s.count('>v1642 · 06/12<')==1; s=s.replace('>v1642 · 06/12<','>v1643 · 07/12<')
open(f,'w',encoding='utf8').write(s); print('ok')
