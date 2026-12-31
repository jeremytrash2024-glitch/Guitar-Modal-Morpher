# python3 outils/maquettes/megadeth.py <base> <sortie> <opts> — maquette « Megadeth — le Mi martèle, les accords montent » (31/12 ; Jérémy : « deux guitares qui se répondent, comme dans Megadeth »).
# ♩ 160. La basse galope sur le Mi, guitare claire en coups secs dans les trous (modèle Descente phrygienne) ; deux guitares saturées, une brillante à gauche, une plus ronde à droite. Un refrain où le Mi bouge enfin (Do, Ré, Mi m, Sol, Si), un duel qui se resserre. Mélodies à nous.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from baroque import *
from patch1976 import FK,FL
VM={"Em":"0-x-5-4-5-x","F/E":"0-x-7-5-6-x","G/E":"0-x-5-4-3-x","Bb/E":"0-x-8-7-6-x","C":"x-3-5-5-5-x","D":"x-5-7-7-7-x","Em^":"x-7-9-9-8-x","G":"3-x-5-4-3-x","B":"x-2-4-4-4-x"}
gM=lambda n:{"Bb/E":"E:6","C":"E:5","D":"E:5","Em^":"E:5","G":"E:5","B":"E:harmonicMinor:0"}.get(n,"E:2")
RM={"Em":28,"F/E":28,"G/E":28,"Bb/E":28,"C":36,"D":38,"Em^":28,"G":31,"B":35}
SI,TI,GL,GA_,DE,CO,FN="metalSilence","metalTic","metalGalopLeger","metalGalop","metalDemi","metalCoup","metalFin"
def arq(o,d,f=1): return '/'.join(' '.join('%gn%g@%d*%g'%(i,3 if i<2 else 3.9-i,x,round(f*(1.15 if i==0 else .9),2)) for i,x in enumerate(o[4*m:4*m+4])) for m in range(d//4))
def arc(o,f=1): return ' '.join('%gn%g@%d*%g'%(i*.5,min(1.5,3.95-i*.5),x,round(f*(1.15 if i%4==0 else .85),2)) for i,x in enumerate(o))
def ks(i,d=4,f=1.25,D=FK):
    o=[]
    for m in range(d//4 or 1): o.append(' '.join(re.sub(r'\*([\d.]+)',lambda z:'*%g'%round(float(z[1])*f,2),h) for h in D[(i+m)%len(D)].split() if float(re.match(r'[\d.]+',h)[0])<d))
    return '/'.join(o)
G4=["0,0,.42 .5,0,.2 .75,0,.2 1,0,.42 1.5,0,.2 1.75,0,.2 2,0,.42 2.5,0,.2 2.75,0,.2 3,0,.9","0,0,.42 .5,0,.2 .75,0,.2 1,0,.9 2,0,.42 2.5,0,.2 2.75,0,.2 3,12,.42 3.5,0,.42"]
def gal(k,d=4): return ' '.join(' '.join('%g,%s'%(float(y.split(',')[0])+4*m,y.split(',',1)[1]) for y in G4[(k+m)%2].split()) for m in range(d//4)) if d>=4 else "0,0,.42 .5,0,.2 .75,0,.2 1,0,.42 1.5,0,.42"
def bd(n,k=0): q=7 if RM[n]+7<=45 else -5; return [" ".join(x+",.6" for x in y.split()) for y in ("0,0,1.4 1.5,0,.4 2,0,.9 3,%d,.9"%q,"0,0,.9 1.5,0,.4 2,%d,.9 3,0,.4 3.5,%d,.4"%(q,q))][k%2]
MM=[("Em",8,SI,-60,arq([0,1,2,3,0,2,3,1],8),"0,0,x 4,0,x","",""),("F/E",8,SI,0,arq([0,2,1,3,0,1,3,2],8),"0,0,3.8 4,0,3.6","",""),
    ("G/E",8,SI,2,arq([0,1,3,2,0,2,1,3],8),"0,0,3.8 4,0,3.6","","0 D5 3.8 v|4 B4 3.6 v"),("Bb/E",4,TI,2,arq([0,1,2,3],4),"0,0,3.6","0 A#4 3.7 v",""),("F/E",4,TI,2,arq([0,3,2,1],4),"0,0,1.9 2,0,1.8","0 A4 3.7 v","")]
MM+=[("Em",8,GL,-60,"0n.1@0*.01/0n.1@0*.01",gal(0,8),"",""),("Em",8,GA_,0,ks(0,8),gal(0,8),"",""),("F/E",4,GA_,0,ks(2),gal(0),"",""),("G/E",4,GA_,0,ks(3),gal(1),"",""),("Bb/E",4,GA_,2,ks(0),gal(0),"","0 A#5 3.7 v"),("F/E",4,GA_,2,ks(1),gal(1),"0 A5 3.7 v","")]
CQ=[("Em",4,"","0 E5 .9|1 G5 .45|1.5 A5 .45|2 B5 1.9 v"),("F/E",4,"","0 C6 .9|1 B5 .45|1.5 A5 .45|2 F5 1.9 v"),("G/E",4,"0 D6 .9|1 B5 .45|1.5 G5 .45|2 D5 1.9 v",""),("Bb/E",2,"0 A#5 .45|.5 F5 .45|1 D5 .9 v",""),("F/E",2,"0 C5 1.85 v",""),
    ("Em",4,"0 E4 .9|1 G4 .45|1.5 A4 .45|2 B4 1.9 v",""),("F/E",4,"0 C5 .9|1 B4 .45|1.5 A4 .45|2 F4 1.9 v",""),("G/E",4,"","0 G5 .45|.5 B5 .45|1 D6 2.8 v"),("Bb/E",2,"","0 F6 .9|1 D6 .45|1.5 A#5 .45"),("F/E",2,"","0 A5 1.85 v")]
MM+=[(n,d,GA_,0,ks(i,d),gal(i,d),p,g) for i,(n,d,p,g) in enumerate(CQ)]
OC=[[0,2,1,3,2,3,1,2],[0,1,2,3,2,1,2,3],[0,3,2,3,1,3,2,3]]
CN=["C","D","Em^","Em^","C","D","G","B"]
C1=["0 E5 1.4|1.5 D5 .45|2 C5 .9|3 G5 .9","0 F#5 2.4 v|2.5 G5 .45|3 A5 .9","0 B5 3.7 v","","0 C6 1.4|1.5 B5 .45|2 A5 .9|3 G5 .9","0 A5 2.4 v|2.5 B5 .45|3 C6 .9","0 D6 3.7 v","0 B5 1.9 v|2 D#6 1.8 v"]
C2=["0 C5 1.4|1.5 B4 .45|2 G4 .9|3 E5 .9","0 D5 2.4 v|2.5 E5 .45|3 F#5 .9","0 G5 3.7 v","1 E5 .9|2 D5 .9|3 B4 .9","0 G5 1.9|2 F#5 .9|3 E5 .9","0 F#5 2.4 v|2.5 G5 .45|3 A5 .9","0 B5 3.7 v","0 F#5 1.9 v|2 B5 1.8 v"]
C3=["0 G5 1.4|1.5 A5 .45|2 C6 .9|3 E6 .9","0 D6 2.4 v|2.5 E6 .45|3 F#6 .9","0 E6 3.7 v","","0 E6 1.4|1.5 D6 .45|2 C6 .9|3 B5 .9","0 D6 2.9 v|3 E6 .9","0 D6 3.7 v","0 D#6 1.9 v|2 F#6 1.8 v"]
C4=C1[:3]+["1 B5 .9|2 A5 .9|3 G5 .9"]+C1[4:6]+["0 B5 3.7 v","0 F#5 1.9 v|2 B5 1.8 v"]
MM+=[(n,4,DE,4,arc(OC[i%3]),bd(n,i),C2[i],C1[i]) for i,n in enumerate(CN)]
DU=[("Em",J(x4(0,"E5 F5 G5 A5 B5 A5 G5 F5"),"2 E5 1.9 v")),("F/E",J(x4(0,"A5 F5 C5 F5 A5 C6 A5 F5"),"2 C6 1.9 v")),("G/E",J(x4(0,"D6 B5 G5 D5 B4 D5 G5 B5"),"2 D6 1.9 v")),("Bb/E",J(x4(0,"A#5 F5 D5 A#4 D5 F5 A#5 D6"),"2 F5 1.9 v")),
    ("Em",J(x4(0,"E5 B5 G5 E5 C6 G5 E5 B5"),"2 G5 1.9 v")),("F/E",J(x6(0,"A4 C5 F5 A5 C6 F6"),"1 C6 2.9 v")),("G/E",J(x4(0,"G5 A5 B5 C6 D6 C6 B5 A5 G5 A5 B5 D6"),"3 G5 .9 v")),("Bb/E",J(x4(0,"D6 C6 A#5 A5 G5 F5 E5 F5 G5 A5 A#5 C6"),"3 D6 .9 v"))]
MM+=[(n,4,GA_,-60 if i<4 else 0,ks(i+1),gal(i),x if i%2 else "","" if i%2 else x) for i,(n,x) in enumerate(DU)]
D2=[("Em","B5 G5 E5 G5","B5"),("F/E","F5 G5 A5 C6","A5"),("G/E","D6 C6 B5 G5","B5"),("Bb/E","F5 A#5 F5 D5","A#5"),("Em","E6 B5 E6 G5","E6"),("F/E","A5 C6 F6 C6","F6"),("G/E","B5 D6 G5 D6","D6"),("Bb/E","A#5 A5 G5 F5","D5")]
MM+=[(n,2,GA_,0,ks(i,2),gal(i,2),*(("",J(x4(0,x),"1 %s .9 v"%f)) if i%2==0 else (J(x4(0,x),"1 %s .9 v"%f),""))) for i,(n,x,f) in enumerate(D2)]
MM+=[("Em",4,GA_,2,ks(0),gal(0),J(x4(0,"G4 A4 B4 C5 D5 E5 F5 G5"),"2 G5 1.9 v"),J(x4(0,"E5 F5 G5 A5 B5 C6 D6 E6"),"2 B5 1.9 v")),("F/E",4,GA_,2,ks(1),gal(1),"0 A5 1.9 v|2 C6 1.8 v","0 C6 1.9 v|2 F6 1.8 v"),
     ("G/E",4,GA_,2,ks(2),gal(0),J(x4(0,"B5 A5 G5 F5 E5 D5 C5 B4"),"2 B4 1.9 v"),J(x4(0,"D6 C6 B5 A5 G5 F5 E5 D5"),"2 G5 1.9 v")),("Bb/E",4,GA_,2,ks(3),gal(1),"0 A#5 3.7 v","0 D6 3.7 v")]
UT=[(0,0),(.5,0),(.75,0),(1,1),(1.5,0),(2,3),(2.5,6),(3,5),(3.5,1)]
NO=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]; nm=lambda m:NO[m%12]+str(m//12-1)
ud=lambda i:.2 if i in(1,2) else .42
ub=' '.join('%g,%d,%g'%(t,o,ud(i)) for i,(t,o) in enumerate(UT)); uk=' '.join('%gn%g@%d*1.1'%(t,ud(i),52+o) for i,(t,o) in enumerate(UT)); us=lambda b:'|'.join('%g %s %g'%(t,nm(b+o),ud(i)) for i,(t,o) in enumerate(UT))
MM+=[("Em",4,TI,-60,uk,ub,"",""),("Em",4,GL,-60,uk,ub,us(52),""),("Em",4,GA_,-60,uk,ub,us(52),us(64)),("Em",4,CO,-60,"0p.3*.7","0,0,.3","0 E5 .4","0 B5 .4")]
MM+=[(n,4,DE,4,arc(OC[(i+1)%3]),bd(n,i+1),C4[i],C3[i]) for i,n in enumerate(CN)]
MM+=[("Em",4,GA_,2,ks(0),gal(0),"0 E4 .9|1 G4 .45|1.5 A4 .45|2 B4 1.9 v",CQ[0][3]),("F/E",4,GA_,2,ks(1),gal(1),"0 C5 .9|1 B4 .45|1.5 A4 .45|2 F4 1.9 v",CQ[1][3]),("G/E",4,GA_,2,ks(2),gal(0),"0 B5 .9|1 G5 .45|1.5 D5 .45|2 B4 1.9 v","0 D6 .9|1 B5 .45|1.5 G5 .45|2 D5 1.9 v"),("Bb/E",4,GA_,2,ks(3),gal(1),"0 D5 1.9 v|2 F5 1.8 v","0 F5 1.9 v|2 A#5 1.8 v"),
     ("Em",8,FN,0,"0k.2@0*1.3 .5k.2@0*1.2 1k.2@0*1.2 1.5k.2@0*1.2 "+' '.join('%gn6@%d*1.3'%(2+i*.06,i) for i in range(4))+'/0n.1@0*.01',"0,6,.42 .5,5,.42 1,3,.42 1.5,1,.42 2,0,1.9 4,0,3","0 A#4 .45|.5 A4 .45|1 G4 .45|1.5 F4 .45|2 E4 5 v","0 A#5 .45|.5 A5 .45|1 G5 .45|1.5 F5 .45|2 E5 5 v")]
def guitare2(s):   # moteur : phraseSon "guitare", une 2e guitare : la claire enregistrée dans un ampli à peine saturé, sombre, à droite avec les gestes du Solo (vibrato, tirés) ; le Solo passe alors à gauche
    s=rep(s,'orgue:["Orgue","⛪"]};','orgue:["Orgue","⛪"], guitare:["Guitare 2","🎸"]};\nlet _g2Entree=null, _g1Entree=null;\nfunction _g2Chaine(){ const ctx=audioCtx, bus=_phraseBus(); if(_g2Entree && _g2Entree.ctx===ctx && _g2Entree.bus===bus) return _g2Entree.n; const pre=ctx.createGain(), sh=ctx.createWaveShaper(), C=new Float32Array(1025); pre.gain.value=12; for(let i=0;i<1025;i++){ const x=(i-512)/512; C[i]=Math.tanh(3.2*x+0.25*x*x)/Math.tanh(3.2); } sh.curve=C; sh.oversample=_surech; const co=ctx.createDynamicsCompressor(); co.threshold.value=-45; co.knee.value=6; co.ratio.value=14; co.attack.value=0.004; co.release.value=0.12; pre.connect(co); const ap=ctx.createGain(); ap.gain.value=1; co.connect(ap); ap.connect(sh); const F=[["highpass",160,0.7,0],["peaking",800,0.8,3],["lowpass",1700,0.8,0]].map(([ty,f,q,g])=>{ const b=ctx.createBiquadFilter(); b.type=ty; b.frequency.value=f; if(q) b.Q.value=q; if(g) b.gain.value=g; return b; }); sh.connect(F[0]); for(let i=0;i<F.length-1;i++) F[i].connect(F[i+1]); const po=ctx.createGain(); po.gain.value=0.13; F[F.length-1].connect(po); let fin=po; if(ctx.createStereoPanner){ const p=ctx.createStereoPanner(); p.pan.value=0.45; fin.connect(p); fin=p; } fin.connect(bus); _g2Entree={ctx,bus,n:pre}; return pre; }\nfunction _g1Chaine(dest){ const ctx=audioCtx; if(!ctx.createStereoPanner) return dest; if(_g1Entree && _g1Entree.ctx===ctx && _g1Entree.dest===dest) return _g1Entree.n; const e=ctx.createBiquadFilter(), p=ctx.createStereoPanner(); e.type="highshelf"; e.frequency.value=1800; e.gain.value=3; p.pan.value=-0.45; e.connect(p); p.connect(dest); _g1Entree={ctx,dest,n:e}; return e; }')
    s=rep(s,'if(_phraseSonGrille==="orgue"){','if(_phraseSonGrille==="guitare"){ const av=_geste; try{ _geste=_gesteDe(String(geste||"").split(/\\s+/)); if(_guitEchJouer("claire", midi, t, dur*1.02, vel*1.0, _g2Chaine(), 0)) return; }catch(e){} finally{ _geste=av; } }\nif(_phraseSonGrille==="orgue"){')
    s=rep(s,'gr.phraseSon==="orgue"||','gr.phraseSon==="orgue"||gr.phraseSon==="guitare"||')
    a='if(_guitEchJouer((_pedSource==="solo" && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.soloGuitare==="nylon") ? "nylon" : _guitEchPour(elec) /* v1912 */, midi, t, Math.min((duration||0.4)*_tenueGuitare(),_KS_RENDER_SEC), vel, '
    assert s.count(a)==1; i=s.index(a)+len(a); print(s[i:i+200]); k=s.index(')) return;',i); d=s[i:k]
    return s[:i]+'(_pedSource==="solo" && _phraseSonGrille==="guitare" && _activeGrid && _activeGrid.phraseSon==="guitare") ? _g1Chaine('+d+') : '+d+s[k:]
if __name__=='__main__':
    s=guitare2(lire(sys.argv[1])); mi=lambda x:NO.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]
    p_,c_,t_=ecrire4(MM,VM,gM); print(t_,'temps',round(t_*60/160,1),'s'); a=sys.argv[3].split(',')
    o='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"guitare", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(a)
    G=tete("maq-a","A",160,GA_,"E:2","E",o,p_,c_); i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+G+',\n'+s[i:])
    for i,(n,d,gr,nap,r,b,p,q) in enumerate(MM):
        pcs={(O[k]+int(x))%12 for k,x in enumerate(VM[n].split('-')) if x!='x'}
        for w,z in [('g2',z) for z in P(p)]+[('g1',z) for z in P(q)]:
            if z[2]>=1.4 and mi(z[1])%12 not in pcs: print(i,n,w,z,'FROTTE' if any((mi(z[1])-c)%12 in(1,11) for c in pcs) else 'couleur')
        for z in P(p):
            for w in P(q):
                if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.4 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,n,z,w)
