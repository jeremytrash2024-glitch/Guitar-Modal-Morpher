# python3 outils/maquettes/maison2.py <base> <sortie> <opts> — 2e maquette « La locrien #2 — la maison cachée » (01/01 ; Jérémy, sur la 1re : « change le début. Mais surtout la basse est fausse et il faut réorganiser comme tu as su le faire avant »).
# La basse : ses harmoniques ajoutées (quinte juste) frottaient contre la quinte diminuée et la quinte augmentée → plus d'harmoniques, et la ligne monte d'une octave (La2 Sol2 Fa2 Mib2) pour s'entendre au téléphone. Elle descend par degrés : la 7e de chaque accord est la basse du suivant.
# La forme : accords de 4 temps, un refrain tout de suite (la phrase d'origine en motif), réponses, la maison en Do mineur, la montée, le refrain ensemble, et la basse qui retombe de Do sur La.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from becker import *
VM3={"Am7b5":"5-x-5-5-4-x","G7":"x-x-5-7-6-7","F7":"x-x-3-5-4-5","Ebaug":"x-6-5-4-4-x","Cm(maj7)":"8-x-9-8-8-x","Cm6":"8-x-7-8-8-x","F9":"x-8-7-8-8-x","G9":"x-10-9-10-10-x"}
gM3=lambda n:"A:melodicMinor:5"
RM3={"Am7b5":33,"G7":31,"F7":29,"Ebaug":39,"Cm(maj7)":36,"Cm6":36,"F9":29,"G9":31}
# (accord, note du milieu, note d'arrivée) en vraies notes, par accord suivant
LM3={("Am7b5","G7"):(45,45,43),("G7","F7"):(43,43,41),("F7","Ebaug"):(41,41,39),("Ebaug","Am7b5"):(39,43,47),("F7","G7"):(41,48,45),("G7","Cm(maj7)"):(43,38,35),("G7","F9"):(43,43,41),("Cm(maj7)","Cm6"):(36,39,43),("Cm6","F9"):(36,39,36),("Cm(maj7)","F9"):(36,39,36),("F9","G9"):(41,45,41),("G9","Cm(maj7)"):(43,41,38),("G9","Cm6"):(43,45,47),("G9","F9"):(43,47,43),("G9","Am7b5"):(43,43,47),("Cm6","Am7b5"):(48,48,48),("G7","Cm6"):(43,47,47)}
def l3(n,m): r,a,b=LM3[n,m]; return r-RM3[n],a-RM3[n],b-RM3[n]
def b1(n,m): r,a,b=l3(n,m); return "0,%d,2.9 3,%d,.9"%(r,b)
def b2(n,m): r,a,b=l3(n,m); return "0,%d,1.4 1.5,%d,.4 2,%d,.9 3,%d,.9"%(r,r,a,b)
def b3(n,m): r,a,b=l3(n,m); return ' '.join('%g,%d,.42'%(i*.5,x) for i,x in enumerate((r,r,r,r,a,a,b,b)))
CR=["Am7b5","G7","F7","Ebaug","Am7b5","G7","F7","G7"]; CH=["Cm(maj7)","Cm6","F9","G9","Cm(maj7)","F9","G9","Cm6"]; CMo=["F9","G9","F9","G9"]
RE=["0 D#5 .9|1 F5 .45|1.5 D#5 .45|2 D5 .9|3 C5 .9","0 B4 2.8 v|3 D5 .9","0 A4 .45|.5 C5 .45|1 D#5 2.8 v","0 D5 .9|1 B4 .9|2 G4 1.9 v","0 D#5 .9|1 F5 .45|1.5 D#5 .45|2 G5 .9|3 F5 .9","0 D5 2.8 v|3 F5 .9","0 A5 .9|1 G5 .45|1.5 F5 .45|2 D#5 1.9 v","0 D5 .9|1 F5 .9|2 B5 1.9 v"]
RP=[("",J("0 D#5 1.9 v",x6(2,"A4 C5 D#5 G5 A5 C6"),"3 A5 .9 v")),("0 B4 .9|1 D5 .9|2 F5 1.9 v",""),("",J(x6(0,"D#6 C6 A5 F5 D#5 C5"),"1 A5 .9|2 C6 1.9 v")),("0 B5 .9|1 G5 .9|2 D#5 1.9 v",""),("","0 C6 .9|1 D6 .45|1.5 C6 .45|2 A5 1.9 v"),("",J("0 B5 .9",x6(1,"G4 B4 D5 F5 G5 B5"),"2 D6 1.9 v")),("0 C6 .9|1 A5 .45|1.5 G5 .45|2 F5 1.9 v",""),("",J(x6(0,"D6 B5 G5 F5 D5 B4"),"1 F5 .9|2 B5 1.9 v"))]
MH=[("","0 C6 .9|1 B5 .9|2 G5 1.9 v"),("","0 A5 .9|1 G5 .9|2 D#5 1.9 v"),("","0 F5 .9|1 G5 .9|2 A5 1.9 v"),("","0 B5 1.9 v|2 F5 .9|3 D5 .9"),("0 D#5 .9|1 G5 .9|2 B5 1.9 v",""),("0 C6 .9|1 A5 .9|2 G5 1.9 v",""),("","0 F5 .9|1 A5 .9|2 B5 1.9 v"),("0 D#5 3.7 v","0 C6 3.7 v")]
MO=[("2 A5 .45|2.5 G5 .45|3 F5 .9 v",J(x6(0,"F4 A4 C5 D#5 G5 A5"),"1 C6 .85 v")),("2 B5 .45|2.5 A5 .45|3 G5 .9 v",J(x6(0,"G4 B4 D5 F5 A5 B5"),"1 D6 .85 v")),("",J(x6(0,"D#6 C6 A5 G5 F5 D#5"),x6(1,"C5 D#5 F5 A5 C6 D#6"),"2 C6 1.9 v")),("0 D5 .9|1 F5 .9|2 B5 1.9 v","0 B5 .9|1 D6 .9|2 F6 1.9 v")]
RF=[("0 G5 .9|1 A5 .45|1.5 G5 .45|2 F5 .9|3 D#5 .9","0 D#6 .9|1 F6 .45|1.5 D#6 .45|2 D6 .9|3 C6 .9"),("0 D5 2.8 v|3 B4 .9","0 B5 2.8 v|3 D6 .9"),("0 C5 .9|1 A5 2.8 v","0 A5 .45|.5 C6 .45|1 D#6 2.8 v"),("0 G5 .9|1 D#5 .9|2 B4 1.9 v","0 D6 .9|1 B5 .9|2 G5 1.9 v"),("0 C5 1.9 v|2 D#5 1.9 v","0 D#6 .9|1 F6 .45|1.5 D#6 .45|2 C6 .9|3 A5 .9"),("0 D5 1.9 v|2 F5 1.9 v",J("0 B5 1.9 v",x6(2,"B5 G5 F5 D5 F5 G5"),"3 D6 .9 v")),("0 A5 .9|1 F5 .9|2 C5 1.9 v","0 C6 .9|1 D6 .45|1.5 C6 .45|2 A5 1.9 v"),("0 B4 .9|1 D5 .9|2 B4 1.9 v","0 D6 .9|1 B5 .9|2 F5 1.9 v")]
L3=[]; n_=lambda L,i,fin: L[i+1] if i+1<len(L) else fin
L3.append(("Am7b5",4,S_,-4,ff(OB[1],4,.9),"0,0,x","","")); L3.append(("G7",4,S_,-4,ff(OB[0],4,.9),b1("G7","F7").replace("3,10,.9","3,12,.9"),"",""))
for i,n in enumerate(CR): L3.append((n,4,S_ if i<4 else TI,-2,ff(OB[i%4],4),b1(n,n_(CR,i,"F7" if 0 else "Cm(maj7)") if i<7 else "Cm(maj7)") if i<7 else "0,12,2.9 3,12,.9",RE[i],""))
for i,n in enumerate(CR): L3.append((n,4,PA3 if i<4 else DE2,0,ff(OB[(i+1)%4],4),b2(n,n_(CR,i,"Cm(maj7)")),*RP[i]))
for i,n in enumerate(CH): L3.append((n,4,DE2,3,ff(OB[(i+2)%4],4),b2(n,n_(CH,i,"Cm(maj7)")) if i<7 else "0,0,1.9 2,0,.9 3,3,.9",*MH[i]))
for i,n in enumerate(CMo): L3.append((n,4,MB,3,ff(OB[(i+3)%4],4),b3(n,n_(CMo,i,"Am7b5")),*MO[i]))
for i,n in enumerate(CR): L3.append((n,4,DE2,3,ff(OB[i%4],4),b3(n,n_(CR,i,"Cm6")) if i%2 else b2(n,n_(CR,i,"Cm6")),*RF[i]))
L3.append(("Cm6",4,PA3,2,ff(OB[2],4),"0,12,1.9 2,12,.9 3,12,.9","0 C5 3.7 v","0 D#5 3.7 v"))
L3.append(("Am7b5",8,FN,2,roule([0,1,2,3]),"0,12,3.8 4,12,3","2 G5 5 v","0 D#5 .9|1 C5 .9|2 B4 5 v"))
# après Cm6 (fin de la maison), la montée part de Fa
def basse_nette(s):   # moteur : basseNette (par grille) — les harmoniques de la basse qui tombent à un demi-ton d'une note de l'accord (quinte juste sous un m7b5 ou un augmenté, tierce majeure sous un mineur) sont creusées, note par note
    s=rep(s,'  g.connect(_getBassComp());   // même compresseur et même saturation douce que les autres basses\n','  const nets=_basseNotches(ctx, midi); let fin=g; nets.forEach(n=>{ fin.connect(n); fin=n; }); fin.connect(_getBassComp());   // même compresseur et même saturation douce que les autres basses\n')
    s=rep(s,'if(hx) hx.forEach(n=>n.disconnect()); }catch(e){} };\n  return true;\n}\nlet _harmBasseCourbe','if(hx) hx.forEach(n=>n.disconnect()); nets.forEach(n=>n.disconnect()); }catch(e){} };\n  return true;\n}\nlet _harmBasseCourbe')
    s=rep(s,'function _playGridBass(midi, durSec, relStart, vel){\n','''let _basseAccord=null;   // l'accord sous lequel la grille joue sa basse (le temps de programmer ses notes)
function _basseNotches(ctx, midi){ try{ const g=(typeof _activeGrid!=="undefined")?_activeGrid:null; if(!g || !g.basseNette || !_basseAccord || !_basseAccord.voicing) return []; const A=new Set(voicingToMidi(_parseVoicing(_basseAccord.voicing),[...INSTRUMENTS[appState.instrument].tunings].reverse()).map(m=>((m%12)+12)%12)), f0=440*Math.pow(2,(midi-69)/12), pc=((Math.round(midi)%12)+12)%12, O=[]; [[3,7],[5,4],[6,7],[10,4]].forEach(([h,iv])=>{ const q=(pc+iv)%12; if(A.has(q) || !(A.has((q+1)%12)||A.has((q+11)%12))) return; const b=ctx.createBiquadFilter(); b.type="peaking"; b.frequency.value=h*f0; b.Q.value=5; b.gain.value=-24; O.push(b); }); return O; }catch(e){ return []; } }
function _playGridBass(midi, durSec, relStart, vel){\n'''.replace('\\n','\n'))
    for a in ('_playGridBass(m, e.dur*beatSec, rel, e.vel*_humV()*resp);','_playGridBass(m, Math.min(e.dur, g.beats-e.beat)*beatSec, rel1+e.beat*beatSec+_feelLagFor("bass", e.beat, beatSec, chord)+_humT(), e.vel*_humV()*resp);'): s=rep(s,a,'_basseAccord=chord; try{ '+a+' } finally{ _basseAccord=null; }')
    return s
if __name__=='__main__':
    from controle import controle
    s=basse_nette(lire(sys.argv[1])); p_,c_,t_=ecrire4(L3,VM3,gM3); print(t_,'temps',round(t_*60/72,1),'s')
    controle([(n,d,g,z,[r]*3,[b]*3,((p,q),)*3) for n,d,g,z,r,b,p,q in L3],VM3,P,RB=RM3)
    NN=["Do","Do#","Ré","Mib","Mi","Fa","Fa#","Sol","Sol#","La","Sib","Si"]; print(' | '.join(x[0]+' '+' '.join(NN[(RM3[x[0]]+int(e.split(',')[1]))%12]+str(RM3[x[0]]+int(e.split(',')[1])) for e in x[5].split()) for x in L3))
    o='voix:"guitar", nappe:"cordesE", phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:%s, soloDb:%s, phraseDb:%s, nappeDb:%s, basseNette:true'%tuple(sys.argv[3].split(','))
    i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+tete("maq-a","A",72,DE2,"A:melodicMinor:5","A",o,p_,c_)+',\n'+s[i:])
