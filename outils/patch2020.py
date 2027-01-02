# python3 outils/patch2020.py [base v2019] — v2020 : les six dernières vieilles Fusion / Funk réécrites ; les quatre de la v2019 validées (Jérémy : « Elles sont toutes validées ») sortent de « À écouter ».
# Rapides (recette v2018, nylon à coups nets, basse de Stern) : fus-shell-corde-vide-mi (le Sol tient, corde de Si case 8 ; plus de corde à vide), fus-melodique-quinte-dessous (un doigt descend, ou c'est tout le reste qui monte), fus-neosoul-long (88 temps, trois tonalités, retour par la même forme qui descend).
# Lentes (recette v1802 validée : lentPose, accords posés et relances, basse aux doigts) : fus-asato-soupir, fu-backdoor-do, fu-neosoul-sib.
import sys,re,json,os; sys.path.insert(0,'outils')
import patch2018 as R_
from recette import *
NIV=json.load(open('outils/niveaux2020.json')) if os.path.exists('outils/niveaux2020.json') else {}
R_.BS=NIV.get('basse',{})
G={}
G["fus-shell-corde-vide-mi"]=dict(nom="Le Sol immobile — tout glisse dessous",t=100,root="E",K="E:1",lec="immobile:3, voicings:2, couleurs:2",o1="sgsgsgsg",o2="gsgsgsgs",
 desc="Le geste : le Sol, corde de Si case 8, ne bouge jamais ; c'est la main qui glisse dessous. De Mi m7 à Mi♭ maj7, deux doigts reculent d'une case, et tout s'éclaire. Le même Sol est tierce, neuvième, treizième, quinte, puis #9. Pour improviser : Mi dorien sur Mi m7, Mi♭ majeur jusqu'au bout du détour, Do lydien. Tiens le Sol : il marche partout.",
 A=[("Em7","x-7-9-7-8-x",8,"E:1",28,12,7,10,10,"0 B4 .5|.5 D5 .5|1 E5 .5|1.5 G5 2.5 v|4.5 F#5 .5|5 E5 .5|5.5 D5 .5|6 B4 1.5 v","0 G5 .75|.75 A5 .25|1 B5 .5|1.5 D6 2 v|4 C#6 .5|4.5 B5 .5|5 A5 .5|5.5 G5 2 v"),
  ("Ebmaj7","x-6-8-7-8-x",8,"D#:0",39,0,-5,4,-5,".5 A#5 .5|1 C6 .5|1.5 D6 2.5 v|4.5 C6 .5|5 A#5 .5|5.5 F5 .5|6 G5 1.5 v","0 D#5 .5|.5 F5 .5|1 G5 2.5 v|4 G#5 .5|4.5 G5 .5|5 F5 .5|5.5 D5 2 v"),
  ("Fm9","x-8-6-8-8-x",4,"F:1",29,0,7,10,7,"0 G#4 .5|.5 C5 .5|1 D#5 .5|1.5 G5 2 v",".5 C6 .5|1 A#5 .5|1.5 G#5 2 v"),
  ("Bb13","6-x-6-7-8-x",4,"A#:4",34,0,-5,4,4,"0 F5 .5|.5 G#5 .5|1 A#5 .5|1.5 D6 2 v","0 G5 1.5 v|1.5 F5 .5|2 D5 1.5 v"),
  ("Ebmaj7","x-6-8-7-8-x",8,"D#:0",39,0,-5,4,-1,"0 F5 .5|.5 D#5 .5|1 D5 .5|1.5 A#4 2 v|4 C5 .5|4.5 D5 .5|5 F5 .5|5.5 G5 2 v","0 D6 .5|.5 C6 .5|1 A#5 .5|1.5 G5 2.5 v|4.5 A#5 .5|5 C6 .5|5.5 D#6 2 v"),
  ("Cmaj7","8-x-9-9-8-x",8,"C:3",36,0,-5,4,-5,"0 E5 .5|.5 G5 .5|1 B5 2.5 v|4 A5 .5|4.5 F#5 .5|5 E5 .5|5.5 G5 2 v",".5 G5 .5|1 F#5 .5|1.5 E5 2.5 v|4.5 D5 .5|5 C5 .5|5.5 B4 2 v"),
  ("F9","x-8-7-8-8-x",4,"F:melodicMinor:3",29,0,7,10,0,"0 C5 .5|.5 D#5 .5|1 F5 .5|1.5 A5 2 v","0 D#6 .5|.5 C6 .5|1 B5 .5|1.5 A5 2 v"),
  ("E7#9","x-7-6-7-8-x",4,"E:harmonicMinor:4",28,0,7,10,10,".5 B5 .5|1 G#5 .5|1.5 G5 2 v","0 D5 .5|.5 E5 .5|1 G#5 .5|1.5 G5 2 v")])
