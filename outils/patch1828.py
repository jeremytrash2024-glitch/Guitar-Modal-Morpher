# python3 outils/patch1828.py [base v1827] — un écran : taille des accords au choix, du plus gros au plus petit (Jérémy : « plusieurs écrans du plus gros au plus petit » ; choix : les accords seulement, un bouton qui tourne) ; Rafales éteint l'Exercice (l'inverse existait déjà)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r(open('outils/ue1827/ue.js',encoding='utf-8').read(),open('outils/ue1828/ue.js',encoding='utf-8').read())
r('height:28px;flex:none;position:relative;padding:0 46px;','height:28px;flex:none;position:relative;padding:0 72px 0 8px;')
r('top:-4px;width:44px;height:36px;padding:0;','top:-4px;width:66px;height:36px;padding:0;font-size:15px;font-weight:700;')
i=s.index('#ueVue .ue-duo{'); j=s.index('#ueVue .ue-carte{',i); s=s[:i]+s[j:]
r('#ueVue .ue-tout .ue-carte.ici{color:#fff;}','#ueVue .ue-tout .ue-carte.ici{color:#fff;border-color:#3f78e8;}\n#ueVue .ue-gros .ue-carte{border-radius:14px;padding:4px;}\n#ueVue .ue-cote .ue-carte{flex-direction:row;gap:4px;}\n#ueVue .ue-cote .ue-carte .ue-nom{flex:1;min-width:0;text-align:center;}\n#ueVue .ue-cote .ue-carte .ue-dia{flex:0 0 var(--ue-ld,120px);width:var(--ue-ld,120px);height:100%;}\n#ueVue .ue-nom small{display:block;margin-top:8px;font-size:15px;font-weight:600;color:#a9b0c0;letter-spacing:0;overflow:hidden;text-overflow:ellipsis;}')
i=s.index('#ueVue .ue-noms{'); j=s.index('}',i); s=s[:i]+'#ueVue .ue-noms{flex:none;display:grid;grid-auto-flow:column;gap:4px;padding:0;border:0;background:transparent;overflow-x:auto;overscroll-behavior:contain;scrollbar-width:none;width:100%;'+s[j:]
r('#ueVue .ue-noms span{height:25px;} #ueVue .ue-noms{max-height:54px;}','#ueVue .ue-noms span{height:26px;}')
r('v=>{ _gridRafOn=v; if(v) _soloReset(); if(typeof _gridSyncToggles','v=>{ if(v && _gridAToi) window._aToi.regler(false); _gridRafOn=v; if(v) _soloReset(); if(typeof _gridSyncToggles')
r('_gridRafOn=!_gridRafOn; if(_gridRafOn) _soloReset(); paintR();','_gridRafOn=!_gridRafOn; if(_gridRafOn && _gridAToi) window._aToi.regler(false); if(_gridRafOn) _soloReset(); paintR();')
r('>v1827 · 23/12</div>','>v1828 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
