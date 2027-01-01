# python3 outils/maquettes/maison.py <base> <sortie> <opts> — maquette « La locrien #2 — la maison cachée » (01/01 ; Jérémy : « je l'aime bien mais je sais que tu peux l'améliorer »). ♩ 72.
# Gardés tels quels : ses huit accords, leurs doigtés, la folk (trois écritures de la v1955) et la phrase du Solo. Ajoutés : une basse écrite, une clarinette qui répond, et un milieu en Do mineur.
# L'idée : La m7b5 = Do m6 avec La en basse. Mêmes notes du début à la fin ; au milieu la basse passe sur Do et l'oreille se pose enfin ; puis elle retombe sur La, et le sol se dérobe.
import sys,json; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from becker import *
OR_=json.load(open('outils/maquettes/locrien2-origine.json'))
VM2={c["name"]:c["voicing"] for c in OR_}; VM2.update({"Cm(maj7)":"8-x-9-8-8-x","Cm6":"8-x-7-8-8-x","F9":"x-8-7-8-8-x","G9":"x-10-9-10-10-x"})
gM2=lambda n:"A:melodicMinor:5"
RM2={"Am7b5":33,"Am7b5/G":31,"G7":31,"G7/F":29,"F7":29,"Ebaug":39,"Ebaug/A":33,"Cm(maj7)":36,"Cm6":36,"F9":29,"G9":31}
N8=[(c["name"],c["beats"]) for c in OR_]
def fol(i,t): return '/'.join(' '.join('%gf%g@%d*%g'%(h[0],h[2],h[3],h[4]) for h in m) for m in OR_[i][("riff","riff2","riff3")[t]])
def orig(i,o=0): return '|'.join('%g %s%d %g%s'%(x[0],x[1][:-1],int(x[1][-1])+o,round(x[2]-.06 if x[2]>=1 else x[2]-.03,2),''.join(' '+{"vib":"v","tiré":"T"}[g] for g in (x[3].split() if len(x)>3 else []))) for x in OR_[i]["soloEcrit"])
def haut(i,o=0):   # la voix à la tierce, déjà écrite par la grille d'origine
    L=OR_[i]["soloEcrit2"][1::2]; return '|'.join('%g %s%d %g%s'%(x[0],x[1][:-1],int(x[1][-1])+o,round(x[2]-.06 if x[2]>=1 else x[2]-.03,2),' v' if len(x)>3 else '') for x in L)
BP={"Am7b5":"0,0,2.9 3,0,.9 4,3,.9 5,0,.9","Am7b5/G":"0,0,1.8","G7":"0,0,2.9 3,0,.9 4,4,.9 5,0,.9","G7/F":"0,0,1.8","F7":"0,0,3.8 4,0,1.9 6,7,.9 7,4,.9","Ebaug":"0,0,2.9 3,0,.9 4,-4,.9 5,-8,.9","Ebaug/A":"0,0,1.8"}
BR={"Am7b5":"0,0,1.4 1.5,0,.4 2,3,.9 3,0,.9 4,6,.9 5,3,.9","Am7b5/G":"0,0,.9 1,0,.9","G7":"0,0,1.4 1.5,0,.4 2,4,.9 3,0,.9 4,7,.9 5,4,.9","G7/F":"0,0,.9 1,0,.9","F7":"0,0,1.4 1.5,0,.4 2,7,.9 3,4,.9 4,0,1.4 5.5,0,.4 6,7,.9 7,4,.9","Ebaug":"0,0,1.4 1.5,0,.4 2,-4,.9 3,0,.9 4,-4,.9 5,-8,.9","Ebaug/A":"0,0,.9 1,0,.9"}
BC={"Cm(maj7)":"0,0,1.4 1.5,0,.4 2,-5,.9 3,3,.9","Cm6":"0,0,1.4 1.5,0,.4 2,-3,.9 3,0,.9","F9":"0,0,1.4 1.5,0,.4 2,7,.9 3,4,.9","G9":"0,0,1.4 1.5,0,.4 2,7,.9 3,4,.9"}
CL=["0 A5 1.4 v|1.5 G5 .4|2 D#5 1.9 v","","0 B5 1.4 v|1.5 A5 .4|2 F5 1.9 v","0 D5 .9|1 F5 .9","0 A5 .9|1 C6 .9|2 D#6 1.9 v","0 G5 1.4 v|1.5 B5 .4|2 D#6 1.9 v","0 B5 .9|1 G5 .9"]
GR=["4 B4 .9|5 D#5 .9","0 G5 1.8 v",J(x6(4,"G4 B4 D5 F5 G5 B5"),"5 F5 .9 v"),"","4 C5 .9|5 D#5 .45|5.5 F5 .45|6 A5 1.8 v",J(x6(4,"D#6 B5 G5 D#5 B4 G4"),"5 B4 .9 v"),""]
MA=[("Cm(maj7)","0 G5 1.4 v|1.5 F5 .4|2 D#5 1.8 v",""),("Cm6","0 D5 .9|1 D#5 .9|2 C5 1.8 v",""),("F9","","0 A5 1.4 v|1.5 G5 .4|2 D#5 1.8 v"),("G9","","0 D5 .9|1 F5 .9|2 B5 1.8 v"),
    ("Cm(maj7)","0 C6 .9|1 B5 .9|2 G5 1.8 v",""),("F9","",J("0 C5 .9",x6(1,"F4 A4 C5 D#5 G5 A5"),"2 C6 1.9 v")),("G9","0 D5 .9|1 F5 .9|2 B5 1.8 v","0 B4 .9|1 D5 .9|2 G5 1.8 v"),("Cm6","0 C6 1.9 v|2 A5 1.8 v","0 D#5 3.7 v")]
