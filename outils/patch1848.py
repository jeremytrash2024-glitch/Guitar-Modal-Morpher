# python3 outils/patch1848.py [base v1847] — Choisir une grille : tuiles, liste, écouter, chercher (maquette A de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# ← : une grille ouverte depuis la liste ramène à la liste
r('const o=origine; showHome(); if(o==="penta" && window._pentagam) _pentagam.rouvrir(); }','const o=origine; showHome(); if(o==="penta" && window._pentagam) _pentagam.rouvrir(); else if(o==="choix" && window._choix) _choix.rouvrir(); }   // v1848')
r('  retour.pile=()=>','  retour.depuis=x=>{ pile=[]; origine=x; };   // v1848\n  retour.pile=()=>')
# les leçons, avec leurs accents
for a,b in (('🌗 Mineur melodique','🌗 Mineur mélodique'),('🎻 Cordes a vide & bourdons','🎻 Cordes à vide & bourdons'),('🪜 Basses & pedales','🪜 Basses & pédales'),('⏱ Metrique','⏱ Métrique'),('🔗 Diminue & chromatisme','🔗 Diminué & chromatisme'),('🌑 Modal — tenir sans resoudre','🌑 Modal — tenir sans résoudre')): r('label:"'+a+'"','label:"'+b+'"')
r('>v1847 · 24/12</div>','>v1848 · 24/12</div>')
css=open('outils/choix1848/cg.css',encoding='utf-8').read(); js=open('outils/choix1848/cg.js',encoding='utf-8').read()
i=s.rindex('</body>'); s=s[:i]+'<style>'+css+'</style>\n<script>\n'+js+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
