import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1770 — Étude en paysage, « Pour aller plus loin » : les menus (Accords du mode, Arpèges…) n'affichaient rien.
# 1) sousVue ne relançait pas paysage() : body.ep-pays restait allumé, son fond noir couvrait l'onglet ouvert.
# 2) le paysage de l'app cache toutes les sections (body.in-app details.acc) : en sous-vue de l'Étude, deux colonnes comme le
#    parcours, le manche à gauche, la section ouverte à droite (elle défile).
rep('>v1769 · 21/12</div>','>v1770 · 21/12</div>')
rep(''' document.body.classList.add("etude-sousvue");
 if(window._showTab) window._showTab(tab);''',''' document.body.classList.add("etude-sousvue");
 paysage();   // v1770 : on quitte les deux colonnes du parcours
 if(window._showTab) window._showTab(tab);''')
rep('''function sortir(){
 document.body.classList.remove("etude-parcours","etude-sousvue");''','''function sortir(){
 document.body.classList.remove("etude-parcours","etude-sousvue","ep-pays","ep-sv");   // v1770''')
rep(''' const avant=document.body.classList.contains("ep-pays");
 document.body.classList.toggle("ep-pays", oui);''',''' const avant=document.body.classList.contains("ep-pays");
 document.body.classList.toggle("ep-pays", oui);
 const sv=document.body.classList.contains("etude-sousvue") && window.matchMedia("(orientation: landscape) and (max-height: 600px)").matches;   // v1770
 if(sv!==document.body.classList.contains("ep-sv")){ document.body.classList.toggle("ep-sv", sv); setTimeout(()=>{ try{ renderFretboard(); }catch(e){} },30); }''')
rep('''body.ep-pays .ep-retour{display:block;''','''body.ep-sv details.acc.tab-active:not(#accBoard){display:block !important;}   /* v1770 : sous-vue en paysage */
body.ep-sv #boardScroll{position:fixed !important;left:4px;top:4px;width:calc(59vw - 8px);height:calc(100vh - 64px);height:calc(100dvh - 64px);overflow:hidden !important;z-index:41;margin:0 !important;}
body.ep-sv svg#board{width:100% !important;min-width:0 !important;height:100% !important;max-height:none !important;}
body.ep-sv .wrap{padding-left:calc(59vw + 6px) !important;padding-right:8px !important;padding-top:6px !important;}
body.ep-sv #boardScaleNow{display:none !important;}
body.ep-sv #etudeRetour{left:10px;bottom:8px;}
body.ep-pays .ep-retour{display:block;''')
open(p,'w',encoding='utf-8').write(s); print("ok")
