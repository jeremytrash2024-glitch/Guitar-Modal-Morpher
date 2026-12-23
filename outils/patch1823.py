# python3 outils/patch1823.py [base v1822] — 🎤 À toi : « reprendre la phrase du sax » (choix de Jérémy) : même rythme que le sax, d'autres notes du mode, la note longue tombe sur la note orange ; l'exemple de la guitare le fait vraiment (3e case de aToi), et un ruban de rythme au-dessus du manche dit quand jouer
import sys, json; sys.path.insert(0,'outils')
from recette import L
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
REP=[("D#","Ré#",'1 B4 1|2 C#5 .5|2.5 D#5 2 v|5 C#5 .5|5.5 B4 .5|6 G#4 1.5'),
 ("D","Ré",'1 D5 1|2 E5 .5|2.5 D5 2 v|5 C#5 .5|5.5 B4 .5|6 A4 1.5'),
 ("G","Sol",'1 B5 1|2 A5 .5|2.5 G5 2 v|5 E5 .5|5.5 D5 .5|6 B4 1.5'),
 ("F#","Fa#",'1 D5 1|2 E5 .5|2.5 F#5 2 v|5 A5 .5|5.5 F#5 .5|6 E5 1.5'),
 ("F","Fa",'1 A4 1|2 G4 .5|2.5 F4 2 v|5 G4 .5|5.5 A4 .5|6 C5 1.5'),
 ("A#","Si♭",'0 F5 1|1 D5 .5|1.5 C5 .5|2 A#4 2.5 v|5 C5 .5|5.5 A#4 .5|6 G4 1.5'),
 ("D#","Mi♭",'1 G5 1|2 F5 .5|2.5 D#5 2 v|5 C5 .5|5.5 D5 .5|6 D#5 1.5')]