FI=[J(orig(0,1)),orig(1,1),J("0 G5 .9|1 A5 .45|1.5 C6 .45|2 B5 1.9 v",x6(4,"B4 D5 F5 G5 B5 D6"),"5 B5 .9 v"),orig(3,1),J("0 F5 .9|1 A5 .45|1.5 C6 .45|2 D#6 1.9 T v|4 F6 .9",x6(5,"D#6 C6 A5 F5 A5 C6"),"6 D6 .9|7 C6 .9 v"),J("0 D#5 .9|1 F5 .45|1.5 G5 .45|2 A5 .9|3 G5 .9",x6(4,"G4 B4 D#5 G5 B5 D#6"),"5 B5 .9 v"),orig(6,1)]
LL=[]
for i,(n,d) in enumerate(N8): LL.append((n,d,S_,-60 if i<2 else -4,fol(i,0),"0,0,x" if i<2 else BP[n],("2 D#5 1.9 v|4 B4 1.9 v" if i==5 else "0 B4 1.8 v" if i==6 else ""),""))
for i,(n,d) in enumerate(N8): LL.append((n,d,"ballad",-1,fol(i,1),BP[n],"",orig(i)))
for i,(n,d) in enumerate(N8): LL.append((n,d,"ballad",1,fol(i,2),BR[n],CL[i],GR[i]))
for i,(n,p,q) in enumerate(MA): LL.append((n,4,DE2,3,ff(OB[i%4],4),BC[n] if i<7 else "0,0,1.9 2,0,.9 3,0,.9",p,q))
for i,(n,d) in enumerate(N8): LL.append((n,d,DE2 if i<5 else "ballad",3,fol(i,1 if i%2 else 2),BR[n],{0:haut(0).replace("4 D5","4 G5"),2:"0 B4 .9|1 C5 .45|1.5 D#5 .45|2 D5 1.9 v|4 F5 .9|5 D5 .9"}.get(i) or haut(i),FI[i]))
LL.append(("Am7b5",8,FN,2,roule([0,1,2,3]),"0,0,3.8 4,0,3","0 C6 .9|1 A5 .9|2 G5 5 v","0 D#5 .9|1 C5 .9|2 B4 5 v"))
def doux(r,f=.42): return re.sub(r'\*([\d.]+)',lambda z:'*%g'%round(float(z[1])*f,2),r)
LL=[(n,d,g,z,doux(r) if g=='ballad' else r,b,p,q) for n,d,g,z,r,b,p,q in LL]   # le rythme « ballad » remonte la guitare d'environ 7 dB
def plus(ch): return [re.sub(r'(voicing:"(?:5-x-5-5-4-x|3-x-5-5-4-x|x-x-3-5-4-5|x-6-5-4-4-x|x-0-5-4-4-x)")',r'folkPlus:71,\1',c,count=1) for c in ch]
if __name__=='__main__':
    from controle import controle
    s=lire(sys.argv[1]); p_,c_,t_=ecrire4(LL,VM2,gM2); print(t_,'temps',round(t_*60/72,1),'s')
    controle([(n,d,g,z,[r]*3,[b]*3,((p,q),)*3) for n,d,g,z,r,b,p,q in LL],VM2,P,RB=RM2)
    o='voix:"guitar", nappe:"cordesE", phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[3].split(','))
    i=s.index('{id:"metal-heavy-phrygien"'); c_=plus(c_) if isinstance(c_,list) else plus([c_])[0]
    open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+tete("maq-a","A",72,"ballad","A:melodicMinor:5","A",o,p_,c_)+',\n'+s[i:])
