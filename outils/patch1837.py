# python3 outils/patch1837.py [base v1836] — onglet Rythme : Rythmes / Ma batterie / Guitare, ▶ et tempo en haut (maquette A, choix de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('{k:"hihat",     short:"Charl.",','{k:"hihat",     short:"Charley",')
r('if(step!==_seqLastStep){\ncells.forEach(row=>{','if(step!==_seqLastStep){\nif(window._rythme && _rythme.tete) _rythme.tete(step);   // v1837\ncells.forEach(row=>{')
r('hint.textContent = `${g} · un tap fait tourner : fantôme → normal → accent → silence. Les niveaux sont relatifs à la frappe la plus forte du motif (appui long sur une case = vélocité exacte).`;','hint.textContent = `${g}. Touche une case plusieurs fois : léger, normal, accent, puis rien.`;')
r('bassOn:seqBassOn} : undefined','bassOn:seqBassOn && !(window._rythme && _rythme.auto && _rythme.auto())} : undefined')
r('  return {ouvrir, entree, fermer, maj, tempoDe, etat:','  return {ouvrir, entree, fermer, maj, tempoDe, regler:regleTempo, etat:')
r('if(b){ b.style.display="block"; b.textContent="\\u26a0 "+msg; }','if(b){ b.classList.remove("info"); b.style.display="block"; b.textContent="\\u26a0 "+msg; }')
r('if(b){ b.style.display="block"; b.style.color="#9bc4ff";','if(b){ b.classList.add("info"); b.style.display="block"; b.style.color="#9bc4ff";')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/rythme1837/ry.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/rythme1837/ry.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1836 · 23/12</div>','>v1837 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
