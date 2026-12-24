# python3 outils/patch1847.py [base v1846] — onglet Manche sans grille : quatre écrans (maquette de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('return !p && c.contains("in-app") && !c.contains("grid-mode") && !c.contains("perf-on"); }\nfunction _npsActif','return (!p || c.contains("manchetab")) && c.contains("in-app") && !c.contains("grid-mode") && !c.contains("perf-on"); }   // v1847 : l\'onglet Manche, couché aussi\nfunction _npsActif')
# le lecteur de gamme : sens, tempo, et le manche redessiné s'allume
r('document.querySelectorAll("#board .em-joue").forEach(e=>e.classList.remove("em-joue"))','document.querySelectorAll("#board .em-joue,#mtManche .em-joue").forEach(e=>e.classList.remove("em-joue"))',2)
r('''document.querySelectorAll('#board g.note-hit[data-midi="'+m+'"]').forEach(e=>e.classList.add("em-joue"));''','''document.querySelectorAll('#board g.note-hit[data-midi="'+m+'"],#mtManche .cl-pt[data-m="'+m+'"]').forEach(e=>e.classList.add("em-joue"));''')
r('const L=_epGrand ? [...new Set(','const L0=_epGrand ? [...new Set(')
r('[...effFormula(modeOf(M)),12].map(x=>base+x), pas=260;','[...effFormula(modeOf(M)),12].map(x=>base+x), L=window._mt?_mt.ordre(L0):L0, pas=window._mt?_mt.pas():260;')
r('$("emJouer").textContent=to?"■":_epGrand?"▶":"▶ Gamme";','$("emJouer").textContent=to?"■":document.body.classList.contains("manchetab")?"▶ Jouer":_epGrand?"▶":"▶ Gamme";')
r('["suite",()=>"⏯ Les modes à la suite",()=>clic($("epJoueTous")?"epJoueTous":"chainScaleBtn"),null]];','["suite",()=>"⏯ Les modes à la suite",()=>clic($("epJoueTous")?"epJoueTous":"chainScaleBtn"),null],["zero",()=>"↺ Premier mode",()=>clic("resetBtn"),null]];')
# le manche dessiné : les pastilles tiennent dans la case, même sur tout le manche
r('r=Math.min(16,(H-24)/((nS-1)*2.3+2)-.8), y0=r+3','r=Math.min(16,(H-24)/((nS-1)*2.3+2)-.8,(W-34)/(b-a+1+(vide?1:0))*.47), y0=r+3')
r('"data-m":midi,cx:X(f)','"data-m":midi,"data-c":(nS-1-c)+":"+f,cx:X(f)')
# l'outil Arpèges prévient l'écran
r('  garder();\n}\n/* v1715','  garder(); if(window._mt) _mt.arp();   // v1847\n}\n/* v1715')
r('  document.querySelectorAll("#arpBoard g[data-midi]").forEach(g=>arpPeint(g,false)); }','  document.querySelectorAll("#arpBoard g[data-midi]").forEach(g=>arpPeint(g,false)); if(window._mt) _mt.allumer(null); }')
r('forEach(g=>arpPeint(g, +g.dataset.c===n.c && +g.dataset.f===n.f)); }','forEach(g=>arpPeint(g, +g.dataset.c===n.c && +g.dataset.f===n.f)); if(window._mt) _mt.allumer(n.midi,n.c,n.f); }')
# la suite écoutée montre chaque accord
r('setTimeout(()=>{\nif(vc && _netLibre())','setTimeout(()=>{ if(window._mt) _mt.montrer(d);   // v1847\nif(vc && _netLibre())')
r('Cha&icirc;ne de modes</label>','Modes &agrave; la suite</label>')
# ← : l'écran d'avant, vue comprise
r('outil:tab==="entrainement"&&B.classList.contains("ent-barre")?outil():"", grille:cle()};','outil:tab==="entrainement"&&B.classList.contains("ent-barre")?outil():"", vue:window._mt?_mt.vue():"", grille:cle()};')
r('a.tab===b.tab&&a.outil===b.outil&&a.grille===b.grille','a.tab===b.tab&&a.outil===b.outil&&a.vue===b.vue&&a.grille===b.grille')
r('"#tabBar .tab-btn,#entBarre button"','"#tabBar .tab-btn,#entBarre button,#mtNav button"')
r('    let x; while((x=pile.pop()) && x.grille!==cle());','    if(window._mt && _mt.rentrer()) return;   // v1847\n    let x; while((x=pile.pop()) && x.grille!==cle());')
r('_entrain.choisir(x.outil); scrollTo(0,0); return; }','_entrain.choisir(x.outil); if(x.vue && window._mt) _mt.choisir(x.vue); scrollTo(0,0); return; }')
r('>v1846 · 24/12</div>','>v1847 · 24/12</div>')
css=open('outils/manchetab1847/mt.css',encoding='utf-8').read(); js=open('outils/manchetab1847/mt.js',encoding='utf-8').read()
i=s.rindex('</body>'); s=s[:i]+'<style>'+css+'</style>\n<script>\n'+js+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
