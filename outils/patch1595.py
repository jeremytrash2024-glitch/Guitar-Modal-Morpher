# v1595 — Solfège dans la fenêtre Claude : l'artefact affichait « Cannot read properties of null (reading 'textContent') »
# (ligne de _gmmSolfegeHTML) : le bloc <script type="application/octet-stream" id="gmmSolfegeB64"> n'existe pas dans la page
# servie par la fenêtre Claude, alors qu'il marche sur GitHub. Les deux blocs « données » (type non JavaScript) sont rangés autrement :
# le Solfège en chaîne JavaScript (window._gmmSolfegeB64Txt), la mise à jour ⟦ancien⟧/⟦nouveau⟧ dans un <textarea> caché.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('<script type="text/plain" id="gmmSolfegePatch">', '<textarea id="gmmSolfegePatch" hidden style="display:none" aria-hidden="true">')
rep('⟦fin⟧\n</script>\n<script type="application/octet-stream" id="gmmSolfegeB64">PCFET0NUWVBFIGh0bWw+',
    '⟦fin⟧\n</textarea>\n<script>window._gmmSolfegeB64Txt="PCFET0NUWVBFIGh0bWw+')
rep('UpOwpyb3V0ZSgpOwo8L3NjcmlwdD4KPC9ib2R5Pgo8L2h0bWw+</script>', 'UpOwpyb3V0ZSgpOwo8L3NjcmlwdD4KPC9ib2R5Pgo8L2h0bWw+";</script>')
rep('const bin=atob(document.getElementById("gmmSolfegeB64").textContent.trim())',
    'const bin=atob((window._gmmSolfegeB64Txt||document.getElementById("gmmSolfegeB64").textContent).trim())')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1595.json','w'),ensure_ascii=False); print("ok",len(E))
