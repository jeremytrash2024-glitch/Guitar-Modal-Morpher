# python3 outils/patch1824.py [base v1823] — 🎤 À toi : interrupteur « 👂 Exemples » (idée de Jérémy). OFF = la guitare se tait, le joueur répond à chaque tour, le sax joue toujours ; choix retenu (gmmAToiEx), ON la première fois. Le nom de la note de couleur est écrit dans le ruban, et cerclé sur le manche, dès la phrase du sax
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('if(_at){ if(((_tourI%2)+2)%2===1) return;','if(_at){ if(window._aToi.joueur(gr,chordIdx)) return;')
r('  const TXT={question:"🎷 question"','''  let ex=true; try{ ex=localStorage.getItem("gmmAToiEx")!=="0"; }catch(e){}   // v1824 : 👂 Exemples
  const EX={};   // la valeur au moment où l'accord a été programmé : le son et l'affichage changent ensemble, à l'accord suivant
  const joueur=(g,ci)=>((Math.floor(ci/g.chords.length)-(g.intro|0))%2+2)%2===1 || !((ci in EX)?EX[ci]:ex);
  function exemples(v){ if(v===undefined) return ex; ex=!!v; try{ localStorage.setItem("gmmAToiEx", ex?"1":"0"); }catch(e){} maj(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); return ex; }
  const TXT={question:"🎷 question"''')
r('joueur=(((_gridTourAudible|0)%2)+2)%2===1, rep=!!g.aToi[i], c=rep?g.aToi[i]:g.aToi[(i+1)%L];\n    return {etat:rep?(joueur?','moi=joueur(g,((_gridTourAudible|0)+(g.intro|0))*L+i), rep=!!g.aToi[i], c=rep?g.aToi[i]:g.aToi[(i+1)%L];\n    return {etat:rep?(moi?')
r('"toi":"exemple"):(joueur?"prepare":"question"), pc:','"toi":"exemple"):(moi?"prepare":"question"), pc:')
r('if(!p || p.etat==="question") return;','if(!p) return;')
r('>audioCtx.currentTime-1); F.push(','>audioCtx.currentTime-1); EX[ci]=ex; F.push(')
r('joueur=((Math.floor(f.ci/L)-(g.intro|0))%2+2)%2===1, k=i+(rep&&joueur?','moi=joueur(g,f.ci), k=i+(rep&&moi?')
r('R.className=rep?(joueur?"toi"','R.className=rep?(moi?"toi"')
r('u.className="but"; if(rep) u.textContent=c[1];','u.className="but"; u.textContent=c[1];')
r('return {phase, maj:()=>maj(), regler, planifier};','return {phase, maj:()=>maj(), regler, planifier, joueur, exemples};')
i=s.index('  ad.textContent="Le sax joue une phrase.'); j=s.index('pa(); _gridToggleSync',i); s=s[:i]+'  '+s[j:]
r('ad.style.display=_gridAToi?"":"none"; };','''ad.style.display=_gridAToi?"":"none"; be.classList.add("at-orange"); be.style.display=_gridAToi?"":"none";
    ad.textContent="Le sax joue une phrase. Reprends son rythme avec d'autres notes du mode ; la note longue tombe sur l'orange. "+(window._aToi.exemples()?"1er tour : la guitare te montre. 2e tour : à toi.":"Sans exemple : c'est à toi à chaque fois."); };
  const be=mk("👂 Exemples",()=>window._aToi.exemples(),v=>window._aToi.exemples(v)); be.id="aToiEx"; be.addEventListener("click",()=>pa());''')
r('toggles.insertBefore(ad, toggles.firstChild); toggles.insertBefore(ba,','toggles.insertBefore(ad, toggles.firstChild); toggles.insertBefore(be, toggles.firstChild); toggles.insertBefore(ba,')
r('paintA(); queueMicrotask(()=>{ rangee.insertBefore(ab, rangee.firstChild);','''const xb=document.createElement("button"); xb.type="button"; xb.className="cp-ch at-orange"; xb.id="cpAToiEx"; xb.textContent="👂 Exemples";   // v1824
      const paintX=()=>{ const v=window._aToi.exemples(); xb.style.display=(typeof _activeGrid!=="undefined" && _aToiActif(_activeGrid))?"":"none"; xb.classList.toggle("on", v); xb.setAttribute("aria-pressed", v?"true":"false"); };
      xb.addEventListener("click",e=>{ e.stopPropagation(); window._aToi.exemples(!window._aToi.exemples()); paintX(); }); ab.addEventListener("click",paintX);
      paintA(); queueMicrotask(()=>{ rangee.insertBefore(xb, rangee.firstChild); _gridToggleSync.push({b:xb, paint:paintX}); paintX(); rangee.insertBefore(ab, rangee.firstChild);''')
r('#atRuban.question b{background:#b8588a;} #atRuban b.but','#atRuban.question b{background:#b8588a;} #atRuban b.but, #atRuban.question b.but')
r('document.body.classList.add("at-ruban"); cle=k; }','document.body.classList.add("at-ruban"); cle=k; maj0(); }')   # le manche en même temps que le ruban
r('>v1823 · 23/12</div>','>v1824 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
