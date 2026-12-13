#!/usr/bin/env python3
"""v1672 — batterie enregistrée pour toutes les grilles (Jérémy : « les mêmes sons que Drum vs Party », kit Rock).
Une banque BATT_ECH_ROCK (≈ 106 Ko, 18 sons Opus tirés de Drum vs Party) ; playDrum joue l'échantillon quand il est prêt,
sinon le son calculé comme avant. Chaque échantillon est mis au niveau du son calculé qu'il remplace (énergie de toute la frappe,
par kit et par frappe) : l'équilibre des grilles, réglé à l'oreille version après version, ne bouge pas.
Les kits jazz gardent une grosse caisse et une caisse claire jazz, le kit metal sa grosse caisse « Power Kick 2 »."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1671 · 13/12</div>', '>v1672 · 13/12</div>')
# 1. la banque, juste avant la banque « Doigts »
BANK = open('outils/batt-ech-rock-1672.txt', encoding='utf-8').read()
rep('<script>/* v1242 — Doigts enregistrés', BANK + ' <script>/* v1242 — Doigts enregistrés')
# 2. le moteur
rep('function playDrum(type, when, vel, kitName){\n_drumBusInit();',
'''// v1672 — BATTERIE ENREGISTRÉE (Drum vs Party, kit Rock). Tant que la banque n'est pas décodée, le son calculé joue.
let _battEchOn=true, _battEch=null;
function _battEchPrepare(){
  try{ if(!_battEchOn) return null; initAudio(); const ctx=audioCtx; if(_battEch && _battEch.ctx===ctx) return _battEch.pret;
    const D=_sonsBanque("BATT_ECH_ROCK", ()=>_battEchPrepare()); if(!D) return null;
    const st={ctx, bufs:{}, gains:{}, fini:false}; _battEch=st;
    st.pret=Promise.all(Object.keys(D).map(k=>{ try{ const bin=atob(D[k]), u=new Uint8Array(bin.length); for(let i=0;i<bin.length;i++) u[i]=bin.charCodeAt(i);
      return ctx.decodeAudioData(u.buffer).then(b=>{ st.bufs[k]=b; }).catch(()=>{}); }catch(e){ return Promise.resolve(); } })).then(()=>{ st.fini=true; });
    return st.pret; }catch(e){ return null; } }
function _battEchNom(type, kitName){
  const k=String(kitName||"");
  if(type==="kick") return /jazz/.test(k) ? "kickJazz" : (/metal/.test(k) ? "kickMetal" : "kick");
  if(type==="snare") return /jazz/.test(k) ? "snareJazz" : "snare";
  return type; }
function _battEchRms(b){ const d=b.getChannelData(0); let s=0; for(let i=0;i<d.length;i++) s+=d[i]*d[i]; return Math.sqrt(s/b.sampleRate); }   // énergie de toute la frappe (mesuré : sur 250 ms, le jazz sortait +3,7 dB)
function _battEchBuf(type, kitName){
  if(!_battEchOn) return null; const st=_battEch;
  if(!st || st.ctx!==audioCtx){ _battEchPrepare(); return null; }
  const b=st.bufs[_battEchNom(type, kitName)]; if(!b) return null;
  const key=(kitName||"")+"|"+type;
  if(st.gains[key]===undefined){ let g=1; try{ const ref=_renderDrumBuffer(type, kitName), r=_battEchRms(b); if(ref && r>0) g=_battEchRms(ref)/r; }catch(e){} st.gains[key]=Math.max(0.05, Math.min(1.6, g)); }   // au niveau du son calculé ; plafond 1,6 (mesuré : la grosse caisse jazz enregistrée, courte, poussée à ×2,3, faisait sortir le jazz +2,5 dB)
  return {b, g:st.gains[key]}; }
function playDrum(type, when, vel, kitName){
_drumBusInit();''')
rep('''const buf=_renderDrumBuffer(type,kitName);
const src=audioCtx.createBufferSource(); src.buffer=buf;
const g=audioCtx.createGain(); g.gain.value=vel*_batterieVol;   // v1136''',
'''const ech=_battEchBuf(type,kitName);   // v1672 : l'échantillon de Drum vs Party s'il est prêt
const buf=ech ? ech.b : _renderDrumBuffer(type,kitName);
const src=audioCtx.createBufferSource(); src.buffer=buf;
const g=audioCtx.createGain(); g.gain.value=vel*_batterieVol*(ech ? ech.g : 1);   // v1136''')
# 3. préparé au lancement d'une grille
rep("if(_kotoGrLock===null){ _gridKotoOn=!!(gr && Array.isArray(gr.kotoMotif)); }",
    "if(_kotoGrLock===null){ _gridKotoOn=!!(gr && Array.isArray(gr.kotoMotif)); }\ntry{ _battEchPrepare(); }catch(e){}   // v1672 : la batterie enregistrée se décode au lancement")
# 4. crédits
rep('licence <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>.</div>',
    'licence <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>.<br>Batterie : FluidR3 Mono © Frank Wen, Michael Cowgill, licence MIT (reprise de Drum vs Party).</div>')
open(F, 'w', encoding='utf-8').write(s); print('v1672 appliquée')
