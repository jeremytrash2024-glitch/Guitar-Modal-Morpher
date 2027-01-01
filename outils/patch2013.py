# python3 outils/patch2013.py [base v2012] — v2013 : la basse qui groove (Höfner poussée, celle de Stern) sur les dix-neuf grilles Fusion qui groovent, les deux Greg Howe compris (Jérémy : « La tierce qui mord : descendre la basse d'une octave et prendre la basse qui groove. Pour Greg Howe aussi. Pour fusion aussi »).
# Une octave plus bas : La tierce qui mord, et Le flou majeur/mineur en Mi (Greg Howe), écrite dans le même registre haut ; le Vamp de Greg Howe est descendu en v2010. Notes et rythmes inchangés. Volumes : basse au niveau de la guitare (300-3000 Hz), réglages dans outils/basses2013.json.
import sys,json,os; sys.path.insert(0,'outils')
from recette import *
BS=json.load(open('outils/basses2013.json')) if os.path.exists('outils/basses2013.json') else {}
FUS="fus-howe-vamp-lam fus-howe-majeur-mineur-mi fus-mineur-tiroirs-la fus-mmaj7-tiroirs-la fus-bright-lydian fus-gardiner-cm-tour fus-gardiner-neosoul-re fus-echmel-lydien-dom fus-echhmaj-lydien-b3 fus-govan-vamp fus-govan-dorien-re fus-miller-triade fus-shell-corde-vide-mi fus-melodique-quinte-dessous fus-asato-soupir fus-neosoul-long fus-two-of-us fu-backdoor-do fu-neosoul-sib".split()
OCT=["fk-tierce-qui-mord","fus-howe-majeur-mineur-mi"]
RESTE="fk-tierce-qui-mord fus-howe-vamp-lam fus-howe-majeur-mineur-mi fus-carlton-dominante-sombre fus-mineur-tiroirs-la fus-mi-mixob6-harmonique rock-thammarat-soulevement cin-japon-cinq-gammes".split()
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
    for x in FUS+["fk-tierce-qui-mord"]:
        i=s.index('{id:"%s"'%x); k=s.index('chords:',i); h=s[i:k]; assert 'id:"' not in h[5:],x
        for c in ('basseSon:"[^"]*"','basseDbSynth:[-\\d.]+','basseSortieDb:[-\\d.]+','basseDb:[-\\d.]+'): h=re.sub(r'(?<![\w])%s,? ?'%c,'',h)
        h=h.replace('{id:"%s",'%x,'{id:"%s", basseSon:"hofner", basseDbSynth:12.6, basseSortieDb:%g,'%(x,BS.get(x,0)),1); assert h.count('basseSortieDb')==1,x; s=s[:i]+h+s[k:]
    for x in OCT:
        i=s.index('{id:"%s"'%x); k=s.index('chords:',i); e=s.index('{id:"',k); b=s[k:e]; n=[0]
        def f(m): n[0]+=1; return '[%s,%d'%(m[1],int(m[2])-12)
        b=re.sub(r'basseLigne\d?:\[\[.*?\]\]',lambda m:re.sub(r'\[([\d.]+),(-?\d+)',f,m[0]),b); s=s[:k]+b+s[e:]; print(x,n[0],'notes descendues'); assert n[0]>20
    a=s.index('const REFAITES="')+16; b=s.index('"',a); L=s[a:b].split(); N=RESTE+[x for x in FUS+L if x not in RESTE]; N=list(dict.fromkeys(N)); s=s[:a]+' '.join(N)+s[b:]; print('À écouter :',len(N))
    s=rep(s,'versions[id]=/^fk-/.test(id)?','versions[id]=/^fk-|^fus?-(?!carlton|mi-)/.test(id)?')
    s=rep(s,'>v2012 · 01/01</div>','>v2013 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
