# v1642 — « La tierce en dessous » : la 2e moitié (tierce au-dessus) ne répète plus le même dessin d'arpège (Jérémy)
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf8').read()
NEW={
 # Ré m7 / Fa maj7 : arpège qui DESCEND depuis le haut, note longue au temps 3, deux croches qui relancent
 6:'[0,"C5",1],[1,"A4",0.5],[1.5,"F4",0.5],[2,"E4",2,"vib"],[4.5,"F4",0.5],[5,"A4",1],[6,"C5",1],[7,"A4",0.5],[7.5,"C5",0.5]',
 # Sol 7 / Si m7♭5 : note longue sur le temps 1, puis arpège BRISÉ en zigzag, deux temps de silence
 7:'[0,"B4",2,"vib"],[2.5,"F4",0.5],[3,"A4",0.5],[3.5,"D4",0.5],[4,"F4",2,"vib"]',
 # Do 6/9 / Mi m7 : APPROCHE d'un demi-ton (Ré# → Mi), phrase décalée, note longue au temps 4, approche (Do# → Ré) vers l'accord suivant
 8:'[0.5,"D#4",0.5],[1,"E4",0.5],[1.5,"G4",0.5],[2,"D4",0.5],[2.5,"G4",0.5],[3,"B4",1.5,"vib"],[4.5,"C5",0.5],[5,"B4",0.5],[5.5,"G4",0.5],[6,"E4",1.5,"vib"],[7.5,"C#4",0.5]',
 # Sol m7 / Si♭ maj7 : note très longue dès le temps 2, approche par-dessus (Si → Si♭), approche (Ré# → Mi) vers l'accord suivant
 9:'[0,"D4",0.5],[0.5,"F4",0.5],[1,"A4",3,"vib"],[4.5,"B4",0.5],[5,"A#4",1],[6,"F4",1],[7,"D4",0.5],[7.5,"D#4",0.5]',
 # Do 7 / Mi m7♭5 : arpège BRISÉ (3-7-5) qui monte puis redescend, deux temps de silence, relance avec approche (Sol# → La)
 10:'[0,"E4",1],[1,"A#4",0.5],[1.5,"G4",0.5],[2,"A#4",0.5],[2.5,"G4",0.5],[3,"E4",0.5],[3.5,"D4",0.5],[6,"D4",0.5],[6.5,"E4",0.5],[7,"G4",0.5],[7.5,"G#4",0.5]',
 # Fa maj7 / La m7 : arpège brisé, Si♭ qui descend sur La, Ré# qui monte sur Mi : on finit sur la 7 de Fa, ouvert
 11:'[0,"A4",1],[1,"E4",0.5],[1.5,"G4",0.5],[2,"C5",1.5,"vib"],[3.5,"A#4",0.5],[4,"A4",0.5],[4.5,"G4",0.5],[5,"E4",0.5],[5.5,"D#4",0.5],[6,"E4",2,"vib"]',
}
i0=s.index('{id:"jz-tierce-dessous"'); i1=s.index('{id:"jz-basse-immobile"',i0)
bloc=s[i0:i1]
lignes=re.findall(r'\{name:"[^"]+",arpJoue:[^\n]*',bloc)
assert len(lignes)==12, len(lignes)
nb=bloc
for k,code in NEW.items():
    l=lignes[k]; m=re.search(r'soloEcrit:\[(.*?)\],soloEcrit2',l); assert m
    nl=l[:m.start(1)]+code+l[m.end(1):]
    assert nb.count(l)==1; nb=nb.replace(l,nl)
nb=nb.replace("v1591 : II-V-I en Do puis en Fa, dessous puis dessus à la guitare, puis le sax ; basse écrite (choix de Jérémy)",
 "v1591 : II-V-I en Do puis en Fa, dessous puis dessus à la guitare, puis le sax ; basse écrite (choix de Jérémy) ; v1642 : la 2e moitié varie le dessin (arpège qui descend, brisé, approches d'un demi-ton, silences) — Jérémy : « les derniers accords ont le même schéma d'arpège »")
old='Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir."'
assert nb.count(old)==1
nb=nb.replace(old,'À la 2e fois, le dessin change à chaque accord : arpège qui descend, arpège brisé en zigzag, une note voisine d\'un demi-ton juste avant la note visée, des silences. Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir ; et ne joue jamais deux fois l\'arpège dans le même sens."')
s=s[:i0]+nb+s[i1:]
assert s.count('>v1641 · 06/12<')==1; s=s.replace('>v1641 · 06/12<','>v1642 · 06/12<')
open(f,'w',encoding='utf8').write(s); print('ok')
