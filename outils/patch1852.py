# python3 outils/patch1852.py [base v1851] — Couleurs modales debout : tout sur un écran (maquette A de Jérémy), sur le moteur de la vue couchée (v1842)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('P=$("modalColorPanel"), pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches,','P=$("modalColorPanel"), haut=()=>matchMedia("(orientation:portrait) and (max-width:700px)").matches, pays=()=>matchMedia("(orientation:landscape) and (max-height:600px), (orientation:portrait) and (max-width:700px)").matches,   // v1852 : debout aussi\n   ')
# les cartes : longueur du nom du mode ; debout, le premier accord est déjà choisi
r('{ const a=renderModalColor; renderModalColor=function(){ const r=a.apply(this,arguments); cartes(); return r; }; }','''{ const a=renderModalColor; renderModalColor=function(){ const r=a.apply(this,arguments); cartes(); document.querySelectorAll("#modalColorChords .mc-chord").forEach(c=>{ const m=c.querySelector(".mc-mode"), y=c.querySelector(".mc-sym"); c.style.setProperty("--mo",Math.max(8,m?m.textContent.length:0)); if(haut()&&y) c.style.setProperty("--n",Math.max(7,y.textContent.length)); }); if(haut() && !_modalPlayTimer && _modalSeq && _modalSeq.nSteps) _modalSeq.activate(0,true); titre(); return r; }; }
  // debout : l'accord en grand, sa couleur, et « Doigté 2 / 7 » entre ‹ et ›
  function titre(){ const box=$("modalColorJoue"), J=_mcJoueInfo(_mcJoueIdx); ["clTit","clCompte","clSorte"].forEach(i=>{ const e=$(i); if(e) e.remove(); }); if(!J||!haut()) return; const c=$("modalColorChords").children[_mcJoueIdx], T=E("div"), n=E("strong"), l=E("span"), m=c?c.querySelector(".mc-mode").textContent:"", q=c?c.querySelector(".mc-pill"):null, t=$("modalColorCouleur").textContent; T.id="clTit"; T.setAttribute("data-nofr",""); n.textContent=J.sym; n.style.setProperty("--n",Math.max(6,J.sym.length));
    l.append(m.charAt(0).toLowerCase()+m.slice(1)); if(q&&!q.classList.contains("mc-calme")){ const x=/ de (\\S+) \\(/.exec(t), z=/\\(([^)]+)\\)\\s*$/.exec(t), b=E("b"), e=E("em"); b.textContent=q.textContent; l.append(", la ",b); if(x) l.append(" de "+x[1]); if(z){ e.textContent=" ("+z[1]+")"; l.append(e); } } else if(q) l.append(q.textContent==="repos"?", c'est le repos":", accord de passage"); T.append(n,l); box.prepend(T);
    const k=E("div"), g=E("div"); k.id="clCompte"; k.textContent=J.formes.length?"Doigté "+(J.idx+1)+" / "+J.formes.length:""; g.id="clSorte"; g.textContent=J.forme?J.forme.label:"Pas de forme connue pour cet accord"; const j=box.querySelector(".mc-joue"); if(j){ j.after(k,g); } else box.append(g); const b=box.querySelector("div:last-child>.mc-transport"); if(b&&/^🎓/.test(b.textContent)){ b.setAttribute("aria-label",b.textContent.slice(3)); b.textContent="🎓 Arpège et gammes"; } }
  { const a=_mcCouleurTxt; _mcCouleurTxt=function(){ const r=a.apply(this,arguments); if(haut()&&_modalSeq) titre(); return r; }; }''')
r('s.setAttribute("viewBox",`-10 ${v[1]} 130 ${v[3]}`); } return r; }; }   // le numéro de case était mordu par la pastille','s.setAttribute("viewBox",`-10 ${v[1]} 130 ${v[3]}`); } titre(); return r; }; }   // le numéro de case était mordu par la pastille')
r('if(!P.classList.contains("hidden")){ ranger(); redessiner(); } },90); }); sync();','if(!P.classList.contains("hidden")){ ranger(); _mcJoueRender(); redessiner(); } },90); }); sync();')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/coul1852/cd.css',encoding='utf-8').read()+'</style>\n'+s[k:]
r('>v1851 · 24/12</div>','>v1852 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
