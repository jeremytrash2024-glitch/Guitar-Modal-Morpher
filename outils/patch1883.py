# python3 outils/patch1883.py — Chromatismes, étape 4 (Jérémy) : le clic au choix (Woodblock par défaut, les sons du métronome), 👂 Écouter la phrase attendue tout de suite, 👣 Pas à pas geste par geste
P='essai/complet.html'; s=open(P,encoding='utf-8').read(); L=lambda f:open('outils/chroma1876/'+f,encoding='utf-8').read()
def bloc(debut,fin,neuf):
    global s; assert s.count(debut)==1,(s.count(debut),debut); i=s.index(debut); k=s.index(fin,i); s=s[:i]+neuf+s[k:]
bloc('/* v1876 — CHROMATISMES','</style>',L('cr.css')); bloc('// v1876 — CHROMATISMES','</script>',L('cr.js'))
a='>v1882 · 25/12</div>'; assert s.count(a)==1; s=s.replace(a,'>v1883 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
