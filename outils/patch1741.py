import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1741 — le bouton « 📋 Fiche » (texte) écrasait « ▶ Jouer la grille » et serrait 🛑 et 🖨️ (capture de Jérémy, texte agrandi) :
#   il devient un symbole seul, du même gabarit que 🛑 et 🖨️.
rep('>v1740 · 20/12</div>','>v1741 · 20/12</div>')
rep('''sfBtn.className="pill-btn"; sfBtn.id="gridFicheArpBtn"; sfBtn.style.cssText="flex:0 0 auto;padding-left:12px;padding-right:12px;font-size:1rem;";
sfBtn.innerHTML="📋 Fiche";''',
'''sfBtn.className="pill-btn"; sfBtn.id="gridFicheArpBtn"; sfBtn.style.cssText="flex:0 0 auto;padding-left:14px;padding-right:14px;font-size:1.05rem;";   // v1741 : comme 🛑 et 🖨️
sfBtn.innerHTML="📋"; sfBtn.setAttribute("aria-label","Fiche accord, arpège, gamme");''')
# et les trois symboles un peu plus serrés, pour que « Jouer la grille » retrouve sa place (163 px avant v1733 à 130 %)
rep('''stopBtn.style.cssText="flex:0 0 auto;padding-left:14px;padding-right:14px;font-size:1.05rem;";''','''stopBtn.style.cssText="flex:0 0 auto;padding-left:9px;padding-right:9px;font-size:1.05rem;";   // v1741''')
rep('''ficheBtn.className="pill-btn"; ficheBtn.id="gridFicheBtn"; ficheBtn.style.cssText="flex:0 0 auto;padding-left:14px;padding-right:14px;font-size:1.05rem;";''',
    '''ficheBtn.className="pill-btn"; ficheBtn.id="gridFicheBtn"; ficheBtn.style.cssText="flex:0 0 auto;padding-left:9px;padding-right:9px;font-size:1.05rem;";   // v1741''')
rep('''sfBtn.style.cssText="flex:0 0 auto;padding-left:14px;padding-right:14px;font-size:1.05rem;";   // v1741 : comme 🛑 et 🖨️''',
    '''sfBtn.style.cssText="flex:0 0 auto;padding-left:9px;padding-right:9px;font-size:1.05rem;";   // v1741 : comme 🛑 et 🖨️''')
rep('''rangee.style.cssText="display:flex;gap:8px;margin-top:14px;align-items:stretch;";''','''rangee.style.cssText="display:flex;gap:6px;margin-top:14px;align-items:stretch;";   // v1741''')
rep('''playBtn.style.cssText="flex:1;min-width:0;";''','''playBtn.style.cssText="flex:1;min-width:0;padding-left:12px;padding-right:12px;";   // v1741''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
