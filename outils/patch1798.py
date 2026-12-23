# python3 outils/patch1798.py [base] — ⚡ Rafales : « Elle descend » partait au-dessus de la case 12, aucune position trouvée, rien d'affiché. La cible descend d'une octave si besoin ; la fenêtre s'élargit au lieu de renoncer.
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r('function _rafBar(ch, gr, chordIdx, debut, barBeats){','''/* v1798 — les notes que la rafale peut prendre sur un accord, et la cible de l'accord i : la rafale de l'accord d'avant doit tenir sous la case 12 (Mi5), sinon tout descend d'une octave */
function _rafPcs(ch, gr){
  const RF=(window._raf && window._raf.etat) || {}, _arp=(RF.matiere==="triade"||RF.matiere==="7e"), _k=_arp && typeof kvParseChord==="function" ? kvParseChord(ch.name) : null;   // v1699 : en arpège, les notes de l'accord en cours
  if(_k){ const iv=[...new Set(_k.iv.map(x=>((x%12)+12)%12))], sus=!iv.includes(3)&&!iv.includes(4);   // v1798 : accord sus : sa 2 ou sa 4 remplace la tierce ; accord de puissance (2 notes) : la gamme
    const P=iv.filter(x=>x===0||x===3||x===4||x===6||x===7||x===8||(sus&&(x===2||x===5))||(RF.matiere==="7e"&&(x===9||x===10||x===11))).map(x=>(_k.root+x)%12); if(P.length>=3) return P; }
  return _soloScalePcs(ch,gr);
}
const RAF_BAS=41, RAF_HAUT=76;   // case 1 de la corde grave, case 12 de la corde aiguë
function _rafNotes(cible, pcs, n, sens){ return _rafApproche(cible, pcs, n, sens).filter(m=>m>=RAF_BAS && m<=RAF_HAUT); }
function _rafCibleDe(gr, i){
  const L=gr.chords.length, k=((i%L)+L)%L, RF=(window._raf && window._raf.etat) || {palier:1, sens:1}, n=((window._raf && window._raf.PALIERS)||[3,5,7])[(RF.palier||1)-1]||3;
  let c=_rafCible(gr.chords[k]); if(c===null) return null;
  const pcs=_rafPcs(gr.chords[(k-1+L)%L], gr);
  const tient=x=>_rafNotes(x, pcs, n, RF.sens||1).length; let best=c;
  for(let m=c%12; m<=RAF_HAUT; m+=12) if(m>=RAF_BAS && (tient(m)>tient(best) || (tient(m)===tient(best) && Math.abs(m-71)<Math.abs(best-71)))) best=m;
  return best;
}
function _rafBar(ch, gr, chordIdx, debut, barBeats){''')
r('i=((chordIdx%L)+L)%L, nx=gr.chords[(i+1)%L], out=[];','i=((chordIdx%L)+L)%L, out=[];')
r('if(debut<1e-6){ const a=_rafCible(ch);','if(debut<1e-6){ const a=_rafCibleDe(gr,i);')
a=s.index('  const _arp=(RF.matiere==="triade"',s.index('function _rafBar(')); b=s.index('  if(dernier){ const c=_rafCible(nx);',a)
s=s[:a]+'  const _pcs=_rafPcs(ch, gr);\n'+s[b:]
r('if(dernier){ const c=_rafCible(nx);','if(dernier){ const c=_rafCibleDe(gr,i+1);')
a='_rafApproche(c, _pcs, n, RF.sens||1).forEach((m,k)=>out.push({beat:depart+k*0.25,'
r(a,'{ const N=_rafNotes(c, _pcs, n, RF.sens||1), d0=Math.max(0, barBeats-N.length*0.25); N.forEach((m,k)=>out.push({beat:d0+k*0.25,')
r('approach:false, raf:"rafale"})); }','approach:false, raf:"rafale"})); } }')
r('const cible=_rafCible(nx), midis=','const cible=_rafCibleDe(gr,i+1), midis=')
r(' const M=maxCase(); let best=null;\n for(let w=1; w<=M-4; w++){',' const M=maxCase(); let best=null;\n for(let ec=4; ec<=11 && !best; ec++)   /* v1798 : 5 cases, plus large seulement si rien ne tient */\n for(let w=1; w<=M-ec; w++){')
r('x.f>=w && x.f<=w+4 && x.f>=1','x.f>=w && x.f<=w+ec && x.f>=1')
r("⚡ La rafale s\\'affichera ici, en fin d\\'accord, avec sa note d\\'arrivée en jaune.","⚡ Lance la grille ▶ : à la fin de chaque accord, la rafale s\\'affiche ici, avec sa note d\\'arrivée en jaune.")
r('>v1797 · 23/12</div>','>v1798 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
