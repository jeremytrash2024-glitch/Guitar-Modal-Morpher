# v1542 — retours de Jérémy (30/11) : le bouton Arpège du manche agit aussi à l'arrêt ; noms « Manche : … » ; Solo dès le 1er passage dans jz-arpeges-cinq-niveaux.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(old,new,n=1):
    global t
    assert t.count(old)==n, (t.count(old), old[:90]); t=t.replace(old,new); E.append({'old_text':old,'new_text':new})
# 1. arpège affiché même sans lecture : l'accord de la grille choisie, sinon l'arpège du mode
rep('function _arpBtnText(){\nreturn _fbArpMode===0 ? "Gamme" : _fbArpMode===1 ? "Gamme + arpège" : "Arpège";',
'''function _fbArpCourant(){   // v1542 : à l'arrêt (Jérémy : « arpège est activé et ça change rien »), l'accord en cours de la grille choisie, sinon l'arpège du mode
if(_fbArp) return _fbArp;
try{ const g=(typeof _activeGrid!=="undefined" && _activeGrid)||(typeof _selectedGrid!=="undefined" && _selectedGrid)||null;
if(g && Array.isArray(g.chords) && g.chords.length){ const i=(typeof _gridAudibleIdx==="number")?_gridAudibleIdx:0; const a=_fbArpDepuisAccord(g.chords[i % g.chords.length]); if(a) return a; } }catch(e){}   // _activeGrid peut ne pas exister encore au chargement
try{ const m=modeOf(appState.source), r=NOTES.indexOf(effSrcRoot()); if(m && Array.isArray(m.formula) && m.formula.length>=7 && r>=0){ const f=m.formula; return {pcs:new Set([0,f[2],f[4],f[6]].map(x=>(r+x)%12)), rootPc:r, nom:"arpège du mode"}; } }catch(e){}
return null;
}
function _arpBtnText(){
return _fbArpMode===0 ? "Manche : gamme" : _fbArpMode===1 ? "Manche : gamme + arpège" : "Manche : arpège";   // v1542 : pour ne plus confondre avec « Solo : arpèges »''')
rep('''let _arpFade=false;
if(_fbArpMode>0 && _fbArp && _fbArp.pcs){
const _pc=((midi%12)+12)%12;
const _inArp=_fbArp.pcs.has(_pc);''','''let _arpFade=false;
const _fbA=_fbArpMode>0 ? _fbArpCourant() : null;   // v1542
if(_fbArpMode>0 && _fbA && _fbA.pcs){
const _pc=((midi%12)+12)%12;
const _inArp=_fbA.pcs.has(_pc);''')
rep('const _semi=((_pc-_fbArp.rootPc)%12+12)%12;\nif(_labelMode==="deg") label=SEMITONE_DEGREE_LABELS[_semi];',
    'const _semi=((_pc-_fbA.rootPc)%12+12)%12;\nif(_labelMode==="deg") label=SEMITONE_DEGREE_LABELS[_semi];')
rep('b.title = _fbArp && _fbArpMode>0\n? "Arpège affiché : "+_fbArp.nom', 'b.title = _fbArpMode>0 && _fbArpCourant()\n? "Arpège affiché : "+_fbArpCourant().nom')
rep('function _loadGridOntoBoard(gr){\nif(!gr) return;', 'function _loadGridOntoBoard(gr){\nif(!gr) return;\n_fbArp=null;   // v1542 : l\'arpège affiché suit la nouvelle grille')
rep('title="Manche : gamme, gamme + arpège de l\'accord, ou arpège seul">Gamme</button>', 'title="Manche : gamme, gamme + arpège de l\'accord, ou arpège seul">Manche : gamme</button>')
# 3. Solo dès le premier passage
i=t.index('{id:"jz-arpeges-cinq-niveaux"'); j=t.index('chords:[',i)+len('chords:[')
k=j
for _ in range(4): k=t.index('\n',k)+1
rep(t[i:k], t[i:k].replace('six fois. D\'abord la rythmique seule, puis un niveau par passage','cinq fois, un niveau par passage').replace("un tour de rythmique, puis le Solo monte","le Solo monte").replace(t[j:k],''))
open(sys.argv[2],'w',encoding='utf-8').write(t)
json.dump(E,open('/home/claude/w/edits1542.json','w'),ensure_ascii=False)
print('ok',len(E))
