# python3 outils/patch1965.py [base v1964] — v1965 : « La croche volée » réécrite en Prog (Jérémy, sur les maquettes : « Cette fois les deux sont carrément superbes »).
# Deux thèmes, 99,5 temps, ♩ 116 : un riff boiteux (4 temps, puis 7 croches ; basse et guitare claire à l'unisson), une chanson droite, puis les deux superposés : la chanson perd une croche toutes les deux mesures. 1er tour = la maquette ; 2e : guitare et synthé échangent leurs places ; 3e : ils se répondent mesure par mesure.
# Moteur : une note de riff « n » dont le numéro est ≥ 20 est une note MIDI ; basseLigne3 (3e tour). Rythmes progVole (4/4), progVole7, progLarge, progStop, progVide.
import sys,re; sys.path.insert(0,'outils')
from recette import *
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in (txt.split('|') if txt else []):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def mes(txt):
    o=[]
    for x in txt.split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d+))?(?:\*([\d.]+))?',x).groups(); o.append([float(b),t,float(d),int(i or 0),round(float(f or 1),2)])
    return o
K="E:2"; GAM=(0,2,4,5,7,9,11); RR=dict(E=52,F=53,G=55,A=57,C=48,D=50); BB=dict(E=28,F=29,G=31,A=33,C=36,D=38)
V={"Em7":"x-7-9-7-8-x","Fmaj7":"x-8-10-9-10-x","G":"3-x-5-4-3-x","Am7":"5-x-5-5-5-x","Dm9":"x-5-3-5-5-x","Cmaj7":"x-3-5-4-5-x"}
def deg(m,n):
    while n>0:
        m+=1
        if m%12 in GAM: n-=1
    return m
TA=[0,.5,.75,1.25,1.5,2,2.5,2.75,3.25,3.5]; TB=[0,.5,.75,1.25,1.5,2,2.5,2.75,3]
DA=[[0,7,4,6,7,2,3,4,2,1],[0,7,4,6,7,8,7,6,4,2],[0,7,4,6,7,2,3,4,6,7]]; DB=[[0,7,4,6,7,8,7,6,4],[0,7,4,6,7,4,3,2,1],[0,7,4,6,7,8,7,4,2]]
def riff(l,b,t):
    T,D,L=(TB,DB[t],3.5) if b else (TA,DA[t],4); T2=T+[L]; g=[]; ba=[]
    for i,x in enumerate(T):
        d=round(max(.2,(T2[i+1]-x)*.85),2); o=deg(BB[l],D[i])-BB[l]
        if BB[l]+o>48: o-=12
        g.append([x,"n",d,deg(RR[l],D[i]),1.1 if x==int(x) else .85]); ba.append([x,o,d])
    return g,ba
MUET=[[0,"n",.2,2,.01]]
def ra(n,nap,*T,b=0,seul=0):
    r=[riff(n[0],b,t) for t in range(3)]
    return (n,3.5 if b else 4,"progVide" if seul else "progVole7" if b else "progVole",nap,[MUET]*3 if seul else [x[0] for x in r],[x[1] for x in r],T or (('',''),)*3)
