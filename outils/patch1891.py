# python3 outils/patch1891.py [base v1890] — v1891 et v1892 : « La mineur mélodique » et « La majeur mélodique » dans le son de leurs jumelles harmoniques (oui de Jérémy). Les quatre grilles du carré jouent
# la même mélodie, aux mêmes niveaux ; une seule note change d'une grille à l'autre : Fa → Fa# (depuis La mineur harmonique), Sol# → Sol (depuis La majeure harmonique).
import sys,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def lire_g(id):
    a=s.index('{id:"%s"'%id); return a,fin_grille(s,a)
def faire(src,id,v,sc0,sc,change,accords,basses,nom,desc,lecons,com,nouv):
    global s
    a,z=lire_g(src); g=s[a:z]; g=rep(g,src,id); g=g.replace(sc0,sc); g=re.sub(r'lecons:\{[^}]*\}',lecons,g,count=1)
    for x,y in change: g=re.sub(r'"%s(\d)"'%re.escape(x),r'"%s\1"'%y,g)
    for x,y in accords: g=rep(g,x,y)
    L1=re.findall(r'basseLigne:\[\[.*?\]\]',g); L2=re.findall(r'basseLigne2:\[\[.*?\]\]',g); assert len(L1)==len(L2)==4
    for i,(m1,m2) in basses.items():   # {ancien intervalle: nouveau} ou une ligne entière
        def f(l,m): return m if isinstance(m,list) else [[n[0],m.get(n[1],n[1])]+n[2:] for n in json.loads(l[l.index(':')+1:])]
        g=rep(g,'{name:"%s"'%accords_noms(g)[i],'\x00'); k=g.index('\x00'); t=g[k:]; t=t.replace(L1[i],'basseLigne:'+j(f(L1[i],m1)),1).replace(L2[i],'basseLigne2:'+j(f(L2[i],m2)),1); g=g[:k]+t; g=g.replace('\x00','{name:"%s"'%NOMS[i])
    g=re.sub(r'name:"La m[^"]*"','name:"%s"'%nom,g,count=1); g=re.sub(r'desc:"[^"]*"',lambda m:'desc:"%s"'%desc,g,count=1); g=re.sub(r'/\* v\d+ :.*?\*/','/* v%d : %s */'%(v,com),g,count=1)
    b,e=lire_g(id); s=s[:b]+g+s[e:]
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v%d : %s"],   // v%d\n'%(id,v,nouv,v))
NOMS=[]
def accords_noms(g):
    NOMS[:]=re.findall(r'\{name:"([^"]+)",beats',g); return NOMS
# --- v1891. Sur Fa# m7b5 : la basse prend La et Mi (b3, b7), jamais le Do tenu (règle v1796). Sur Mi 7 au 2e tour, elle monte Mi Fa# Sol# La : la gamme mélodique elle-même.
faire("cin-la-mineur-harmonique","cin-la-mineur-melodique",1891,"A:harmonicMinor:0","A:melodicMinor:0",[("F","F#")],
 [('{name:"E7b9/G#",beats:8,voicing:"4-x-3-4-5-x"','{name:"Eadd9/G#",beats:8,voicing:"4-x-4-4-5-x"'),('{name:"Fmaj7",beats:8,voicing:"x-x-3-5-5-5"','{name:"F#m7b5",beats:8,voicing:"x-x-4-5-5-5"')],
 {2:([[0,0,1.5],[1.5,3,.5],[2.5,10,1],[3.5,3,.5],[4,12,1],[5,10,.5],[5.5,3,.5],[6,10,1],[7,0,1]],[[0,0,1],[1,10,.5],[1.5,3,.5],[2.5,0,.5],[3,3,.5],[3.5,10,.5],[4,12,1],[5.5,10,.5],[6,3,1],[7,0,1]]),3:({},{1:2})},
 "La mineur mélodique — le Fa devient Fa#, la seconde augmentée disparaît",
 "Le geste : la main reste entre les cases 4 et 7, et le Mi, case 5 sur la corde de Si, ne bouge jamais. La basse descend La, Sol#, Fa#, Mi, sans plus aucun saut. La mélodie est celle de La mineur harmonique avec Fa# : le frottement a disparu, il reste un mineur clair, presque jazz. Pour improviser : La mineur mélodique partout. Appuie le Fa# sur le Fa# m7b5 : c'est la note qui a changé.",
 "lecons:{melodique:3, immobile:2, basses:2, cadences:1}","la jumelle de cin-la-mineur-harmonique, Fa → Fa#","la mineur mélodique — la même mélodie que La mineur harmonique, le Fa devient Fa# (Cinéma)")
if '--1891' not in sys.argv:
 # --- v1892. Plus de sensible : la basse descend La Sol Fa Mi (l'andalouse) et remonte Mi Fa Sol La, sans demi-ton pour finir.
 faire("cin-la-majeur-harmonique","cin-la-majeur-melodique",1892,"A:harmonicMajor:0","A:melodicMinor:4",[("G#","G")],
  [('{name:"Amaj7",beats:8,voicing:"5-x-6-6-5-x"','{name:"A7",beats:8,voicing:"5-x-5-6-5-x"'),('{name:"E7b9/G#",beats:8,voicing:"4-x-3-4-5-x"','{name:"G13",beats:8,voicing:"3-x-3-4-5-x"'),('{name:"E7",beats:8,voicing:"x-7-6-7-5-x"','{name:"Em7",beats:8,voicing:"x-7-5-7-5-x"')],
  {0:({11:10},{11:10}),1:({3:4,8:9},{3:4,8:9,6:7,-4:-3}),3:({4:3},{4:3})},
  "La majeur mélodique (mixolydien b6) — le Sol# devient Sol, la basse devient andalouse",
  "Le geste : la main reste entre les cases 3 et 7, et le Mi, case 5 sur la corde de Si, ne bouge jamais. La basse descend La, Sol, Fa, Mi, comme la cadence andalouse. La mélodie est celle de La majeure harmonique avec Sol : plus rien ne tire vers le La, on s'y pose. Pour improviser : La mixolydien b6 partout. Joue Do#, Fa, Sol : toute la couleur tient dans ces trois notes.",
  "lecons:{melodique:3, immobile:2, basses:2, modal:1}","la jumelle de cin-la-majeur-harmonique, Sol# → Sol","la majeur mélodique — la même mélodie que La majeure harmonique, le Sol# devient Sol (Cinéma)")
s=rep(s,'>v1890 · 25/12</div>','>v1892 · 25/12</div>' if '--1891' not in sys.argv else '>v1891 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
