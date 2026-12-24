# python3 outils/patch1843.py [base v1842] — Arpège et gammes (Penta ↔ Accords) : un accord à la fois, sur un écran, couché et debout
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# le manche de Couleurs modales (v1842) devient un dessin réutilisable : place, notes, couleur et chiffres donnés par l'écran
r('if(!pays() || z.width<50 || z.height<50) return null;\n    const L=pos.filter(Array.isArray).flat(),','if(!pays() || z.width<50 || z.height<50) return null; return dessin(z,pos,tun,rootPc,pc=>charPc!==null && charPc!==undefined && pc===charPc,(f,pc)=>_npsDotLabel(f,pc,rootPc,degRoot,force)); }\n  function dessin(z,pos,tun,rootPc,coul,chiffre,cadre){\n    const L=cadre||pos.filter(Array.isArray).flat(),')
r('C=!R && charPc!==null && charPc!==undefined && pc===charPc, lab=_npsDotLabel(f,pc,rootPc,degRoot,force), cy','C=!R && coul(pc), lab=chiffre(f,pc), cy')
r('return {manche, vue:()=>vue, reglages};','return {manche, dessin, vue:()=>vue, reglages};')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/arpgam1843/pg.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/arpgam1843/pg.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1842 · 24/12</div>','>v1843 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
