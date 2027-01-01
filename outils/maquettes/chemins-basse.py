# python3 outils/maquettes/chemins-basse.py <base> <sortie> — le refrain de La locrien #2 avec trois chemins de basse (01/01 ; Jérémy : les fondamentales La Sol Fa Mib « sonnent faux », quel que soit le timbre).
# 1 = sans basse (témoin) ; 2 = pédale de La ; 3 = Do Si La Sol, une note de chaque accord, par degrés.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
import importlib; from maison2 import *
octaves=importlib.import_module('trois-basses').octaves
PC={"Am7b5":{9,0,3,7},"G7":{7,11,2,5},"F7":{5,9,0,3},"Ebaug":{3,7,11}}
LIG={1:None,2:[45]*8,3:[48,47,45,43,48,47,45,43]}
s=octaves(lire(sys.argv[1])); T=''
for j,N in LIG.items():
    L=[]
    for i,n in enumerate(CR):
        b="0,0,x"
        if N:
            r=N[i]-RM3[n]; b="0,%d,1.4 1.5,%d,.4 2,%d,1.8"%(r,r,r); print(j,n,N[i],'note de l\'accord' if N[i]%12 in PC[n] else 'couleur')
        L.append((n,4,TI if i>1 else S_,-60,ff(OB[i%4],4),b,RE[i],""))
    p,c,t=ecrire4(L,VM3,gM3)
    o='voix:"guitar", nappe:"cordesE", phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", rythmeDb:20, basseDb:-6.6, basseNette:true, basseGrave:-2, basseOct:6, basseCreux:-9, soloDb:-7, phraseDb:2, nappeDb:2'
    T+=tete("ch-%d"%j,str(j),72,DE2,"A:melodicMinor:5","A",o,p,c)+',\n'
i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+T+s[i:])
