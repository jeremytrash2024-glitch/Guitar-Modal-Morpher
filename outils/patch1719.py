import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# HTML : menu « depuis » + interrupteur
rep('''            <div class="ctrl-row" style="gap:6px;flex-wrap:wrap;margin-top:8px;">   <!-- v1715 : mode édition -->''',
'''            <div class="ctrl-row" id="arpDepRow" style="gap:6px;flex-wrap:wrap;margin-top:8px;">   <!-- v1719 : commencer par un degré -->
                <select id="arpDepuis" class="cp-voix" aria-label="Arpège depuis" style="flex:1 1 120px;"><option value="R">Depuis : R</option><option value="3">Depuis : 3</option><option value="5">Depuis : 5</option><option value="6">Depuis : 6</option><option value="7">Depuis : 7</option></select>
                <button class="pill-btn" id="arpDepMode" type="button" style="flex:1 1 150px;">Posé sur le degré</button>
            </div>
            <div class="ctrl-row" style="gap:6px;flex-wrap:wrap;margin-top:8px;">   <!-- v1715 : mode édition -->''')
# état
rep('''let edit=false, editIv=new Set([0,4,7]), editDe=null;''',
'''let dep="R", depMode="pose";   /* v1719 : depuis R/3/5/6/7 ; pose = le même type posé sur le degré, part = on part du degré en jouant */
let edit=false, editIv=new Set([0,4,7]), editDe=null;''')
rep('''if(s.vue==="position") vue="position"; if(s.pos>=0) pos=s.pos; }catch(e){}''',
'''if(s.vue==="position") vue="position"; if(s.pos>=0) pos=s.pos; if(["R","3","5","6","7"].includes(s.dep)) dep=s.dep; if(s.depMode==="part") depMode="part"; }catch(e){}''')
rep('''localStorage.setItem("gmmArpOutil",JSON.stringify({note,type,vue,pos}));''','''localStorage.setItem("gmmArpOutil",JSON.stringify({note,type,vue,pos,dep,depMode}));''')
rep('''const degre=s=>(edit || estPerso(type)) ? LAB12[s] : (type==="dim7" && s===9) ? "bb7" : DEG[s];''',
'''const degre=s=>(edit || estPerso(type)) ? LAB12[s] : (type==="dim7" && s===9) ? "bb7" : DEG[s];
const depOn=()=>!edit && dep!=="R";
function decal(){ const I=new Set(iv()), h=x=>I.has(x);   // v1719 : où poser l'arpège (demi-tons au-dessus de la note)
  return dep==="3" ? (h(3)&&!h(4)?3:4) : dep==="5" ? (h(7)?7:h(6)?6:h(8)?8:7) : dep==="6" ? (h(9)?9:h(8)?8:9) : dep==="7" ? (h(11)?11:h(10)?10:(h(9)&&h(6))?9:(h(3)&&!h(4))?10:11) : 0; }
const pose=()=>depOn() && depMode==="pose";
const ivAff=()=>{ if(!pose()) return iv(); const o=decal(); return iv().map(x=>(x+o)%12).sort((a,b)=>a-b); };
function depart(){ if(!depOn()) return 0; if(pose()) return decal();   // la note d'où l'on part
  const W={"3":2,"5":4,"6":5,"7":6}[dep], I=iv(), t=I.find(x=>ARP_DL[degre(x)]===W); if(t!==undefined) return t;
  const nom={"3":4,"5":7,"6":9,"7":11}[dep]; return I.find(x=>x>=nom) ?? 0; }
function lab(s){ if(!pose()) return degre(s); const A=new Set(ivAff()), h=x=>A.has(x);   // posé : les degrés comptés depuis la note
  return {0:"R",1:"b9",2:"9",3:(h(4)?"#9":"b3"),4:"3",5:"11",6:(h(7)?"#11":"b5"),7:"5",8:(h(7)?"b13":"#5"),9:"13",10:"b7",11:"7"}[s]; }''')
