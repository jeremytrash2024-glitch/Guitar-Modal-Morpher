# v1570 — solos réécrits à la main pour « La dominante qui ne résout pas » (Jérémy : « ça sonne mécanique »)
# + nuances dans le moteur : « fort » (accent) et « fantôme » (note à peine effleurée), pour le Solo écrit et pour la Phrase (sax)
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
# --- moteur : nuances
rep('    const vel=0.5+(k===0?0.08:0), _mots=String(e[3]||"").split(/\\s+/),',
    '    const _mots=String(e[3]||"").split(/\\s+/), vel=(0.5+(k===0?0.08:0))*_nuance(_mots),')
rep('function _gesteDe(mots){',
    '/* v1570 — NUANCES : « fort » = accent, « fantôme » = note à peine effleurée (Solo écrit et Phrase) */\n'
    'function _nuance(mots){ mots=Array.isArray(mots)?mots:String(mots||"").split(/\\s+/); return mots.includes("fort") ? 1.45 : mots.includes("fantôme") ? 0.35 : 1; }\n'
    'function _gesteDe(mots){')
rep('try{ _phraseNote(m, startTime+(t-s)*beatSec+_swingLag(t-s,beatSec,_acc), d*beatSec, 0.2, g); }catch(e){}',
    'try{ _phraseNote(m, startTime+(t-s)*beatSec+_swingLag(t-s,beatSec,_acc), d*beatSec, 0.2*_nuance(g), g); }catch(e){}   /* v1570 : nuances */')
# --- solos écrits à la main. Mesures : b0 Bm7b5 (arp Am7) · b1 E7alt (Dm7b5) · b2 Fmaj7 (Em7) · b3 Dm7 (Cmaj7) · b4 Bm7b5 · b5 E7alt · b6-b7 Am9 (Gmaj7)
T=1/3
S1={0:[[0.5,"A3",0.125],[0.625,"C4",0.125],[0.75,"E4",0.125],[0.875,"G4",0.125],[1,"A4",1,"fort tiré½ vib"],[2.5,"G4",0.5,"fantôme"],[3,"E4",0.5],[3.5,"C4",0.5]],   # mini sweep, tiré, ça retombe
    1:[], 2:[[0,"A4",1.5,"glissé½ vib"],[1.5,"E5",0.25],[1.75,"D5",0.25],[2,"B4",0.25],[2.25,"G4",0.25],[2.5,"E4",0.25],[2.75,"D4",0.25],[3,"B3",0.5,"fort"]],   # le Sol# du sax monte au La en glissant, puis cascade
    3:[], 4:[[0,"A4",T],[T,"E5",T,"fort"],[2*T,"C5",T],[1,"A4",T],[1+T,"E5",T,"fort"],[1+2*T,"C5",T],[2,"G4",2,"tiré½ vib"]],   # tap en triolets
    5:[], 6:[[0,"B4",2,"glissé½ vib"],[2.5,"D5",0.5,"fantôme"],[3,"F#4",1,"vib"]]}
S2={0:[], 1:[[0,"C5",0.125],[0.125,"G#4",0.125],[0.25,"F4",0.125],[0.375,"D4",0.125],[1,"F4",0.5],[1.5,"G#4",0.5,"tiré½"],[2,"G4",0.25,"fantôme"],[2.25,"A4",0.25,"fantôme"],[2.5,"G#4",1.5,"fort vib"]],   # sweep descendant, puis on encercle le Sol#
    2:[], 3:[[0.5,"B4",3,"tiré½ vib"]],   # une seule note qui chante
    4:[[3.5,"C#5",0.5,"fantôme"]],   # anticipation : la guitare entre sur le « et » du 4
    5:[[0,"C5",0.5,"fort"],[0.5,"G#4",T],[0.5+T,"F4",T],[0.5+2*T,"D4",T],[1.5,"F4",0.5],[2,"G#4",2,"glissé½ vib"]],
    6:[[4.5,"G4",0.5],[5,"B4",0.5],[5.5,"D5",0.5],[6,"F#4",0.5,"fantôme"],[6.5,"G4",1.5,"glissé½ vib"]]}
