# python3 outils/patch1831.py [base v1830] — deux interfaces au choix, la dernière utilisée est gardée (page complète par défaut) ; la version visible dans l'écran unique (Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r(open('outils/ue1830/ue.js',encoding='utf-8').read(),open('outils/ue1831/ue.js',encoding='utf-8').read())
r('window._ue.ouvrir(); }catch(e){ console.warn(e); }   // v1827 : une grille s\'ouvre en un écran (debout)','window._ue.entree(); }catch(e){ console.warn(e); }   // v1831 : l\'interface choisie la dernière fois')
r('#ueVue .ue-titre i{','#ueVue .ue-tt{min-width:0;display:flex;flex-direction:column;} #ueVue .ue-tt small{font-size:11px;font-weight:600;line-height:1.1;white-space:nowrap;}\n#ueVue .ue-titre i{')
r('>v1830 · 23/12</div>','>v1831 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
