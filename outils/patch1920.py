# python3 outils/patch1920.py [base v1919] — v1920 : trois grilles Manouche en La dorien #4, comme les maquettes (Jérémy : « les trois remontent le niveau du style Manouche : les trois comme les démos »).
# A « La dorien #4 — un doigt pleure » (man-echharm-dorien-4 réécrite, violon) ; B « Le diminué grimpe » (man-diminue-grimpe, clarinette) ; C « La valse de la roulotte » (man-valse-roulotte, accordéon).
# Trois instruments enregistrés pour la Phrase : phraseSon "violon", "clarinette", "accordeon" (outils/instruments1920.json, FluidR3 GM, même banque et même mécanique que le sax).
# 1er tour : la pompe seule ; 2e : la mélodie de la maquette ; 3e : places échangées, nouvelle mélodie, basse en marche.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
def M(t,d=.9): return [[i,int(x),d] for i,x in enumerate(t.split(','))]   # basse en marche, une note par temps
S="A:harmonicMinor:3"
TETE='root:"A", scale:"%s", fondamentale:"nom", intro:1, voix:"guitar", nappeAccord:true, phraseAuto:true, soloAuto:true, soloAigu:true, basseSon:"uprightReel", basseHarmoniques:-12,'%S
# ---- A : swing, violon
A=[("Am6","5-x-4-5-5-x","0,0,.9 2,7,.9","0,3,7,9",
    "0 E5 1.5 v|1.5 D#5 .5|2 E5 .5|2.5 A5 1.5 v","0 A4 .5|.5 C5 .5|1 E5 .5|1.5 F#5 .5|2 E5 1.5 v|3.5 C5 .5"),
   ("Adim7","5-x-4-5-4-x","0,0,.9 2,6,.9","0,3,6,3",
    "0 D#5 2.5 v|2.5 C5 .5|3 A4 .5|3.5 C5 .5","0 D#5 .5|.5 E5 .5|1 D#5 1 v|2 C5 .5|2.5 A4 .5|3 F#4 .5|3.5 A4 .5"),
   ("Am6","5-x-4-5-5-x","0,0,.9 2,7,.9 3,9,.8","0,7,9,3",
    "0 E5 .5|.5 F#5 .5|1 A5 1|2 C6 1.5 v|3.5 B5 .5","0 C5 1|1 B4 .5|1.5 C5 .5|2 E5 .5|2.5 A5 1.5 v"),
   ("Adim7","5-x-4-5-4-x","0,0,.9 2,6,.9 3,2,.8","0,6,3,2",
    "0 A5 .5|.5 F#5 .5|1 D#5 3 v","0 F#5 .5|.5 A5 .5|1 C6 1 v|2 A5 .5|2.5 F#5 .5|3 D#5 1"),
   ("Cmaj7","8-x-9-9-8-x","0,0,.9 2,7,.9","0,4,7,4",
    "0 E5 .5|.5 G5 .5|1 B5 1.5 v|2.5 A5 .5|3 G5 .5|3.5 E5 .5","0 G5 1|1 E5 .5|1.5 G5 .5|2 C6 .5|2.5 B5 1.5 v"),
   ("C6","8-x-7-9-8-x","0,0,.9 2,4,.9 3,0,.8","0,4,9,0",
    "0 G5 1|1 E5 .5|1.5 C5 .5|2 A4 .5|2.5 C5 .5|3 E5 1","0 A5 1.5 v|1.5 G5 .5|2 E5 1|3 G5 .5|3.5 A5 .5"),
   ("B7","7-x-7-8-7-x","0,0,.9 2,7,.9","0,4,7,10",
    "0 D#5 1|1 F#5 .5|1.5 A5 .5|2 B5 1.5 v|3.5 A5 .5","0 B5 .5|.5 C6 .5|1 B5 .5|1.5 A5 .5|2 D#6 2 v"),
   ("B7b9","7-x-7-8-7-8","0,0,.9 1,4,.9 2,7,.9 3,10,.9","0,10,7,1",
    "0 C6 1|1 B5 .5|1.5 A5 .5|2 F#5 .5|2.5 D#5 .5|3 B4 .5|3.5 D#5 .5","0 C6 1.5 v|1.5 B5 .5|2 A5 .5|2.5 F#5 .5|3 D#5 1")]
