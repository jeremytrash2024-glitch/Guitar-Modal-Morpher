# python3 outils/patch1834.py [base v1833] — onglet Entraîn. : une barre, un outil à la fois ; Rafales, manche et ▶ en haut ; Études en liste ; longs textes derrière ? (maquette B, choix de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# Positions
r('<summary aria-label="Entraînement" title="Entraînement">🎯 <span class="acc-lbl" id="npsSectionTitle">Entraînement</span></summary>','<summary aria-label="Positions" title="Positions">🎯 <span class="acc-lbl" id="npsSectionTitle">Positions</span></summary>')
# Études : une liste, un seul nom ouvert
i=s.index('const card=document.createElement("div");\ncard.className="study-card";'); j=s.index('card.appendChild(head);\nconst desc=',i)
s=s[:i]+'''const card=document.createElement("div");
card.className="study-card"+(s.name===_studyOuverte?" ouvert":"");   // v1834 : une ligne par étude, on touche pour l'ouvrir
if(s.name===_loadedStudyName) card.classList.add("loaded");
const head=document.createElement("button");
head.type="button"; head.className="study-head"; head.setAttribute("aria-expanded",s.name===_studyOuverte?"true":"false");
head.innerHTML=`<span><span class="study-name">${s.name}</span><span class="study-tags">${s.tags}</span></span>`;
const badge=(t,c)=>{ const b=document.createElement("span"); b.className="study-badge"+(c||""); b.textContent=t; head.appendChild(b); };
if(s.name===_loadedStudyName) badge("✓ Chargée"," loaded-badge"); else if(score>0 && rank===0) badge("Conseillée");
const fl=document.createElement("i"); fl.textContent=s.name===_studyOuverte?"▴":"▾"; head.appendChild(fl);
const corps=document.createElement("div"); corps.className="study-corps";
head.addEventListener("click",()=>{ _studyOuverte=_studyOuverte===s.name?"":s.name; [...box.children].forEach(c=>{ const o=c===card && !!_studyOuverte; c.classList.toggle("ouvert",o); const h=c.querySelector(".study-head"); h.setAttribute("aria-expanded",o?"true":"false"); h.querySelector("i").textContent=o?"▴":"▾"; });
if(_studyOuverte){ const y=head.getBoundingClientRect().top; if(y<0) scrollBy(0,y-12); } });
'''+s[j:]
k=s.index('box.appendChild(card);\n});\n}\nlet _loadedStudyName=null;',i); t=s[i:k]
for a,b in [('card.appendChild(head);','card.append(head,corps);'),('card.appendChild(desc);','corps.appendChild(desc);'),('card.appendChild(chips);','corps.appendChild(chips);'),('card.appendChild(deg);','corps.appendChild(deg);'),('card.appendChild(btn);','corps.appendChild(btn);')]:
    assert t.count(a)==1,a; t=t.replace(a,b)
s=s[:i]+t+s[k:]
r('let _loadedStudyName=null;','let _loadedStudyName=null, _studyOuverte="";')
# Oreille : une ligne courte, le reste derrière ?
r('''<p class="analysis mem-suivi">'+(e.cercle<O.length?(\'🔒 Le mode suivant''','''<p class="analysis mem-suivi">'+(e.cercle<O.length?\'🔒 \':\'\')+_memProgres()+\'</p><p class="analysis mem-long">'+(e.cercle<O.length?(\'🔒 Le mode suivant''')
r('<p class="analysis">Ici, rien à deviner','<p class="analysis mem-long">Ici, rien à deviner')
r('''<p class="analysis">L\\'app choisit un mode''','''<p class="analysis mem-long">L\\'app choisit un mode''')
# Oreille : A et B étaient traduits en « La » et « Si » (la mise en français des notes), alors que tout est sur Mi
r('<b>A</b> \'+sel("memSelA"','<b>①</b> \'+sel("memSelA"'); r('<b>B</b> \'+sel("memSelB"','<b>②</b> \'+sel("memSelB"')
r('<p class="mem-mini-lbl"><b>A</b> — ','<p class="mem-mini-lbl"><b>①</b> '); r('<p class="mem-mini-lbl"><b>B</b> — ','<p class="mem-mini-lbl"><b>②</b> '); r(' En B, tu peux aussi prendre',' En ②, tu peux aussi prendre')
r('aria-label="Écouter A"','aria-label="Écouter le premier mode"'); r('aria-label="Écouter B"','aria-label="Écouter le second mode"')
# Rafales : ordre des commandes
i=s.index(' p.innerHTML=`<h1>⚡ Rafales</h1>'); j=s.index('<button class="back-fab" id="rfBackBtn"',i); v=s[i:j]
import re
P1,P2=re.findall(r'<p class="rf-p.*?</p>',v,re.S)
for a,b in [('(en jaune, sous le manche)','(en jaune)'),('où le palier 3 serait juste un peu trop rapide','où 7 notes seraient juste un peu trop rapides')]:
    assert P2.count(a)==1,a; P2=P2.replace(a,b)
