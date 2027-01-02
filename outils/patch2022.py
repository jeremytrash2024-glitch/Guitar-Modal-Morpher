# python3 outils/patch2022.py [base v2021] — v2022 : « Just The Two Of Us (néo-soul) » remise. Jérémy : « j'ai pas compris pourquoi il fallait en supprimer une. J'ai donc choisi celle-ci par dépit. » Ma question du tri l'obligeait à choisir.
# Enchaînement gardé (Do maj7, Si augmenté, Mi m9, Ré m9, Sol 13), réécrite comme les quatorze autres du tri, recette des lentes v2020. Le geste : Si 7#5 → Mi m9, deux doigts reculent d'une case (Ré# → Ré, Sol → Fa#) ; La 7#5 → Ré m9, le même geste deux cases plus bas.
import sys,re; sys.path.insert(0,'outils')
from recette import *
import patch2020 as L
ID="fus-two-of-us"
NOM="Just The Two Of Us (néo-soul) — le même geste, deux cases plus bas"
L.LENTES=(ID,); L.NIV={ID:[13,11.5,5.7]}; L.R_.BS={ID:6}
L.R_.G={ID:dict(nom=NOM,t=84,root="C",K="C:0",lec="cadences:3, voicings:2",o1="ssgsggsgsgs",o2="ggsgssgsgsg",
 desc="Le geste : Si 7#5 vers Mi m9. Sur les cordes de Sol et de Si, deux doigts reculent ensemble d'une case, 8 puis 7. Au deuxième passage, La 7#5 vers Ré m9 : exactement le même geste, deux cases plus bas. Pour improviser : Do majeur partout, avec le Ré# sur Si 7#5 et le Do# sur La 7#5. Invente une phrase sur le premier geste, puis rejoue-la deux cases plus bas sur le second.",
 A=[("Cmaj7","8-x-9-9-8-x",4,"C:0",36,0,-5,4,0,".5 E5 .5|1 G5 .5|1.5 B4 2 v","0 B5 .5|.5 C6 .5|1 D6 .5|1.5 E6 2 v"),
  ("B7#5","7-x-7-8-8-x",4,"B:harmonicMinor:4",35,0,-2,4,-4,"0 B4 .5|.5 C5 .5|1 D#5 .5|1.5 G5 2 v","0 D#6 .5|.5 C6 .5|1 B5 .5|1.5 G5 2 v"),
  ("Em9","x-7-5-7-7-x",8,"E:1",28,0,7,10,9,".5 G5 .5|1 E5 .5|1.5 G5 .5|2 F#5 2 v|4.5 G5 .5|5 B5 .5|5.5 D6 2 v","0 F#5 2 v|2.5 E5 .5|3 D5 .5|3.5 B4 .5|4 C#5 .5|4.5 D5 .5|5 E5 .5|5.5 G5 2 v"),
  ("Dm9","x-5-3-5-5-x",4,"D:1",38,0,-5,3,-5,"0 A5 .5|.5 G5 .5|1 F5 .5|1.5 E5 2 v","0 F5 .5|.5 A5 .5|1 C6 .5|1.5 D6 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,-2,4,4,"0 B5 .5|.5 A5 .5|1 G5 .5|1.5 E5 2 v","0 D5 .5|.5 C5 .5|1 B4 .5|1.5 G4 2 v"),
  ("Cmaj7","8-x-9-9-8-x",4,"C:0",36,0,4,-5,0,"0 G5 .5|.5 E5 .5|1 G5 .5|1.5 B5 2 v","0 C5 .5|.5 D5 .5|1 E5 .5|1.5 G5 2 v"),
  ("B7#5","7-x-7-8-8-x",4,"B:harmonicMinor:4",35,0,4,-2,-4,"0 G5 .5|.5 F#5 .5|1 E5 .5|1.5 D#5 2 v","0 B5 .5|.5 C6 .5|1 B5 .5|1.5 D#6 2 v"),
  ("Em9","x-7-5-7-7-x",4,"E:1",28,0,7,10,7,".5 B5 .5|1 A5 .5|1.5 D6 2 v","0 D5 .5|.5 E5 .5|1 G5 .5|1.5 F#5 2 v"),
  ("A7#5","5-x-5-6-6-x",4,"A:harmonicMinor:4",33,0,-2,4,4,"0 F5 .5|.5 E5 .5|1 D5 .5|1.5 C#5 2 v","0 A5 .5|.5 A#5 .5|1 A5 .5|1.5 C#6 2 v"),
  ("Dm9","x-5-3-5-5-x",4,"D:1",38,0,3,-5,-5,".5 A5 .5|1 G5 .5|1.5 C6 2 v","0 C5 .5|.5 D5 .5|1 F5 .5|1.5 E5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,4,-2,4,"0 D5 .5|.5 F5 .5|1 D5 .5|1.5 B4 2 v","0 D6 .5|.5 B5 .5|1 A5 .5|1.5 F5 2 v")])}
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); assert ID+'"' not in s.replace('just-two-of-us','')
    t=L.texte(ID).replace('v2020 : réécrite','v2022 : remise et réécrite'); print(len(L.R_.G[ID]['desc']),'signes')
    k='{id:"fus-beautiful-e"'; assert s.count(k)==1; s=s.replace(k,t+',\n'+k)   # à sa place d'avant
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v2022 : %s (remise et réécrite)"],   // v2022\n'%(ID,NOM))
    a=s.index('versions[id]=/^fk-|^fus?-'); b=s.index('; });',a); s=s[:a]+'versions[id]=(NOUVEAUTES.find(e=>e[0]===id)||[0,""])[1]'+s[b:]   # « À écouter » dit ce qui a changé, plus « le son de basse de Stern » pour tout
    s=rep(s,'const REFAITES=""','const REFAITES="%s"'%ID); s=rep(s,'>v2021 · 02/01</div>','>v2022 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
