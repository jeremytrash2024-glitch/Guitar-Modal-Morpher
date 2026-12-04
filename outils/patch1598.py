# v1598 — « Supprime le bouton accueil » (Jérémy, 04/12, capture en paysage : « ← Accueil » recouvrait le bouton Gamme).
# Les flèches de retour redeviennent la flèche ← seule (comme avant v1597). Dans les raccourcis (Paires, Chercher), plus de
# bouton « ← Accueil » non plus : c'est la flèche ← d'origine qui ramène à l'accueil. « ← Parcours » reste dans l'Étude modale.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('''.back-fab{width:auto !important;min-width:52px;padding:0 16px;border-radius:26px !important;font-size:.95rem !important;font-weight:600;gap:6px;}
body.etude-sousvue #appBackBtn{display:none !important;}''',
'''body.etude-sousvue.sv-parcours #appBackBtn{display:none !important;}
body.etude-sousvue:not(.sv-parcours) #etudeRetour{display:none !important;}''')
rep('''function etiqueterRetours(){ document.querySelectorAll(".back-fab").forEach(b=>{ if(!b.dataset.lbl){ b.dataset.lbl="1"; b.textContent="← Accueil"; b.setAttribute("aria-label","Retour à l'accueil"); } }); }''',
'''function etiqueterRetours(){}   /* v1598 : retiré à la demande de Jérémy, la flèche ← reste seule */''')
rep(''' const rb=$("etudeRetour"); if(rb){ rb.textContent = retour==="accueil" ? "← Accueil" : "← Parcours"; rb.dataset.retour = retour||""; }''',
''' const rb=$("etudeRetour"); if(rb){ rb.textContent = retour==="accueil" ? "← Accueil" : "← Parcours"; rb.dataset.retour = retour||""; }
 document.body.classList.toggle("sv-parcours", retour!=="accueil");''')
rep('''const rb=$("etudeRetour"); if(rb){ rb.textContent="← Accueil"; rb.dataset.retour="accueil"; } }''',
'''const rb=$("etudeRetour"); if(rb){ rb.textContent="← Accueil"; rb.dataset.retour="accueil"; } document.body.classList.remove("sv-parcours"); }''')
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1598.json','w'),ensure_ascii=False); print("ok",len(E))
