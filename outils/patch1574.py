# v1574 — Arpège : (1) les gammes notées en bémol (Si♭, Ré♭, Sol♭) n'étaient pas reconnues par le manche (carte Si♭maj7 vide,
#   gamme décalée d'un demi-ton) ; (2) en mode Arpège seul, toutes les notes de l'arpège s'affichent, même hors gamme ou hors penta (Jérémy).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('''const p=v.split(":");
return (p.length===2)''','''const p=v.split(":"); p[0]=({"Db":"C#","Eb":"D#","Gb":"F#","Ab":"G#","Bb":"A#"})[p[0]]||p[0];   // v1574 : le manche ne lit que les dièses (la carte Si♭maj7 était vide)
return (p.length===2)''')
rep('''const _magicSeul = homeMode==="magic" && appState.morphProgress===0;''',
    '''const _arpSeul = (_fbArpMode===2) ? _fbArpCourant() : null;   // v1574 : arpège seul = toutes les notes de l'accord, même hors gamme / hors penta (Jérémy)
const _arpZone = (_arpSeul && _npsGarde && _npsGarde.size) ? (()=>{ const F=[..._npsGarde].map(k=>+k.split(":")[1]); return [Math.min(...F)-1, Math.max(...F)+1]; })() : null;   // en vue position, on reste dans les cases de la forme
const _magicSeul = homeMode==="magic" && appState.morphProgress===0;''')
rep('''if(!inS&&!inT) continue;
if(_magicSeul && !inS) continue;
if(_npsGarde && !_npsGarde.has(s+":"+f)) continue;   // v1063''',
    '''if(_arpSeul && _arpSeul.pcs){ if(!_arpSeul.pcs.has(((midi%12)+12)%12)) continue; if(_arpZone && (f<_arpZone[0] || f>_arpZone[1])) continue; }   // v1574
else {
if(!inS&&!inT) continue;
if(_magicSeul && !inS) continue;
if(_npsGarde && !_npsGarde.has(s+":"+f)) continue;   // v1063
}''')
rep('''_arpFade=true;                        // gamme + arpège : le fond recule
}
}''','''_arpFade=true;                        // gamme + arpège : le fond recule
}
}
if(_arpSeul && (label===null || label===undefined)) label = _labelMode==="fret" ? String(f) : (/^[A-G]b/.test(_arpSeul.nom||"") ? _NOTES_BEMOL : NOTES)[((midi%12)+12)%12];   // v1574 : note hors gamme''')
rep('''const _estCarac = !isRoot && (''','''const _estCarac = !_arpSeul && !isRoot && (''')   # v1574 : pas d'anneau de mode sur l'arpège seul
rep('''if(!g.hasAttribute("opacity")){ const _ro=''','''if(!g.hasAttribute("opacity") && !_arpSeul){ const _ro=''')
rep('''if(_repereCerclee(p<50?semiS:semiT, p<50?src.formula:tgt.formula)){''','''if(!_arpSeul && _repereCerclee(p<50?semiS:semiT, p<50?src.formula:tgt.formula)){''')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1574.json','w'),ensure_ascii=False); print("ok",len(E))
