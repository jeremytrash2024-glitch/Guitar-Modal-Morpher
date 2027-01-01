# python3 outils/patch2006.py [base v2005] — v2006 : « La locrien #2 — la maison cachée », la basse ne bouge plus (Jérémy, 01/01 : « J'y crois pas la basse est fausse », puis sur trois timbres de la même ligne « les trois sonnent faux », puis sur trois chemins : « 2 » = la pédale de La).
# Chaque note était pourtant la fondamentale de son accord, et accordée : c'est le chemin La Sol Fa Mib (tons entiers, arrêt sur le triton) qui sonnait faux. Pédale de La2 sous tous les accords, seul le rythme change. Mélodies, accords, guitare : inchangés.
# Moteur : basseNette = la note et ses octaves devant, les autres harmoniques en retrait (basseGrave, basseOct, basseCreux, par grille), le son exact du MP3 choisi.
import sys,importlib; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch2005 import *
octaves=importlib.import_module('trois-basses').octaves
RY=dict(M="0 1.4|1.5 .4|2 1.8",T="0 3.8",S="0 1.4|1.5 .9|2.5 1.3",B="0 .9|1.5 .4|2 .9|3.5 .4",E="0 .9|1 .4|1.5 .4|2 .9|3 .9",F="0 3.8|4 3",G="0 1.9|2 1.8|4 3",H="0 1.9|2 1.8")
#      intro  refrain     réponses    la maison   montée   refrain     fin
T_=["TT"+"MMMMMMMM"+"MMMBMMMB"+"STSTSSSH"+"EEEE"+"MBMBMBMB"+"H"+"F",
    "TH"+"MMMBMMMB"+"BMBMBMBM"+"MSMSMSMH"+"BEBE"+"BBMEBBME"+"T"+"G",
    "HM"+"SMSMSMSM"+"BBBMBBBM"+"HTHTSHSH"+"EEBE"+"BMBEBMBE"+"H"+"F"]
assert all(len(t)==40 for t in T_)
def ligne(n,c): r=45-RM3[n]; return ' '.join("%s,%d,%s"%(x.split()[0],r,x.split()[1]) for x in RY[c].split('|'))
LP=[(n,d,gr,nap,G,[ligne(n,T_[t][i]) for t in range(3)],m) for i,(n,d,gr,nap,G,_,m) in enumerate(LV)]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-echmel-locrien-2"; ph,ch,t0=ecrire5(LP,VM3,gM3); assert t0==164,t0; controle(LP,VM3,P)
    OG=texte(ID,"A","A:melodicMinor:5","{melodique:3, modal:2, voicings:1}",'voix:"guitar", phraseSon:"clarinette", rythmeDb:20, basseDb:-6.6, basseNette:true, basseGrave:-2, basseOct:6, basseCreux:-9, soloDb:-7, phraseDb:2, nappeDb:2','v2006 : la basse ne bouge plus',"La locrien #2 — la maison cachée",72,DE2,"Le geste : la basse reste sur La et la main se promène au-dessus, La, Sol, Fa, Mib. Au milieu, Do mineur : un doigt descend (Si, puis La), et la même forme glisse. Do m6 a les mêmes notes que La m7b5 : la maison était cachée dans le premier accord. Pour improviser : une seule gamme, La Si Do Ré Mib Fa Sol. Appuie le Si sur La m7b5, et pose-toi sur Do au milieu.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s=octaves(s)
    s=rep(s,"v2005 : La locrien #2, la maison cachée — clarinette et guitare, la basse décide où est la maison (Metal)","v2006 : La locrien #2, la maison cachée — clarinette et guitare, la basse reste sur La (Metal)")
    s=rep(s,'>v2005 · 01/01</div>','>v2006 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