# ---- B : vif, clarinette
Bb=[("Am6","5-x-4-5-5-x","0,0,.9 2,7,.9 4,0,.9 6,7,.9","0,3,7,9,12,9,7,3",
    "0 A4 .5|.5 C5 .5|1 E5 .5|1.5 F#5 .5|2 A5 1.5 v|3.5 F#5 .5|4 E5 .5|4.5 C5 .5|5 A4 .5|5.5 C5 .5|6 E5 2 v","0 E5 1|1 F#5 .5|1.5 E5 .5|2 C5 1|3 A4 1|4 C5 .5|4.5 E5 .5|5 A5 .5|5.5 C6 .5|6 A5 2 v"),
   ("Adim7","5-x-4-5-4-x","0,0,.9 2,6,.9 3,2,.8","0,3,6,2",
    "0 D#5 .5|.5 F#5 .5|1 A5 .5|1.5 F#5 .5|2 D#5 1|3 C5 .5|3.5 D#5 .5","0 F#5 .5|.5 D#5 .5|1 C5 .5|1.5 A4 .5|2 D#5 1.5 v|3.5 F#5 .5"),
   ("Cdim7","8-x-7-8-7-x","0,0,.9 2,6,.9 3,4,.8","0,6,9,4",
    "0 F#5 .5|.5 A5 .5|1 C6 .5|1.5 A5 .5|2 F#5 1|3 D#5 .5|3.5 F#5 .5","0 A5 .5|.5 F#5 .5|1 D#5 .5|1.5 C5 .5|2 F#5 1.5 v|3.5 A5 .5"),
   ("D#dim7","11-x-10-11-10-x","0,0,.9 2,6,.9 3,0,.8","0,3,6,0",
    "0 A5 .5|.5 C6 .5|1 D#6 .5|1.5 C6 .5|2 A5 1|3 F#5 .5|3.5 A5 .5","0 C6 .5|.5 A5 .5|1 F#5 .5|1.5 D#5 .5|2 A5 1.5 v|3.5 C6 .5"),
   ("Am6/E","12-x-10-11-10-x","0,0,.9 2,5,.9 3,7,.8","0,5,8,7",
    "0 C6 .5|.5 D#6 .5|1 E6 3 v","0 D#6 .5|.5 C6 .5|1 A5 .5|1.5 F#5 .5|2 E5 2 v"),
   ("Cmaj7","8-x-9-9-8-x","0,0,.9 2,7,.9 3,0,.8","0,4,7,0",
    "0 G5 .5|.5 E5 .5|1 C5 .5|1.5 E5 .5|2 B4 1|3 C5 .5|3.5 E5 .5","0 E5 .5|.5 G5 .5|1 B5 1 v|2 C6 .5|2.5 B5 .5|3 G5 1"),
   ("B7","7-x-7-8-7-x","0,0,.9 2,7,.9 3,10,.9","0,7,4,1",
    "0 D#5 .5|.5 F#5 .5|1 A5 .5|1.5 C6 .5|2 B5 1|3 F#5 .5|3.5 D#5 .5","0 A5 .5|.5 B5 .5|1 D#6 .5|1.5 F#6 1.5 v|3 D#6 .5|3.5 B5 .5")]
