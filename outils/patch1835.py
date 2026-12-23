# python3 outils/patch1835.py [base v1834] — Positions : le manche en haut ; une étude chargée depuis une grille ferme la grille et s'ouvre dans l'Étude modale (choix de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('_loadedStudyName=study.name;\n','''_loadedStudyName=study.name;
const enGrille=document.body.classList.contains("grid-mode");   // v1835 : la grille se ferme et laisse la place à l'étude
if(enGrille){ document.body.classList.remove("onglet-sans-manche"); applyHomeChoice("study"); }   // avant la chaîne : l'Étude modale remet d'abord celle de la dernière fois
''')
r('if(window._showTab) window._showTab("manche");\nsetTimeout(()=>{\nconst b=document.getElementById("board");','if(enGrille){ window.scrollTo(0,0); return; }\nif(window._showTab) window._showTab("manche");\nsetTimeout(()=>{\nconst b=document.getElementById("board");')
r('function rendreEtat(){','function rendreEtat(){\n try{ if(window._etudeChargee) window._etudeChargee(); }catch(e){}   // v1835')
r('b.textContent=OVERLAY_TEXTE[_duoOverlay];','b.textContent={aucune:"Harmoniser : non",tierce:"Harmoniser : à la tierce",sixte:"Harmoniser : à la sixte"}[_duoOverlay];   // v1835 : « Aucun » ne disait pas de quoi')
r('id="npsOverlayBtn">Aucun</button>','id="npsOverlayBtn">Harmoniser : non</button>')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/pos1835/pos.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/pos1835/pos.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1834 · 23/12</div>','>v1835 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
