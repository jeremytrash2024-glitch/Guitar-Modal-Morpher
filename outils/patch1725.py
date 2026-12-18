import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# 1. le 2e arpège : empilé en tierces dans la gamme tirée du type (v1725)
rep('''const ivAff=()=>{ if(!pose()) return iv(); const o=decal();
  const B=coeur();   // v1720 : posé sur un degré, un arpège de 4 notes au plus (Jérémy : « trop de notes pour un arpège »)
  return B.map(x=>(x+o)%12).sort((a,b)=>a-b); };''','''/* v1725 : « Posé sur le degré » = deux arpèges à la fois — la base en bleu, en orange l'arpège de 4 notes empilé en tierces
   dans la gamme tirée du type (m7 → dorien, maj7 → ionien, 7 → mixolydien, m7♭5 → locrien…) ; sans gamme (dim7, aug) : le même type posé (v1720) */
const ARP_GAMMES={ion:[0,2,4,5,7,9,11],dor:[0,2,3,5,7,9,10],mix:[0,2,4,5,7,9,10],lyd:[0,2,4,6,7,9,11],loc:[0,1,3,5,6,8,10],mel:[0,2,3,5,7,9,11],alt:[0,1,3,4,6,8,10],phd:[0,1,4,5,7,8,10]};
const ARP_GAMME_TYPE={maj:"ion",m:"dor","7":"mix",maj7:"ion",m7:"dor",m7b5:"loc",sus2:"ion",sus4:"mix","6":"ion",m6:"dor",mmaj7:"mel"};
function gammeArp(){ const g=ARP_GAMME_TYPE[type]; if(g) return ARP_GAMMES[g]; if(!estPerso(type)) return null;
  const I=iv(); for(const k of ["dor","ion","mix","lyd","loc","mel","alt","phd"]) if(I.every(x=>ARP_GAMMES[k].includes(x))) return ARP_GAMMES[k]; return null; }
function supIv(){ const S=gammeArp(); if(!S){ const o=decal(); return coeur().map(x=>(x+o)%12); }
  const k={"3":2,"5":4,"6":5,"7":6}[dep]; return [0,2,4,6].map(j=>S[(k+j)%7]); }   // dans l'ordre d'empilement : la 1re = sa fondamentale
const supRoot=()=>supIv()[0];
const ivAff=()=>{ if(!pose()) return iv(); return [...new Set(iv().concat(supIv()))].sort((a,b)=>a-b); };''')
rep('''function depart(){ if(!depOn()) return 0; if(pose()) return decal();''','''function depart(){ if(!depOn()) return 0; if(pose()) return supRoot();''')
# 2. degrés : la base garde les siens, l'orange est compté depuis la base
rep('''function lab(s){ if(!pose()) return degre(s); const A=new Set(ivAff()), h=x=>A.has(x);   // posé : les degrés comptés depuis la note''','''function lab(s){ if(!pose() || iv().includes(s)) return degre(s); const A=new Set(iv()), h=x=>A.has(x);   // posé : l'orange compté depuis l'arpège de base (v1725)''')
rep('''if(I.includes(s)) out.push({c,f,midi:o+f,s}); } }); return out; }''','''if(I.includes(s)) out.push({c,f,midi:o+f,s, b:!pose()||iv().includes(s), o:pose()&&supIv().includes(s)}); } }); return out; }''')
# 3. dessin : bleu, orange, ou moitié-moitié
rep('''    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'"'+(dp?' data-depart="1"':'')+'><circle cx="'+cx+'" cy="'+cy+'" r="17" fill="#4d82e8" stroke="'+(r?"#f5c518":dp?"#19e0ff":"#6f9cf0")+'" stroke-width="'+((r||dp)?3.5:2)+'"/><text''','''    const fl=n.b?"#4d82e8":"#f08a24", moit=(n.b&&n.o) ? '<path class="arp-moitie" d="M'+cx+' '+(cy-17)+' A17 17 0 0 1 '+cx+' '+(cy+17)+' Z" fill="#f08a24"/>' : '';   // v1725
    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'" data-fill="'+fl+'"'+(n.o?' data-sup="1"':'')+(n.b?' data-base="1"':'')+(dp?' data-depart="1"':'')+'><circle cx="'+cx+'" cy="'+cy+'" r="17" fill="'+fl+'" stroke="'+(r?"#f5c518":dp?"#19e0ff":n.b?"#6f9cf0":"#f7b267")+'" stroke-width="'+((r||dp)?3.5:2)+'"/>'+moit+'<text''')