G["fus-melodique-quinte-dessous"]=dict(nom="Le lydien dominant — un doigt, ou tous les autres",t=96,root="A",K="A:4",lec="melodique:2, modal:3, dominantes:2, couleurs:2",o1="ssggssggssg",o2="ggssggssggs",
 desc="Le geste : regarde la corde de Si. Sur La 7, un doigt descend d'une case, case 5 puis 4 : La 7#11. Ensuite l'inverse : ce doigt reste, et c'est tout le reste de la main qui monte d'une case : Si♭ 7#11. Même jeu en Ré, cases 10 et 9. Pour improviser : mixolydien sur le 7, lydien dominant sur le 7#11, une seule note à monter, la quarte. Pose-toi sur la note de ce doigt.",
 A=[("A7","5-x-5-6-5-x",4,"A:4",33,0,-5,-2,-2,"0 C#5 .5|.5 A4 .5|1 B4 .5|1.5 E5 2 v","0 A5 .5|.5 C#6 .5|1 D6 .5|1.5 E6 2 v"),
  ("A7#11","5-x-5-6-4-x",4,"A:melodicMinor:3",33,0,-2,4,-2,"0 C#5 .5|.5 A4 .5|1 B4 .5|1.5 D#5 2 v","0 A5 .5|.5 C#6 .5|1 B5 .5|1.5 D#6 2 v"),
  ("A7","5-x-5-6-5-x",4,"A:4",33,0,4,-5,0,".5 G5 .5|1 F#5 .5|1.5 E5 2 v","0 G5 .5|.5 F#5 .5|1 G5 .5|1.5 E5 2 v"),
  ("Bb7#11","6-x-6-7-5-x",4,"A#:melodicMinor:3",34,0,-2,4,2,"0 A#5 .5|.5 G#5 .5|1 F5 .5|1.5 E5 2 v","0 D5 .5|.5 F5 .5|1 G5 .5|1.5 E5 2 v"),
  ("D7","10-x-10-11-10-x",4,"D:4",38,0,-5,-2,-2,"0 F#5 .5|.5 E5 .5|1 F#5 .5|1.5 A5 2 v","0 D6 .5|.5 C6 .5|1 B5 .5|1.5 A5 2 v"),
  ("D7#11","10-x-10-11-9-x",4,"D:melodicMinor:3",38,0,-2,4,-2,"0 F#5 .5|.5 E5 .5|1 F#5 .5|1.5 G#5 2 v","0 D6 .5|.5 C6 .5|1 B5 .5|1.5 G#5 2 v"),
  ("D7","10-x-10-11-10-x",4,"D:4",38,0,4,-5,0,"0 A5 .25|.25 B5 .25|.5 C6 .5|1 D6 .5|1.5 C6 2 v",".5 D5 .5|1 C5 .5|1.5 A4 2 v"),
  ("Eb7#11","11-x-11-12-10-x",4,"D#:melodicMinor:3",39,0,-2,4,-5,"0 C#6 .5|.5 A#5 .5|1 G5 .5|1.5 A5 2 v","0 G4 .5|.5 A4 .5|1 A#4 .5|1.5 A4 2 v"),
  ("A7","5-x-5-6-5-x",4,"A:4",33,0,-5,4,-5,"0 E5 .5|.5 G5 .5|1 A5 .5|1.5 E5 2 v",".5 E6 .5|1 C#6 .5|1.5 G5 2 v"),
  ("A7#11","5-x-5-6-4-x",4,"A:melodicMinor:3",33,0,-2,4,0,"0 D#5 .5|.5 G5 .5|1 A5 .5|1.5 D#5 2 v",".5 D#6 .5|1 C#6 .5|1.5 G5 2 v"),
  ("Bb7#11","6-x-6-7-5-x",8,"A#:melodicMinor:3",34,0,-2,4,-2,"0 D6 .5|.5 C6 .5|1 A#5 .5|1.5 G#5 2 v|4 G5 .5|4.5 F5 .5|5 E5 2.5 v","0 G#5 .5|.5 G5 .5|1 F5 .5|1.5 D5 2 v|4 C5 .5|4.5 D5 .5|5 E5 2.5 v")])
