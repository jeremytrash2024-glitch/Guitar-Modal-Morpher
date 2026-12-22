import sys,json
# appel : python3 outils/patch1778.py 3 12.6 1.7 2 -0.5  (rythmeDb, basseDbSynth, basseSortieDb, soloDb, phraseDb mesurés)
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1778 — « Le blues de studio » refait en shuffle sur la recette de v1775 ; basse +4 dB aussi sur Blues jazz en Fa et Tour en Sol mineur (Jérémy)
rep('>v1777 · 22/12</div>','>v1778 · 22/12</div>')
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-carlton-blues","v1778 : le blues de studio refait en shuffle — nylon qui coupe net, basse, sax et Solo écrits (Fusion)"],   // v1778\n')
for i in ("jz-blues-fa","jz-wes-solmineur"): rep('{id:"%s", coupsNets:'%i,'{id:"%s", basseSortieDb:4, coupsNets:'%i)
# groove : la batterie d'un shuffle de studio ; la guitare pique entre les coups de grosse caisse (0, 2), avec la caisse sur 2 et 4
rep('shuffleBlues:{label:"🎷 Blues shuffle", kit:"rock", shuffle:true,','''shuffleStudio:{label:"🎷 Shuffle de studio (guitare nette)", kit:"rock", shuffle:true,   // v1778
drum:{kick:[[0,.95],[2,.85],[3.5,.45]],snare:[[1,1.15],[3,1.15],[1.5,.2]],clap:[[1,.5],[3,.5]],
hihat:[[0,.72],[.5,.42],[1,.7],[1.5,.42],[2,.72],[2.5,.42],[3,.7],[3.5,.45]]},
guitar:{mode:"strum",hits:[[.5,.2,"u"],[1,.25],[1.5,.75],[2.5,.2,"u"],[3,.25],[3.5,.2,"u"]]}},
shuffleBlues:{label:"🎷 Blues shuffle", kit:"rock", shuffle:true,''')
rep('shuffleBlues:"boogie_shuffle",','shuffleBlues:"boogie_shuffle", shuffleStudio:"boogie_shuffle",')
rep('ringo7 shuffleBlues rockabilly','ringo7 shuffleBlues shuffleStudio rockabilly')
rep('shuffleBlues:"guitar",','shuffleBlues:"guitar", shuffleStudio:"guitar",')
V="vib"
D,G,A=("D9","x-x-4-5-5-x","D:4"),("G13","x-x-3-4-5-x","G:4"),("A13","x-x-5-6-7-x","A:4")
CH=[(D,4,4),(G,4,6),(D,8,4),(G,8,6),(D,8,6),(A,4,-1),(G,4,6),(D,8,-1)]   # G → Ré par le Do# (le Mib tombait sous la corde de Mi grave)
ph=[["A4",.5,.5],["D5",1,.5],["F5",1.5,.5],["F#5",2,1.5,V],["E5",3.5,.5],["D5",4,1.5],["B4",5.5,.5],["D5",6,1.5],
    ["B4",16.5,.5],["D5",17,.5],["F5",17.5,.5],["E5",18,1.5,V],["D5",19.5,.5],["B4",20,1.5],["A4",21.5,.5],["G4",22,1.5],
    ["E5",32.5,.5],["F#5",33,.5],["A5",33.5,1.5,V],["F#5",35,.5],["E5",35.5,.5],["D5",36,.5],["E5",36.5,.5],["G5",37,1.5,V],["E5",38.5,.5],["D5",39,1]]
ph2=[["C5",8.5,.5],["D5",9,.5],["F#5",9.5,1.5,V],["E5",11,.5],["D5",11.5,.5],["C5",12,.5],["A4",12.5,.5],["D5",13,2,V],
     ["A4",24.5,.5],["C5",25,.5],["D5",25.5,.5],["F5",26,.5],["F#5",26.5,1.5,V],["E5",28,.5],["D5",28.5,.5],["A4",29,2,V],
     ["F5",40.5,.5],["F#5",41,.5],["A5",41.5,1,V],["F#5",42.5,.5],["E5",43,.5],["D5",43.5,.5],["C5",44,.5],["A4",44.5,.5],["D5",45,2.5,V]]
