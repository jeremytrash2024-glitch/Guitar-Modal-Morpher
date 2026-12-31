# python3 outils/patch1972.py [base v1971] — v1972 : nouvelle grille Metal « Ceux qui se croisent », Fa# phrygien (Jérémy : « Les deux », et « des fois […] des passages Sweep ou tap »).
# ♩ 88, 79 s par tour, folk et cordes : la main descend, le violon monte ; elle remonte, la guitare descend ; les croisements se resserrent, un coup, le silence, puis ils se croisent une dernière fois et finissent sur la même note, Fa#. 1er tour = la maquette ; 2e : les rôles s'échangent, la guitare monte en balayages ; 3e : elle retombe en balayages, tapping seule dans le silence.
import sys; sys.path.insert(0,'outils')
from patch1971 import *
def st(t,d,f): return ' '.join('%gf%g@%d*%g'%(round(t+k*.02,2),d,k,round(f,3)) for k in range(4))
FO=["0f3.9@0*1.2 .5f3@1*.8 1f2.9@2*.9 2f1.9@3*1 3f.9@2*.7","0f3.9@0*1.1 1f2.9@2*.8 1.5f2.4@3*1 2.5f1.4@1*.7 3f.9@2*.8","0f3@0*1.2 .5f2.4@1*.8 1f2.4@2*.9 1.5f2@3*1 2f1.9@2*.8 2.5f1.4@3*.9 3f.9@1*.7 3.5f.4@2*.8","0f3.9@0*1.2 .1f3.8@1*.9 .2f3.7@2*.9 .3f3.6@3*1.1 2f1.9@2*.8 3f.9@3*.9"]
F2=[st(0,.9,.95)+' '+st(1,.4,.75)+' '+st(1.5,.4,.85),st(0,.4,1)+' '+st(.5,.4,.7)+' '+st(1,.9,.9),st(0,.4,1)+' '+st(.75,.2,.7)+' '+st(1,.4,.9)+' '+st(1.5,.4,.8)]
SI="metalSilence"; PA="metalPas"; DE="metalDemi"; DI="metalDispute"
b0=Bs(*["0,0,x"]*3); bl=Bs("0,0,3.8","0,0,1.8 2,0,1.8","0,0,2.8 3,0,.8"); b3=Bs("0,0,1.2 1.5,0,1.2 3,0,.8","0,0,1.2 1.5,0,.4 2,0,.9 3,0,.8","0,0,.4 .5,0,.8 1.5,0,1.2 3,0,.8"); b2=Bs("0,0,.4 .5,0,.4 1.5,0,.4","0,0,.4 .75,0,.2 1.5,0,.4","0,0,.4 .5,0,.4 1,0,.4 1.5,0,.4")
ORD={0:(0,1,2),1:(1,2,0),2:(2,0,1),3:(3,2,3)}
def c(n,b,r,nap,*T,gr=SI): return (n,4,gr,nap,[[mes(FO[k])] for k in ORD[r]],b,T or (("",""),)*3)
def d(n,r,*T): return (n,2,DI,0,[[mes(F2[(r+t)%3])] for t in range(3)],b2,T)
def e(n,q,r,*T): return (n,8,DE,3,[[mes(FO[(r+t)%3]),mes(FO[(r+t+1)%3])] for t in range(3)],Bs(f"0,0,1.2 1.5,0,.8 2.5,0,1.3 4,0,1.2 5.5,0,.8 6.5,{q},.8",f"0,0,1.2 1.5,0,2.3 4,0,1.2 5.5,0,.4 6,{q},.8 7,0,.8",f"0,0,1.2 1.5,0,.8 2.5,0,.4 3,{q},.8 4,0,1.2 5.5,0,.8 6.5,{q},.8"),T)
def ech(v,g): return (v,g),(g,v)
def m(n,v,r,nap,b=bl,gr=SI,t3=None): return c(n,b,r,nap,(v,""),("",v),t3 or (v,""),gr=gr)
def des(n,g,r,t3=None): return c(n,b3,r,1,("",g),(g,""),t3 or ("",g),gr=DE)
def sw(n): return vite(0,SW[n])+f"|1 {HAUT[n]} .9 v"
def sd(n): x=inv(n).split(); return vite(0,' '.join(x))+f"|1 {x[3]} .9 v"
C=[c("Bm",b0,0,-3),c("A",b0,1,-2),c("G",b0,0,-1,("",""),("0 D5 3.6 v",""),("","0 B4 3.6 v")),c("F#m",b0,1,0,("",""),("0 C#5 3.6 v",""),("","0 A4 3.6 v")),
 m("Bm","1 B4 .5|1.5 C#5 .5|2 D5 1.9 v",2,0),m("A","1 C#5 .5|1.5 D5 .5|2 E5 1.9 v",0,0),m("G","1 D5 .5|1.5 E5 .5|2 G5 1.9 v",2,0),m("F#m","0 F#5 .5|.5 G5 .5|1 A5 2.8 v",1,0),
 m("Bm","0 A5 .5|.5 B5 3.2 v",3,1,b3,PA,("0 A5 .5|.5 B5 3.2 v","1 D5 .5|1.5 F#5 .5|2 D5 1.8 v")),m("A","0 B5 .5|.5 C#6 3.2 v",2,1,b3,PA,("0 B5 .5|.5 C#6 3.2 v","1 E5 .5|1.5 A5 .5|2 E5 1.8 v")),m("G","0 C#6 .5|.5 D6 3.2 v",3,1,b3,PA,("0 C#6 .5|.5 D6 3.2 v","1 G5 .5|1.5 B5 .5|2 G5 1.8 v")),m("F#m","0 D6 .5|.5 E6 2.8 v",0,1,b3,PA,("0 D6 .5|.5 E6 2.8 v","1 A5 .5|1.5 C#6 .5|2 A5 1.8 v")),
 des("F#m","0 C#6 2.8 v|3 B5 .5|3.5 A5 .5",3),des("G","0 B5 2.8 v|3 A5 .5|3.5 G5 .5",2),des("A","0 A5 2.8 v|3 G5 .5|3.5 F#5 .5",3),des("Bm","0 F#5 1|1 E5 .5|1.5 D5 .5|2 B4 1.9 v",2),
 d("Bm",0,("0 B4 .5|.5 D5 .5|1 F#5 .9 v",""),("",sw("Bm")),("0 B4 .5|.5 D5 .5|1 F#5 .9 v","")),d("A",1,("0 C#5 .5|.5 E5 .5|1 A5 .9 v",""),("",sw("A")),("0 C#5 .5|.5 E5 .5|1 A5 .9 v","")),d("G",0,("0 D5 .5|.5 G5 .5|1 B5 .9 v",""),("",sw("G")),("0 D5 .5|.5 G5 .5|1 B5 .9 v","")),d("F#m",1,("0 F#5 .5|.5 A5 .5|1 C#6 .9 v",""),("",sw("F#m")),("0 F#5 .5|.5 A5 .5|1 C#6 .9 v","")),
 d("F#m",0,("","0 C#6 .5|.5 A5 .5|1 F#5 .9 v"),("0 C#6 .5|.5 A5 .5|1 F#5 .9 v",""),("",sd("F#m"))),d("G",1,("","0 B5 .5|.5 G5 .5|1 D5 .9 v"),("0 B5 .5|.5 G5 .5|1 D5 .9 v",""),("",sd("G"))),d("A",0,("","0 A5 .5|.5 E5 .5|1 C#5 .9 v"),("0 A5 .5|.5 E5 .5|1 C#5 .9 v",""),("",sd("A"))),d("Bm",1,("","0 F#5 .5|.5 D5 .5|1 B4 .9 v"),("0 F#5 .5|.5 D5 .5|1 B4 .9 v",""),("",sd("Bm"))),
 ("Em",4,"metalCoup",-60,[[mes(st(0,1.4,1.2))]]*3,Bs(*["0,0,.4"]*3),(("",""),("",vite(3,SW["Em"])),("",tape(1,"B5 E5 G5",4)+'|'+tape(3,"D6 G5 B5",2)))),
 e("D",-5,2,*ech("0 A4 1|1 D5 1|2 F#5 5.5 v","0 D6 1|1 C#6 1|2 A5 5.5 v"),("0 A4 1|1 D5 1|2 F#5 5.5 v","0 D6 1|1 C#6 1|2 A5 5.5 v")),e("A",7,0,*ech("0 F#5 1|1 G5 1|2 A5 5.5 v","0 A5 1|1 F#5 1|2 E5 5.5 v"),("0 F#5 1|1 G5 1|2 A5 5.5 v","0 A5 1|1 F#5 1|2 E5 5.5 v")),
 e("G",7,1,*ech("0 A5 1|1 C#6 1|2 D6 5.5 v","0 E5 1|1 C#5 1|2 B4 5.5 v"),("0 A5 1|1 C#6 1|2 D6 5.5 v",tape(0,TP["G"],4)+"|2 B4 5.5 v")),
 ("F#m",8,"metalFin",3,[[mes(FO[3]),mes("1f2.8@2*.6 2f1.8@3*.7")]]*3,Bs(*["0,0,3.8 4,0,3.6"]*3),(*ech("0 C#6 1|1 A5 1|2 F#5 5.5 v","0 C#5 1|1 E5 1|2 F#5 5.5 v"),("0 C#6 1|1 A5 1|2 F#5 5.5 v",vite(0,SW["F#m"])+"|1 E5 1|2 F#5 5.5 v")))]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-ceux-qui-se-croisent"; ph,ch,t0=ecrire2(C,K,V); assert t0==116,t0; assert '"%s"'%ID not in s
    OG='''{id:"%s", lecons:{modal:3, basses:2}, root:"F#", scale:"%s", fondamentale:"nom", feel:"droit", voix:"guitar", echo:true, nappeAccord:true, nappe:"cordesE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, rythmeDb:19.5, basseDb:-2, basseHarmoniques:-12, soloDb:-6.5, phraseDb:8.5, nappeDb:3, jeuVivant:true,   /* v1972 */
name:"Ceux qui se croisent — Fa# phrygien", tempo:88, groove:"metalDemi",
desc:"Le geste : la main descend cases 7, 5, 3, 2 (Si m, La, Sol, Fa# m), puis remonte par le même chemin. Quand elle descend, le violon monte ; quand elle remonte, la guitare descend. À la fin, tous les deux sur le même Fa#. Pour improviser : Fa# phrygien partout (Fa# Sol La Si Do# Ré Mi). Va toujours à l'inverse de ta main gauche : elle descend, tu montes.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    i=s.index('{id:"metal-heavy-phrygien"'); k=fin_grille(s,i); assert s[k]==','; s=s[:k+1]+'\n'+OG+s[k:]
    s=rep(s,'\nmetalGalop:{label:','''
metalDemi:{label:"🤘 Metal large, demi-temps", kit:"metal", drum:{kick:[[0,1],[1.5,.7],[3,.5]],snare:[[2,1]],hihat:[[0,.42],[1,.32],[2,.42],[3,.32]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1972
metalPas:{label:"🤘 Metal, au pas", hidden:true, kit:"metal", drum:{kick:[[0,.8],[2,.6]],snare:[],hihat:[[1,.35],[3,.35]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalGalop:{label:''')
    s=rep(s,'metalSilence metalGalop ','metalSilence metalDemi metalPas metalGalop '); s=rep(s,'metalGalop:"guitar", ','metalGalop:"guitar", metalDemi:"guitar", metalPas:"guitar", ')
    s=rep(s,'["metalGalop","Heavy","galop qui respire"],','["metalGalop","Heavy","galop qui respire"],["metalDemi","Metal large","demi-temps"],')
    s=nouveaute(s,ID,"v1972 : nouvelle grille, Ceux qui se croisent — Fa# phrygien, violon et guitare en sens contraire, balayages et tapping (Metal)",1972)
    s=rep(s,'>v1971 · 31/12</div>','>v1972 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
