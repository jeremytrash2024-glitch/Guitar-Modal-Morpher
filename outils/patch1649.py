#!/usr/bin/env python3
"""v1649 — l'accueil défile avec la page (plus de « tout est figé » dans la fenêtre de l'app Claude).
Cause : #homeScreen était une couche fixe qui défilait à l'intérieur d'elle-même (overflow-y:auto) pendant que le
corps était bloqué (body.home-open{overflow:hidden}). Dans un cadre qui prend la hauteur de son contenu (aperçu
d'artefact de l'app Claude), le doigt fait défiler cette couche intérieure de quelques pixels et la page ne bouge pas.
Désormais, accueil ouvert : #homeScreen est dans le flux et c'est la page qui défile ; l'app (.wrap) reste construite
(même largeur, pour les mesures) mais invisible et intouchable derrière. Position de défilement : 0 à chaque écran de
l'accueil, et l'app retrouve la sienne au retour."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1648 · 09/12</div>', '>v1649 · 09/12</div>')
CSS = ('/* v1649 — accueil dans le flux : c\'est la page qui défile (cadre de l\'app Claude, texte agrandi) */\n'
 'body.home-open{overflow:visible !important;}\n'
 'body.home-open #homeScreen:not(.hidden){position:relative;inset:auto;overflow:visible;}\n'
 'body.home-open .wrap{position:fixed !important;inset:0;visibility:hidden;pointer-events:none;overflow:hidden;}\n')
rep('/* v1648 — crédits en bas de l\'accueil', CSS + '/* v1648 — crédits en bas de l\'accueil')
JS = ('<script>/* v1649 — défilement : 0 à chaque écran de l\'accueil, l\'app retrouve sa position au retour */\n'
 '(function(){ const hs=document.getElementById("homeScreen"); if(!hs) return;\n'
 '  const accueil=()=>document.body.classList.contains("home-open") && !hs.classList.contains("hidden");\n'
 '  let appY=0, etait=accueil(), vue="";\n'
 '  const vueAccueil=()=>[...hs.children].filter(e=>e.id && !e.classList.contains("hidden")).map(e=>e.id).join(",");\n'
 '  addEventListener("scroll",()=>{ if(!accueil()) appY=scrollY; },{passive:true});\n'
 '  const voir=()=>{ const a=accueil();\n'
 '    if(a!==etait){ etait=a; vue=a?vueAccueil():""; if(a) scrollTo(0,0); else requestAnimationFrame(()=>scrollTo(0,appY)); return; }\n'
 '    if(a){ const v=vueAccueil(); if(v!==vue){ vue=v; scrollTo(0,0); } } };\n'
 '  const mo=new MutationObserver(voir); mo.observe(document.body,{attributes:true,attributeFilter:["class"]});\n'
 '  mo.observe(hs,{attributes:true,attributeFilter:["class"],subtree:true});\n'
 '  vue=vueAccueil(); })();\n</script>\n</body>')
i = s.rfind('</body>'); s = s[:i] + JS + s[i+len('</body>'):]
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
