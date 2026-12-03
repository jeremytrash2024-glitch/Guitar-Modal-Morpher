# v1573 — Gamme + arpège : les notes hors arpège moins transparentes (Jérémy : « un peu plus visibles ») ; le bouton du paysage ne déborde plus
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('if(_arpFade) g.setAttribute("opacity","0.22");','if(_arpFade) g.setAttribute("opacity","0.45");   // v1573 : 0,22 → 0,45 (Jérémy)')
rep('#ltArp{left:max(6px, env(safe-area-inset-left, 0px));font-size:.66rem;line-height:1.05;text-align:center;white-space:normal;}   /* v1572 */',
    '#ltArp{left:max(6px, env(safe-area-inset-left, 0px));font-size:10px;line-height:1.05;text-align:center;white-space:normal;overflow:hidden;padding:0 2px;}   /* v1572 ; v1573 : taille fixe, le texte débordait sur le téléphone */')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1573.json','w'),ensure_ascii=False); print("ok",len(E))
