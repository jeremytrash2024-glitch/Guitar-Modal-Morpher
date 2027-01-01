# python3 outils/maquettes/trois-basses.py <base> <sortie> [db1,db2,db3] — trois sons de basse « octaves seules », même passage (La locrien #2, le refrain), pour choisir à l'oreille (01/01 ; Jérémy : « J'y crois pas la basse est fausse », « Et trop forte »).
# Au haut-parleur d'un téléphone, la fondamentale ne passe pas : on entend les harmoniques 3, 5, 6, 7 (quinte, tierce, septième) presque autant que les octaves. On ne garde donc que les octaves (1, 2, 4, 8), sous tous les accords, et la ligne ne joue que des fondamentales.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from maison2 import *
def octaves(s):
    a=s.index('function _basseNotches(ctx, midi){'); b=s.index('\nfunction _playGridBass(',a)
    return s[:a]+'''function _basseNotches(ctx, midi){ try{ const g=(typeof _activeGrid!=="undefined")?_activeGrid:null; if(!g || !g.basseNette) return []; const f0=440*Math.pow(2,(midi-69)/12); return [3,5,6,7,9,10,11,12].filter(h=>h*f0<3600).map(h=>{ const b=ctx.createBiquadFilter(); b.type="peaking"; b.frequency.value=h*f0; b.Q.value=h*1.8; b.gain.value=(typeof g.basseCreux==="number")?g.basseCreux:-26; return b; }).concat([[1,+(g.basseGrave||0)],[2,+(g.basseOct||0)],[4,+(g.basseOct||0)+4],[8,+(g.basseOct||0)]].filter(([h,d])=>d && h*f0<3600).map(([h,d])=>{ const b=ctx.createBiquadFilter(); b.type="peaking"; b.frequency.value=h*f0; b.Q.value=h===1?1.2:h*1.4; b.gain.value=d; return b; })); }catch(e){ return []; } }'''+s[b:]
if __name__=='__main__':
    s=octaves(lire(sys.argv[1])); D=(sys.argv[3] if len(sys.argv)>3 else '-4,-4,-4').split(',')
    R12={"Am7b5":12,"G7":12,"F7":12,"Ebaug":0}; T=''
    for j,(son,db,gr,oc,cr) in enumerate(zip(("fingerReel",)*3,D,(-6,-2,0),(10,6,0),(-26,-9,0))):
        L=[]
        for i,n in enumerate(CR): r=R12[n]; L.append((n,4,TI if i>1 else S_,-60,ff(OB[i%4],4),"0,%d,1.4 1.5,%d,.4 2,%d,1.8"%(r,r,r),RE[i],""))
        p,c,t=ecrire4(L,VM3,gM3)
        o='voix:"guitar", nappe:"cordesE", phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", rythmeDb:20, basseDb:%s, basseNette:true, basseGrave:%d, basseOct:%d, basseCreux:%d, soloDb:-7, phraseDb:2, nappeDb:2'%(db,gr,oc,cr)
        T+=tete("bs-%d"%(j+1),str(j+1),72,DE2,"A:melodicMinor:5","A",o,p,c).replace('basseSon:"fingerReel"','basseSon:"%s"'%son)+',\n'
    i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+T+s[i:])
