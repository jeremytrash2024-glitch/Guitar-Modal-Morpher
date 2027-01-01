# python3 outils/patch2014.py [base v2013] — v2014 : « Une seule fois, le Ré# » (fus-mi-mixob6-harmonique) réécrite en UNE ambiance (Jérémy : « il faut quelques ajustements » ; ce qui gêne : « Deux ambiances très différentes en boucles »).
# Avant : demi-temps, puis cycle de 3, puis ghost notes, en 21 s, sax et Solo ensemble. Maintenant : funkFusion du début à la fin, nylon à coups nets, la basse qui groove (Stern), sax et guitare claire qui se répondent, places échangées au 2e tour.
# Accords et doigtés gardés ; Si 7♭9 passe de 2 à 4 temps et Mi maj7 de 6 à 8 (tout tombe sur une mesure). Le fil : Si Do Ré (en l'air) à chaque entrée, et une seule fois Si Do Ré# Mi, à la mélodie et à la basse.
# Liste « À écouter » : les cinq validées sortent (La tierce qui mord, les deux Greg Howe, La dominante sombre, Le mineur à tiroirs).
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
ID="fus-mi-mixob6-harmonique"; NIV='rythmeDb:12, basseDbSynth:12.6, basseSortieDb:2, soloDb:8, phraseDb:7'
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def RR(a,b): d=lambda m:json.dumps(m,separators=(',',':')); return 'riff:%s, riff2:%s, '%(d(a),d(b))
M,H="E:melodicMinor:4","E:harmonicMajor:0"
n1=[[0,"p",.22],[.75,"h",.18],[1.5,"h",1.1],[3,"h",.18],[3.5,"h",.18]]; n2=[[.5,"h",.18],[1,"h",.18],[1.75,"h",.18],[2.5,"h",.9]]; n3=[[0,"p",.22],[1,"h",.18],[1.75,"h",1.1],[3.25,"h",.18]]
n4=[[0,"p",.9],[1.5,"h",.18],[2.25,"h",.18],[3,"h",.18],[3.75,"h",.18]]; n5=[[.75,"h",.18],[1.5,"h",.18],[2,"h",1.1],[3.5,"h",.18]]
d1=[[0,"p",.22],[.75,"h",.7]]; d2=[[.5,"h",.18],[1,"h",.18],[1.5,"h",.35]]
def l1(r,q,a): return B(f"0,{r},1.2 1.75,{r},.25 2.5,{q},.8 3.5,{a},.4")
def l2(r,q,x,a): return B(f"0,{r},.7 .75,{r},.25 1.75,{r},.25 2.5,{q},.4 3,{x},.4 3.5,{a},.4")
def m1(r,a): return B(f"0,{r},.9 1.5,{a},.4")
def m2(r,q,a): return B(f"0,{r},.6 .75,{q},.25 1.5,{a},.4")
E8a=B("0,12,1.2 1.75,12,.25 2.5,7,.9 4,12,1.2 5.75,12,.25 6.5,7,.4"); E8b=B("0,12,.7 .75,12,.25 1.75,12,.25 2.5,7,.4 3.25,4,.4 4,12,.7 4.75,12,.25 5.75,7,.25 6.5,4,.4 7.5,7,.4")
A=[("E7","x-7-9-7-9-x",4,M,l1(12,7,12),l2(12,7,10,12),[n1],[n3],[('s','.5 B4 .5|1 C5 .5|1.5 D5 2.3 v')],[('g','0 E5 .5|.5 D5 .5|1 B4 .5|1.5 D5 2.3 v')]),
   ("D6","x-5-7-4-7-x",4,M,l1(0,-5,-3),l2(0,-5,0,-3),[n2],[n5],[('s','0 A4 .5|.5 B4 .5|1 A4 .5|1.5 F#4 2.2 v')],[('g','0 D5 .5|.5 F#5 .5|1 A5 .5|1.5 B5 2.2 v')]),
   ("Am(maj7)","5-x-6-5-5-x",4,M,l1(0,7,3),l2(0,7,0,3),[n3],[n1],[('g','.5 B4 .5|1 C5 .5|1.5 E5 1 v|2.5 D5 .5|3 C5 .9')],[('s','0 C5 .5|.5 E5 .5|1 G#5 2.6 v')]),
   ("Bm7","7-x-7-7-7-x",4,M,l1(0,7,0),l2(0,7,3,0),[n2],[n4],[('g','0 B4 .5|.5 C5 .5|1 D5 2.6 v')],[('s','.5 A5 .5|1 F#5 .5|1.5 D5 2.2 v')]),
   ("Cmaj7#5","8-x-9-9-9-x",4,M,l1(0,4,4),l2(0,4,0,4),[n1],[n3],[('s','.5 B4 .5|1 C5 .5|1.5 G#5 1.3 v|3 E5 .9')],[('g','0 E5 .5|.5 G#5 .5|1 B5 .5|1.5 C6 2.2 v')]),
   ("F#m7b5","x-x-4-5-5-5",4,M,l1(12,15,10),l2(12,15,12,10),[n5],[n2],[('s','0 F#5 .5|.5 E5 .5|1 C5 2.5 v')],[('g','0 B5 .5|.5 A5 .5|1 F#5 1.4 v|2.5 E5 .5|3 C5 .9')]),
   ("D#dim7","x-6-7-5-7-x",2,H,m1(0,-3),m2(0,3,-3),[d1],[d2],[('g','0 C5 .5|.5 D#5 1.2')],[('s','0 F#5 .5|.5 D#5 1.2')]),
   ("Bm7","7-x-7-7-7-x",2,M,m1(0,-2),m2(0,3,-2),[d2],[d1],[('g','0 D5 1.7 v')],[('s','0 D5 .5|.5 B4 1.2 v')]),
   ("B7b9","7-x-10-8-10-x",4,H,l1(0,-2,4),l2(0,-2,0,4),[n4],[n1],[('s','.5 B4 .5|1 C5 .5|1.5 D#5 2.4 v')],[('g','0 A5 .5|.5 B5 .5|1 C6 .5|1.5 D#6 2.4 v')]),
   ("Emaj7","x-7-9-8-9-x",8,H,E8a,E8b,[n3,n2],[n4,n5],[('s','0 E5 3.5 v'),('g','4.5 B4 .5|5 G#5 .5|5.5 E5 2 v')],[('g','0 E6 3.5 v'),('s','4 G#5 .5|4.5 F#5 .5|5 E5 .5|5.5 B4 2 v')])]
