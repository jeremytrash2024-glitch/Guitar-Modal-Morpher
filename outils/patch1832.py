# python3 outils/patch1832.py [base v1831] — page complète rangée, un instrument par ligne ; ▶ juste sous le manche (Jérémy, maquette validée)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('_rgcPompe(gr,card);\nprogBox.appendChild(card);\n}','_rgcPompe(gr,card);\nif(window._rang) window._rang.jouer(card);\nprogBox.appendChild(card);\nif(window._rang) setTimeout(()=>{ try{ if(card.isConnected) window._rang.ranger(gr,card); }catch(e){ console.warn(e); } },0);   // v1832 : après les boutons posés en différé (niveau et voix du Solo)\n}')
r('function renderChords(){\nif(_activeGrid){ renderGridChords(_activeGrid); return; }','function renderChords(){\nif(_activeGrid){ renderGridChords(_activeGrid); return; }\nif(window._rang) window._rang.vider();   // v1832 : plus de grille, plus de ▶ sous le manche')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/rang1832/rang.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/rang1832/rang.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1831 · 23/12</div>','>v1832 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
