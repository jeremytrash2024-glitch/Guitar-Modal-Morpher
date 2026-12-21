import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1762 — « ça recommence, j'ai que le drone » (Jérémy). Reproduit : l'arrêt d'une grille (stopGridPlay, appelé aussi en changeant
# d'écran) coupe la sortie générale, programme « muet » sur l'horloge audio, puis la rouvre 0,75 s plus tard. Si l'horloge audio est
# arrêtée entre-temps (app en arrière-plan, son suspendu par le téléphone), la réouverture tombe AVANT le « muet » programmé :
# la sortie reste à zéro. Les grilles s'en sortaient (leur ▶ rouvre la sortie) ; l'Étude non, seul le drone (sorti à part) sonnait.
rep('>v1761 · 21/12</div>','>v1762 · 21/12</div>')
rep('''setTimeout(()=>{ if(_amGains.master && !_gridPlayOn) _amGains.master.gain.setValueAtTime(0.8, audioCtx.currentTime); }, (_GRID_AHEAD+0.15)*1000);''',
'''setTimeout(()=>{ if(_amGains.master && !_gridPlayOn){ const g=_amGains.master.gain, n=audioCtx.currentTime; g.cancelScheduledValues(n); g.setValueAtTime(0.8, n); } }, (_GRID_AHEAD+0.15)*1000);   // v1762 : efface le « muet » encore programmé''')
rep('''function startBacking(depart){
  initAudio();''','''function _ebSortieOuverte(){   // v1762 : comme le ▶ d'une grille, l'accompagnement rouvre la sortie générale
  try{ if(_amBusReady && _amGains.master && audioCtx && !_gridPlayOn){ const g=_amGains.master.gain, n=audioCtx.currentTime; g.cancelScheduledValues(n); g.setValueAtTime(0.8, n); } }catch(e){}
}
function startBacking(depart){
  initAudio(); _amBus(); _ebSortieOuverte();''')
open(p,'w',encoding='utf-8').write(s); print("ok")
