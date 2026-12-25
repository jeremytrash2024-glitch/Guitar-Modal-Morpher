# python3 outils/patch1894.py [base v1893] — v1894 : deux nouvelles grilles Rock, jumelles : « Le Ré dans l'ombre » (Ré mixolydien b6) et « Le Ré au soleil » (Ré mixolydien, Sib → Si).
# Choix de Jérémy : idée A (doigtés sur diagrammes), Rock ♩ 100 sur le modèle de « Lumière en La », jumelle en mixolydien. Le Ré, corde de Si case 3, ne bouge pas ; corde de Sol, le doigt fait Do Sib Do Sib (Do Si Do Si).
# Un tour de rythmique seule ; 1er tour : le thème, long puis en croches ; 2e tour : doubles croches, sommet au 3e accord (Ré6 tiré), puis on se pose. Deux glissés par tour.
import sys; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:12, basseDb:-4.5, basseHarmoniques:-12, soloDb:-10, phraseDb:4'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
M={'v':'vib','g':'glissé','t':'tiré','h':'tiré½'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(M[c] for c in a[3])] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
T1=['0 F#5 2 v|2 E5 .5|2.5 D5 .5|3 C5 1|4 D5 3 v','0 D5 1 g|1 G5 .5|1.5 F#5 .5|2 G5 .5|2.5 A5 .5|3 A#5 3 hv',
    '.5 E5 .5|1 G5 1|2 F#5 .5|2.5 E5 .5|3 C5 .5|3.5 D5 .5|4 E5 3 v','0 D5 .5|.5 E5 .5|1 G5 .5|1.5 A5 .5|2 A#5 1 h|3 A5 .5|3.5 G5 .5|4 E5 .5|4.5 C5 .5|5 D5 2.5 gv']
T2=['0 A5 1.5 tv|'+run(1.5,'F#5 E5 D5 E5 F#5 A5')+'|3 C6 1 v|4 A5 .5|4.5 F#5 .5|5 D5 2.5 gv',run(1,'D5 E5 G5 A5')+'|2 A#5 1.5 v|'+run(3.5,'A5 G5 E5 G5 A5 A#5')+'|5 D6 2.5 v',
    run(0,'A4 C5 D5 E5 G5 E5 D5 E5 G5 A5 C6 A5 G5 A5')+'|3.5 C6 .5|4 D6 3 tv',run(1,'A#5 A5 G5 E5 G5 E5 D5 C5')+'|3 A#4 1|4 C5 .5|4.5 D5 3 gv']
B=[([[0,0,1.5],[1.5,0,.5],[2,7,1],[3,10,.5],[3.5,7,.5],[4,0,1.5],[5.5,0,.5],[6,-2,1],[7,-5,.5],[7.5,-8,.5]],
    [[0,0,.5],[.5,0,.5],[1,7,.5],[1.5,0,.5],[2,10,1],[3,7,.5],[3.5,4,.5],[4,0,1],[5,0,.5],[5.5,7,.5],[6,-2,.5],[6.5,-2,.5],[7,-5,.5],[7.5,-8,.5]]),
   ([[0,0,1],[1,0,.5],[1.5,7,.5],[2,9,1],[3,7,.5],[3.5,3,.5],[4,0,1.5],[5.5,0,.5],[6,7,1],[7,0,.5],[7.5,3,.5]],
    [[0,0,1],[1,7,.5],[1.5,9,.5],[2,12,1],[3,9,.5],[3.5,7,.5],[4,3,1],[5,0,.5],[5.5,3,.5],[6,7,.5],[6.5,9,.5],[7,0,.5],[7.5,3,.5]]),
   ([[0,0,.5],[.5,0,.5],[1,7,1],[2,0,1.5],[3.5,10,.5],[4,7,1],[5,5,.5],[5.5,3,.5],[6,0,1],[7,0,.5],[7.5,5,.5]],
    [[0,0,1],[1,7,.5],[1.5,10,.5],[2,12,1],[3,10,.5],[3.5,7,.5],[4,3,.5],[4.5,5,.5],[5,7,1],[6,0,.5],[6.5,-2,.5],[7,0,.5],[7.5,5,.5]]),
   ([[0,0,1.5],[1.5,0,.5],[2,7,1],[3,4,.5],[3.5,7,.5],[4,0,1.5],[5.5,0,.5],[6,-2,1],[7,0,1]],
    [[0,0,1],[1,4,.5],[1.5,7,.5],[2,10,1],[3,7,.5],[3.5,4,.5],[4,0,1],[5,7,.5],[5.5,4,.5],[6,-2,.5],[6.5,-2,.5],[7,0,.5],[7.5,0,.5]])]
