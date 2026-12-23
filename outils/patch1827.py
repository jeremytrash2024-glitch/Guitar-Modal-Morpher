# python3 outils/patch1827.py [base v1826] — une grille en un écran (Jérémy) : téléphone debout, une grille s'ouvre sur une vue sans défilement (outils/ue1827/) ; page complète inchangée, bouton bleu pour y revenir
import sys,re
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
css=open('outils/ue1827/ue.css',encoding='utf-8').read(); js=open('outils/ue1827/ue.js',encoding='utf-8').read()
i=s.index('#couchesPanel .cp-ch{display:flex;'); j=s.index('#couchesBtn{display:none;}',i); pan=s[i:j]; assert pan.count('{')==pan.count('}') and '@media' not in pan   # le panneau 🎚 n'avait de style qu'en paysage
css=css.replace('@@PANNEAU@@',pan.strip())
k=s.rindex('</body>'); s=s[:k]+'<style>'+css+'</style>\n<script>\n'+js+'</script>\n'+s[k:]
r('d.parentNode.insertBefore(c, d);\n}\n}\nfunction enterApp(){','d.parentNode.insertBefore(c, d);\n}\ntry{ if(window._ue) window._ue.ouvrir(); }catch(e){ console.warn(e); }   // v1827 : une grille s\'ouvre en un écran (debout)\n}\nfunction enterApp(){')
r('if(gr.tempo){\nbackingBpm=gr.tempo;','if(gr.tempo){\nbackingBpm=window._ue ? window._ue.tempoDe(gr) : gr.tempo;   // v1827 : le tempo réglé sur l\'écran de la grille tient à la reprise')
r('_allumerPuce(_gridAudibleIdx);\nif(window._aToi)','_allumerPuce(_gridAudibleIdx);\nif(window._ue) setTimeout(()=>window._ue.maj(),0);   // v1827\nif(window._aToi)')
r('>v1826 · 23/12</div>','>v1827 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
