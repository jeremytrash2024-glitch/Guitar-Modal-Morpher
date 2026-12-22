import sys
# appel : python3 outils/patch1777.py 4.5 4
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1777 — basse plus forte au haut-parleur du téléphone sur « La forme à deux noms » et « Sortir d'un demi-ton » (Jérémy, HP).
# basseDbSynth agit AVANT le compresseur et la saturation de la basse : +1,4 dB n'en donnait plus que +0,3. basseSortieDb agit après.
rep('>v1776 · 22/12</div>','>v1777 · 22/12</div>')
rep('_lim.connect(_amBus().bass);\n','window._bassSortie=ctx.createGain(); _lim.connect(window._bassSortie); window._bassSortie.connect(_amBus().bass);   // v1777\n')
rep('_basseDiag.appels++;\n','''_basseDiag.appels++;
try{ _getBassComp(); const sd=(typeof _activeGrid!=="undefined" && _activeGrid && typeof _activeGrid.basseSortieDb==="number") ? Math.pow(10,_activeGrid.basseSortieDb/20) : 1; if(window._bassSortie && Math.abs(window._bassSortie.gain.value-sd)>1e-3) window._bassSortie.gain.value=sd; }catch(e){}   // v1777 : volume de la basse après son compresseur, par grille
''')
rep('rythmeDb:-9, basseDbSynth:12.6,','rythmeDb:-9, basseDbSynth:12.6, basseSortieDb:%s,'%sys.argv[1])
rep('rythmeDb:-7, basseDbSynth:12.6,','rythmeDb:-7, basseDbSynth:12.6, basseSortieDb:%s,'%sys.argv[2])
open(p,'w',encoding='utf-8').write(s); print("ok")