# ---- C : valse, accordéon
C=[("Am6","5-x-4-5-5-x","0,0,1.6 3,7,1.6","0,7,3,0,7,9",
    "0 E5 2 v|2 F#5 1|3 A5 2 v|5 E5 1","0 A4 1|1 C5 1|2 E5 1|3 F#5 2 v|5 E5 1"),
   ("B7/A","5-x-4-4-4-x","0,0,1.6 3,6,1.6","0,6,9,0,2,0",
    "0 D#5 2 v|2 E5 1|3 F#5 1|4 D#5 1|5 B4 1","0 D#5 1|1 F#5 1|2 A5 1|3 B5 2 v|5 A5 1"),
   ("Em/G","3-x-5-4-5-x","0,0,1.6 3,4,1.6 5,0,.8","0,4,9,0,4,0",
    "0 G5 2 v|2 F#5 1|3 E5 3 v","0 G5 1|1 B5 1|2 G5 1|3 E5 2 v|5 D#5 1"),
   ("F#m7b5","2-x-2-2-1-x","0,0,1.6 3,3,1.6 5,5,.8","0,3,6,0,6,5",
    "0 C6 1|1 A5 1|2 F#5 1|3 E5 2 v|5 C5 1","0 E5 1|1 C5 1|2 A4 1|3 C5 2 v|5 E5 1"),
   ("Cmaj7","x-3-5-4-5-x","0,0,1.6 3,7,1.6 5,0,.8","0,4,7,0,7,0",
    "0 E5 1|1 G5 1|2 B5 1|3 G5 1|4 E5 1|5 C5 1","0 G5 2 v|2 C6 1|3 B5 2 v|5 G5 1"),
   ("B7b9","x-2-1-2-1-x","0,0,1.6 3,4,1 4,7,1 5,10,.8","0,4,7,10,7,1",
    "0 D#5 1|1 F#5 1|2 A5 1|3 C6 1.5 v|4.5 B5 .5|5 A5 1","0 A5 1|1 B5 1|2 C6 1|3 D#6 2 v|5 B5 1"),
   ("Am6","5-x-4-5-5-x","0,0,1.6 3,7,1.6","0,3,7,12,9,7",
    "0 C6 2 v|2 B5 1|3 A5 2 v|5 F#5 1","0 E5 .5|.5 F#5 .5|1 E5 1|2 C5 1|3 A4 2 v|5 C5 1"),
   ("Adim7","5-x-4-5-4-x","0,0,1.6 3,6,1 4,9,1 5,6,.8","0,6,3,0,6,9",
    "0 D#5 3 v|3 F#5 1|4 D#5 1|5 C5 1","0 F#5 1|1 A5 1|2 C6 1|3 A5 1|4 F#5 1|5 D#5 1")]
def faire(id,ent,nom,tempo,groove,desc,L,durees,o1):
    o2=''.join('g' if q=='s' else 's' for q in o1)
    return grille(id,ent+' '+TETE,nom,tempo,groove,desc,[(n,v,S,d,'',(B(b1),M(b2))) for (n,v,b1,b2,_,_),d in zip(L,durees)],[[(q,P(x[4])) for q,x in zip(o1,L)],[(q,P(x[5])) for q,x in zip(o2,L)]])
GA=faire("man-echharm-dorien-4",'lecons:{harmonique:3, diminue:1, modal:2, voicings:1}, feel:"shuffle", phraseSon:"violon", rythmeDb:16.5, basseDb:6, soloDb:9.5, phraseDb:11.8,   /* v1920 : réécrite, mesurés */',
 "La dorien #4 — un doigt pleure (Échelle harmonique 3/7)",126,"pompeGrace",
 "Le geste : un seul doigt à la fois. La m6 → La dim7, celui de la corde de Si recule d'une case ; Do maj7 → Do 6, celui de la corde de Ré ; Si 7 → Si 7♭9, le petit doigt s'ajoute en haut. Pour improviser : La dorien #4 partout (La Si Do Ré# Mi Fa# Sol). Sur La m6, tiens le Mi ; quand le doigt recule, laisse-le tomber sur le Ré#.",
 A,[4]*8,'ssssgggg')
GB=faire("man-diminue-grimpe",'lecons:{diminue:3, harmonique:3, voicings:1}, feel:"shuffle", phraseSon:"clarinette", rythmeDb:15.5, basseDb:4.5, soloDb:9, phraseDb:4,   /* v1920 : nouvelle, mesurés */',
 "Le diminué grimpe — La dorien #4, vif",168,"pompeVive",
 "Le geste : la forme du diminué monte de trois cases en trois cases, 5, 8, 11. Tout en haut, la basse seule avance d'une case et c'est encore La m6. Pour improviser : La dorien #4 partout (La Si Do Ré# Mi Fa# Sol). Sur les diminués, monte La Do Ré# Fa# avec la main, et pose-toi sur le Mi tout en haut.",
 Bb,[8,4,4,4,4,4,4],'sssssgg')
