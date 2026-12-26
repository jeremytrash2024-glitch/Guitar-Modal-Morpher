# python3 outils/patch1897.py [base v1896] — v1897 : la guitare saturée du Solo (soloSon "saturee" ou "legere", 33 grilles) se charge dès l'ouverture et le lancement de la grille.
# Avant : elle ne se chargeait qu'à sa première note ; toute la première phrase sortait avec le son de secours, 11 dB trop bas (mesuré sur « Le Sib chante en haut » : −34,5 dB au lieu de −23,4).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
C='(gr.soloSon==="saturee"||gr.soloSon==="legere")'
s=rep(s,'  _gb.forEach(id=>_guitEchPrepare(id)); }catch(e){} }','  if('+C+') _gb.add("saturee");   // v1897 : la saturée du Solo, sinon sa première phrase sort au son de secours\n  _gb.forEach(id=>_guitEchPrepare(id)); }catch(e){} }')
s=rep(s,'  _g0.forEach(id=>_guitEchPrepare(id)); }catch(e){} }','  if('+C+') _g0.add("saturee");   // v1897\n  _g0.forEach(id=>_guitEchPrepare(id)); }catch(e){} }')
s=rep(s,'if(t.son==="crunch" || (t.chords||[]).some(c=>c.son==="crunch") || Array.isArray(t.riff)) G.add("saturee");','if(t.son==="crunch" || t.soloSon==="saturee" || t.soloSon==="legere" || (t.chords||[]).some(c=>c.son==="crunch") || Array.isArray(t.riff)) G.add("saturee");')
# Au-dessus du Do6 (l'enregistrement s'arrête au La5, écart permis 3), même son de secours : avec soloAigu:true la saturée monte jusqu'au Fa#6. Posé seulement sur les trois grilles neuves en Ré ; une trentaine d'autres ont quelques notes au-dessus du Do6, pas touchées.
s=rep(s,'  if(best===null || Math.abs(best-m)>3) return false;','  if(best===null || Math.abs(best-m)>((id==="saturee" && m>best && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.soloAigu) ? 9 : 3)) return false;   // v1897 : soloAigu')
for id in ('rock-re-ombre','rock-re-soleil','prog-sib-en-haut'):
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a); s=s[:a]+rep(s[a:z],'soloSon:"saturee",','soloSon:"saturee", soloAigu:true,')+s[z:]
s=rep(s,'>v1896 · 25/12</div>','>v1897 · 26/12</div>')
f='outils/twin1890/tw.js'; t=open(f,encoding='utf-8').read(); a='if(t.son==="crunch" || (t.chords||[]).some(c=>c.son==="crunch") || Array.isArray(t.riff)) G.add("saturee");'
if a in t: open(f,'w',encoding='utf-8').write(rep(t,a,a.replace('if(t.son==="crunch" ||','if(t.son==="crunch" || t.soloSon==="saturee" || t.soloSon==="legere" ||')))
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