S1={2:[[.5,"A5",.5],[1,"F#5",.5],[1.5,"E5",.5],[2,"D5",1.5,V],[3.5,"C5",.5],[4,"A4",.5],[4.5,"C5",.5],[5,"D5",2,V]],
    4:[[.5,"D5",.5],[1,"E5",.5],[1.5,"F5",.5],[2,"F#5",1.5,V],[3.5,"A5",.5],[4,"C6",1,V],[5,"A5",.5],[5.5,"F#5",.5],[6,"E5",1.5]],
    7:[[.5,"F5",.5],[1,"F#5",.5],[1.5,"A5",.5],[2,"F#5",.5],[2.5,"E5",.5],[3,"D5",2,V],[5.5,"A4",.5],[6,"C5",.5],[6.5,"D5",1.5]]}
S2={0:[[0,"D5",.5],[.5,"F5",.5],[1,"F#5",1],[2,"A5",.5],[2.5,"F#5",.5],[3,"E5",.5],[3.5,"D5",.5]],1:[[0,"B4",.5],[.5,"D5",.5],[1,"E5",2,V],[3,"D5",1]],
    3:[[.5,"D5",.5],[1,"E5",.5],[1.5,"G5",1.5,V],[3,"F5",.5],[3.5,"E5",.5],[4,"D5",.5],[4.5,"B4",.5],[5,"A4",.5],[5.5,"G4",1.5]],
    5:[[0,"C#5",.5],[.5,"E5",.5],[1,"A5",1.5,V],[2.5,"F#5",.5],[3,"E5",.5],[3.5,"C#5",.5]],6:[[0,"D5",.5],[.5,"E5",.5],[1,"G5",1],[2,"E5",.5],[2.5,"D5",.5],[3,"B4",1]]}
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
out=[]
for i,((nom,v,sc),b,app) in enumerate(CH):
    un=[[0,0,.9],[1.5,0,.4],[2,7,.9],[3.5,9,.4]]
    b1=un if b==4 else un+[[4,0,.9],[5.5,0,.4],[6,7,.9],[7.5,10,.4]]
    b2=[[0,0,.9],[1,4,.9],[2,7,.9],[3,9,.5],[3.5,app,.5]] if b==4 else [[0,0,.9],[1,4,.9],[2,7,.9],[3,9,.9],[4,10,.9],[5,9,.9],[6,7,.9],[7,0,.5],[7.5,app,.5]]
    out.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(nom,b,v,sc,j(b1),j(b2),j(S1.get(i,[])),j(S2.get(i,[]))))
a=s.index('{id:"fus-carlton-blues"'); b=s.index('{id:"fus-carlton-si-immobile"')
s=s[:a]+'''{id:"fus-carlton-blues", coupsNets:{sec:0.14, tient:1.5, temps:0.75}, feel:"shuffle", lecons:{voicings:2, dominantes:2}, fondamentale:"nom", root:"D", scale:"D:4", voix:"nylon", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:%s, basseDbSynth:%s, basseSortieDb:%s, soloDb:%s, phraseDb:%s,   /* v1778 : refait sur la recette de « La forme à deux noms » (v1775), en shuffle */
name:"Le blues de studio — dans la langue de Larry Carlton", tempo:100, groove:"shuffleStudio",
desc:"Le geste : de Ré 9 à Sol 13, le Mi du haut ne bouge pas, les deux notes du bas descendent d'une case ; de La 13 à Sol 13, la même forme descend de deux cases. Pour improviser : mixolydien de chaque accord, et le Fa qui glisse vers le Fa# sur Ré 9.",
phrase:%s,
phrase2:%s,
chords:['''%(*sys.argv[1:6],j(ph),j(ph2))+',\n'.join(out)+']},\n        '+s[b:]
open(p,'w',encoding='utf-8').write(s); print("ok")
