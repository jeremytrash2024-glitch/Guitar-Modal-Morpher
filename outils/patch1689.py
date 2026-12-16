#!/usr/bin/env python3
"""v1689 — Note en tête : la rythmique laisse sonner (Jérémy : « laisser plus sonner les accords » ; choix : deux coups qui tiennent).
Quand la forme d'une mesure vient de Note en tête, la rythmique ne joue plus le motif du groove : deux coups grattés, sur le 1 et
sur le « et » du 2 (en 4/4 : temps 1 et 2½), chacun tenu jusqu'au suivant, sans étouffer. Autres mesures : 1 et ~5/8 de la mesure.
Les accords que Note en tête ne change pas gardent le motif de la grille."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1688 · 16/12</div>', '>v1689 · 16/12</div>')
rep('let _gridNtOn=false;   // v1680', 'let _gridNtOn=false, _ntSubst=false;   // v1689 : _ntSubst = la mesure que _scheduleGuitarBar va jouer vient de Note en tête\nfunction _ntCoups(B){ if(B<2) return [[0,B]]; const s2=Math.round(B*0.625*2)/2; return [[0,s2],[s2,B-s2]]; }   // v1689 : deux coups qui tiennent (4/4 : 1 et 2½)\n// v1680')
rep('''  return f.midis.slice(); }catch(e){ return voicingMidi; } }''', '''  _ntSubst=true; return f.midis.slice(); }catch(e){ return voicingMidi; } }''')
rep('function _ntMesure(gr, chord, barIdx, voicingMidi, t){ if(!_gridNtOn || !window._nt) return voicingMidi;', 'function _ntMesure(gr, chord, barIdx, voicingMidi, t){ _ntSubst=false; if(!_gridNtOn || !window._nt) return voicingMidi;')
rep('''if(_isGrid && !_isKeys && !_guitarModeOverride && g.mode==="arp" && !g.garderArp && !(typeof _gridArpOn!=="undefined" && _gridArpOn) && _grilleCinema()){''',
    '''window._ntDerniersCoups=null;
if(_isGrid && typeof _ntSubst!=="undefined" && _ntSubst){ _ntSubst=false; if(!_isKeys){ g={mode:"strum", hits:_ntCoups(_barBeats)}; window._ntDerniersCoups=g.hits; } }   // v1689 : Note en tête — deux coups qui laissent sonner
else if(_isGrid && !_isKeys && !_guitarModeOverride && g.mode==="arp" && !g.garderArp && !(typeof _gridArpOn!=="undefined" && _gridArpOn) && _grilleCinema()){''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1689')
