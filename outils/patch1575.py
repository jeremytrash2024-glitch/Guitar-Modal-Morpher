# v1575 — Arpège seul : plus de doublons (Jérémy). Une même note (même hauteur) n'apparaît qu'une fois sur le manche :
#   on garde la case la plus proche de l'accord de la carte (centre des cases de son doigté), à égalité la plus grave.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('''function _fbArpDepuisAccord(chord){''','''function _arpCentre(chord){ try{ const F=_parseVoicing(String(chord.voicing||"")).map(v=>v.fret).filter(f=>f!==null && f>0); return F.length ? F.reduce((a,b)=>a+b,0)/F.length : null; }catch(e){ return null; } }   // v1575 : où la main joue l'accord
function _fbArpDepuisAccord(chord){''')
rep('''joue:true, nom:chord.arpJoue+" sur "+chord.name};''','''joue:true, nom:chord.arpJoue+" sur "+chord.name, centre:_arpCentre(chord)};''')
rep('''return {pcs:pcs, rootPc:rootPc, nom:chord.name||""};''','''return {pcs:pcs, rootPc:rootPc, nom:chord.name||"", centre:_arpCentre(chord)};''')
rep('''const _magicSeul = homeMode==="magic" && appState.morphProgress===0;''','''const _arpGarde = (_arpSeul && _arpSeul.pcs) ? (()=>{   // v1575 : pas de doublons — une seule case par hauteur, la plus proche de l'accord (Jérémy)
  const c = (typeof _arpSeul.centre==="number") ? _arpSeul.centre : (_arpZone ? (_arpZone[0]+_arpZone[1])/2 : 5), best={};
  for(let s=0;s<nStr;s++) for(let f=0;f<=frets;f++){ const m=inst.tunings[s]+f; if(!_arpSeul.pcs.has(((m%12)+12)%12)) continue;
    if(_arpZone && (f<_arpZone[0] || f>_arpZone[1])) continue;
    const d=Math.abs(f-c); if(!best[m] || d<best[m].d || (d===best[m].d && f<best[m].f)) best[m]={s,f,d}; }
  return new Set(Object.values(best).map(b=>b.s+":"+b.f)); })() : null;
const _magicSeul = homeMode==="magic" && appState.morphProgress===0;''')
rep('''if(_arpZone && (f<_arpZone[0] || f>_arpZone[1])) continue; }   // v1574''','''if(_arpGarde && !_arpGarde.has(s+":"+f)) continue; }   // v1574 ; v1575 : sans doublons''')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1575.json','w'),ensure_ascii=False); print("ok",len(E))
