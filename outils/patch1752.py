import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1752 — Jérémy, après écoute de la v1751 : « très bien », la nappe un poil plus forte par défaut (choix : +1,5 dB, toutes les nappes)
#   et le raccourci aussi en paysage (choix : en tête du panneau 🎚).
rep('>v1751 · 21/12</div>','>v1752 · 21/12</div>')
rep('let _nappeEtagere=null, _nappeVoileNode=null, _routeNappeVoile=false;',
    'let _nappeEtagere=null, _nappeVoileNode=null, _routeNappeVoile=false;\nconst NAPPE_DEFAUT_DB=1.5;   // v1752 : toute la nappe +1,5 dB par défaut (Jérémy : « un poil plus fort ») ; le volume nappe 100 % vaut ce niveau\nfunction _nappeDefaut(){ return Math.pow(10, NAPPE_DEFAUT_DB/20); }')
rep('if(_nappeBusNode) _nappeBusNode.gain.value=_nappeNiveau*_nappeCorr()*_nappeVol; }',
    'if(_nappeBusNode) _nappeBusNode.gain.value=_nappeNiveau*_nappeCorr()*_nappeVol*_nappeDefaut(); }')
rep('_nappeBusNode.gain.value=_nappeNiveau*_nappeCorr()*_nappeVol;   // réglable en console',
    '_nappeBusNode.gain.value=_nappeNiveau*_nappeCorr()*_nappeVol*_nappeDefaut();   // v1752 : × +1,5 dB par défaut ; réglable en console')
# raccourci en tête du panneau 🎚 du paysage
rep('    construit=true; }', '    pan.insertBefore(_nappeRaccourci({id:"nappeRacPaysage"}), pan.firstChild);   // v1752 : raccourci nappe en tête du panneau 🎚\n    construit=true; }')
rep('#couchesPanel .cp-ch.on{background:#f5c518;border-color:#f5c518;color:#111;}',
    '''#couchesPanel .cp-ch.on{background:#f5c518;border-color:#f5c518;color:#111;}
#couchesPanel .nappe-rac{flex:0 0 100%;flex-wrap:nowrap;margin:0 0 2px;}
#couchesPanel .nappe-rac-lb{flex:0 0 auto;margin:0 4px 0 0;font-size:.8rem;}
#couchesPanel .nappe-rac-b{flex:0 0 auto;padding:7px 14px !important;border-radius:999px;font-weight:700;}
#couchesPanel .nappe-rac-b.on{background:#f5c518;border-color:#f5c518;color:#111;}''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