def chg(L,m): return [[n[0],m.get(n[1],n[1])]+n[2:] for n in L]
Bs=[B[0],tuple(chg(l,{3:4}) for l in B[1]),B[2],tuple(chg(l,{10:11,-2:-1}) for l in B[3])]   # Sib → Si
def ent(sc): return 'lecons:{immobile:2, melodique:3, voicings:1}, root:"D", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,'%(sc,NIV)
ph=[list(zip('sgsg',map(P,T1))),list(zip('gsgs',map(P,T2)))]
def si(N): return [[n[0],n[1].replace('A#','B'),n[2]]+([n[3].replace('tiré½','tiré')] if len(n)>3 and n[1].startswith('A#') else n[3:]) for n in N]   # la corde se tire d'un ton au lieu d'un demi-ton
phs=[[(q,si(N)) for q,N in t] for t in ph]
O=grille("rock-re-ombre",ent("D:melodicMinor:4")+'   /* v1894 : idée A choisie par Jérémy */',"Le Ré dans l'ombre — Ré mixolydien b6",100,"rock",
 "Le geste : la main reste entre les cases 2 et 5, et le Ré, case 3 sur la corde de Si, est dans les quatre accords. Corde de Sol, un doigt va et vient : Do, Sib, Do, Sib. C'est lui qui fait passer l'ombre. Un tour de rythmique seule, puis le synthé pose le thème et la guitare accélère. Pour improviser : Ré mixolydien b6 partout. Tire le La d'un demi-ton sur Sol m6 : le Sib est la couleur du mode.",
 [("D7","x-5-4-5-3-x","D:melodicMinor:4",8,'',B[0]),("Gm6","3-x-2-3-3-x","D:melodicMinor:4",8,'',B[1]),("Am11","5-x-5-5-3-x","D:melodicMinor:4",8,'',B[2]),("C9","x-3-2-3-3-x","D:melodicMinor:4",8,'',B[3])],ph)
S=grille("rock-re-soleil",ent("D:4")+'   /* v1894 : la jumelle, Sib → Si */',"Le Ré au soleil — Ré mixolydien, le Sib devient Si",100,"rock",
 "Le geste : comme « Le Ré dans l'ombre », mais corde de Sol, le doigt s'arrête une case plus haut : Do, Si, Do, Si. Sol m6 devient Sol 6, Do 9 devient Do maj9, et l'ombre s'en va. Même thème, même basse, une seule note de différence. Pour improviser : Ré mixolydien partout. Tire le La d'un ton entier sur Sol 6 : le Si éclaire tout.",
 [("D7","x-5-4-5-3-x","D:4",8,'',Bs[0]),("G6","3-x-2-4-3-x","D:4",8,'',Bs[1]),("Am11","5-x-5-5-3-x","D:4",8,'',Bs[2]),("Cmaj9","x-3-2-4-3-x","D:4",8,'',Bs[3])],phs)
a=s.index('{id:"rock-timmons-lumiere-la"'); z=fin_grille(s,a); assert s[z]==','
s=s[:z+1]+'\n'+O+',\n'+S+','+s[z+1:]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["rock-re-ombre","v1894 : nouvelle : le Ré dans l\'ombre — Ré mixolydien b6, guitare saturée et synthé lead (Rock)"],   // v1894\n["rock-re-soleil","v1894 : nouvelle : le Ré au soleil — sa jumelle en mixolydien, le Sib devient Si (Rock)"],   // v1894\n')
t='    ["cin-la-ukrainien","cin-la-dorien","Ré# → Ré","Ré → Ré#"],\n'; n=t+'    ["rock-re-ombre","rock-re-soleil","Sib → Si","Si → Sib"],   // v1894\n'
s=rep(s,t,n); f=open('outils/twin1890/tw.js',encoding='utf-8').read()
if 'rock-re-ombre' not in f: open('outils/twin1890/tw.js','w',encoding='utf-8').write(rep(f,t,n))
s=rep(s,'>v1893 · 25/12</div>','>v1894 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