GC=faire("man-valse-roulotte",'lecons:{harmonique:3, basses:2, diminue:1, voicings:1}, sig:3, feel:"droit", phraseSon:"accordeon", rythmeDb:15, basseDb:5.5, soloDb:10, phraseDb:9.5,   /* v1920 : nouvelle, mesurés */',
 "La valse de la roulotte — La dorien #4",180,"pompeValse",
 "Le geste : boum, tchik, tchik. La basse descend La, Sol, Fa#, puis remonte par Do et Si. De La m6 à Si 7/La, deux doigts descendent ensemble d'une case. Pour improviser : La dorien #4 partout (La Si Do Ré# Mi Fa# Sol). Une note par temps suffit ; sur Si 7♭9, vise le Do et laisse-le tomber sur le Si.",
 C,[6]*8,'ssssggss')
i=s.index('{id:"man-echharm-dorien-4"'); s=s[:i]+GA+',\n'+GB+',\n'+GC+s[fin_grille(s,i):]
# les grooves : la pompe nette des maquettes
s=rep(s,'valse: {label:"🪗 Valse musette"','''pompeGrace:{label:"🎻 Pompe, coup de grâce", kit:"jazz",   // v1920
drum:{kick:[[0,.3],[2,.26]],snare:[[1,.3],[3,.3]],hihat:[]},
guitar:{mode:"pompe",pompe:{net:true,boum:0.62,tchik:0.05,grace:true},hits:[[0,"boum"],[1,"tchik"],[2,"boum"],[3,"tchik"]]}},
pompeVive:{label:"🎻 Pompe vive", kit:"jazz",   // v1920
drum:{kick:[[0,.35],[2,.3]],snare:[[1,.34],[3,.34]],hihat:[]},
guitar:{mode:"pompe",pompe:{net:true,boum:0.50,tchik:0.045,grace:false},hits:[[0,"boum"],[1,"tchik"],[2,"boum"],[3,"tchik"]]}},
pompeValse:{label:"🎻 Valse manouche", kit:"jazz", mesure:3,   // v1920
drum:{kick:[[0,.4]],snare:[[1,.22],[2,.26]],hihat:[]},
guitar:{mode:"pompe",pompe:{net:true,boum:0.80,tchik:0.055,grace:false},hits:[[0,"boum"],[1,"tchik"],[2,"tchik"]]}},
valse: {label:"🪗 Valse musette"''')
s=rep(s,'pompeModerne:"guitar",','pompeModerne:"guitar", pompeGrace:"guitar", pompeVive:"guitar", pompeValse:"guitar",')
s=rep(s,'["pompeModerne","Pompe","moderne"],','["pompeModerne","Pompe","moderne"],["pompeGrace","Pompe","coup de grâce"],["pompeVive","Pompe","vive"],["pompeValse","Valse manouche",""],')
s=rep(s,'if(gr.groove==="pompe" || (_currentFamily && _currentFamily.groove==="pompe")){','if((gr.groove||(_currentFamily && _currentFamily.groove))==="pompe"){   // v1920 : les pompes nettes ont leur propre réglage')
# les trois instruments
I=json.load(open('outils/instruments1920.json')); T={'SOUF_ECH_VIOLON':'Violon : FluidR3 GM (CC BY 3.0), une note tous les trois demi-tons de Do#4 à Sol6','SOUF_ECH_CLARINETTE':'Clarinette : FluidR3 GM (CC BY 3.0), une note tous les trois demi-tons de La#3 à Sol6','SOUF_ECH_ACCORDEON':'Accordéon : FluidR3 GM (CC BY 3.0), une note tous les trois demi-tons de La#3 à Sol6'}
a='<script>/* v1751 — Nappe enregistrée « Nappe chaude »'
s=rep(s,a,''.join('<script>/* v1920 — %s. Pour la Phrase. */\nwindow.%s=%s;\n</script>\n'%(T[k],k,json.dumps(v,separators=(',',':'))) for k,v in I.items())+a)
s=rep(s,'''  saxAlto:()=>_sonsBanque("SOUF_ECH_SAX",()=>_guitEchPrepare("saxAlto"))};''','''  violon:()=>_sonsBanque("SOUF_ECH_VIOLON",()=>_guitEchPrepare("violon")), clarinette:()=>_sonsBanque("SOUF_ECH_CLARINETTE",()=>_guitEchPrepare("clarinette")), accordeon:()=>_sonsBanque("SOUF_ECH_ACCORDEON",()=>_guitEchPrepare("accordeon")),   // v1920
  saxAlto:()=>_sonsBanque("SOUF_ECH_SAX",()=>_guitEchPrepare("saxAlto"))};''')
