# python3 outils/patch1783.py [niveaux] — « La basse qui file » : sa ligne de basse gardée note pour note, mélodies écrites autour du Fa#
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-4,12.6,1,2,0.8"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
s=lire(); a=s.index('{id:"fk-jaco-basse-file"'); z=fin_grille(s,a); BL=[json.loads(x) for x in re.findall(r'basseLigne:(\[\[.*?\]\])',s[a:z])]; assert len(BL)==4
T1=['1 B4 .5|1.5 E5 .5|2 F#5 2 v','.5 E5 .5|1 C#5 .5|1.5 E5 .5|2 F#5 2 v','.5 A5 .5|1 F#5 .5|1.5 E5 .5|2 F#5 2 v','.5 D5 .5|1 E5 .5|1.5 F#5 1.5 v|3 A5 .5|3.5 B5 .5',
    '0 G#5 1.5 v|1.5 F#5 .5|2 E5 .5|2.5 F#5 1.5 v','.5 G5 .5|1 F#5 2 v|3 E5 .5|3.5 C#5 .5','.5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 A5 1.5 v|3.5 F#5 .5','0 E5 .5|.5 D5 .5|1 C#5 .5|1.5 D5 .5|2 F#5 2 v']
T2=['.5 B5 .5|1 G#5 .5|1.5 F#5 1.5 v|3 E5 .5|3.5 F#5 .5','0 A5 1.5 v|1.5 G5 .5|2 F#5 2 v','1 F#5 .5|1.5 E5 .5|2 C#5 1.5 v|3.5 E5 .5','0 F#5 2.5 v|3 E5 .5|3.5 D5 .5',
    '0 D6 .5|.5 B5 .5|1 G#5 .5|1.5 B5 .5|2 F#5 2 v','.5 C#6 .5|1 B5 .5|1.5 A5 .5|2 F#5 1.5 v|3.5 E5 .5','.5 E5 .5|1 F#5 .5|1.5 A5 2 v','0 F#5 .5|.5 E5 .5|1 F#5 2.5 v']
acc=[(n,v,sc,4,'',(b,b)) for (n,v,sc),b in zip([("E9","x-7-6-7-7-x","E:4"),("A13","5-x-5-6-7-x","A:4"),("Dmaj7","x-5-7-6-7-x","D:0"),("Bm7","7-x-7-7-7-x","B:1")],BL)]*2
g=grille("fk-jaco-basse-file",entete('lecons:{basses:2, immobile:2}, basseSon:"hofner", root:"E", scale:"E:4",',niv),
 "La basse qui file — dans la langue de Jaco Pastorius",100,"funkFusion",
 "Le geste : à la guitare, le Fa# reste sous l'auriculaire, case 7 de la corde de Si, pendant que Mi 9, La 13, Ré maj7 et Si m7 changent dessous. À la basse, des doubles croches qui ne s'arrêtent pas, et trois demi-tons qui filent vers l'accord suivant. Pour improviser : Mi mixolydien, La mixolydien, Ré majeur, Si dorien ; vise le Fa#, il va avec tout.",
 acc,[list(zip("ssggssgg",map(L,T1))),list(zip("ggssggss",map(L,T2)))])
s=poser(s,"fk-jaco-basse-file",g,"mélodies écrites, nylon nette ; ligne de basse inchangée ; les quatre mesures écrites deux fois","la basse qui file — sa basse gardée, sax et Solo écrits autour du Fa#, nylon net (Funk)",1783)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
