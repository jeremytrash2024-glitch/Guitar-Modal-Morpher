# v1600 — « Écouter la note qui change » (Jérémy, 04/12) : choix « petite phrase ».
# Étape 3 : ▶ Entendre la note qui change. L'app joue, dans le 1er mode puis dans le 2e, une phrase de 3 ou 4 notes autour
# de la tonique qui passe par la note qui change, s'y arrête, puis se pose sur la note de l'accord la plus proche
# (R, 3, 5 ou octave). Exemple La mixolydien → La lydien dominant : R 3 4 3, puis R 3 #4 5. Sur le drone (allumé pour
# l'occasion s'il était éteint, puis éteint à la fin).
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('''let _droneRegle=false, _chaineRendue=false;''','''let _droneRegle=false, _chaineRendue=false;
/* v1600 : la phrase qui passe par la note qui change, dans un mode ; renvoie sa durée en secondes */
function phraseNote(ref, c, depart){
 const f=modeOf(ref).formula, k=f.indexOf(c); if(k<0) return 0;
 const T=[0, f[2], f[4], 12].filter(x=>x!==c);
 let r=T[0]; T.forEach(x=>{ if(Math.abs(x-c)<Math.abs(r-c)) r=x; });
 const notes=(k>=2 ? [0, f[k-1], c, r] : [0, c, r]), durs=(k>=2 ? [0.42,0.42,1.0,1.3] : [0.45,1.0,1.3]);
 const base=getNoteMidi(rootOf(ref), appState.instrument==="bass4"?3:4);
 let t0=depart||0; notes.forEach((s,i)=>{ playPluck(base+s, t0, durs[i]+0.25, 3.4); t0+=durs[i]; });
 return t0-(depart||0);
}
let _phraseFin=null;
function entendreChangement(){
 initAudio();
 const st=appState.chainStep, a=appState.chain[st], b=appState.chain[st+1];
 const ma=modeOf(a), mb=modeOf(b), ra=NOTES.indexOf(rootOf(a)), rb=NOTES.indexOf(rootOf(b));
 const pa=ma.formula.map(s=>(ra+s)%12), pb=mb.formula.map(s=>(rb+s)%12);
 const part=pa.filter(x=>!pb.includes(x)), arr=pb.filter(x=>!pa.includes(x));
 if(!part.length || !arr.length){ const d=gammeEtude(a,0); gammeEtude(b,d+0.35); return; }
 let x=part[0], y=arr.find(v=>Math.min((v-x+12)%12,(x-v+12)%12)===1); if(y===undefined) y=arr[0];
 const allume=!isDronePlaying; if(allume){ toggleDrone(); rendreEtat(); }
 const d1=phraseNote(a,(x-ra+12)%12,0.15), d2=phraseNote(b,(y-rb+12)%12,0.15+d1+0.6);
 if(_phraseFin) clearTimeout(_phraseFin);
 if(allume) _phraseFin=setTimeout(()=>{ _phraseFin=null; if(isDronePlaying){ toggleDrone(); rendreEtat(); } }, (0.15+d1+0.6+d2+0.4)*1000);
}''')
rep(''' const vo=$("epVoir");
 vo.appendChild(bouton("","primary",animerPassage,"epAnimer"));''',''' const vo=$("epVoir");
 vo.appendChild(bouton("▶ Entendre la note qui change","primary",entendreChangement,"epEntendre"));
 vo.appendChild(bouton("","",animerPassage,"epAnimer"));''')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1600.json','w'),ensure_ascii=False); print("ok",len(E))
