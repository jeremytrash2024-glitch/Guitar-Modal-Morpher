#!/usr/bin/env python3
"""v1715 — outil Arpèges : mode ✎ Éditer (Jérémy : « choisir les qualités qu'on veut pour en faire des arpèges, au tap » ;
choix : 12 boutons de degrés ET tap sur le manche ; gardés dans la liste des types « ★ … » ; outil seulement pour l'instant)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1714 · 17/12</div>', '>v1715 · 17/12</div>')
# HTML : la rangée d'édition
rep('''                <select id="arpType" class="cp-voix" aria-label="Type d'accord" style="flex:2 1 140px;"></select>
            </div>''', '''                <select id="arpType" class="cp-voix" aria-label="Type d'accord" style="flex:2 1 140px;"></select>
            </div>
            <div class="ctrl-row" style="gap:6px;flex-wrap:wrap;margin-top:8px;">   <!-- v1715 : mode édition -->
                <button class="pill-btn" id="arpEditer" type="button" style="flex:1 1 auto;">✎ Éditer</button>
                <button class="pill-btn" id="arpSuppr" type="button" style="flex:0 0 auto;display:none;" aria-label="Supprimer cet arpège">🗑</button>
            </div>
            <div id="arpEdit" style="display:none;margin-top:8px;">
                <div id="arpDegres" style="display:grid;grid-template-columns:repeat(6,1fr);gap:6px;"></div>
                <p class="analysis" style="margin:8px 0 4px;font-size:.82rem;">Touche les degrés, ou les pastilles pâles du manche, pour les ajouter ou les enlever. La fondamentale reste.</p>
                <div class="ctrl-row" style="gap:6px;margin-top:6px;">
                    <button class="pill-btn primary" id="arpGarder" type="button" style="flex:1 1 auto;">★ Garder</button>
                    <button class="pill-btn" id="arpAnnuler" type="button" style="flex:0 0 auto;">Annuler</button>
                </div>
            </div>''')
# données et états
rep('''let note=0, type="maj7", vue="manche", pos=0, timers=[], joue=false;''', '''let note=0, type="maj7", vue="manche", pos=0, timers=[], joue=false;
const LAB12={0:"R",1:"b9",2:"9",3:"b3",4:"3",5:"11",6:"#11",7:"5",8:"b13",9:"13",10:"b7",11:"7"};   // v1715 : degrés des arpèges faits main
let edit=false, editIv=new Set([0,4,7]), editDe=null;   // editDe : la clé de l'arpège perso qu'on retouche (null = nouveau)
let PERSO=[]; try{ PERSO=JSON.parse(localStorage.getItem("gmmArpPerso")||"[]").filter(p=>p && p.k && Array.isArray(p.iv)); }catch(e){ PERSO=[]; }
PERSO.forEach(p=>ARP_TYPES.push([p.k,"★ "+p.nom,p.iv]));
const garderPerso=()=>{ try{ localStorage.setItem("gmmArpPerso",JSON.stringify(PERSO)); }catch(e){} };
const estPerso=k=>/^p\\d/.test(String(k));
function nomAuto(I){ const S=new Set(I), h=x=>S.has(x);
  const base = h(3)&&h(6)&&h(10) ? "m7♭5" : h(3)&&h(7)&&h(10) ? "m7" : h(3)&&h(7)&&h(11) ? "m(maj7)" : h(4)&&h(7)&&h(10) ? "7" : h(4)&&h(7)&&h(11) ? "maj7" : h(3)&&h(7) ? "m" : h(4)&&h(7) ? "" : null;
  if(base===null) return [...S].sort((a,b)=>a-b).map(x=>LAB12[x]).join(" ");
  let nom=(base===""?"maj":base), pris=new Set();
  if(["m7","7","maj7"].includes(base) && h(2)){ let ext=9; pris.add(2); if(h(5)){ ext=11; pris.add(5); if(h(9)){ ext=13; pris.add(9); } }   // m7+9 = m9, +11 = m11, +13 = m13
    nom = base==="m7" ? "m"+ext : base==="7" ? String(ext) : "maj"+ext; }
  const add=[1,2,5,6,8,9].filter(x=>h(x) && !pris.has(x)).map(x=>LAB12[x]);
  return nom+(add.length?"("+add.join(",")+")":""); }''')
rep('''const iv=()=>ARP_TYPES.find(t=>t[0]===type)[2];
const degre=s=>(type==="dim7" && s===9) ? "bb7" : DEG[s];''', '''const iv=()=>edit ? [...editIv].sort((a,b)=>a-b) : (ARP_TYPES.find(t=>t[0]===type)||ARP_TYPES[0])[2];
const degre=s=>(edit || estPerso(type)) ? LAB12[s] : (type==="dim7" && s===9) ? "bb7" : DEG[s];''')
rep('''try{ const s=JSON.parse(localStorage.getItem("gmmArpOutil")||"{}"); if(s.note>=0&&s.note<12) note=s.note; if(ARP_TYPES.some(t=>t[0]===s.type)) type=s.type;''',
    '''try{ const s=JSON.parse(localStorage.getItem("gmmArpOutil")||"{}"); if(s.note>=0&&s.note<12) note=s.note; if(ARP_TYPES.some(t=>t[0]===s.type) || (/^p\\d/.test(String(s.type)) && (JSON.parse(localStorage.getItem("gmmArpPerso")||"[]")).some(p=>p.k===s.type))) type=s.type;''')
# dessin : en édition, les autres demi-tons en pâle, à toucher
rep('''  svg.setAttribute("viewBox","0 0 "+W+" "+H); svg.innerHTML=h;
  const t=ARP_TYPES.find(x=>x[0]===type), nom=ARP_FR[note]+(type==="maj"?"":" "+t[1]);''', '''  if(edit){ const I=new Set(iv()); TUN.forEach((o,c)=>{ for(let f=(vue==="manche"?0:p0);f<=(vue==="manche"?12:p1);f++){ if(f===0 && de>0) continue; const s=((o+f-note)%12+12)%12; if(I.has(s)) continue;   // v1715
      const cx=X(f), cy=top+c*rowH; h+='<g class="arp-ajout" data-s="'+s+'" style="cursor:pointer"><circle cx="'+cx+'" cy="'+cy+'" r="14" fill="#4d82e8" fill-opacity=".18" stroke="#6f9cf0" stroke-opacity=".45" stroke-width="1.5"/><text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="12" fill="#9fb6e8" fill-opacity=".7">'+LAB12[s]+'</text></g>'; } }); }
  svg.setAttribute("viewBox","0 0 "+W+" "+H); svg.innerHTML=h;
  const t=edit ? [null, nomAuto(iv())] : (ARP_TYPES.find(x=>x[0]===type)||ARP_TYPES[0]), nom=ARP_FR[note]+(type==="maj"&&!edit?"":" "+t[1]);
  peindreEdit();''')
rep('''function arreter(){ timers.forEach(clearTimeout);''', '''/* v1715 — mode édition */
function peindreEdit(){
  const box=document.getElementById("arpEdit"), bt=document.getElementById("arpEditer"), sup=document.getElementById("arpSuppr"), dg=document.getElementById("arpDegres"); if(!box) return;
  box.style.display=edit?"":"none"; bt.textContent=edit?"✎ Édition en cours…":(estPerso(type)?"✎ Retoucher cet arpège":"✎ Éditer"); bt.classList.toggle("on",edit);
  sup.style.display=(!edit && estPerso(type))?"":"none";
  if(dg && !dg.childElementCount) for(let s=0;s<12;s++){ const b=document.createElement("button"); b.type="button"; b.className="pill-btn arp-deg"; b.dataset.s=s; b.textContent=LAB12[s]; b.style.padding="8px 0";
    b.addEventListener("click",()=>basculer(s)); dg.appendChild(b); }
  if(dg) dg.querySelectorAll(".arp-deg").forEach(b=>{ const on=editIv.has(+b.dataset.s); b.classList.toggle("on",on); b.style.background=on?"#4d82e8":""; b.style.color=on?"#fff":""; b.style.borderColor=on?"#6f9cf0":""; b.disabled=(+b.dataset.s===0); });
}
function basculer(s){ if(s===0) return; arreter(); if(editIv.has(s)) editIv.delete(s); else editIv.add(s); dessiner(); }
function editer(){ arreter(); if(edit) return; editIv=new Set(iv()); editIv.add(0); editDe=estPerso(type)?type:null; edit=true; dessiner(); }
function annuler(){ arreter(); edit=false; editDe=null; dessiner(); }
function remplirTypes(){ const st=document.getElementById("arpType"); if(!st) return; st.innerHTML=""; ARP_TYPES.forEach(([v,l])=>{ const o=document.createElement("option"); o.value=v; o.textContent=l; st.appendChild(o); }); st.value=type; }
function garderArp(){ arreter(); const I=[...editIv].sort((a,b)=>a-b); if(I.length<2){ return; }
  let p=editDe ? PERSO.find(x=>x.k===editDe) : null;
  if(p){ p.iv=I; p.nom=nomAuto(I); const t=ARP_TYPES.find(x=>x[0]===p.k); t[1]="★ "+p.nom; t[2]=I; }
  else { p={k:"p"+Date.now(), nom:nomAuto(I), iv:I}; PERSO.push(p); ARP_TYPES.push([p.k,"★ "+p.nom,I]); }
  garderPerso(); type=p.k; edit=false; editDe=null; remplirTypes(); dessiner(); }
function supprimer(){ arreter(); if(!estPerso(type)) return; PERSO=PERSO.filter(x=>x.k!==type); const i=ARP_TYPES.findIndex(x=>x[0]===type); if(i>=0) ARP_TYPES.splice(i,1);
  garderPerso(); type="maj7"; remplirTypes(); dessiner(); }
function arreter(){ timers.forEach(clearTimeout);''')
rep('''  document.getElementById("arpJouer").addEventListener("click",jouer);
  dessiner();
}''', '''  document.getElementById("arpJouer").addEventListener("click",jouer);
  document.getElementById("arpEditer").addEventListener("click",editer);   // v1715
  document.getElementById("arpAnnuler").addEventListener("click",annuler);
  document.getElementById("arpGarder").addEventListener("click",garderArp);
  document.getElementById("arpSuppr").addEventListener("click",supprimer);
  document.getElementById("arpBoard").addEventListener("click",e=>{ if(!edit) return; const g=e.target.closest && e.target.closest("g[data-midi], g.arp-ajout"); if(!g) return;
    const s=g.classList.contains("arp-ajout") ? +g.dataset.s : ((+g.dataset.midi-note)%12+12)%12; basculer(s); });
  dessiner();
}''')
rep('''  st.addEventListener("change",()=>{ arreter(); type=st.value; dessiner(); });''', '''  st.addEventListener("change",()=>{ arreter(); type=st.value; edit=false; editDe=null; dessiner(); });''')
rep('''window._arpOutilEtat=()=>({note,type,vue,pos,positions:positions(),fenetre:fenetre()});''', '''window._arpOutilEtat=()=>({note,type,vue,pos,positions:positions(),fenetre:fenetre(),edit,editIv:[...editIv],perso:PERSO.map(p=>({...p}))});''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1715')
