# v1551 — leçon 2 « Une position, quatre arpèges » ; v1552 — leçon 3 « L'arpège de la tierce : 3, 5, 7, 9 » (mêmes accords, même position).
# Usage : patch1551.py entree sortie 2|3
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); L=sys.argv[3]
js=lambda l: json.dumps(l, ensure_ascii=False, separators=(",",":"))
cro=lambda s: [[i*0.5,n,0.5] for i,n in enumerate(s.split())]
V=[("Am7","5-x-5-5-5-x","A:5",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]]),
   ("Dm7","x-5-7-5-6-x","D:1",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]]),
   ("G7","x-x-5-7-6-7","G:4",[[0,12,1],[1,16,1],[2,19,1],[3,16,1]]),
   ("Cmaj7","x-3-5-4-5-x","C:0",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]])]
if L=="2":
    S=[cro("A2 C3 E3 G3 A3 C4 E4 G4"), cro("D4 C4 A3 F3 D3 F3 A3 C4"), cro("B3 D4 F4 G4 B4 G4 F4 D4"), cro("C4 E4 G4 B4 C5 B4")+[[3,"G4",1,"vib"]]]
    gid,nom,nv="jz-une-position","Une position, quatre arpèges","nouvelle v1551 : une position, quatre arpèges"
    desc="Le geste : La m7, Ré m7, Sol 7, Do maj7 sans que la main quitte la position (cases 3 à 8). Le Solo joue chaque arpège dans cette même position : regarde les quatre dessins se superposer. Pour improviser : reste dans la position, vise les notes de l'accord."
    com="v1551 — Jérémy (30/11), leçon 2 sur les arpèges : la main reste cases 3 à 8, doigtés choisis par lui"
else:
    S=[cro("C3 E3 G3 B3 C4 E4 G4 B4"), cro("F4 E4 C4 A3 F3 A3 C4 E4"), cro("B3 D4 F4 A4 B4 A4 F4 D4"), cro("E4 G4 B4 G4 E4 B3")+[[3,"D4",1,"vib"]]]
    gid,nom,nv="jz-arpege-tierce","L'arpège de la tierce : 3, 5, 7, 9","nouvelle v1552 : l'arpège de la tierce (3, 5, 7, 9)"
    desc="Le geste : les accords de la leçon 2, mais le Solo part de la tierce : Do maj7 sur La m7, Fa maj7 sur Ré m7, Si m7b5 sur Sol 7, Mi m7 sur Do maj7. On joue 3, 5, 7 et 9 : la fondamentale reste à la basse, la 9 ouvre le son. Pour improviser : sur chaque accord, l'arpège qui part de sa tierce."
    com="v1552 — Jérémy (30/11), leçon 3 sur les arpèges : 3, 5, 7, 9 (l'arpège qui part de la tierce), mêmes accords que la leçon 2"
ch=",\n".join('{name:"%s",beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(n,v,s,js(b),js(so)) for (n,v,s,b),so in zip(V,S))
g=('{id:"%s", fondamentale:"nom", soloAuto:true, soloDb:7.5, basseDb:-2.5, rythmeDb:12.5, root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // %s\n'%(gid,com)+
   'name:"%s",\ntempo:76, groove:"jazz",\ndesc:"%s",\nchords:[%s]},\n'%(nom,desc.replace('"','\\"'),ch))
anc='{id:"jz-deux-noms-un-accord"'; assert t.count(anc)==1; t=t.replace(anc,g+anc)
a2='const NOUVEAUTES=[\n'; assert t.count(a2)==1; t=t.replace(a2,a2+'["%s","%s"],   // v155%s\n'%(gid,nv,"1" if L=="2" else "2"))
open(sys.argv[2],'w',encoding='utf-8').write(t)
json.dump([{'old_text':a2,'new_text':a2+'["%s","%s"],   // v155%s\n'%(gid,nv,"1" if L=="2" else "2")},{'old_text':anc,'new_text':g+anc}],open('/home/claude/w/edits155%s.json'%("1" if L=="2" else "2"),'w'),ensure_ascii=False)
print('ok')
