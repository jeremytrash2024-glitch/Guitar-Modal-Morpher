# v1601 — « Accords qui révèlent » (Jérémy, 04/12) : choix « 2 ou 3 diagrammes à toucher ».
# Étape 3 : les accords du 2e mode qui contiennent la note qui arrive, rangés par ce qu'ils révèlent le mieux (la note en
# tierce, puis en septième, puis en quinte, puis en fondamentale), 3 au plus. Doigtés de l'app (chordVoicing) ;
# un tap = l'accord plaqué à la guitare.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('''.ep-passage button{min-width:44px;}''','''.ep-passage button{min-width:44px;}
.ep-acc-titre{font-size:.8rem;color:#cfd6e6;margin:12px 0 6px;}
.ep-accords{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;}
.ep-accord{background:#11131c;border:1px solid #2a2f45;border-radius:12px;padding:8px 4px;text-align:center;color:#e8eef8;}
.ep-accord .s{font-weight:700;font-size:.9rem;}
.ep-accord .r{font-size:.7rem;color:#4fd18a;margin-top:2px;}
.ep-accord svg{max-width:100%;height:auto;}''')
rep('''  <div class="ep-ligne" style="margin-top:12px" id="epVoir"></div></section>''','''  <div class="ep-ligne" style="margin-top:12px" id="epVoir"></div>
  <div id="epAccordsBox"></div></section>''')
rep('''/* v1600 : la phrase qui passe par la note qui change''','''/* v1601 : les accords du 2e mode qui contiennent la note qui arrive (3 au plus) */
const ROLE=["fondamentale","tierce","quinte","septième"], RANG=[3,0,2,1];
function accordsRevelateurs(a,b){
 const ma=modeOf(a), mb=modeOf(b), ra=NOTES.indexOf(rootOf(a)), rb=NOTES.indexOf(rootOf(b));
 const pa=ma.formula.map(s=>(ra+s)%12), arr=mb.formula.map(s=>(rb+s)%12).filter(x=>!pa.includes(x));
 if(!arr.length || mb.formula.length!==7) return null;
 const y=arr[0], sy=(y-rb+12)%12, out=[];
 mb.formula.forEach((deg,i)=>{
   const iv=stackChordSemitones(mb.formula,i), q=nameChordQuality(iv), semis=iv.map(s=>deg+s);
   const j=semis.findIndex(s=>((s%12)+12)%12===sy); if(j<0) return;
   const root=NOTES[(rb+deg)%12];
   out.push({ch:{degree:DEGREE_LABELS[i], root, symbol:root+(q==="maj"?"":q==="min"?"m":q), quality:q, semis}, role:j, rang:RANG[j], i});
 });
 out.sort((u,v)=>u.rang-v.rang || u.i-v.i);
 return {note:y, liste:out.slice(0,3)};
}
function rendreAccords(a,b){
 const box=$("epAccordsBox"); if(!box) return; box.innerHTML="";
 const r=accordsRevelateurs(a,b); if(!r || !r.liste.length) return;
 const nomY=FR(_spellPc(r.note, rootOf(b), modeOf(b).formula));
 const ti=document.createElement("div"); ti.className="ep-acc-titre"; ti.textContent=`Les accords qui font entendre ${nomY} (touche pour écouter) :`; box.appendChild(ti);
 const g=document.createElement("div"); g.className="ep-accords"; box.appendChild(g);
 const tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();
 r.liste.forEach(o=>{
   const c=document.createElement("button"); c.type="button"; c.className="ep-accord";
   const s0=o.ch.symbol.replace("augMaj7","maj7♯5").replace("mMaj7","m(maj7)"), sym=(window._frTraduire?window._frTraduire(s0):s0);
   c.innerHTML=`<div class="s">${sym}</div><div class="r">${nomY} = ${ROLE[o.role]}</div>`;
   let v=null; try{ v=chordVoicing(o.ch, o.ch.semis[0], rootOf(b)); }catch(e){}
   if(v){ const rs=v.findIndex(x=>x.fret!==null); c.appendChild(buildChordDiagramSVG(v,{rootString:rs}));
     c.addEventListener("click",()=>{ initAudio(); playMidiNotes(voicingToMidi(v,tun),"block","guitar"); }); }
   g.appendChild(c);
 });
}
/* v1600 : la phrase qui passe par la note qui change''')
rep(''' $("epChange").innerHTML=ceQuiChange(a,b);''',''' $("epChange").innerHTML=ceQuiChange(a,b);
 rendreAccords(a,b);''')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1601.json','w'),ensure_ascii=False); print("ok",len(E))
