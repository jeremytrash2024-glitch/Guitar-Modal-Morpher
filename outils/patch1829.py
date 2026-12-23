# python3 outils/patch1829.py [base v1828] — un écran : parcourir les écrans en pause (‹ › ou glisser), ▶ part de l'accord encadré ; la tonique et le mode de deux couleurs (Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r(open('outils/ue1828/ue.js',encoding='utf-8').read(),open('outils/ue1829/ue.js',encoding='utf-8').read())
i=s.index('#ueVue .ue-mode{'); j=s.index('#ueVue .ue-bascule{',i)
s=s[:i]+"""#ueVue .ue-mode{display:flex;align-items:center;gap:4px;height:34px;flex:none;}
#ueVue .ue-lib{flex:1;min-width:0;display:flex;align-items:baseline;justify-content:center;gap:.45em;white-space:nowrap;font-size:17px;}
#ueVue .ue-lib b{min-width:0;font-weight:700;color:#f2f4f8;overflow:hidden;text-overflow:ellipsis;}
#ueVue .ue-lib b i{font-style:normal;color:#f5c518;}
#ueVue .ue-lib em{font-style:normal;font-size:.82em;color:#c3a6ff;flex:none;}
#ueVue .ue-fl{width:36px;height:34px;flex:none;padding:0 0 3px;border:0;border-radius:10px;background:#17191f;color:#7aa5ff;font-size:24px;line-height:1;font-weight:700;}
#boardScaleNow .mod,#gridScaleNow .mod{color:#f2f4f8;}
body.in-app.grid-mode.gm-grille.ue #ueVue .ue-accords,body.in-app.grid-mode.gm-grille.ue #boardScroll{touch-action:pan-y;}
"""+s[j:]
r('#ueVue .ue-bascule{position:absolute;right:0;top:-4px;width:66px;height:36px;','#ueVue .ue-bascule{flex:none;width:60px;height:34px;')
r('#ueVue .ue-noms span{height:26px;}','#ueVue .ue-noms span{height:26px;} #ueVue .ue-mode{height:29px;} #ueVue .ue-fl,#ueVue .ue-bascule{margin:-2px 0;}')
r('>v1828 · 23/12</div>','>v1829 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
