# python3 outils/patch1918.py [base v1917] — v1918 : dossier « ❤️ Préférées », en tête des dossiers, styles mélangés (idée de Jérémy, 27/12).
# Sa sélection (PREFEREES) est livrée avec l'app : tout le monde la voit. Le ♡ de chaque ligne et de l'écran d'une grille ajoute ou retire ; seul l'écart avec la sélection est gardé
# sur le téléphone (gmmPreferees = {plus, moins}), donc une grille ajoutée plus tard à PREFEREES arrive chez tout le monde. Les grilles restent aussi dans leur style.
import sys; sys.path.insert(0,'outils')
from recette import *
P='''cin-berceuse-chateau fus-carlton-sans-fondamentale cin-rondo-dorien-si rock-echhmaj-mixo-b2 fus-quartes-sowhat cin-echharm-lydien-2 fus-carlton-seule-dominante cin-japon-cinq-gammes rock-timmons-lumiere-la jz-sol-change-de-role cin-echmel-lydien-aug cin-echhmaj-lydien-aug-2'''.split()
assert len(set(P))==12
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'// v1903 — PROVISOIRE : « Refaites »','''// v1918 — « Préférées » : la sélection de Jérémy, tous styles mélangés, livrée à tout le monde ; le ♡ ajoute (en tête) ou retire. Le téléphone ne garde que l'écart : {plus:[…], moins:[…]}.
const PREFEREES="%s".split(" "), PREF_CLE="gmmPreferees";
let _prefs=null;
function _prefLire(){ if(_prefs) return _prefs; let o=null; try{ o=JSON.parse(localStorage.getItem(PREF_CLE)||"null"); }catch(e){} const L=x=>Array.isArray(x)?x.filter(i=>typeof i==="string"):[]; return _prefs={plus:L(o&&o.plus),moins:L(o&&o.moins)}; }
function _prefListe(){ const p=_prefLire(); return [...new Set(p.plus.concat(PREFEREES.filter(id=>!p.moins.includes(id))))]; }
function _estPreferee(id){ return _prefListe().includes(id); }
function _prefBasculer(id){ const p=_prefLire(), oui=!_estPreferee(id), sans=L=>L.filter(x=>x!==id); p.plus=sans(p.plus); p.moins=sans(p.moins); if(oui){ if(!PREFEREES.includes(id)) p.plus.unshift(id); } else if(PREFEREES.includes(id)) p.moins.push(id); try{ localStorage.setItem(PREF_CLE,JSON.stringify(p)); }catch(e){} return oui; }
function _prefPeindre(b,id){ const o=_estPreferee(id); b.textContent=o?"♥":"♡"; b.classList.toggle("aime",o); b.setAttribute("aria-pressed",String(o)); b.setAttribute("aria-label",o?"Retirer des Préférées":"Ajouter aux Préférées"); }
function _groupePreferees(){
const famDe={}, grids=[];
_prefListe().forEach(id=>{ const f=STYLE_FAMILIES.find(x=>(x.grids||[]).some(g=>g.id===id)); if(!f) return; grids.push(f.grids.find(g=>g.id===id)); famDe[id]=f; });
return grids.length ? {label:"❤️ Préférées", nouveautes:true, preferees:true, id:null, groove:null, grids, famDe} : null;
}
// v1903 — PROVISOIRE : « Refaites »'''%' '.join(P))
s=rep(s,'return [nv, _groupeRefaites(), sh].filter(Boolean).concat(base);','return [_groupePreferees(), nv, _groupeRefaites(), sh].filter(Boolean).concat(base);')
# --- la liste : un ♡ au bout de chaque ligne
s=rep(s,'#cgNombre{margin:0 0 8px;','''.cg-r{position:relative;} .cg-r>button{padding-right:50px !important;} .cg-ai{position:absolute;top:0;right:0;width:48px;height:100%;max-height:56px;} #cgListe .cg-aime{display:flex;align-items:center;justify-content:center;width:100%;height:100%;padding:0;border:0;border-radius:12px;background:none;color:#7d869b;font-size:22px;line-height:1;} #cgListe .cg-aime.aime{color:#ff5c7a;}
#cgNombre{margin:0 0 8px;''')
s=rep(s,'''if(x) x.scrollIntoView({block:"nearest"}); }); r.append(b);''','''if(x) x.scrollIntoView({block:"nearest"}); }); r.append(b); const co=E("button",null,"cg-aime"); _prefPeindre(co,g.id); co.addEventListener("click",()=>aimer(g,co)); const ca=E("span",null,"cg-ai"); ca.append(co); r.append(ca);''')
s=rep(s,'  // écouter : les premiers accords, à leur tempo,','''  // v1918 — ♡ : la ligne reste sous le doigt (on peut se raviser) ; les menus cachés suivent, car le dossier Préférées peut apparaître ou disparaître
  function aimer(g,b){ _prefBasculer(g.id); _prefPeindre(b,g.id); const l=_currentFamily.label, G=_groupesAxe(), i=G.findIndex(x=>x.label===l); fs.innerHTML=""; G.forEach((x,j)=>fs.append(new Option(x.label,j)));
    if(i<0){ taire(); ouvert=null; if(memo[_axe]===l){ delete memo[_axe]; garder(); } aller(0); if(cherche===null){ menu=true; parBouton=false; } rendre(true); return; } fs.value=String(i); entete(); }
  // écouter : les premiers accords, à leur tempo,''')