i=s.index('{id:"fus-lumiere-baisse", aToi:['); j=s.index('], ',s.index('["D#","Mi♭"]',i))+3
s=s[:i]+'{id:"fus-lumiere-baisse", aToi:['+','.join('null,'+json.dumps([a,b,L(t)],ensure_ascii=False,separators=(',',':')) for a,b,t in REP)+'], '+s[j:]
# l'exemple : la réponse au rythme du sax (sinon, la réponse écrite de la grille)
r('evs=(Array.isArray(ch.soloEcrit) && ch.soloEcrit.length) ? _soloEcritBar(ch,barBeats,barDansAccord,debutDansAccord) : []; }','const _ce=_aToiEx(gr,chordIdx,ch); evs=_ce.length ? _soloEcritBar(Object.assign({},ch,{soloEcrit:_ce}),barBeats,barDansAccord,debutDansAccord) : []; }')
r('Array.isArray(gr.aToi));','Array.isArray(gr.aToi)); const _aToiEx=(gr,i,ch)=>{ const L=gr.chords.length, a=gr.aToi[((i%L)+L)%L]; return (a && Array.isArray(a[2])) ? a[2] : (Array.isArray(ch.soloEcrit)?ch.soloEcrit:[]); };')
r('if((_gridPhraseOn || _aToiActif(gr)) && gr && !_boucleTait(gr)) _phrasePlanifier(','if(_aToiActif(gr)) window._aToi.planifier(gr, chordIdx, startTime, chordBeats, beatSec);   // v1823 : le ruban de rythme\nif((_gridPhraseOn || _aToiActif(gr)) && gr && !_boucleTait(gr)) _phrasePlanifier(')
r("(impair && Array.isArray(c.soloEcrit2)) ? c.soloEcrit2 : c.soloEcrit; (L||[])","_at ? _aToiEx(g,i,c) : (impair && Array.isArray(c.soloEcrit2)) ? c.soloEcrit2 : c.soloEcrit; (L||[])")
# le ruban
r('  return {phase, maj, regler};\n})();','''  /* v1823 : le ruban — le rythme de la phrase du sax, 8 temps de large ; il défile sous la question, puis de nouveau pendant la réponse */
  let F=[], raf=0, cle="";
  function planifier(g,ci,t0,beats,bs){ F=F.filter(f=>f.t0+f.beats*f.bs>audioCtx.currentTime-1); F.push({g,ci,t0,beats,bs}); if(!raf) raf=requestAnimationFrame(tic); }
  function rythme(g,i){ let q=i; const L=g.chords.length; if(g.aToi[i]) q=(i-1+L)%L; const s=_phraseDebutAccord(g,q), n=_chordBeats(g.chords[q],_chordSig(g,g.chords[q]));
    const E=_phraseDe(g,0).filter(e=>e[1]>=s-1e-6 && e[1]<s+n-1e-6).map(e=>({t:(e[1]-s)/n, d:Math.min(e[2]/n,1-(e[1]-s)/n)})), m=Math.max(0,...E.map(e=>e.d)); let vu=false; E.forEach(e=>{ if(!vu && e.d===m){ e.but=true; vu=true; } }); return {E,n}; }
  function ruban(){ let R=document.getElementById("atRuban"); if(!R){ R=document.createElement("div"); R.id="atRuban"; R.setAttribute("aria-hidden","true"); const b=document.getElementById("boardScroll"); b.parentElement.insertBefore(R,b); } return R; }
  function oter(){ const R=document.getElementById("atRuban"); if(R) R.remove(); document.body.classList.remove("at-ruban"); cle=""; }
  function tic(){ raf=0; const g=(typeof _activeGrid!=="undefined")?_activeGrid:null; if(!_aToiActif(g)){ F=[]; oter(); return; }
    if(!_gridPlayOn){ F=[]; if(_gridReprise===null) oter(); return; }
    const now=audioCtx.currentTime-0.04, f=F.find(x=>x.g===g && x.t0<=now && now<x.t0+x.beats*x.bs);
    if(f){ const L=g.chords.length, i=((f.ci%L)+L)%L, rep=!!g.aToi[i], joueur=((Math.floor(f.ci/L)-(g.intro|0))%2+2)%2===1, k=i+(rep&&joueur?"t":rep?"e":"q"), R=ruban(), x=(now-f.t0)/(f.beats*f.bs);
      if(k!==cle){ const {E,n}=rythme(g,i), c=g.aToi[i]||g.aToi[(i+1)%L]; R.className=rep?(joueur?"toi":"exemple"):"question"; R.textContent="";
        for(let z=1;z<n;z++){ const u=document.createElement("i"); u.style.left=(100*z/n)+"%"; if(z%4===0) u.className="barre"; R.appendChild(u); }
        E.forEach(e=>{ const u=document.createElement("b"); u.style.left=(100*e.t)+"%"; u.style.width="calc("+(100*e.d)+"% - 3px)"; u.dataset.t=e.t; u.dataset.d=e.d; if(e.but){ u.className="but"; if(rep) u.textContent=c[1]; } R.appendChild(u); });
        const u=document.createElement("em"); R.appendChild(u); document.body.classList.add("at-ruban"); cle=k; }
      R.lastChild.style.left=(100*x)+"%"; R.querySelectorAll("b").forEach(b=>b.classList.toggle("joue", x>=+b.dataset.t && x<+b.dataset.t+ +b.dataset.d)); }
    raf=requestAnimationFrame(tic); }
  const maj0=maj; maj=function(){ maj0(); if(!phase()){ F=[]; oter(); } };
  return {phase, maj:()=>maj(), regler, planifier};
})();''')
r('ad.textContent="Le sax demande, la guitare montre une réponse. Au tour suivant, même question : c\'est toi qui réponds. Pose-toi sur la note orange."','ad.textContent="Le sax joue une phrase. Reprends son rythme avec d\'autres notes du mode ; la note longue tombe sur l\'orange. 1er tour : la guitare te montre. 2e tour : à toi."')
r('svg#board.at-pale g.note-hit{opacity:.92;}','''svg#board.at-pale g.note-hit{opacity:.92;}
#atRuban{position:relative;order:3;flex:none;height:22px;margin:2px 0 6px;background:#10131d;border:1px solid #33405e;border-radius:6px;overflow:hidden;}   /* v1823 : le rythme de la phrase */
#atRuban.toi{border-color:#ff8a2b;box-shadow:0 0 0 1px #ff8a2b;}
#atRuban i{position:absolute;top:0;bottom:0;width:1px;background:#28324a;} #atRuban i.barre{background:#5b6a8d;width:2px;}
#atRuban b{position:absolute;top:3px;bottom:3px;box-sizing:border-box;border-radius:4px;background:#4a78d6;color:#2b1200;font-size:11px;line-height:1;display:flex;align-items:center;justify-content:center;overflow:hidden;}
#atRuban.question b{background:#b8588a;} #atRuban b.but{background:#ff8a2b;} #atRuban b.joue{outline:2px solid #fff;outline-offset:-2px;filter:brightness(1.3);}
#atRuban em{position:absolute;top:0;bottom:0;width:2px;margin-left:-1px;background:#fff;}
@media (orientation:landscape) and (max-height:600px){ body.grid-mode.at-ruban #atRuban{position:fixed;z-index:900;left:108px;right:108px;top:34px;height:16px;margin:0;} body.grid-mode.at-ruban #atRuban b{top:2px;bottom:2px;font-size:10px;} body.in-app.grid-mode.at-ruban #boardScroll{border-top:18px solid #000;box-sizing:border-box;} body.in-app.grid-mode.at-ruban #boardScroll svg#board{height:calc(100dvh - 54px) !important;max-height:calc(100dvh - 54px) !important;} body.pv-accords #atRuban{display:none;} }''')
r('>v1822 · 23/12</div>','>v1823 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