G["fus-neosoul-long"]=dict(nom="Néo-soul long — trois maisons, une seule route",t=100,root="C",K="C:1",lec="cadences:3, voicings:1",o1="gsgsgsgsgsgsgsg",o2="sgsgsgsgsgsgsgs",
 desc="Le geste : trois maisons, Do mineur, La♭ majeur, puis Mi 9. Le Mi♭ 9 ouvre la porte de La♭. Pour rentrer, la même forme de neuvième descend toute seule : Mi 9 case 7, Ré 9 case 5, Ré♭ 9 case 4, et tu tombes sur Do m9. Pour improviser : Do dorien, La♭ majeur, Mi mixolydien. Sur le retour, garde la même phrase et laisse-la descendre avec la main.",
 A=[("Cm9","x-3-1-3-3-x",8,"C:1",36,0,-5,-2,-5,"0 G5 .5|.5 A#5 .5|1 C6 .5|1.5 D6 2.5 v|4.5 C6 .5|5 A#5 .5|5.5 G5 2 v","0 G4 .5|.5 A#4 .5|1 C5 .5|1.5 D5 2 v|4 D#5 .5|4.5 D5 .5|5 C5 .5|5.5 A#4 2 v"),
  ("F13","1-x-1-2-3-x",8,"F:4",29,0,7,10,9,".5 C5 .5|1 D5 .5|1.5 D#5 2 v|4 F5 .5|4.5 G5 .5|5 F5 .5|5.5 A5 2 v","0 D6 .5|.5 C6 .5|1 A#5 .5|1.5 A5 2.5 v|4.5 G5 .5|5 F5 .5|5.5 D5 2 v"),
  ("Cm9","x-3-1-3-3-x",4,"C:1",36,0,-5,3,2,"0 D#6 .5|.5 D6 .5|1 C6 .5|1.5 G5 2 v",".5 D#5 .5|1 F5 .5|1.5 G5 2 v"),
  ("Eb9","x-6-5-6-6-x",4,"D#:4",39,0,-5,-2,-5,"0 A#4 .5|.5 C5 .5|1 C#5 .5|1.5 F5 2 v","0 A#5 .5|.5 C6 .5|1 A#5 .5|1.5 C#6 2 v"),
  ("Abmaj7","4-x-5-5-4-x",8,"G#:0",32,0,7,4,4,"0 C6 .5|.5 A#5 .5|1 G#5 .5|1.5 G5 2 v|4 D#5 .5|4.5 G5 .5|5 G#5 .5|5.5 C6 2 v","0 D#5 .5|.5 C#5 .5|1 C5 2.5 v|4 A#4 .5|4.5 C5 .5|5 D#5 .5|5.5 G5 2 v"),
  ("Bbm7","6-x-6-6-6-x",4,"A#:1",34,0,-5,-2,3,"0 F5 .5|.5 D#5 .5|1 C#5 .5|1.5 G#4 2 v",".5 C#6 .5|1 D#6 .5|1.5 C#6 2 v"),
  ("Eb9","x-6-5-6-6-x",4,"D#:4",39,0,-2,-5,-5,"0 C#6 .5|.5 A#5 .5|1 G5 .5|1.5 F5 2 v","0 G5 .5|.5 F5 .5|1 D#5 .5|1.5 C#5 2 v"),
  ("Abmaj7","4-x-5-5-4-x",8,"G#:0",32,0,4,7,-1,"0 C5 .5|.5 D#5 .5|1 G5 2.5 v|4 G#5 .5|4.5 G5 .5|5 F5 .5|5.5 D#5 2 v",".5 D#6 .5|1 C#6 .5|1.5 C6 2 v|4 A#5 .5|4.5 G#5 .5|5 F5 .5|5.5 G#5 2 v"),
  ("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,7,"0 G#5 .5|.5 F#5 .5|1 G#5 .5|1.5 B5 2 v|4 C#6 .5|4.5 D6 .5|5 E6 .5|5.5 D6 2 v","0 G#5 1.5 v|1.5 F#5 .5|2 E5 1.5 v|4 D5 .5|4.5 E5 .5|5 F#5 .5|5.5 B4 2 v"),
  ("A13","5-x-5-6-7-x",8,"A:4",33,0,-5,4,-3,"0 C#5 .5|.5 E5 .5|1 F#5 .5|1.5 G5 2 v|4 F#5 .5|4.5 E5 .5|5 C#5 .5|5.5 A4 2 v",".5 E5 .5|1 G5 .5|1.5 A5 2.5 v|4.5 B5 .5|5 A5 .5|5.5 F#5 2 v"),
  ("E9","x-7-6-7-7-x",4,"E:4",28,0,7,10,0,"0 B5 .5|.5 D6 .5|1 C#6 .5|1.5 G#5 2 v",".5 B4 .5|1 D5 .5|1.5 F#5 2 v"),
  ("F#m9","x-9-7-9-9-x",4,"F#:1",30,0,7,3,-2,"0 C#5 .5|.5 E5 .5|1 F#5 .5|1.5 A5 2 v","0 C#6 .5|.5 B5 .5|1 A5 .5|1.5 G#5 2 v"),
  ("E9","x-7-6-7-7-x",4,"E:4",28,0,7,10,9,"0 B5 .5|.5 G#5 .5|1 F#5 .5|1.5 E5 2 v","0 E5 .5|.5 D5 .5|1 E5 .5|1.5 G#5 2 v"),
  ("D9","x-5-4-5-5-x",4,"D:4",38,0,-5,4,-2,"0 A5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 2 v","0 A5 .5|.5 C6 .5|1 D6 .5|1.5 E6 2 v"),
  ("Db9","x-4-3-4-4-x",8,"C#:melodicMinor:3",37,0,-5,-2,-2,"0 F5 .5|.5 G5 .5|1 G#5 .5|1.5 B5 2 v|4 A#5 .5|4.5 G#5 .5|5 G5 .5|5.5 D#5 2 v","0 D#5 .5|.5 F5 .5|1 G5 .5|1.5 F5 2 v|4 D#5 .5|4.5 C#5 .5|5 B4 .5|5.5 G#4 2 v")])
LENTES=("fus-asato-soupir","fu-backdoor-do","fu-neosoul-sib")
G["fus-asato-soupir"]=dict(nom="Le 13 qui soupire — dans la langue de Mateus Asato",t=76,root="E",K="E:0",lec="dominantes:2, couleurs:2, voicings:1",o1="sgsggsggss",o2="gsgssgssgg",
 desc="Le geste : tout tient entre les cases 7 et 9. Sur la corde de Si, un doigt recule deux fois : Si 13 case 9, Si 7♭13 case 8, Mi maj9 case 7. La dominante soupire, Sol# Sol Fa#. Au milieu, un deuxième soupir : La maj7, puis La m6, le Do# devient Do. Pour improviser : Mi majeur, avec le Sol sur Si 7♭13 et le Do sur La m6. Joue peu, laisse tomber la note avec le doigt.",
 A=[("Emaj9","x-7-6-8-7-x",8,"E:0",28,0,7,11,11,".5 B4 .5|1 D#5 .5|1.5 E5 .5|2 F#5 2 v|4.5 G#5 .5|5 F#5 .5|5.5 D#5 2 v","0 B5 1|1 G#5 .5|1.5 F#5 .5|2 D#5 2 v|4.5 E5 .5|5 G#5 .5|5.5 B5 2 v"),
  ("C#m7","9-x-9-9-9-x",8,"C#:5",37,0,-5,-2,-5,".5 G#5 .5|1 B5 .5|1.5 C#6 .5|2 E6 1.5 v|4 D#6 .5|4.5 C#6 .5|5 B5 .5|5.5 G#5 2 v","0 G#4 .5|.5 B4 .5|1 C#5 .5|1.5 E5 2.5 v|4.5 D#5 .5|5 C#5 .5|5.5 B4 2 v"),
  ("F#m9","x-9-7-9-9-x",8,"F#:1",30,0,7,3,3,".5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 G#5 2 v|4.5 A5 .5|5 G#5 .5|5.5 E5 2 v","0 A5 .5|.5 B5 .5|1 C#6 .5|1.5 A5 2.5 v|4.5 G#5 .5|5 F#5 .5|5.5 G#5 2 v"),
  ("B13","7-x-7-8-9-x",4,"B:4",35,0,-5,4,-2,"0 F#5 .5|.5 A5 .5|1 B5 .5|1.5 G#5 2 v","0 B4 .5|.5 D#5 .5|1 F#5 .5|1.5 G#5 2 v"),
  ("B7b13","7-x-7-8-8-x",4,"B:melodicMinor:4",35,0,-2,4,-4,"0 F#5 .5|.5 A5 .5|1 B5 .5|1.5 G5 2 v","0 B4 .5|.5 D#5 .5|1 F#5 .5|1.5 G5 2 v"),
  ("Emaj9","x-7-6-8-7-x",8,"E:0",28,0,7,11,4,"0 F#5 2 v|2.5 E5 .5|3 D#5 .5|3.5 B4 .5|4 C#5 .5|4.5 E5 .5|5 G#4 2.5 v","0 F#5 1.5 v|2 G#5 .5|2.5 B5 .5|3 C#6 .5|3.5 D#6 1.5 v|5 B5 .5|5.5 G#5 2 v"),
  ("Amaj7","5-x-6-6-5-x",4,"A:3",33,0,-5,4,-1,".5 E5 .5|1 G#5 .5|1.5 C#6 2 v",".5 E5 .5|1 D#5 .5|1.5 C#5 2 v"),
  ("Am6","5-x-4-5-5-x",4,"A:melodicMinor:0",33,0,-5,3,3,".5 E5 .5|1 F#5 .5|1.5 C6 2 v",".5 E5 .5|1 D5 .5|1.5 C5 2 v"),
  ("B13","7-x-7-8-9-x",4,"B:4",35,0,4,-2,-2,"0 D#5 .5|.5 C#5 .5|1 B4 .5|1.5 G#4 2 v","0 D#6 .5|.5 C#6 .5|1 A5 .5|1.5 G#5 2 v"),
  ("B7b13","7-x-7-8-8-x",4,"B:melodicMinor:4",35,0,-4,-2,-4,"0 D#5 .5|.5 C#5 .5|1 B4 .5|1.5 G4 2 v","0 D#6 .5|.5 C#6 .5|1 A5 .5|1.5 G5 2 v")])
G["fu-backdoor-do"]=dict(nom="Porte de service en Do — le Mi devant, le Sol derrière",t=84,root="C",K="C:0",lec="cadences:3, immobile:2",o1="sgsgsgsg",o2="gsgsgsgs",
 desc="Le geste : deux chemins pour rentrer en Do. Par la porte d'entrée, le Mi tient en haut, corde de Si case 5, sur cinq accords. Par la porte de service, c'est le Sol, case 8 : Fa m9, Si♭ 13, et Do maj7 là-haut. Pour improviser : Do majeur, puis Fa dorien et Si♭ mixolydien sur le détour : le Si, le Mi et le La descendent d'un demi-ton. Tiens le Sol pour rentrer.",
 A=[("Cmaj7","x-3-5-4-5-x",8,"C:0",36,0,-5,4,-1,".5 G4 .5|1 B4 .5|1.5 D5 .5|2 E5 2 v|4.5 D5 .5|5 C5 .5|5.5 B4 2 v","0 G5 .5|.5 A5 .5|1 B5 1|2 E5 2 v|4.5 G5 .5|5 A5 .5|5.5 B5 2 v"),
  ("Am7","5-x-5-5-5-x",8,"A:5",33,0,3,-2,3,".5 A5 .5|1 C6 .5|1.5 D6 .5|2 E6 1.5 v|4 D6 .5|4.5 C6 .5|5 A5 .5|5.5 G5 2 v","0 C5 .5|.5 B4 .5|1 A4 .5|1.5 E5 2.5 v|4.5 G5 .5|5 E5 .5|5.5 C5 2 v"),
  ("Dm9","x-5-3-5-5-x",4,"D:1",38,0,-5,3,-5,"0 D5 .5|.5 F5 .5|1 A5 .5|1.5 E5 2 v","0 A5 .5|.5 F5 .5|1 D5 .5|1.5 E5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,-2,4,4,"0 B5 .5|.5 D6 .5|1 B5 .5|1.5 F5 2 v","0 D5 .5|.5 F5 .5|1 G5 .5|1.5 B4 2 v"),
  ("Cmaj7","x-3-5-4-5-x",8,"C:0",36,0,-5,4,-5,"0 C5 2 v|2.5 D5 .5|3 E5 .5|3.5 G5 1.5 v|5 F5 .5|5.5 E5 2 v","0 C6 1.5 v|2 B5 .5|2.5 A5 .5|3 G5 .5|3.5 E5 1.5 v|5.5 G5 2 v"),
  ("Fm9","x-8-6-8-8-x",8,"F:1",29,0,7,10,3,".5 C6 .5|1 A#5 .5|1.5 G#5 .5|2 G5 2 v|4.5 F5 .5|5 G5 .5|5.5 G#5 2 v","0 G#4 .5|.5 C5 .5|1 D#5 .5|1.5 G5 2.5 v|4.5 F5 .5|5 D#5 .5|5.5 C5 2 v"),
  ("Bb13","6-x-6-7-8-x",8,"A#:4",34,0,-5,4,4,".5 F5 .5|1 G#5 .5|1.5 G5 2.5 v|4.5 F5 .5|5 D#5 .5|5.5 D5 2 v","0 A#5 .5|.5 C6 .5|1 D6 2.5 v|4 D#6 .5|4.5 D6 .5|5 A#5 .5|5.5 G5 2 v"),
  ("Cmaj7","8-x-9-9-8-x",8,"C:0",36,0,-5,4,-1,"0 E6 2 v|2.5 D6 .5|3 C6 .5|3.5 B5 .5|4 G5 3 v","0 G5 2.5 v|3 E5 .5|3.5 D5 .5|4 C5 3 v")])
G["fu-neosoul-sib"]=dict(nom="Néo-soul en Sib — le Fa veille, le Sib attend",t=80,root="A#",K="A#:0",lec="cadences:2, immobile:2",o1="sgsggsgss",o2="gsgssgsgg",
 desc="Le geste : le Fa, corde de Si case 6, reste en haut de tous les accords ; la main tourne dessous, entre les cases 4 et 8. Fa 7sus4 reste en l'air, et n'est résolu qu'à la toute fin : un doigt recule d'une case, corde de Ré, le Si♭ tombe sur le La. Pour improviser : Si♭ majeur partout, et Ré♭ lydien sur le Ré♭ maj7, la seule couleur sombre. Garde le La pour la fin.",
 A=[("Bbmaj7","6-x-7-7-6-x",8,"A#:0",34,0,-5,4,2,".5 D5 .5|1 C5 .5|1.5 A#4 .5|2 A4 2 v|4.5 A#4 .5|5 D5 .5|5.5 F5 2 v","0 F5 .5|.5 A5 .5|1 C6 .5|1.5 D6 2.5 v|4.5 C6 .5|5 A#5 .5|5.5 A5 2 v"),
  ("Dm7","x-5-7-5-6-x",8,"D:2",38,0,-5,3,0,".5 F5 .5|1 A5 .5|1.5 A#5 .5|2 C6 2 v|4.5 D6 .5|5 C6 .5|5.5 A5 2 v","0 F5 1.5 v|1.5 D#5 .5|2 D5 .5|2.5 C5 .5|3 A4 1.5 v|5 C5 .5|5.5 D5 2 v"),
  ("Ebmaj9","x-6-5-7-6-x",8,"D#:3",39,0,-5,4,-1,".5 A#4 .5|1 D5 .5|1.5 D#5 .5|2 F5 2 v|4.5 G5 .5|5 F5 .5|5.5 D5 2 v","0 G5 .5|.5 A#5 .5|1 C6 .5|1.5 D6 .5|2 A#5 2 v|4.5 A5 .5|5 G5 .5|5.5 F5 2 v"),
  ("Cm11","8-x-8-8-6-x",4,"C:1",36,0,-5,3,-5,"0 D#6 .5|.5 D6 .5|1 C6 .5|1.5 A#5 2 v","0 C5 .5|.5 D5 .5|1 D#5 .5|1.5 F5 2 v"),
  ("F7sus4","x-8-8-8-6-x",4,"F:4",29,0,7,5,7,"0 A#5 .5|.5 C6 .5|1 A#5 .5|1.5 F5 2 v",".5 G5 .5|1 F5 .5|1.5 A#4 2 v"),
  ("Bbmaj7","6-x-7-7-6-x",8,"A#:0",34,0,-5,4,2,"0 D5 2.5 v|3 C5 .5|3.5 A#4 .5|4 C5 .5|4.5 D5 .5|5 F5 .5|5.5 A5 2 v",".5 D6 .5|1 A#5 .5|1.5 A5 .5|2 F5 2 v|4.5 G5 .5|5 A5 .5|5.5 D6 2 v"),
  ("Dbmaj7","x-4-6-5-6-x",8,"C#:3",37,0,-5,4,-5,"0 C6 .5|.5 A#5 .5|1 G#5 2.5 v|4 G5 .5|4.5 G#5 .5|5 A#5 .5|5.5 C6 2 v","0 F5 .5|.5 G5 .5|1 G#5 2.5 v|4 G5 .5|4.5 F5 .5|5 D#5 .5|5.5 C5 2 v"),
  ("F7sus4","x-8-8-8-6-x",4,"F:4",29,0,7,10,0,"0 C5 .5|.5 D#5 .5|1 C5 .5|1.5 A#4 2 v","0 C6 .5|.5 D#6 .5|1 C6 .5|1.5 A#5 2 v"),
  ("F7","x-8-7-8-6-x",4,"F:4",29,0,7,4,4,"0 C5 .5|.5 D#5 .5|1 C5 .5|1.5 A4 2 v","0 C6 .5|.5 D#6 .5|1 C6 .5|1.5 A5 2 v")])
R_.G=G; RR0=R_.RR
def texte(ID):
    l=ID in LENTES; R_.RR=(lambda *a:'') if l else RR0; t=R_.texte(ID).replace('v2018 : réécrite','v2020 : réécrite')
    if l:
        n=NIV.get(ID,[1.2,2.2,0.4])
        t=rep(t,'basseSon:"hofner", rythmeDb:12,','basseSon:"fingerReel", basseHauteurReelle:true, coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, rythmeDb:%g,'%n[0])
        t=rep(t,'soloDb:8, phraseDb:7,','soloDb:%g, phraseDb:%g,'%(n[1],n[2])); t=rep(t,'groove:"funkFusion"','groove:"lentPose"')
    return t
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
    for ID in G:
        i=s.index('{id:"%s"'%ID); s=s[:i]+texte(ID)+s[fin_grille(s,i):]; s,n=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); s,m=re.subn(r'\["%s","(?:v\d|remix)[^"]*"\],? ?'%ID,'',s); print(ID,sum(c[2] for c in G[ID]['A']),'temps,',len(G[ID]['desc']),'signes, volumes auto',n,'nouveautés',m)
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","v2020 : %s (réécrite)"],   // v2020\n'%(x,G[x]['nom']) for x in G))
    a=s.index('const REFAITES="')+16; b=s.index('"',a); V="fk-rock-e fus-govan-vamp fus-govan-dorien-re fus-miller-triade".split(); L=[x for x in s[a:b].split() if x not in V and x not in G]; s=s[:a]+' '.join(list(G)+L)+s[b:]; print('À écouter :',len(L)+len(G),L)
    s=rep(s,'>v2019 · 02/01</div>','>v2020 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
