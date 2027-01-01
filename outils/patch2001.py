# python3 outils/patch2001.py [base v2000] — v2001 : « Becker en canon », metal-becker-sweep réécrite (maquette B, 01/01 ; Jérémy : « On garde la B »). La mineur harmonique, ♩ 96, 95 s par tour.
# 1er tour = la maquette : la guitare 1 (gauche) mène, la 2 (droite) reprend chaque phrase une ronde d'accords plus tard. 2e : c'est la 2 qui mène, trois phrases neuves. 3e : l'écho se resserre à deux temps, puis les deux balaient en sens contraire, et finissent en tierces et sixtes.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from becker import *
from controle import controle
Q1=["0 C5 1.9 v|2 A4 1.8 v","0 A4 .9|1 C5 .9|2 F5 1.8 v","0 D5 2.9 v|3 B4 .9","0 G#4 1.9 v|2 B4 1.8 v","0 E5 .9|1 C5 .9|2 A5 1.8 v","0 G5 2.9 v|3 D5 .9","0 C5 1.9 v|2 F5 1.8 v","0 E5 3.7 v"]
Q2=["2 C5 .45|2.5 D5 .45|3 E5 .9","0 F4 1.9 v|2 A4 .45|2.5 G4 .45|3 A4 .9","1 F4 .45|1.5 G#4 .45|2 B4 .9|3 F5 .9","1 B4 .45|1.5 C5 .45|2 D5 .9|3 E5 .9","2 C5 .45|2.5 B4 .45|3 C5 .9","1 B4 .9|2 D5 .45|2.5 C5 .45|3 B4 .9","1 F4 .45|1.5 G4 .45|2 A4 .9|3 C5 .9","1 G#4 .9|2 A4 .45|2.5 B4 .45|3 G#4 .9"]
Q3=[J(x6(0,"E6 C6 A5 E5 A5 C6"),"1 A5 2.8 v"),J(x6(0,"D5 F5 A5 D6 F6 D6"),"1 A5 1.4 v|2.5 C6 .45|3 D6 .9 v"),J(x8(0,"G#4 B4 D5 F5 G#5 B5 D6 F6"),"1 D6 2.8 v"),J(x6(0,"E5 G#5 B5 E6 B5 G#5"),"1 B5 2.8 v"),J("0 C6 .9",x6(1,"A5 E5 C5 A4 C5 E5"),"2 A5 1.9 v"),J(x6(0,"B5 D6 B5 G5 D5 G5"),"1 B5 2.8 v"),J(x8(0,"C6 A5 F5 C5 A4 C5 F5 A5"),"1 C6 1.9 v|3 F5 .9 v"),J(x6(0,"B4 E5 G#5 B5 E6 B5"),"1 E6 2.8 v")]
Q4=["0 E5 1.9 v|2 C5 1.8 v","0 D5 3.7 v","0 F5 1.9 v|2 B4 1.8 v","0 E5 3.7 v","0 C5 1.9 v|2 E5 1.8 v","0 D5 3.7 v","0 F5 1.9 v|2 A4 1.8 v","0 B4 3.7 v"]
def dec(x,t): return '|'.join('%g %s'%(float(e.split()[0])+t,e.split(' ',1)[1]) for e in x.split('|'))
mo=lambda a,f: J(x4(0,a),"1 %s .85 v"%f)
E1=[mo("A5 C6 E6 C6","A5"),mo("D6 C6 A5 F5","D5"),mo("B5 D6 F6 D6","B5"),mo("G#5 B5 E6 B5","G#5"),mo("E6 D6 C6 B5","A5"),mo("B5 C6 D6 B5","G5"),mo("A5 F5 C5 F5","A5"),mo("G#5 A5 B5 G#5","E5")]   # l'écho à deux temps
b6=lambda a,f: J(x6(0,a),"1 %s .85 v"%f)
E2=[(b6("A3 C4 E4 A4 C5 E5","A4"),b6("E6 C6 A5 E5 C5 A4","E5")),(b6("D5 A4 F4 D4 F4 A4","D5"),b6("F5 A5 C6 D6 C6 A5","F5")),(b6("B3 D4 F4 G#4 F4 D4","B4"),b6("D6 B5 G#5 F5 G#5 B5","D6")),(b6("E5 B4 G#4 E4 B3 E4","G#4"),b6("E5 B5 G#5 E6 B5 G#5","B5")),
    (b6("C5 E5 A4 C5 E4 A4","C5"),b6("A5 E5 C6 A5 E6 C6","A5")),(b6("D4 G4 B4 D5 B4 G4","D5"),b6("G5 B5 D6 G5 B5 D5","G5")),(b6("F4 C5 A4 F5 C5 A4","F4"),b6("C6 A5 F5 A5 C6 F6","C6")),(b6("G#4 B4 E5 G#5 E5 B4","E5"),b6("B5 E6 B5 G#5 E5 G#5","B5"))]