def rc(n,nap,*T,seul=0): return ra(n,nap,*T,b=1,seul=seul)
LA=["0n3@0*1 .5n2@1*.8 1n2@2*.9 1.5n2@3*1 2n1.9@2*.8 2.5n1.4@3*.9 3n.9@1*.75 3.5n.5@2*.85","0n3@0*1 .5n2@2*.8 1n2@3*1 2n1.9@1*.8 2.5n1.4@2*.9 3n.9@3*1","0n3.9@0*1 .5n2@1*.8 .75n2@2*.75 1n2@3*1 2n1.9@2*.8 2.5n1.4@1*.75 3n.9@2*.85 3.5n.5@3*.9"]
def cl(n,ba,f,nap,*T,d=0): return (n,4,"progLarge",nap,[[[z[0],z[1],z[2],z[3],round(z[4]*f,2)] for z in mes(LA[(t+d)%3])] for t in range(3)],[B(x) for x in ba],T)
c1=lambda q,x:(f"0,0,2.4 2.5,{q},.4 3,{x},.9",f"0,0,1.9 2,{q},.9 3,{x},.9",f"0,0,1.4 1.5,0,.4 2,{q},.9 3,{x},.9")
c2=lambda q,x:(f"0,0,1.4 1.5,0,.4 2.5,{q},.4 3,{x},.9",f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{x},.9",f"0,0,1.4 1.5,0,.4 2.5,{q},.4 3,0,.4 3.5,{x},.4")
# la chanson : quatre mesures droites, puis les mêmes en perdant une croche (…7)
S={'A':"0 C5 1|1 E5 1|2 A5 1.9 v",'C':"0 G5 1.5 v|1.5 E5 .5|2 G5 1.9 v",'G':"0 D5 1|1 G5 1|2 B5 1.9 v",'F':"0 C6 1.5 v|1.5 B5 .5|2 A5 1.9 v",
   'A2':"0 C6 1|1 B5 .5|1.5 C6 .5|2 E6 1.9 v",'a2':"0 A5 1|1 G5 .5|1.5 A5 .5|2 C6 1.9 v",'C2':"0 E6 1.5 v|1.5 D6 .5|2 G5 1.9 v",'c2':"0 C6 1.5 v|1.5 B5 .5|2 E5 1.9 v",'G2':"0 B5 1|1 D6 1|2 D6 1.9 v",'g2':"0 G5 1|1 B5 1|2 B5 1.9 v",'D2':"0 C6 1|1 A5 1|2 F5 1.8 v",'d2':"0 A5 1|1 F5 1|2 D5 1.8 v"}
S.update({'C7':S['C'].replace('1.9','1.4'),'F7':S['F'].replace('1.9','1.4'),'C27':S['C2'].replace('1.9','1.4'),'c27':S['c2'].replace('1.9','1.4')})
s_=S.get
# nom, temps, rythme, nappe (dB), guitare ×3, basse ×3, (synthé, guitare) ×3
L=[ra("Em7",-60,seul=1),rc("Em7",-60,seul=1),ra("Em7",-8),rc("Em7",-8),
 ra("Fmaj7",-4,("0 C6 3.8 v",""),("","0 A5 .5|.5 B5 .5|1 C6 2.8 v"),("0 C6 1.8 v","2 E6 .5|2.5 D6 .5|3 C6 .9 v")),
 rc("Fmaj7",-4,("0 B5 1.5 v|1.5 A5 1.8 v",""),("","0 E6 1.5 v|1.5 C6 1.8 v"),("0 A5 1.4 v","1.5 C6 1.8 v")),
 ra("Em7",-4,("0 B5 3.8 v",""),("","0 D6 .5|.5 C6 .5|1 B5 2.8 v"),("0 B5 1.8 v","2 D6 .5|2.5 C6 .5|3 B5 .9 v")),
 rc("Em7",-4,("0 D6 1.5 v|1.5 B5 1.8 v",""),("","0 G5 1.5 v|1.5 B5 1.8 v"),("0 G5 1.4 v","1.5 D6 1.8 v")),
 cl("Am7",c1(7,10),.9,0,(s_('A'),""),("",s_('A')),(s_('A'),"")),
 cl("Cmaj7",c1(-5,-1),.9,0,(s_('C'),""),("",s_('C')),("",s_('C')),d=1),
 cl("G",c1(7,4),.95,0,(s_('G'),""),("",s_('G')),(s_('G'),""),d=2),
 cl("Fmaj7",c1(7,4),.95,0,(s_('F'),""),("","0 C6 1.5 v|1.5 D6 .5|2 C6 1.9 v"),("","0 C6 1.5 v|1.5 D6 .5|2 E6 1.9 v")),
 cl("Am7",c2(7,10),1,2,(s_('A2'),s_('a2')),(s_('a2'),s_('A2')),("0 E6 3.6 v",s_('A')),d=1),
 cl("Cmaj7",c2(-5,-1),1,2,(s_('C2'),s_('c2')),(s_('c2'),s_('C2')),("0 D6 1|1 C6 1|2 B5 1.9 v",s_('C')),d=2),
 cl("G",c2(7,4),1.05,2,(s_('G2'),s_('g2')),(s_('g2'),s_('G2')),("0 B5 1|1 D6 1|2 G6 1.9 v",s_('G'))),
 cl("Dm9",c2(-5,-2),1.05,2,(s_('D2'),s_('d2')),(s_('d2'),s_('D2')),("0 F6 1|1 E6 1|2 C6 1.8 v",s_('d2')),d=1),
 ("Em7",3.5,"progStop",-60,[mes("0p.4*1.1")]*3,[B("0,0,.4")]*3,
  (("","0 E5 .4 F|1 B4 .25|1.25 D5 .25|1.5 E5 .25|1.75 F5 .25|2 G5 .25|2.25 A5 .25|2.5 B5 .25|2.75 D6 .25|3 E6 .5 F"),
   ("0 E6 .4 F|1 E6 .25|1.25 D6 .25|1.5 B5 .25|1.75 A5 .25|2 G5 .25|2.25 F5 .25|2.5 E5 .25|2.75 D5 .25|3 B4 .5 F",""),
   ("2 G5 .25|2.25 A5 .25|2.5 B5 .25|2.75 D6 .25|3 E6 .5 F","0 E5 .4 F|1 B4 .25|1.25 D5 .25|1.5 E5 .25|1.75 F5 .25"))),
 ra("Am7",3,(s_('A'),""),("",s_('A')),(s_('A'),"0 E5 3.6 v")),rc("Cmaj7",3,(s_('C7'),""),("",s_('C7')),(s_('C7'),"0 E5 3.2 v")),ra("G",3,(s_('G'),""),("",s_('G')),(s_('G'),"0 D5 3.6 v")),rc("Fmaj7",3,(s_('F7'),""),("",s_('F7')),(s_('F7'),"0 C5 3.2 v")),
 ra("Am7",3,(s_('A2'),s_('a2')),(s_('a2'),s_('A2')),(s_('A2'),"0 E5 1|1 D5 .5|1.5 E5 .5|2 A5 1.9 v")),
 rc("Cmaj7",3,(s_('C27'),s_('c27')),(s_('c27'),s_('C27')),(s_('C27'),"0 G5 1.5 v|1.5 G5 .5|2 E5 1.4 v")),
 ra("G",3,(s_('G2'),s_('g2')),(s_('g2'),s_('G2')),("0 B5 1|1 D6 1|2 G6 1.9 v","0 G5 1|1 B5 1|2 D6 1.9 v")),
 rc("Fmaj7",3,("0 C6 1 v|1 E6 2.3 v","0 A5 1 v|1 C6 2.3 v"),("0 A5 1 v|1 C6 2.3 v","0 C6 1 v|1 E6 2.3 v"),("0 F6 1 v|1 E6 2.3 v","0 C6 1 v|1 A5 2.3 v")),
 ("Em7",4,"progStop",3,[mes("0p3.8*1.1")]*3,[B("0,0,3.5")]*3,(("0 D6 .5|.5 B5 3.2 v","0 B5 .5|.5 G5 3.2 v"),("0 B5 .5|.5 G5 3.2 v","0 D6 .5|.5 B5 3.2 v"),("0 D6 .5|.5 E6 3.2 v","0 B5 .5|.5 G5 3.2 v")))]
def ecrire(L,K,V):
    """chords et phrases, trois tours"""
    ph=[[],[],[]]; ch=[]; t0=0
    for n,d,gr,nap,g3,b3,T in L:
        for t in range(3): ph[t]+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in P(T[t][0])]
        t0+=d; x=''
        if g3: x=''.join('riff%s:%s,'%(['','2','3'][t],j([g3[t]])) for t in range(3))
        ch.append('{name:"%s",beats:%g,%svoicing:"%s",scale:"%s",%s%s%snappeDb:%d,%s}'%(n,d,'sig:3.5,' if d==3.5 else '',V[n],K,'groove:"%s",'%gr if gr else '',x,''.join('basseLigne%s:%s,'%(['','2','3'][t],j(b3[t])) for t in range(3)),nap,','.join('soloEcrit%s:%s'%(['','2','3'][t],j(P(T[t][1]))) for t in range(3))))
    return ph,ch,t0
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-croche-volee"; ph,ch,t0=ecrire(L,K,V); assert t0==99.5
    OG='''{id:"%s", lecons:{metrique:3, basses:3, modal:2}, root:"E", scale:"%s", fondamentale:"nom", feel:"droit", voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, nappe:"chaudeE", phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, rythmeDb:9, basseDb:-8, basseHarmoniques:-8, soloDb:-8.2, phraseDb:9.5, nappeDb:3, jeuVivant:true,   /* v1965 : réécrite en Prog, deux thèmes */
name:"La croche volée — deux thèmes (4/4 puis 7/8)", tempo:116, groove:"progVole",
desc:"Le geste : le riff, basse et guitare ensemble, sur Mi m7 (case 7) puis Fa maj7, l'index une case plus haut. Compte quatre temps, puis sept croches : la dernière est volée. Au refrain, La m7, Do maj7, Sol, Fa maj7, bien droit. À la fin, les deux ensemble. Pour improviser : Mi phrygien partout (Mi Fa Sol La Si Do Ré). Des notes longues au-dessus du riff, et le Fa qui retombe sur le Mi.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    # elle quitte Metal pour Prog, à côté de la mixolydien b6
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); assert s[k]==','; s=s[:i]+s[k+1:].lstrip('\n')
    i=s.index('{id:"prog-echmel-mixo-b6"'); s=s[:i]+OG+',\n'+s[i:]
    s=rep(s,'\n"%s":6.5,'%ID,'')
    s=rep(s,'\nprogArp7:{label:','''
