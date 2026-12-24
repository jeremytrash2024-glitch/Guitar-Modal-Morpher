# python3 outils/patch1850.py [base v1849] — Magic : quatre vues et Ma progression toujours en bas (maquette de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# changer de tonalité ou de mode ne vide plus Ma progression : chaque accord garde sa gamme
r('if(typeof renderChords==="function") renderChords();\n_magicClearProg();\n});\nms.addEventListener','if(typeof renderChords==="function") renderChords();\nif(!window._mgp) _magicClearProg();   // v1850\n});\nms.addEventListener')
r('  onChainChanged();\n}\n_magicClearProg();\n});\n_magicPickerBuilt=true;','  onChainChanged();\n}\nif(!window._mgp) _magicClearProg();   // v1850\n});\n_magicPickerBuilt=true;')
# couché : l'écran de suivi s'ouvre avec 🖼️ et se referme avec ←
r('&& typeof homeMode!=="undefined" && homeMode==="magic" && _magicLandItems().length>0','&& (!window._mgp || _mgp.grand())   // v1850\n&& typeof homeMode!=="undefined" && homeMode==="magic" && _magicLandItems().length>0')
r('barre.className="ml-barre"; o.appendChild(barre);\nconst res=','barre.className="ml-barre"; o.appendChild(barre);\nif(window._mgp){ const q=document.createElement("button"); q.type="button"; q.className="ml-retour"; q.textContent="←"; q.setAttribute("aria-label","Revenir à Magic"); q.addEventListener("click",()=>_mgp.reduire()); barre.appendChild(q); }   // v1850\nconst res=')
# la forme du rondo (A B A C A) n'est pas une suite de notes : le traducteur la laisse tranquille
r('<div id="rondoGen" class="mp-panel" hidden>','<div id="rondoGen" class="mp-panel" data-nofr hidden>')
r('t.className="ml-sec"; t.textContent=x.section;','t.className="ml-sec"; t.setAttribute("data-nofr",""); t.textContent=x.section;')
r('rq.className="ml-quoi"; rq.textContent=T.quoi;','rq.className="ml-quoi"; if(/^Rondo/.test(T.quoi)) rq.setAttribute("data-nofr",""); rq.textContent=T.quoi;')
r('cpt.id="mlCompteur"; cpt.textContent=','cpt.id="mlCompteur"; if(it.some(x=>x.section)) cpt.setAttribute("data-nofr",""); cpt.textContent=')
r('  if(sec.l) seg.dataset.section=sec.l;','  if(sec.l){ seg.dataset.section=sec.l; seg.setAttribute("data-nofr",""); }')
# vue d'ensemble ouverte pendant la lecture : la tonalité de Magic, pas celle de l'accord qui joue
r('const src=modeOf(appState.source);\nconst rootName=effSrcRoot();\n_ovSel=null;','const _tm=window._mgp&&homeMode==="magic"?_mgp.etat().ton:null;   // v1850\nconst src=_tm?SCALES[_tm.family].modes[_tm.idx]:modeOf(appState.source);\nconst rootName=_tm?_tm.root:effSrcRoot();\n_ovSel=null;')
r('>v1849 · 24/12</div>','>v1850 · 24/12</div>')
css=open('outils/magic1850/mg.css',encoding='utf-8').read(); js=open('outils/magic1850/mg.js',encoding='utf-8').read()
i=s.rindex('</body>'); s=s[:i]+'<style>'+css+'</style>\n<script>\n'+js+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