E3=[(J(x6(0,"E5 C5 A4 E4 C4 A3"),"1 A4 2.8 v"),J(x6(0,"A4 C5 E5 A5 C6 E6"),"1 E6 2.8 v")),(J(x6(0,"A3 D4 F4 A4 D5 F5"),"1 F5 2.8 v"),J(x6(0,"F6 D6 A5 F5 D5 A4"),"1 A4 1.4 v|2.5 C5 .45|3 D5 .9 v")),(J(x6(0,"D5 B4 G#4 F4 D4 B3"),"1 G#4 2.8 v"),J(x8(0,"F4 G#4 B4 D5 F5 G#5 B5 D6"),"1 F6 2.8 v")),(J(x6(0,"B3 E4 G#4 B4 E5 G#5"),"1 G#5 2.8 v"),J(x6(0,"B5 E6 B5 G#5 E5 B4"),"1 B4 2.8 v")),
    (J(x6(0,"C5 A4 E4 C4 E4 A4"),"1 C5 2.8 v"),J(x6(0,"C5 E5 A5 C6 E6 C6"),"1 A5 2.8 v")),(J(x6(0,"G4 B4 D5 G5 D5 B4"),"1 D5 2.8 v"),J(x6(0,"D6 B5 G5 D5 G5 B5"),"1 B5 2.8 v")),(J(x6(0,"A4 F4 C4 F4 A4 C5"),"1 F4 2.8 v"),J(x6(0,"C5 F5 A5 C6 F6 C6"),"1 A5 2.8 v")),(J(x8(0,"E3 B3 E4 G#4 B4 E5 G#5 B5"),"1 E5 2.8 v"),J(x8(0,"E6 B5 G#5 E5 B4 E5 G#5 B5"),"1 G#5 2.8 v"))]
E4=["0 C6 2.9 v|3 A5 .9","0 A5 2.9 v|3 D6 .9","0 D6 1.9 v|2 B5 1.8 v","0 B5 3.7 v","0 A5 2.9 v|3 C6 .9","0 B5 2.9 v|3 G5 .9","0 A5 1.9 v|2 F5 1.8 v","0 E5 3.7 v"]
n0=("","")
T2=[n0,n0,("2 D5 .9|3 F5 .9",""),("0 E5 1.9 v|2 B4 .9|3 G#4 .9","")]+[(x,"") for x in Q1]+[(a,b) for a,b in zip(Q2,Q1)]+[(bas(a),b) for a,b in zip(Q3,Q2)]+[(a,b) for a,b in zip(Q4,Q3)]+[("0 A4 5 v","0 C5 5 v")]
T3=[n0,n0,("","2 B5 .9|3 D6 .9"),("","0 E6 1.9 v|2 B5 .9|3 G#5 .9")]+[(dec(bas(x),2),x) for x in E1]+[(a,dec(b,2)) for a,b in E2]+E3+[(b,a) for a,b in zip(P4,E4)]+[(J(x8(0,"A3 C4 E4 A4 C5 E5 C5 A4"),"1 C5 5.5 v"),J(x8(0,"A3 C4 E4 A4 C5 E5 A5 C6"),"1 E6 5.5 v"))]
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(LB):
    m=LB[i+1][0] if i<36 else None; c=(i-4)//8; r=(i-4)%8
    if i<4: G=[g,ff(OB[(i+2)%4],4,.9),ff(OB[(i+3)%4],4,.9)]; B_=[b,b_pose(n,m),b_marche(n,m,1)]
    elif i==36: G=[g]*3; B_=[b,"0,0,1.9 2,0,1.8 4,0,3","0,0,3.8 4,0,3"]
    else: G=[g,ff(OB[(r+c+2)%4],4),ff(OB[(r+c+3)%4],4)]; B_=[b,b_marche(n,m,r),b_cont(n,m,r)] if c==0 else [b,b_cont(n,m,r+c+1) if c<3 else b_marche(n,m,r),b_marche(n,m,r+1) if c==2 else b_cont(n,m,r+1)]
    LV.append((n,d,gr,nap,G,B_,((p,so),T2[i],T3[i])))