# 4. le nom : base + orange
rep('''    const nm = pose() ? epeler(d0,"lab")+(estPerso(type)?qual4(coeur()):tn)+" sur "+ARP_FR[note] : depOn() ? nom+" depuis la "+dep : nom;''','''    const nm = pose() ? "🔵 "+nom+" + 🟠 "+epeler(d0,"lab")+qual4(supIv().map(x=>(x-d0+12)%12).sort((a,b)=>a-b)) : depOn() ? nom+" depuis la "+dep : nom;   // v1725''')
rep('''{ const d0=depart(), L=ivAff().slice().sort(''','''{ const d0=depart(), L=(pose()?supIv():ivAff()).slice().sort(''')
# 5. ▶ Jouer : la base, un silence, puis l'orange
rep('''  const [p0,p1]=fenetre(), vus=new Map(); notes(p0,p1).sort((x,y)=>x.midi-y.midi || y.c-x.c).forEach(n=>{ if(!vus.has(n.midi)) vus.set(n.midi,n); });
  const tous=[...vus.values()]; let monte=tous; if(depOn()){ const d0=depart(), i=monte.findIndex(n=>n.s===d0); if(i>0) monte=monte.slice(i); }   // v1719 : on part du degré choisi
  let seq;   // v1722 : sens de lecture
  if(sens==="m") seq=monte;
  else if(sens==="d"){ let j=tous.length-1; if(depOn()){ const d0=depart(); for(let k=tous.length-1;k>=0;k--) if(tous[k].s===d0){ j=k; break; } } seq=tous.slice(0,j+1).reverse(); }   // du plus haut dans la position
  else if(sens==="s1324"){ seq=[]; for(let i=0;i+3<monte.length;i++) seq.push(monte[i],monte[i+2],monte[i+1],monte[i+3]); if(!seq.length) seq=monte; }
  else seq=monte.concat(monte.slice(0,-1).reverse());''','''  const [p0,p1]=fenetre();
  const liste=garde=>{ const vus=new Map(); notes(p0,p1).filter(garde).sort((x,y)=>x.midi-y.midi || y.c-x.c).forEach(n=>{ if(!vus.has(n.midi)) vus.set(n.midi,n); }); return [...vus.values()]; };
  const ligne=(tous,d0)=>{ let monte=tous; if(d0!==null){ const i=monte.findIndex(n=>n.s===d0); if(i>0) monte=monte.slice(i); }   // v1719 : on part du degré choisi
    if(sens==="m") return monte;   // v1722 : sens de lecture
    if(sens==="d"){ let j=tous.length-1; if(d0!==null){ for(let k=tous.length-1;k>=0;k--) if(tous[k].s===d0){ j=k; break; } } return tous.slice(0,j+1).reverse(); }   // du plus haut dans la position
    if(sens==="s1324"){ const q=[]; for(let i=0;i+3<monte.length;i++) q.push(monte[i],monte[i+2],monte[i+1],monte[i+3]); return q.length?q:monte; }
    return monte.concat(monte.slice(0,-1).reverse()); };
  const seq = pose() ? ligne(liste(n=>n.b),null).concat([null],ligne(liste(n=>n.o),depart()))   // v1725 : la base, un silence, puis l'arpège orange
                     : ligne(liste(()=>true), depOn()?depart():null);''')
rep('''  seq.forEach((n,i)=>{ try{ playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, 0.55); }catch(e){}
    timers.push(setTimeout(()=>{ document.querySelectorAll("#arpBoard g[data-midi]").forEach(g=>{ const on=(+g.dataset.c===n.c && +g.dataset.f===n.f);
      g.querySelector("circle").setAttribute("fill", on?"#ffd84d":"#4d82e8"); g.querySelector("text").setAttribute("fill", on?"#182234":"#fff"); }); }, (0.1+i*pas)*1000)); });''','''  seq.forEach((n,i)=>{ if(!n) return; try{ playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, 0.55); }catch(e){}
    timers.push(setTimeout(()=>{ document.querySelectorAll("#arpBoard g[data-midi]").forEach(g=>arpPeint(g, +g.dataset.c===n.c && +g.dataset.f===n.f)); }, (0.1+i*pas)*1000)); });''')
rep('''function arreter(){ timers.forEach(clearTimeout); timers=[]; joue=false; const b=document.getElementById("arpJouer"); if(b) b.textContent="▶ Jouer";
  document.querySelectorAll("#arpBoard g[data-midi] circle").forEach(c=>c.setAttribute("fill","#4d82e8")); document.querySelectorAll("#arpBoard g[data-midi] text").forEach(t=>t.setAttribute("fill","#fff")); }''','''function arpPeint(g,on){ g.querySelector("circle").setAttribute("fill", on?"#ffd84d":(g.dataset.fill||"#4d82e8")); g.querySelector("text").setAttribute("fill", on?"#182234":"#fff");   // v1725 : chaque pastille retrouve sa couleur
  const m=g.querySelector(".arp-moitie"); if(m) m.style.opacity=on?"0":""; }
function arreter(){ timers.forEach(clearTimeout); timers=[]; joue=false; const b=document.getElementById("arpJouer"); if(b) b.textContent="▶ Jouer";
  document.querySelectorAll("#arpBoard g[data-midi]").forEach(g=>arpPeint(g,false)); }''')
rep('''pose = le même type posé sur le degré, part = on part du degré en jouant */''','''pose = deux arpèges (base + l'arpège de la gamme posé sur le degré, v1725), part = on part du degré en jouant */''')
rep('''const F={"0,3,6,9":"dim7","0,3,6":"dim","0,4,8":"aug","0,4,7":""}[j];''','''const F={"0,3,6,9":"dim7","0,3,6":"dim","0,4,8":"aug","0,4,7":"","0,3,6,10":"m7♭5"}[j];   /* v1725 : m7♭5 sans (#11) */''')
rep('>v1724 · 18/12</div>','>v1725 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
