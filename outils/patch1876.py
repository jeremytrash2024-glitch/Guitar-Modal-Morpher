# python3 outils/patch1876.py — Chromatismes dans l'onglet Entraîn. (maquette acceptée par Jérémy) ; quatre sons abîmés remplacés par l'original (sons-1876.json, tirés de gleitz/midi-js-soundfonts)
import json,re
P='essai/complet.html'; s=open(P,encoding='utf-8').read(); L=lambda f:open('outils/chroma1876/'+f,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
a='    <details class="acc" id="accMemOreille" data-tab="entrainement">'
r(a,'    <details class="acc" id="accChroma" data-tab="entrainement">\n        <summary aria-label="Chromatismes" title="Chromatismes">🪜 <span class="acc-lbl">Chromatismes</span></summary>\n        <div class="acc-body" id="crCorps"></div>\n    </details>\n\n'+a)
r('const O=[["accRafales","⚡","Rafales"],["accMemOreille"','const O=[["accRafales","⚡","Rafales"],["accChroma","🪜","Chroma"],["accMemOreille"')
# S[1] et S[3] visaient Oreille et Études par leur rang
r('tete(S[1].querySelector(".acc-body"),"Mémoire d\'oreille",()=>$("memBody")); tete(S[3].querySelector(".acc-body"),"Études de guitaristes",()=>S[3].querySelector(".acc-body"));','tete($("accMemOreille").querySelector(".acc-body"),"Mémoire d\'oreille",()=>$("memBody")); tete($("accStudies").querySelector(".acc-body"),"Études de guitaristes",()=>$("accStudies").querySelector(".acc-body"));')
r('"#rfGo","#emJouer"','"#rfGo","#crJouer","#emJouer"')
r('if(rang("#vxPas button",d)) return true;','if(window._chroma&&_chroma.cote&&_chroma.cote(d)) return true; if(rang("#vxPas button",d)) return true;')
for banque,k,mauvais,bon in json.load(open('outils/chroma1876/sons-1876.json')): r(mauvais,bon)
k=s.rindex('</body>'); s=s[:k]+'<style>'+L('cr.css')+'</style>\n<script>\n'+L('cr.js')+'</script>\n'+s[k:]
r('>v1875 · 25/12</div>','>v1876 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
