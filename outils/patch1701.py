#!/usr/bin/env python3
"""v1701 — la carte Rafales aussi dans l'onglet 🎓 Entraîn. (barre du bas), dépliable, lisible en portrait et en paysage
(Jérémy : « il faut aller où ? » ; choix : les deux — ici l'accès depuis la barre du bas, le manche sur la grille viendra ensuite)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1700 · 17/12</div>', '>v1701 · 17/12</div>')
rep('''    <details class="acc" id="accMemOreille" data-tab="entrainement">''', '''    <details class="acc" id="accRafales" data-tab="entrainement">
        <summary aria-label="Rafales" title="Rafales">⚡ <span class="acc-lbl">Rafales — la vitesse à la Chris Brooks</span></summary>
        <div class="acc-body" id="rfAccBody"></div>
    </details>

    <details class="acc" id="accMemOreille" data-tab="entrainement">''')
rep('''function ouvrir(){
 construire();
 ["pentaMapPanel","modalColorPanel","chordMelodyPanel","voiceLeadingPanel","emotionsPanel","playPanel","tqPanel","ntPanel"]''', '''function ouvrir(){
 construire(); rapatrier();
 ["pentaMapPanel","modalColorPanel","chordMelodyPanel","voiceLeadingPanel","emotionsPanel","playPanel","tqPanel","ntPanel"]''')
rep('''window._raf={ouvrir, fermer, rendre, etat:RF, bloc, rafale, calendrier, modeIv, PALIERS, arreter, nomAccord};''',
'''/* v1701 — la même carte, dépliée dans l'onglet 🎓 Entraîn. : on y déplace le panneau, sans la flèche de retour ; replié = arrêt */
let maison=null;
function rapatrier(){ const p=$("rfPanel"); if(p && maison && p.parentNode!==maison.parent){ maison.parent.insertBefore(p, maison.next); } const b=$("rfBackBtn"); if(b) b.style.display=""; if(p) p.classList.remove("rf-onglet"); }
function deplier(){
 construire(); const p=$("rfPanel"), corps=$("rfAccBody"); if(!p || !corps) return;
 if(!maison) maison={parent:p.parentNode, next:p.nextSibling};
 corps.appendChild(p); p.classList.remove("hidden"); p.classList.add("rf-onglet"); const b=$("rfBackBtn"); if(b) b.style.display="none"; rendre();
}
function brancherOnglet(){ const a=$("accRafales"); if(!a || a.dataset.rf) return; a.dataset.rf="1";
 a.addEventListener("toggle",()=>{ if(a.open) deplier(); else arreter(); }); if(a.open) deplier(); }
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded", brancherOnglet); else brancherOnglet();
window._raf={ouvrir, fermer, rendre, etat:RF, bloc, rafale, calendrier, modeIv, PALIERS, arreter, nomAccord, deplier};''')
rep('#rfPanel{width:100%;', '@media (orientation: landscape) and (max-height: 600px){ body.in-app.onglet-sans-manche #accRafales:not(.tab-hidden){display:block !important;} }   /* v1701 : en paysage, l onglet Entraîn. montre au moins les Rafales */\n#rfPanel.rf-onglet{max-width:none;padding:4px 0 16px;}\n#rfPanel.rf-onglet h1{display:none;}\nbody.in-app #rfPanel.rf-onglet #rfManche svg{max-height:46vh;}\n#rfPanel{width:100%;')
open(F, 'w', encoding='utf-8').write(s); print('OK v1701')
