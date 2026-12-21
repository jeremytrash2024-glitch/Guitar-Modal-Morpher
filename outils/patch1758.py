import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1758 — Étude modale (Jérémy : « Arpège qui glisse : c'est pas clair », « troisièmes modes et plus : comment on écoute ? »).
# Choix : carte 2, un ▶ par mode de la chaîne + « ⏯ Tous à la suite » ; carte 3, « Arpège qui glisse » remplacé par
# l'arpège du 1er mode puis le même dans le 2e (4 notes, seule la note qui change bouge, le manche bascule pour la montrer en vert).
rep('>v1757 · 21/12</div>','>v1758 · 21/12</div>')
rep(''' ec.appendChild(bouton("","",()=>gammeEtude(appState.chain[appState.chainStep],0),"epJoueA"));
 ec.appendChild(bouton("","",()=>gammeEtude(appState.chain[appState.chainStep+1],0),"epJoueB"));
 ec.appendChild(bouton("⏯ L'un puis l'autre","",()=>{ const d=gammeEtude(appState.chain[appState.chainStep],0); gammeEtude(appState.chain[appState.chainStep+1],d+0.35); }));''',
''' { const jm=document.createElement("div"); jm.id="epJoueModes"; jm.className="ep-ligne"; jm.style.flex="1 1 100%"; ec.appendChild(jm); }   // v1758 : un ▶ par mode, rempli par rendre()''')
rep(''' $("epJoueA").textContent="▶ "+nomMode(a); $("epJoueB").textContent="▶ "+nomMode(b);''',
''' { const jm=$("epJoueModes"); if(jm){ jm.innerHTML="";   // v1758 : un ▶ par mode de la chaîne, puis toute la chaîne à la suite
   c.forEach((ref,i)=>jm.appendChild(bouton("▶ "+nomMode(ref),"",()=>gammeEtude(appState.chain[i],0), i===0?"epJoueA":i===1?"epJoueB":"epJoue"+i)));
   jm.appendChild(bouton(c.length>2?"⏯ Tous à la suite":"⏯ L'un puis l'autre","",()=>{ let t=0; appState.chain.forEach(ref=>{ t+=gammeEtude(ref,t)+0.35; }); },"epJoueTous")); } }''')
rep(''' vo.appendChild(bouton("","",()=>{ clic("arpMorphBtn"); setTimeout(rendreEtat,50); },"epArp"));''',
''' vo.appendChild(bouton("▶ Arpège : l'un puis l'autre","",arpegeAB,"epArp"));   // v1758
 { const t=document.createElement("div"); t.id="epArpTxt"; t.className="ep-sous"; t.style.flex="1 1 100%"; vo.appendChild(t); }''')
rep(''' $("epArp").textContent = (typeof arpMorphOn!=="undefined" && arpMorphOn) ? "■ Arrêter l'arpège" : "▶ Arpège qui glisse";\n''','')
rep('''// v1757 — le son d'« Animer le passage »''','''// v1758 — l'arpège du 1er mode, puis le même dans le 2e : fondamentale, tierce, quinte et la note qui change
// (si elle est déjà dans l'accord, la septième), 4 notes qui montent ; seule la note qui change bouge.
// Le manche montre le 1er mode, puis bascule sur le 2e quand son arpège commence (la note qui arrive en vert).
let _arpABTimer=null;
function _arpABNotes(ref, chg, seule){
 const m=modeOf(ref), r=NOTES.indexOf(rootOf(ref)), sq=_ebSquelette(m.formula, m.intervals, m.name);
 const pcs=[0,sq.t,sq.q].filter(v=>v!==null).map(v=>(r+v)%12);
 if(chg!==null && !seule) pcs.push(chg); else if(sq.s!==null) pcs.push((r+sq.s)%12);
 let prev=69+((r-9+12)%12)-1; const out=[];   // La4 à Sol#5 : comme le choix v1757, audible au téléphone
 [...new Set(pcs)].sort((x,y)=>((x-r+12)%12)-((y-r+12)%12)).forEach(pc=>{ let mm=prev+1+((pc-prev-1)%12+12)%12; out.push(mm); prev=mm; });
 return out;
}
function arpegeAB(){
 initAudio(); if(_anim){ cancelAnimationFrame(_anim); _anim=null; } if(_arpABTimer){ clearTimeout(_arpABTimer); _arpABTimer=null; }
 const st=appState.chainStep, a=appState.chain[st], b=appState.chain[st+1]; if(!a || !b) return;
 const {paires}=_ebPaires(a,b), pr=paires.find(p=>p[0]!==null && p[1]!==null) || paires[0] || [null,null];
 const ra=NOTES.indexOf(rootOf(a)), ma=modeOf(a), sqa=_ebSquelette(ma.formula, ma.intervals, ma.name);
 const dansAccord=pr[0]!==null && [0,sqa.t,sqa.q].filter(v=>v!==null).map(v=>(ra+v)%12).includes(pr[0]);
 const A=_arpABNotes(a, pr[0], dansAccord), B=_arpABNotes(b, pr[1], dansAccord);
 const pas=0.42, now=audioCtx.currentTime+0.05, dA=A.length*pas+0.6;
 A.forEach((m,i)=>playSoloTouche(m, now+i*pas, i===A.length-1?1.3:0.9, 1));
 B.forEach((m,i)=>playSoloTouche(m, now+dA+i*pas, i===B.length-1?1.6:0.9, 1));
 versPassage(st,0); rendreEtat(); _arpABTimer=setTimeout(()=>{ _arpABTimer=null; versPassage(st,100); rendreEtat(); }, dA*1000);
 const nom=m=>FR(NOTES[((m%12)+12)%12]), t=$("epArpTxt");
 if(t) t.innerHTML=A.map(nom).join(" ")+" → "+B.map((m,i)=>A.indexOf(m)<0 ? `<b style="color:#4cd97b">${nom(m)}</b>` : nom(m)).join(" ");
}
// v1757 — le son d'« Animer le passage »''')
# le curseur du passage s'arrête à 98 % quand un autre passage suit : à 99 %, le curseur Morph arrondi (49,5 → 50) passait au passage suivant
# (vu avec Animer le passage et l'arpège sur une chaîne de 3 modes)
rep(''' local=Math.max(0,Math.min(step<s-1?99:100,local));''',''' local=Math.max(0,Math.min(step<s-1?98:100,local));   // v1758 : 99 % arrondi au passage suivant''')
open(p,'w',encoding='utf-8').write(s); print("ok")