rep('''function notes(de,a){ const I=iv(), out=[];''','''function notes(de,a){ const I=ivAff(), out=[];''')
rep('''const cx=X(n.f), cy=top+n.c*rowH, r=n.s===0;
    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'"><circle cx="'+cx+'" cy="'+cy+'" r="17" fill="#4d82e8" stroke="'+(r?"#f5c518":"#6f9cf0")+'" stroke-width="'+(r?3.5:2)+'"/><text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">'+degre(n.s)+'</text></g>'; });''',
'''const cx=X(n.f), cy=top+n.c*rowH, r=n.s===0, dp=depOn() && n.s===depart() && !r;   // v1719 : la note de départ cerclée de cyan
    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'"'+(dp?' data-depart="1"':'')+'><circle cx="'+cx+'" cy="'+cy+'" r="17" fill="#4d82e8" stroke="'+(r?"#f5c518":dp?"#19e0ff":"#6f9cf0")+'" stroke-width="'+((r||dp)?3.5:2)+'"/><text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">'+lab(n.s)+'</text></g>'; });''')
rep('''  document.getElementById("arpInfo").textContent=nom+" : "+iv().map(s=>epeler(s)+" ("+degre(s)+")").join(" · ");''',
'''  { const d0=depart(), L=ivAff().slice().sort((a,b)=>((a-d0+12)%12)-((b-d0+12)%12)), tn=(type==="maj"&&!edit)?"":" "+t[1];   // v1719
    const nm = pose() ? epeler(d0,"lab")+tn+" sur "+ARP_FR[note] : depOn() ? nom+" depuis la "+dep : nom;
    document.getElementById("arpInfo").textContent=nm+" : "+L.map(s=>epeler(s,lab(s))+" ("+lab(s)+")").join(" · "); }
  { const dr=document.getElementById("arpDepRow"), dm=document.getElementById("arpDepMode"), ds=document.getElementById("arpDepuis");
    if(dr) dr.style.display=edit?"none":""; if(ds) ds.value=dep; if(dm){ dm.textContent=depMode==="pose"?"Posé sur le degré":"Part du degré"; dm.disabled=(dep==="R"); dm.style.opacity=dep==="R"?".5":""; } }''')
# epeler accepte un degré écrit
rep('''function epeler(s){   /* v1716 : une lettre par degré depuis la fondamentale (Sol m9 : Sol La Si♭ Ré Fa) */
  const L0=ARP_L7.indexOf(ARP_LET[note]), dl=ARP_DL[degre(s)];''',
'''function epeler(s, lb){   /* v1716 : une lettre par degré depuis la fondamentale (Sol m9 : Sol La Si♭ Ré Fa) ; v1719 : lb = le degré écrit */
  if(lb==="lab") lb=lab(s); const L0=ARP_L7.indexOf(ARP_LET[note]), dl=ARP_DL[lb===undefined?degre(s):lb];''')
rep('''const ARP_DL={R:0,b9:1,"9":1,"2":1,''','''const ARP_DL={R:0,b9:1,"9":1,"2":1,"#9":1,''')
# jouer : on part de la note de départ
rep('''  const monte=[...vus.values()], seq=monte.concat(monte.slice(0,-1).reverse());''',
'''  let monte=[...vus.values()]; if(depOn()){ const d0=depart(), i=monte.findIndex(n=>n.s===d0); if(i>0) monte=monte.slice(i); }   // v1719 : on part du degré choisi
  const seq=monte.concat(monte.slice(0,-1).reverse());''')
rep('''  document.getElementById("arpJouer").addEventListener("click",jouer);''',
'''  document.getElementById("arpJouer").addEventListener("click",jouer);
  document.getElementById("arpDepuis").addEventListener("change",e=>{ arreter(); dep=e.target.value; dessiner(); });   // v1719
  document.getElementById("arpDepMode").addEventListener("click",()=>{ arreter(); depMode=depMode==="pose"?"part":"pose"; dessiner(); });''')
rep('''window._arpOutilEtat=()=>({note,type,vue,pos,''','''window._arpOutilEtat=()=>({note,type,vue,pos,dep,depMode,depart:depart(),ivAff:ivAff(),''')
rep('>v1718 · 18/12</div>','>v1719 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
