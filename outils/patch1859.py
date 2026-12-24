# python3 outils/patch1859.py [base v1858] — Palette d'émotions : une liste, une fiche, une note qui change (maquette de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# choisir un son sans rejouer la mélodie de l'autre écran
r('return {note,taire,prete,choisir,sons:SONS,son:()=>son};','const regler=id=>{ taire(); son=id; try{ localStorage.setItem(CLE,id); }catch(e){} return prete(); };\n  return {note,taire,prete,choisir,regler,sons:SONS,son:()=>son};')
r('else if(o==="choix" && window._choix) _choix.rouvrir(); }','else if(o==="choix" && window._choix) _choix.rouvrir(); else if(o==="emotion" && window._emo) _emo.rouvrir(); }')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/emo1859/em.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/emo1859/em.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1858 · 24/12</div>','>v1859 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