progVole:{label:"🌀 Prog, la croche volée", kit:"rock", drum:{kick:[[0,1],[.75,.7],[2,.9],[2.75,.7]],snare:[[1,1],[3,1],[3.75,.35]],hihat:[[0,.5],[.5,.35],[1,.5],[1.5,.35],[2,.5],[2.5,.35],[3,.5],[3.5,.35]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1965
progVole7:{label:"🌀 Prog, la croche volée 7/8", hidden:true, kit:"rock", mesure:3.5, drum:{kick:[[0,1],[.75,.7],[2,.9]],snare:[[1,1],[2.75,.5],[3,1]],hihat:[[0,.5],[.5,.35],[1,.5],[1.5,.35],[2,.5],[2.5,.35],[3,.5]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
progLarge:{label:"🌀 Prog large, demi-temps", hidden:true, kit:"rock", drum:{kick:[[0,1],[1.5,.5],[2.5,.6]],snare:[[2,1]],hihat:[[0,.45],[1,.4],[2,.45],[3,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
progStop:{label:"🌀 Prog, un coup", hidden:true, kit:"rock", drum:{kick:[[0,1]],snare:[[0,.7]],hihat:[]}, guitar:{mode:"strum",hits:[[0.02,.4]]}},
progVide:{label:"🌀 Prog, sans batterie", hidden:true, kit:"rock", drum:{kick:[],snare:[],hihat:[]}, guitar:{mode:"strum",hits:[[0,.9]]}},
progArp7:{label:''')
    s=rep(s,'["power","rock rock7 ','["power","progVole progVole7 progLarge progStop progVide rock rock7 '); s=rep(s,'progArp7:"guitar", progArp4:"guitar",','progVole:"guitar", progVole7:"guitar", progLarge:"guitar", progStop:"guitar", progVide:"guitar", progArp7:"guitar", progArp4:"guitar",')
    s=rep(s,'["progArp4","Prog 4/4","arpèges liés"],','["progArp4","Prog 4/4","arpèges liés"],["progVole","Prog pressé","le riff de la croche volée"],')
    # moteur
    s=rep(s,': [_asc[Math.min(_asc.length-1, idx|0)]]).forEach',': [(idx|0)>=20 ? (idx|0) : _asc[Math.min(_asc.length-1, idx|0)]]).forEach')   # v1965
    s=rep(s,'if(chord && Array.isArray(chord.basseLigne2) && chord.basseLigne2.length && o.tour%2===1) chord=','if(chord && Array.isArray(chord.basseLigne3) && chord.basseLigne3.length && o.tour%3===2) chord=Object.assign({},chord,{basseLigne:chord.basseLigne3});   // v1965 : trois lignes, trois tours\nelse if(chord && Array.isArray(chord.basseLigne2) && chord.basseLigne2.length && (chord.basseLigne3 ? o.tour%3===1 : o.tour%2===1)) chord=')
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s,n=re.subn(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s); print('nouveautés retirées :',n)
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1965 : La croche volée réécrite en Prog, un riff boiteux, une chanson droite, puis les deux ensemble"],   // v1965\n'%ID)
    s=rep(s,'>v1964 · 30/12</div>','>v1965 · 30/12</div>')
    open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