def texte():
    ph=[[],[]]; ch=[]; t=0
    for n,v,d,K,b1,b2,r1,r2,x1,x2 in A:
        so=[[],[]]
        for k,X in enumerate((x1,x2)):
            for q,tx in X:
                for z in P(tx):
                    if q=='s': ph[k].append([z[1],round(t+z[0],3)]+z[2:])
                    else: so[k].append(z)
        ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%sbasseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(n,d,v,K,RR(r1,r2),j(b1),j(b2),j(so[0]),j(so[1]))); t+=d
    assert t==40
    return '''{id:"%s", lecons:{immobile:3, modal:3}, root:"E", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, basseLue:true, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, soloTour1Muet:false, basseSon:"hofner", %s,   /* v2014 : réécrite */
name:"Une seule fois, le Ré# — mixolydien b6 → majeur harmonique", tempo:100, groove:"funkFusion",
desc:"Le geste : Mi 7 et Mi maj7 sont le même accord, un seul doigt bouge, corde de Sol, case 7 puis case 8 : Ré, puis Ré#. Toute la grille retient ce Ré#. La mélodie dit Si, Do, Ré et reste en l'air ; une seule fois, elle dit Si, Do, Ré#, Mi. Pour improviser : Mi mixolydien b6 (Mi Fa# Sol# La Si Do Ré), et Ré# à la place du Ré sur Ré# dim7, Si 7b9 et Mi maj7.",
phrase:%s,
phrase2:%s,
chords:[%s]}'''%(ID,M,NIV,j(ph[0]),j(ph[1]),',\n'.join(ch))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); i=s.index('{id:"%s"'%ID); OG=texte(); s=s[:i]+OG.replace(' soloTour1Muet:false,','')+s[fin_grille(s,i):]
    s,n=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',n); s,n=re.subn(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s)
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v2014 : Une seule fois, le Ré# — réécrite en une seule ambiance (Fusion)"],   // v2014\n'%ID)
    a=s.index('const REFAITES="')+16; b=s.index('"',a); V="fk-tierce-qui-mord fus-howe-vamp-lam fus-howe-majeur-mineur-mi fus-carlton-dominante-sombre fus-mineur-tiroirs-la".split(); L=[x for x in s[a:b].split() if x not in V and x!=ID]; s=s[:a]+' '.join([ID]+L)+s[b:]; print('À écouter :',len(L)+1)
    s=rep(s,'>v2013 · 01/01</div>','>v2014 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
