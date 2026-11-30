# v1540 — Solo en arpèges, 5 niveaux (3e mode du Solo), niveau fixe ou auto, rythme réglable.
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def rep(old,new,n=1):
    global t
    assert t.count(old)==n, (t.count(old), old[:80]); t=t.replace(old,new)
moteur=open('outils/arp1540.js',encoding='utf-8').read().rstrip('\n')
# 1. le moteur, juste après _soloEcritBar
rep("var _soloLastMidi=72;\nvar _soloPhraseSeed=17;", moteur+"\nvar _soloLastMidi=72;\nvar _soloPhraseSeed=17;")
# 2. l'appel
rep("let evs;\nconst _tour2=", "let evs;   // v1540 : 3e mode « arpeges »\nconst _tour2=")
rep("if(_soloMode===\"ecrit\" && _tour2) evs=_soloEcritBar(", "if(_soloMode===\"arpeges\") evs=_soloArpBar(ch,gr,barBeats,chordIdx,barDansAccord,debutDansAccord,beatSec,_tourI);\nelse if(_soloMode===\"ecrit\" && _tour2) evs=_soloEcritBar(")
# 3. remise à zéro
rep("function _soloReset(){_soloLastMidi=72;", "function _soloReset(){_arpLigne=null;_arpPrev=64;_soloLastMidi=72;")
# 4. bouton portrait : toujours visible, trois modes
rep('''  const dispo=_soloEcritDispo(g); b.style.display=dispo?"":"none";
  b.className="grid-toggle"+(_gridSoloOn?"":" dim"); b.textContent=_soloMode==="ecrit"?"Solo : écrit":"Solo : improvisé"; };''',
'''  const dispo=_soloEcritDispo(g); b.style.display="";   // v1540 : toujours visible (le mode Arpèges marche sur toutes les grilles)
  b.className="grid-toggle"+(_gridSoloOn?"":" dim"); b.textContent=_soloMode==="arpeges"?"Solo : arpèges":(_soloMode==="ecrit"&&dispo)?"Solo : écrit":"Solo : improvisé"; };''')
rep('''paint(); b.addEventListener("click",()=>{ _soloMode=_soloMode==="ecrit"?"impro":"ecrit"; _soloReset();''',
'''(function(){   // v1540 : niveau et rythme des arpèges, visibles en mode Arpèges seulement
const mkA=(txt,cyc)=>{ const x=document.createElement("button"); x.type="button";
  const p=()=>{ x.style.display=_soloMode==="arpeges"?"":"none"; x.className="grid-toggle"+(_gridSoloOn?"":" dim"); x.textContent=txt(); };
  p(); x.addEventListener("click",()=>{ cyc(); _arpLigne=null; if(typeof _gridSyncToggles==="function") _gridSyncToggles(); else p(); });
  _gridToggleSync.push({b:x, paint:p}); return x; };
const an=mkA(_arpNivTexte,_arpCycleNiv), ar=mkA(_arpRythmeTexte,_arpCycleRythme);
setTimeout(()=>{ if(b.parentNode){ b.after(an); an.after(ar); } else { toggles.appendChild(an); toggles.appendChild(ar); } },0);
})();
paint(); b.addEventListener("click",()=>{ const g=(typeof _activeGrid!=="undefined" && _activeGrid)||(typeof _selectedGrid!=="undefined" && _selectedGrid), dispo=_soloEcritDispo(g);
  _soloMode = _soloMode==="arpeges" ? (dispo?"ecrit":"impro") : (_soloMode==="ecrit" && dispo) ? "impro" : "arpeges"; _soloReset();''')
rep('''b.title="Écrit : le thème composé pour la grille. Improvisé : une phrase inventée qui appuie la note qui vient d'arriver.";''',
'''b.title="Écrit : le thème composé pour la grille. Improvisé : une phrase inventée qui appuie la note qui vient d'arriver. Arpèges : les arpèges des accords, niveau 1 à 5.";''')
# 5. paysage : le menu déroulant
rep('''[["ecrit","Solo : écrit"],["impro","Solo : improvisé"]].forEach(([v,l])=>{ const o=document.createElement("option"); o.value=v; o.textContent=l; sm.appendChild(o); });
        const paintM=()=>{ const g=(typeof _activeGrid!=="undefined" && _activeGrid)||null; const dispo=_soloEcritDispo(g);
          sm.style.display=dispo?"":"none"; sm.value=_soloMode; sm.disabled=!_gridSoloOn; };''',
'''[["ecrit","Solo : écrit"],["impro","Solo : improvisé"],["arpeges","Solo : arpèges"]].forEach(([v,l])=>{ const o=document.createElement("option"); o.value=v; o.textContent=l; sm.appendChild(o); });
        const paintM=()=>{ const g=(typeof _activeGrid!=="undefined" && _activeGrid)||null; const dispo=_soloEcritDispo(g);   // v1540 : toujours visible ; « écrit » caché sans thème
          sm.style.display=""; sm.options[0].hidden=!dispo; sm.value=(_soloMode==="ecrit"&&!dispo)?"impro":_soloMode; sm.disabled=!_gridSoloOn; };''')
rep('''        paintM(); _gridToggleSync.push({b:sm, paint:paintM}); grp.appendChild(sm);''',
'''        paintM(); _gridToggleSync.push({b:sm, paint:paintM}); grp.appendChild(sm);
        [["Niveau de l'arpège",[["auto","Arpèges solo : auto (1→5)"],...ARP_NIVEAUX.map(([n,l])=>[String(n),"Arpèges solo : "+n+" "+l])],()=>String(_soloArpNiv),v=>{ _soloArpNiv=v==="auto"?"auto":+v; try{ localStorage.setItem("gmmArpNiv",v); }catch(e){} }],
         ["Rythme de l'arpège",ARP_RYTHMES.map(([v,l])=>[v,"Rythme solo : "+l]),()=>_soloArpRythme,v=>{ _soloArpRythme=v; try{ localStorage.setItem("gmmArpRythme",v); }catch(e){} }]].forEach(([aria,opts,get,set])=>{   // v1540
          const s=document.createElement("select"); s.className="cp-voix"; s.setAttribute("aria-label",aria);
          opts.forEach(([v,l])=>{ const o=document.createElement("option"); o.value=v; o.textContent=l; s.appendChild(o); });
          const pa=()=>{ s.style.display=_soloMode==="arpeges"?"":"none"; s.value=get(); s.disabled=!_gridSoloOn; };
          s.addEventListener("click",e=>e.stopPropagation());
          s.addEventListener("change",()=>{ set(s.value); _arpLigne=null; if(typeof _gridSyncToggles==="function") _gridSyncToggles(); });
          pa(); _gridToggleSync.push({b:s, paint:pa}); grp.appendChild(s); });''')
open(sys.argv[2],'w',encoding='utf-8').write(t)
print('ok')
