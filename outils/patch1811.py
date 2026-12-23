# python3 outils/patch1811.py [base v1810] — ⚡ Rafales : dès que le bouton est allumé, même pendant l'intro (rythmique seule) ; visible aussitôt, effacée quand on l'éteint
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r('if(_tourI<0) return;\nlet evs;','if(_tourI<0 && !_gridRafOn) return;   // v1811 : les Rafales jouent même pendant l\'intro (Jérémy)\nlet evs;')
V='if(window._rafG){ if(_gridRafOn) window._rafG.renouveler(); else window._rafG.effacer(); }'
r('_gridRafOn=v; if(v) _soloReset(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); }','_gridRafOn=v; if(v) _soloReset(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); '+V+' }')
r('if(_gridRafOn) _soloReset(); paintR(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); }','if(_gridRafOn) _soloReset(); paintR(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); '+V+' }')
# noms que kvParseChord ne lit pas (« Am7(no5) »…) : fondamentale du nom, notes du doigté (_sfAcc, v1738)
r('function _rafCible(c){\n  const k=(typeof kvParseChord==="function") ? kvParseChord(c && c.name) : null;','function _rafCible(c){\n  const k=_sfAcc(c);')
r('_k=_arp && typeof kvParseChord==="function" ? kvParseChord(ch.name) : null;','_k=_arp ? _sfAcc(ch) : null;')
r('function lab(m, c){ const k=(typeof kvParseChord==="function")?kvParseChord(c && c.name):null;','function lab(m, c){ const k=_sfAcc(c);')
r('>v1810 · 23/12</div>','>v1811 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
