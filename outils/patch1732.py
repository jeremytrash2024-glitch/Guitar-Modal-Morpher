import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1732 — la tablature de la basse montre le tour joué (Jérémy : « la tablature ne correspond pas à ce qui est joué ») :
#   au 2e tour la basse joue basseLigne2 (v1584), la tablature restait sur le 1er tour et allumait de mauvaises notes.
rep('let _bassTabTimers=[];\nfunction _ligneBasseEcrite(gr){',
    'let _bassTabTimers=[], _bassTabTour=0;   // v1732 : 0 = 1er tour, 1 = 2e tour (basseLigne2)\n'
    'function _bassTabA2(gr){ return !!(gr && Array.isArray(gr.chords) && gr.chords.some(c=>Array.isArray(c.basseLigne2) && c.basseLigne2.length)); }\n'
    'function _ligneBasseEcrite(gr, tour){')
rep('_gridBassEventsForBar(chord, {barIdx:bar, barBeats:p.beats}).forEach((e,k)=>{',
    '_gridBassEventsForBar(chord, {tour:tour|0, barIdx:bar, barBeats:p.beats}).forEach((e,k)=>{   // v1732 : la ligne du tour montré')
rep('const L=_ligneBasseEcrite(gr), D=L ? _doigteBasse(L.notes) : null;',
    'const a2=_bassTabA2(gr); if(!a2) _bassTabTour=0;\nconst L=_ligneBasseEcrite(gr, _bassTabTour), D=L ? _doigteBasse(L.notes) : null;')
rep("""box.innerHTML='<div class="bt-titre">🎸 Ligne de basse</div><div class="bt-defile">'+s+'</div>';
box.onclick=_bassTabToucher;""",
"""box.innerHTML='<div class="bt-titre"'+(a2?' data-tours="1" style="cursor:pointer;"':'')+'>🎸 Ligne de basse'+(a2?' · '+(_bassTabTour?'2e':'1er')+' tour <span style="opacity:.7">⇄</span>':'')+'</div><div class="bt-defile">'+s+'</div>';
box._gr=gr;
box.onclick=_bassTabToucher;""")
rep("""function _bassTabToucher(e){   // v971 — la note seule, avec le son de basse choisi ; la grille, si elle joue, continue
const g=""","""function _bassTabToucher(e){   // v971 — la note seule, avec le son de basse choisi ; la grille, si elle joue, continue
const ti=e.target && e.target.closest ? e.target.closest(".bt-titre[data-tours]") : null;   // v1732 : à l'arrêt, le titre passe d'un tour à l'autre
if(ti){ const box=document.getElementById("bassTab"); if(box && box._gr && !(typeof _gridPlayOn!=="undefined" && _gridPlayOn)){ _bassTabTour=_bassTabTour?0:1; _rgcTabBasse(box._gr); } return; }
const g=""")
# en lecture : au début de chaque accord, la tablature passe au tour qui joue
rep("""_nuancePlanifier(chord, startTime);   // v917""",
"""_nuancePlanifier(chord, startTime);   // v917
try{ if(_bassTabA2(gr) && gr.chords && gr.chords.length){ const _bx=document.getElementById("bassTab"); if(_bx){   // v1732 : la tablature montre le tour qui joue
  const _tr=Math.floor(chordIdx/gr.chords.length)-(gr.intro|0), _par=(_tr%2===1)?1:0, _ms=Math.max(0,(startTime-audioCtx.currentTime)*1000-40);
  _bassTabTimers.push(setTimeout(()=>{ if(_bassTabTour!==_par){ _bassTabTour=_par; const b=document.getElementById("bassTab"); if(b) _rgcTabBasse(b._gr||gr); } }, _ms)); } } }catch(e){}""")
rep('>v1731 · 20/12</div>','>v1732 · 20/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
# (ajouté) une autre grille repart du 1er tour
s=open(p,encoding='utf-8').read()
a='const a2=_bassTabA2(gr); if(!a2) _bassTabTour=0;'
if a in s:
    s=s.replace(a,'const a2=_bassTabA2(gr); { const _b0=document.getElementById("bassTab"); if(!a2 || (_b0 && _b0._gr && _b0._gr!==gr && _b0._gr.id!==gr.id)) _bassTabTour=0; }   // v1732 : une autre grille repart du 1er tour')
    open(p,'w',encoding='utf-8').write(s)
# (ajouté) basse 5 cordes (Si grave) quand la ligne descend sous le Mi1, cases jusqu'à 20 : sinon la tablature disparaissait
s=open(p,encoding='utf-8').read()
def rep2(a,b):
    global s
    if s.count(a)!=1: sys.exit('ancre2 : '+a[:70])
    s=s.replace(a,b)
rep2('function _doigteBasse(notes){','function _doigteBasse(notes, cordes){   // v1732 : cordes = accordage (4 ou 5 cordes)\nconst _BT=cordes||_BT_CORDES;')
rep2('const candNote=n=>_BT_CORDES.map((o,s)=>({s, f:n.midi-o})).filter(c=>c.f>=0 && c.f<=17);','const candNote=n=>_BT.map((o,s)=>({s, f:n.midi-o})).filter(c=>c.f>=0 && c.f<=20);   // v1732 : jusqu\'à la case 20')
rep2('const L=_ligneBasseEcrite(gr, _bassTabTour), D=L ? _doigteBasse(L.notes) : null;',
     'const L=_ligneBasseEcrite(gr, _bassTabTour), _5c=!!(L && L.notes.some(n=>n.midi<28)), _CO=_5c?[23,28,33,38,43]:_BT_CORDES, D=L ? _doigteBasse(L.notes, _CO) : null;   // v1732 : sous le Mi1, une 5e corde (Si grave)')
rep2('X0=18, Y=[70,54,38,22];   // corde 0 (Mi) en bas','X0=18, Y=_5c?[86,70,54,38,22]:[70,54,38,22], H=_5c?96:80;   // corde 0 (Mi, ou Si en 5 cordes) en bas')
rep2('''height="80" viewBox="0 0 '+W+' 80">';''','''height="'+H+'" viewBox="0 0 '+W+' '+H+'">';''')
rep2('["E","A","D","G"].forEach((n,i)=>{','(_5c?["B","E","A","D","G"]:["E","A","D","G"]).forEach((n,i)=>{')
rep2('''y1="14" x2="'+x+'" y2="76" class="bt-barre"/>''','''y1="14" x2="'+x+'" y2="'+(H-4)+'" class="bt-barre"/>''')
open(p,'w',encoding='utf-8').write(s)
