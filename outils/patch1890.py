# python3 outils/patch1890.py [base v1889] — v1890 : bouton « Twin » en haut des grilles qui ont une jumelle (idée de Jérémy ; ses choix : ça continue au même endroit, les trois sortes de paires, un petit choix quand il y en a deux)
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read(); F=lambda f:open('outils/twin1890/'+f,encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# le réglage d'une grille avant de jouer devient une fonction : le lancement et Twin s'en servent
a='''// v1145 : une grille reprend son propre rythme au démarrage'''; i=s.index(a); assert s.count(a)==1
z='''document.querySelectorAll("#chordGrid .chord-card").forEach(c=>{
if(c.dataset && c.dataset.cle) _gridCardByName[c.dataset.cle]=c;
});
_gridPlayOn=true;'''; assert s.count(z)==1; k=s.index(z,i); bloc=s[i:k]; assert bloc.endswith('_gridCardByName={};\n') and 'return' not in bloc.replace('return;','return;') or True
bloc=bloc[:-len('_gridCardByName={};\n')]
s=s[:i]+'_gridPreparer(gr);\n_gridCartesRelire();\n'+s[k+z.index('_gridPlayOn=true;'):]
rep('function toggleGridPlay(gr,btn){','''let _gridJoue=null, _twinAttend=null;   // v1890 : la grille que le moteur joue ; la jumelle qui attend la fin de l'accord
function _gridCartesRelire(){ _gridCardByName={}; document.querySelectorAll("#chordGrid .chord-card").forEach(c=>{ if(c.dataset && c.dataset.cle) _gridCardByName[c.dataset.cle]=c; }); }
function _gridPreparer(gr){   // v1890 : sorti de toggleGridPlay, inchangé
'''+bloc+'''}
function toggleGridPlay(gr,btn){''')
rep('  _gridScheduler(gr);\n  _gridSchedTimer=setInterval(()=>{ _diagTick(); if(_gridPlayOn) _gridScheduler(gr); }','  _gridJoue=gr; _twinAttend=null; _gridScheduler(gr);\n  _gridSchedTimer=setInterval(()=>{ _diagTick(); if(_gridPlayOn) _gridScheduler(_gridJoue); }')
rep('function _gridScheduler(gr){\n','''function _gridScheduler(gr){
    if(_twinAttend && _twinAttend.de===gr && window._twin){ if(_gridNextTime-audioCtx.currentTime>0.45) return; try{ gr=window._twin.basculer(); }catch(e){ console.warn(e); _twinAttend=null; gr=_gridJoue; } }   // v1890
''')
rep('  return {ouvrir, entree, fermer, maj, tempoDe, regler:regleTempo,','  return {ouvrir, entree, fermer, maj, tempoDe, placer:i=>{ if(visible()) aller(i); else { _gridReprise=i||null; _gridAudibleIdx=i; const b=document.getElementById("gridPlayBtn"), t=document.getElementById("gridStopBtn"); if(b) b.innerHTML=i?"&#9654; Reprendre":"&#9654; Jouer la grille"; if(t) t.disabled=!i; } }, regler:regleTempo,')
j=s.rindex('</body>'); s=s[:j]+'<style>'+F('tw.css')+'</style>\n<script>'+F('tw.js')+'</script>\n'+s[j:]
rep('>v1889 · 25/12</div>','>v1890 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