s=s[:i]+''' p.innerHTML=`<div class="rf-tete"><div><h1>⚡ Rafales</h1><div id="rfRafale"></div></div><button type="button" class="en-aide" id="rfAide" aria-pressed="false" aria-label="Expliquer">?</button></div>
 '''+P1+'\n '+P2+'''
 <div id="rfManche"></div>
 <div class="rf-g rf-jeu"><button class="mc-transport" id="rfGo">&#9654; Rafales</button><button class="mc-transport" id="rfSens"></button></div>
 <div class="rf-g rf-tps"><button class="rf-fl" id="rfTm" aria-label="Moins vite">−</button><span class="rf-dim" id="rfTempo"></span><button class="rf-fl" id="rfTp" aria-label="Plus vite">+</button><button class="mc-transport" id="rfClic"></button></div>
 <div class="rf-g" id="rfPaliers"></div>
 <div class="rf-g rf-dep"><span class="rf-dim" id="rfPos"></span><button class="rf-fl" id="rfPosM" aria-label="Position précédente">‹</button><button class="rf-fl" id="rfPosP" aria-label="Position suivante">›</button></div>
 <div class="rf-titre">La gamme</div>
 <div class="rf-g"><select id="rfTon" aria-label="Tonique"></select></div>
 <div class="rf-g" id="rfModes"></div>
 <div class="rf-titre">Ce qu'on joue</div>
 <div class="rf-g" id="rfMat"></div>
 <div class="rf-g" id="rfCordes"></div>
 '''+s[j:]
r('b.textContent="Palier "+(i+1)+" · "+n+" notes"; b.addEventListener("click",()=>{ RF.palier=i+1;','b.textContent=n+" notes"; b.setAttribute("aria-label","Palier "+(i+1)+" : "+n+" notes"); b.addEventListener("click",()=>{ RF.palier=i+1;')
r('b.textContent=[CORDE[c],CORDE[c+1],CORDE[c+2]].map(x=>x.split(" ")[0]).join(" · ");','b.textContent=[CORDE[c],CORDE[c+1],CORDE[c+2]].map(x=>x.split(" ")[0]).join(" ");')
r('[["gamme","Gamme"],["triade","Arpège · triade"],["7e","Arpège · 7e"]].forEach(([x,t])=>{ const b=document.createElement("button"); b.className="rf-choix";','[["gamme","Gamme"],["triade","Arpège triade"],["7e","Arpège 7e"]].forEach(([x,t])=>{ const b=document.createElement("button"); b.className="rf-choix";')
r(' $("rfGo").addEventListener("click", lancer);',' $("rfGo").addEventListener("click", lancer);\n $("rfAide").addEventListener("click",()=>{ const v=p.classList.toggle("aide"); $("rfAide").setAttribute("aria-pressed",v?"true":"false"); });   // v1834')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/entrain1834/en.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/entrain1834/en.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1833 · 23/12</div>','>v1834 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
