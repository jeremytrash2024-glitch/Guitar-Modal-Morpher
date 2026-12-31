# python3 outils/maquettes/lamento.py <base> <sortie> <opts> — maquette « Malmsteen — la basse descend, le La reste » (31/12 ; Jérémy : « À l'opposé de celle d'avant avec un orgue d'église pour changer »).
# Ballade, ♩ 72. L'orgue ouvre seul et chante en face de la guitare ; trois traits rapides en tout. La basse descend en mineur (La Sol Fa# Fa Mi), puis en majeur (Do Si La Sol Fa Mi Ré Mi) ; à la fin l'orgue tient le La tout en haut, et la dernière cadence tombe en La majeur.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from baroque import *
VL_={"Am":"x-0-7-5-5-5","Am/G":"3-x-x-5-5-5","D/F#":"2-x-0-2-3-2","Fmaj7":"x-8-7-5-5-5","E7sus4":"0-x-7-7-5-5","E7":"0-x-6-7-5-4","C":"x-3-5-5-5-x","G/B":"x-2-5-4-3-x","Am^":"5-x-7-5-5-x","Em/G":"3-x-2-4-5-x","F":"x-8-7-5-6-x","C/E":"x-7-5-5-5-x","Dm":"x-5-7-7-6-x","A":"5-x-7-6-5-x"}
gL_=lambda n:{"D/F#":"A:1","E7":"E:harmonicMinor:4","E7sus4":"E:harmonicMinor:4","A":"A:0"}.get(n,"A:5")
CY=[("Am",4),("Am/G",4),("D/F#",4),("Fmaj7",4),("E7sus4",2),("E7",2)]
CM=[("C",4),("G/B",4),("Am^",4),("Em/G",4),("F",4),("C/E",4),("Dm",4),("E7",4)]
BM={"Am":45,"Am/G":43,"D/F#":42,"Fmaj7":41,"E7sus4":40,"E7":40}   # le pédalier de l'orgue
def org(n,d,f=1,t='o'): # accord d'orgue tenu : le pédalier et trois voix
    k=4 if n not in("Am/G",) else 4; h='/'.join(' '.join('0%s%g@%d*%g'%(t,3.95,x,f) for x in range(4)) if b==0 else '0n.1@0*.01' for b in range(1)); return h.replace('3.95','%g'%(d-.05))