P1=[["C5",4,T],["D5",4+T,T],["C5",4+2*T,T],["G#4",5,0.5],["F4",5.5,0.5],["D4",6,0.5,"fantôme"],["G#4",6.5,1.5,"fort"],
    ["B4",11.5,0.5,"fort"],["C5",12,2,"vib"],["E5",14.5,0.5],["B4",15,0.75],
    ["F5",20,0.5,"fort"],["D5",20.5,0.5],["C5",21,0.5],["G#4",21.5,0.5],["A4",22,0.5,"fantôme"],["G4",22.5,0.5,"fantôme"],["G#4",23,1],
    ["G5",28.5,T],["F#5",28.5+T,T],["D5",28.5+2*T,T],["B4",29.5,2.5,"vib"]]
P2=[["E5",0,1,"fort"],["C5",1,0.5],["A4",1.5,0.5],["G4",2,0.5],["A4",2.5,1.5,"vib"],
    ["A4",8,0.5],["B4",8.5,0.5],["D5",9,0.5],["E5",9.5,1.5,"vib"],["B4",11,0.5,"fantôme"],["G4",11.5,0.5],
    ["G5",16,0.25],["E5",16.25,0.25],["C5",16.5,0.25],["A4",16.75,0.25],["G4",17,0.25],["E4",17.25,0.25],["C4",17.5,0.5],["E4",18,1.5,"vib"],
    ["F#5",24.5,0.5],["E5",25,0.5,"fantôme"],["D5",25.5,0.5],["B4",26,2,"vib"]]
r3=lambda x:round(x,3)
def nettoie(L,glob=False): return [[e[0],r3(e[1]),r3(e[2])]+e[3:] if glob else [r3(e[0]),e[1],r3(e[2])]+e[3:] for e in L]
# contrôles : jamais ensemble, dans la mesure, rien qui déborde
DEB=[0,4,8,12,16,20,24]
def occ_g(S): return [(DEB[i]+e[0],DEB[i]+e[0]+e[2]) for i,L in S.items() for e in L]
def occ_p(P): return [(e[1],e[1]+e[2]) for e in P]
for S,P in ((S1,P1),(S2,P2)):
    for a,b in occ_g(S):
        assert b<=32+1e-6
        for c,d in occ_p(P): assert b<=c+1e-6 or d<=a+1e-6,("ensemble",a,b,c,d)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
i=t.index('{id:"jz-dominante-trompeuse"'); j=t.index('\n{id:',i+5); blk=t[i:j]; nb=blk
nb=re.sub(r'\nphrase:\[.*?\], phrase2:\[.*?\],\n', lambda m:'\nphrase:'+J(nettoie(P1,1))+', phrase2:'+J(nettoie(P2,1))+',\n', nb, count=1, flags=re.S)
k=[0]
def sub(m):
    c=k[0]; k[0]+=1; return 'soloEcrit:'+J(nettoie(S1[c]))+',soloEcrit2:'+J(nettoie(S2[c]))+'}'
nb=re.sub(r'soloEcrit:\[.*?\],soloEcrit2:\[.*?\]\}(?=\]?\}?,?(?:\n|$))',sub,nb)
assert k[0]==7,k[0]
nb=nb.replace('// v1569 — série « un accord change de rôle », Solo en arpèges de la 7e (choix de Jérémy, 02/12)','// v1569 — série « un accord change de rôle », Solo en arpèges de la 7e ; v1570 : solos réécrits à la main (glissés, approches bebop, tirés, nuances, sweeps, tap, triolets, anticipations)',1)
nb=nb.replace("phraseSon:\"sax\", phraseDb:5.5, soloDb:8, basseDb:-3.5, rythmeDb:15, root:\"A\"","phraseSon:\"sax\", phraseDb:5, soloDb:6.5, basseDb:-3.5, rythmeDb:15, root:\"A\"",1)
assert "soloDb:6.5" in nb
rep(blk,nb)
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1570.json','w'),ensure_ascii=False); print("ok",len(E))
