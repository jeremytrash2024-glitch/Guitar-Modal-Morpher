# python3 outils/patch1873.py — Mes données : 💾 Enregistrer / ↩ Remettre, en bas de l'accueil (premortem du 25/12, point 2)
P='essai/complet.html'; s=open(P,encoding='utf-8').read(); L=lambda f:open('outils/sauve1873/'+f,encoding='utf-8').read()
assert s.count('>v1872 · 25/12</div>')==1; s=s.replace('>v1872 · 25/12</div>','>v1873 · 25/12</div>')
i=s.rindex('</body>'); s=s[:i]+'<style>'+L('sv.css')+'</style>\n<script>\n'+L('sv.js')+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