def ped(n,d,f=1.3): return '0o%g@%d*%g'%(d-.05,BM[n],f)
TH1={"Am":"0 E5 2.4 v|2.5 F5 .5|3 E5 .9","Am/G":"0 D5 2.4 v|2.5 E5 .5|3 C5 .9","D/F#":"0 D5 1.9 v|2 A4 .9|3 D5 .9","Fmaj7":"0 C5 2.4 v|2.5 D5 .5|3 A4 .9","E7sus4":"0 A4 1.8 v","E7":"0 G#4 .9|1 B4 .9"}
TH2={"Am":"0 C5 .9|1 E5 .9|2 A5 1.8 v","Am/G":"0 G5 2.6 v","D/F#":"0 F#5 2.6 v","Fmaj7":"0 E5 .9|1 F5 .9|2 C6 1.8 v","E7sus4":"0 B5 1.6 v","E7":""}
MAJ={"C":"0 G5 2.4 v|2.5 A5 .5|3 G5 .9","G/B":"0 G5 1.9 v|2 D5 1.8 v","Am^":"0 C5 .9|1 D5 .9|2 E5 1.8 v","Em/G":"0 G5 1.9 v|2 B4 1.8 v","F":"0 A5 2.4 v|2.5 B5 .5|3 C6 .9","C/E":"0 G5 1.9 v|2 E5 1.8 v","Dm":"0 F5 .9|1 E5 .9|2 D5 1.8 v","E7":"0 G#5 1.9 v|2 B5 1.8 v"}
x8=lambda t,a: serie(t,a,8)
SOLO_={"Am":"0 C6 1.9 v|2 B5 .5|2.5 A5 .5|3 E5 .9 v","Am/G":J(x8(0,"E4 A4 C5 E5 A5 C6 E6 C6"),"1 E6 2.6 v"),"D/F#":"0 D6 2.6 v","Fmaj7":J("0 C6 1.9 v",x8(2,"C6 B5 A5 G5 F5 E5 D5 C5"),"3 A4 .9 v"),"E7sus4":"","E7":x8(0,"E5 F5 G#5 A5 B5 A5 B5 C6 D6 C6 B5 C6 D6 E6 D6 E6")}
f8=lambda o,d,f=1: ' '.join('%gf%g@%d*%g'%(i*.5,2,x,round(f*(1.15 if i%4==0 else .9),2)) for i,x in enumerate(o[:d*2]))
OR=[[0,1,2,3,2,1,2,3],[0,2,1,3,2,3,1,2],[0,1,3,2,3,1,2,1]]
pas=["0,0,1.4 1.5,0,.4 2,0,1.4 3.5,0,.4","0,0,1.4 1.5,0,.4 2,0,.9 3,0,.8"]
LM=[]
for i,(n,d) in enumerate(CY): LM.append((n,d,S_,-60,org(n,d,.8)+' '+ped(n,d),"0,0,x",TH1[n] if i else "",""))
for i,(n,d) in enumerate(CY): LM.append((n,d,S_,-3,f8(OR[i%3],d),"0,0,%g"%(d-.3),"",TH2[n]))
for i,(n,d) in enumerate(CM): LM.append((n,d,DE2 if i>1 else PA3,0,f8(OR[i%3],d,.9),pas[i%2],MAJ[n] if i<4 else "",MAJ[n] if i>=4 else ""))
for i,(n,d) in enumerate(CY): LM.append((n,d,DE2,2,f8(OR[(i+1)%3],d)+' '+org(n,d,.55,'q'),pas[i%2] if d==4 else "0,0,1.4 1.5,0,.4","",SOLO_[n]))
LM.append(("E7",4,S_,-60,org("E7",4,.9)+' '+ped("E7",4),"0,0,x","","0 E6 2.8 v"))
for i,(n,d) in enumerate(CY): LM.append((n,d,PA3,2,f8(OR[i%3],d),pas[1] if d==4 else "0,0,1.8","0 A5 %g v"%(d-.15) if n!="E7" else "0 G#5 1.85 v",TH1[n]))
LM.append(("A",8,FN,3,org("A",4,.6,'q').replace('q3.95','q7.5')+' '+ped("Am",7.6,1.2)+' .5f7@0*1.2 .62f7@1*1.1 .74f7@2*1.1 .86f7@3*1.1/0n.1@0*.01',"0,0,3.8 4,0,3","0 A5 1.9|2 B5 1.9|4 C#6 3.4 v","0 E5 3.6 v|4 A4 3.4 v"))
def orgue(s):   # moteur : phraseSon "orgue" (plein jeu), et dans un riff « o » = orgue doux, « q » = plein jeu (idx = rang ou note MIDI, force)
    s=rep(s,'function _keysOut(){\ntry{\n','let _clefsVers=null; const _orguesVers=new Set();\nfunction _orguesCouper(){ const n=audioCtx?audioCtx.currentTime:0; _orguesVers.forEach(g=>{ try{ g.gain.cancelScheduledValues(n); g.gain.setValueAtTime(g.gain.value,n); g.gain.linearRampToValueAtTime(0,n+0.03); }catch(e){} }); _orguesVers.clear(); }   // v1993 : quand on arrête, les tuyaux tenus se taisent\nfunction _orgueVers(bus, gain, midi, t, dur, reg){ const g=audioCtx.createGain(); g.gain.value=gain; g.connect(bus); _orguesVers.add(g); _clefsVers=g; try{ _orgueTuyau(midi, t, dur, reg); } finally{ _clefsVers=null; } setTimeout(()=>{ _orguesVers.delete(g); try{ g.disconnect(); }catch(e){} }, Math.max(0,(t-audioCtx.currentTime)+dur+2)*1000); }\nfunction _keysOut(){\ntry{\nif(_clefsVers) return _clefsVers;\n')
    s=rep(s,'accordeon:["Accordéon","🪗"]};','accordeon:["Accordéon","🪗"], orgue:["Orgue","⛪"]};')
    s=rep(s,'if(_phraseSonGrille==="rudess"){ try{ _rudessNote(','if(_phraseSonGrille==="orgue"){ try{ _orgueVers(_phraseBus(), Math.max(0.05,vel)*5, midi, t, dur, "plein"); return; }catch(e){} }\nif(_phraseSonGrille==="rudess"){ try{ _rudessNote(')
    s=rep(s,'_phraseSonGrille=(gr.phraseSon==="shakuhachi"||gr.phraseSon==="rudess"||','_phraseSonGrille=(gr.phraseSon==="shakuhachi"||gr.phraseSon==="rudess"||gr.phraseSon==="orgue"||')
    s=rep(s,'_phraseCouper();   // v900\n_nuanceReset();   // v917','_phraseCouper();   // v900\n_orguesCouper();   // v1993\n_nuanceReset();   // v917')
    return rep(s,'    if(typ==="v"){   /* clavecin','    if(typ==="o" || typ==="q"){   /* orgue d\'église : o = fonds doux, q = plein jeu */\n      if(_horsFenetre(t0)) return; const m=(idx|0)>=20 ? (idx|0) : _asc[Math.min(_asc.length-1, idx|0)]; _orgueVers(_amBus().piano, fo*(typeof _rythmeVol==="number"?_rythmeVol:1)*(typeof _activeGrid.orgueGain==="number"?_activeGrid.orgueGain:1), m, audioCtx.currentTime+Math.max(0.08,t0), Math.max(0.2,(dur||1)*beatSec), typ==="o"?"fonds":"plein"); return; }\n    if(typ==="v"){   /* clavecin')
if __name__=='__main__':
    s=orgue(lire(sys.argv[1])); p_,c_,t_=ecrire4(LM,VL_,gL_); print(t_,'temps',round(t_*60/72,1),'s')
    a=sys.argv[3].split(','); o='voix:"guitar", nappe:"cordesE", phraseSon:"orgue", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s, orgueGain:%s'%tuple(a)
    G=tete("maq-a","A",72,"metalDemi","A:5","A",o,p_,c_); i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+G+',\n'+s[i:])
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for i,(n,d,gr,nap,r,b,p,q) in enumerate(LM):
        pcs={(O[k]+int(x))%12 for k,x in enumerate(VL_[n].split('-')) if x!='x'}
        for w,z in [('p',z) for z in P(p)]+[('g',z) for z in P(q)]:
            if z[2]>=1.4 and mi(z[1])%12 not in pcs: print(i,n,w,z,'hors accord','FROTTE' if any((mi(z[1])-c)%12 in(1,11) for c in pcs) else '')
        for z in P(p):
            for w in P(q):
                if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,n,z,w)