s=rep(s,'saxAlto:SAX_DB_MESURE};','saxAlto:SAX_DB_MESURE, violon:SAX_DB_MESURE, clarinette:SAX_DB_MESURE, accordeon:SAX_DB_MESURE};')
s=rep(s,'const PHRASE_SON_FAMILLE={','const PHRASE_ECH={sax:"saxAlto", violon:"violon", clarinette:"clarinette", accordeon:"accordeon"}, PHRASE_NOMS={rudess:["Synthé","🎹"], sax:["Sax","🎷"], shakuhachi:["Shakuhachi","🌬️"], violon:["Violon","🎻"], clarinette:["Clarinette","🎶"], accordeon:["Accordéon","🪗"]};   // v1920 : les voix enregistrées de la Phrase, et leur nom sur les boutons\nconst PHRASE_SON_FAMILLE={')
s=rep(s,'function _phraseNom(){ return _phraseSonGrille==="rudess" ? "Synthé" : _phraseSonGrille==="sax" ? "Sax" : _phraseSonGrille==="shakuhachi" ? "Shakuhachi" : "Phrase"; }','function _phraseNom(){ return (PHRASE_NOMS[_phraseSonGrille]||["Phrase"])[0]; }')
s=rep(s,'function _phraseIco(){ return _phraseSonGrille==="rudess" ? "🎹" : _phraseSonGrille==="sax" ? "🎷" : _phraseSonGrille==="shakuhachi" ? "🌬️" : "🎵"; }','function _phraseIco(){ return (PHRASE_NOMS[_phraseSonGrille]||["","🎵"])[1]; }')
s=rep(s,'if(_phraseSonGrille==="sax"){ try{ if(_guitEchJouer("saxAlto", midi,','if(PHRASE_ECH[_phraseSonGrille]){ try{ if(_guitEchJouer(PHRASE_ECH[_phraseSonGrille], midi,')
s=rep(s,'_phraseSonGrille=(gr.phraseSon==="shakuhachi"||gr.phraseSon==="rudess") ?','_phraseSonGrille=(gr.phraseSon==="shakuhachi"||gr.phraseSon==="rudess"||(gr.phraseSon!=="sax"&&PHRASE_ECH[gr.phraseSon])) ?')
s=rep(s,'if(_phraseSonGrille==="sax"){ try{ _guitEchPrepare("saxAlto"); }catch(e){} }','if(PHRASE_ECH[_phraseSonGrille]){ try{ _guitEchPrepare(PHRASE_ECH[_phraseSonGrille]); }catch(e){} }')
s=rep(s,'PHRASE_SON_FAMILLE[f.id]==="sax")) G.add("saxAlto");','PHRASE_SON_FAMILLE[f.id]==="sax"&&!t.phraseSon)) G.add("saxAlto"); else if(PHRASE_ECH[t.phraseSon]) G.add(PHRASE_ECH[t.phraseSon]);')
s=rep(s,'"(?:Sax|Phrase|Synthé|Shakuhachi)",[/^Niveau (?:sax|phrase|synthé|shakuhachi) :/i','"(?:Sax|Phrase|Synthé|Shakuhachi|Violon|Clarinette|Accordéon)",[/^Niveau (?:sax|phrase|synthé|shakuhachi|violon|clarinette|accordéon) :/i')
# Nouveautés, Refaites, volumes automatiques
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["man-echharm-dorien-4","v1920 : La dorien #4 réécrite — un doigt pleure, violon (Manouche)"],   // v1920\n["man-diminue-grimpe","v1920 : Le diminué grimpe, clarinette (Manouche)"],   // v1920\n["man-valse-roulotte","v1920 : La valse de la roulotte, accordéon (Manouche)"],   // v1920\n')
s,n=re.subn(r'\n\["man-echharm-dorien-4","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"man-echharm-dorien-4":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="man-echharm-dorien-4 ','const REFAITES="')
s=rep(s,'>v1919 · 27/12</div>','>v1920 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(s)//1024,'Ko')