s=rep(s,'if(g) box.append(ligne(g)); }); liste.append(box);','if(g) box.append(ligne(g,_currentFamily.preferees?_currentFamily.famDe[g.id]:null)); }); liste.append(box);')
s=rep(s,'  function rendre(haut){ if(P.classList.contains("hidden")||!_currentFamily) return; const G=','  function rendre(haut){ if(!entete()) return; remplir(); if(haut){ const T=tuiles.firstChild; liste.scrollTop=0; const o=liste.querySelector(".cg-r.ouvert"); if(o) o.scrollIntoView({block:"center"}); const t=T.querySelector("[aria-pressed=true]"); if(t&&pays()) t.scrollIntoView({block:"nearest"}); } }\n  function entete(){ if(P.classList.contains("hidden")||!_currentFamily) return false; const G=')
s=rep(s,'''T.append(b); });
    remplir(); if(haut){ liste.scrollTop=0; const o=liste.querySelector(".cg-r.ouvert"); if(o) o.scrollIntoView({block:"center"}); const t=T.querySelector("[aria-pressed=true]"); if(t&&pays()) t.scrollIntoView({block:"nearest"}); } }''','''T.append(b); });
    return true; }''')
# --- l'écran d'une grille : un ♡ dans la barre du haut ; la page complète : le même, devant les étoiles
s=rep(s,'</select></div><button type="button" class="ue-rond ue-bleu" id="ueSortir"','</select></div><button type="button" class="ue-rond" id="ueCoeur"></button><button type="button" class="ue-rond ue-bleu" id="ueSortir"')
s=rep(s,'#ueVue .ue-bleu{color:#7aa5ff;}','#ueVue .ue-bleu{color:#7aa5ff;} #ueVue #ueCoeur{color:#9aa3b5;} #ueVue #ueCoeur.aime,.grid-toggle.aime{color:#ff5c7a;}')
s=rep(s,'    q("#ueRetour").addEventListener("click",','    q("#ueCoeur").addEventListener("click",e=>{ const g=G(); if(!g) return; _prefBasculer(g.id); _prefPeindre(e.currentTarget,g.id); });\n    if(typeof ResizeObserver==="function") new ResizeObserver(nomEntier).observe(q(".ue-titre"));\n    q("#ueRetour").addEventListener("click",')
s=rep(s,'  function titre(g){ E.querySelector(".ue-titre span")','  function titre(g){ _prefPeindre(E.querySelector("#ueCoeur"),g.id); E.querySelector(".ue-titre span")')
s=rep(s,'textContent=String(g.name||"").split(" — ")[0]; const s=E.querySelector("#ueGrilles")','textContent=String(g.name||"").split(" — ")[0]; nomEntier(); const s=E.querySelector("#ueGrilles")')
s=rep(s,'  function titre(g){','  function nomEntier(){ const t=E.querySelector(".ue-titre span"); t.style.fontSize=""; const l=t.clientWidth, w=t.scrollWidth; if(l&&w>l) t.style.fontSize=Math.max(13,Math.floor(parseFloat(getComputedStyle(t).fontSize)*l/w*10-1)/10)+"px"; }   // v1918 : le nom rétrécit un peu au lieu d\'être coupé par le ♡ ; refait dès que l\'écran reparaît ou change de largeur\n  function titre(g){')
s=rep(s,'''peindre();
avis.appendChild(etoiles);''','''peindre();
const coeur=document.createElement("button");   // v1918
coeur.className="grid-toggle"; coeur.style.cssText="padding:6px 12px;min-width:44px;font-size:1.25rem;line-height:1;flex:0 0 auto;"; _prefPeindre(coeur,gr.id);
coeur.addEventListener("click",()=>{ _prefBasculer(gr.id); _prefPeindre(coeur,gr.id); });
avis.appendChild(coeur);
avis.appendChild(etoiles);''')
s=rep(s,'>v1917 · 27/12</div>','>v1918 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