def trait_net(s):   # moteur : traitNet (par grille) — dans un trait rapide, chaque note attaque tout de suite et se tait quand la suivante arrive (avant : 40 ms pour parler, et 1,8 fois sa durée, donc tout se recouvrait)
    s=rep(s,'const deb=st.debut[best]||0, dispo=(b.duration-deb)/src.playbackRate.value, rel=','const _net=!!(_activeGrid && _activeGrid.traitNet) && _trBrut<9, _vite=_net && _trBrut<0.17, _pose=_net && !_vite && Math.abs(t-_trFin)<0.05; if(_vite) _trFin=t+_trBrut; const deb=(st.debut[best]||0)+((_vite||_pose)?_trAttaque(st,best):0), dispo=(b.duration-deb)/src.playbackRate.value, rel=_vite ? 0.02 : ')
    s=rep(s,'tenue=Math.max(0.04, Math.min(tenueMax, dispo-rel));\n  if(_geste)','tenue=Math.max(0.04, Math.min(_vite ? _trBrut/0.96+0.002 : tenueMax, dispo-rel));\n  if(_geste)')
    s=rep(s,'g.gain.linearRampToValueAtTime(lvl,t+Math.min(atk,tenue*0.8)); } else g.gain.setValueAtTime(lvl,t);\n  g.gain.setValueAtTime(lvl,t+tenue);','g.gain.linearRampToValueAtTime(lvl,t+Math.min(atk,tenue*0.8)); } else if(_vite||_pose){ g.gain.setValueAtTime(0.0001,t); g.gain.linearRampToValueAtTime(lvl*(_vite?1.9:1.3),t+0.003); g.gain.setTargetAtTime(lvl*(_vite?1.25:1),t+0.010,0.018); } else g.gain.setValueAtTime(lvl,t);\n  g.gain.setValueAtTime(lvl*(_vite?1.25:1),t+tenue);')
    s=rep(s,'function playGuitarMidi(midi,duration,startTime,vel){\n',"""/* v2001 : _trBrut = durée écrite de la note de Solo ou de guitare 2 (s), 9 = autre chose ; _trFin = fin du dernier trait ; _trAttaque = où la note enregistrée parle (60 % de son niveau entre 60 et 120 ms) */
let _trBrut=9, _trFin=-9;
function _trAttaque(st,k){ st.atk=st.atk||{}; if(st.atk[k]!==undefined) return st.atk[k]; const b=st.bufs[k], d=b.getChannelData(0), sr=b.sampleRate, i0=Math.round((st.debut[k]||0)*sr), w=Math.round(0.005*sr), niv=i=>{ let q=0; for(let j=i;j<i+w&&j<d.length;j++) q+=d[j]*d[j]; return Math.sqrt(q/w); }; let ref=0, a=0; for(let i=i0+Math.round(0.06*sr);i<i0+0.12*sr;i+=w) ref=Math.max(ref,niv(i)); for(let i=i0;i<i0+0.06*sr;i+=w){ if(niv(i)>=ref*0.6){ a=(i-i0)/sr; break; } } return st.atk[k]=a; }
function playGuitarMidi(midi,duration,startTime,vel){ _trBrut=(_pedSource==="solo")?(duration||0.4):9; try{ return _playGuitarMidi(midi,duration,startTime,vel); } finally{ _trBrut=9; } }
function _playGuitarMidi(midi,duration,startTime,vel){\n""".replace("\\n","\n"))
    return rep(s,'_geste=_gesteDe(String(geste||"").split(/\\s+/)); if(_guitEchJouer("claire", midi, t, dur*1.02, vel*1.0, _g2Chaine(), 0)) return; }catch(e){} finally{ _geste=av; }','_geste=_gesteDe(String(geste||"").split(/\\s+/)); _trBrut=dur; if(_guitEchJouer("claire", midi, t, dur*1.02, vel*1.0, _g2Chaine(), 0)) return; }catch(e){} finally{ _geste=av; _trBrut=9; }')
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-becker-sweep"; ph,ch,t0=ecrire5(LV,VBK,gBK); assert t0==152,t0
    controle(LV,VBK,P,RB=RB); ch=[c.replace('name:"Am^"','name:"Am"') for c in ch]
    OG=texte(ID,"A","A:harmonicMinor:0","{harmonique:2, voicings:2}",'voix:"guitar", phraseSon:"guitare", rythmeDb:20, basseDb:-3, basseHarmoniques:-8, soloDb:-6, phraseDb:10.5, nappeDb:2, traitNet:true','v2001 : réécrite',"Becker en canon — le sweep passe d'une guitare à l'autre",96,MB,"Le geste : sur La m et Ré m7, La et Do ne bougent pas, deux doigts seulement changent. Une guitare dit une phrase, l'autre la reprend pendant que la première continue ; au 3e tour, l'écho revient au bout de deux temps. Pour improviser : La mineur, avec Sol# sur Sol# dim7 et sur Mi. Coupe une des deux guitares et prends sa place.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=trait_net(s); s=nouveaute(s,ID,"v2001 : Becker en canon — deux guitares qui se passent les sweeps (Metal)",2001)
    s=rep(s,'>v2000 · 01/01</div>','>v2001 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]),len("Becker en canon"))
