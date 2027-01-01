# python3 outils/patch2017.py [base v2016] — v2017, sur une capture de Jérémy (Le m(maj7) à tiroirs) : « Il manque le Do sur la corde de Si. Regarde aussi les différentes orthographes pour les La. »
# 1. Manche cadré près du sillet (cases 1 à 5) : quand une note existe deux fois (corde de Sol et corde de Si, v1934), on garde celle que l'accord joue, sinon la case la plus basse. Plus haut sur le manche, la règle qu'il avait demandée pour « La boîte à musique cassée » ne change pas.
# 2. Carte d'accord : le nom ne se coupe plus qu'entre la note et la suite (« La » / « m(maj7) »), et il rapetisse s'il déborde.
# 3. Une seule écriture par accord, à l'affichage seulement : m(maj7), m(add9), add9, m7♭5, 7alt, 7♭9, 7♭13, maj7#11… au lieu de mMaj7, madd9, m(9), (add9), ø7, alt, 7(b9)… Les données et le son ne changent pas.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'''une hauteur = une seule pastille ; on cache la case la plus basse
''','''une hauteur = une seule pastille ; on cache la case la plus basse ; v2017 : près du sillet, on garde au contraire celle que l'accord joue, sinon celle du bas
''')
s=rep(s,''' if(!w || _fbArpMode===2 || _epDebout()) return; const vu={};
''',''' if(!w || _fbArpMode===2 || _epDebout()) return; const vu={};
 let V=[]; try{ const g=_activeGrid, i=(typeof _gridAudibleIdx==="number")?_gridAudibleIdx:0; if(g && g.chords && g.chords.length) V=_parseVoicing(g.chords[((i%g.chords.length)+g.chords.length)%g.chords.length].voicing||"").map(v=>v.fret).reverse(); }catch(e){ V=[]; }   // de la corde de Mi aigu au Mi grave, comme le dessin
 const joue=(g,f)=>{ const c=g.querySelector("circle"); return V[Math.round((+c.getAttribute("cy")-26)/54)]===f; };
''')
s=rep(s,'const bas=f<a.f?{g,f}:a; if(bas===a) vu[m]={g,f};','const ja=joue(a.g,a.f), jb=joue(g,f), garde=w.a>1 ? (f<a.f?a:{g,f}) : (ja!==jb) ? (jb?{g,f}:a) : (f<a.f?{g,f}:a), bas=garde===a?{g,f}:a; if(bas===a) vu[m]={g,f};')
s=rep(s,'function _accFr(nom){','''function _accUni(q){   // v2017 : une seule écriture par accord (Jérémy : « les différentes orthographes »)
  return String(q||"").trim().replace(/^m[Mm]aj(7|9)/,"m(maj$1)").replace(/^mM(7|9)/,"m(maj$1)").replace(/^m(?:add9|\\(9\\))(?=$|\\/)/,"m(add9)").replace(/^m\\(11\\)$/,"m(add11)").replace(/^\\((add\\d+)\\)/,"$1").replace(/^ø7?$/,"m7b5").replace(/^alt/,"7alt")
    .replace(/^(7|maj7|maj9|maj13)\\(([b♭#♯](?:5|9|11|13))\\)$/,"$1$2").replace(/^m7\\(add11\\)$/,"m7(11)"); }
function _accFr(nom){''')
s=rep(s,'let q=m[3].replace(/b(5|9|13|6)/g,"♭$1");','let q=_accUni(m[3]).replace(/b(5|9|13|6)/g,"♭$1");')
s=rep(s,'let qq=q.replace(/b(?=\\d)/g,"♭").replace(/^Maj/,"maj").replace(/^M(?=7|9)/,"maj");','let qq=_accUni(q).replace(/b(?=\\d)/g,"♭").replace(/^Maj/,"maj").replace(/^M(?=7|9)/,"maj");')
s=rep(s,'</style>','''
#chordGrid > .chord-card .sym { overflow-wrap: normal; word-break: keep-all; }   /* v2017 : « La » / « m(maj7) », jamais « m(ma » / « j7) » */
</style>''',None) if False else s
s=rep(s,'.chord-card .sym { font-size: 1.15rem; font-weight: 600; overflow-wrap: anywhere; }','.chord-card .sym { font-size: 1.15rem; font-weight: 600; overflow-wrap: anywhere; }\n#chordGrid > .chord-card .sym { overflow-wrap: normal; word-break: keep-all; }   /* v2017 : « La » puis « m(maj7) », jamais coupé au milieu ; _symTient le rapetisse s\'il déborde */')
s=rep(s,'\\d|#|b|♭|♯|\\/(?=\\d)|\\([A-Za-z0-9#b♭♯]+\\))*"','\\d|#|b|♭|♯|\\/(?=\\d)|\\([A-Za-z0-9#b♭♯,]+\\))*"') if False else s
k=s.index('const QUAL="(?:maj|Maj'); z=s.index('\n',k); q=s[k:z]; assert q.count('#b♭♯]+')==1; s=s[:k]+q.replace('#b♭♯]+','#b♭♯,]+')+s[z:]   # « (b9,b13) » aussi
s=rep(s,'sep=(qq && !/^[\\(\\/]/.test(qq)) ? " " : "";','sep=(qq && !/^\\//.test(qq)) ? " " : "";   /* v2017 : « Mi (♭13) », comme sur les cartes */')
s=rep(s,'  return accords(r);\n','  return accords(r).replace(/((?:Do|Ré|Mi|Fa|Sol|La|Si)[#♭]?) alt(?![\\wÀ-ÿ])/g,"$1 7alt");   // v2017\n')
s=rep(s,'window._frTraduire=traduire;   // pour les tests\n','''window._frTraduire=traduire;   // pour les tests
(function(){   // v2017 — le nom de l'accord tient dans sa carte
  let prevu=false; const G=document.getElementById("chordGrid"); if(!G) return;
  function tient(){ prevu=false; G.querySelectorAll(":scope > .chord-card .sym").forEach(e=>{ e.style.fontSize=""; if(!e.clientWidth || e.scrollWidth<=e.clientWidth) return; const px=()=>parseFloat(getComputedStyle(e).fontSize), a=px(); e.style.fontSize="10px"; let t=a/(px()/10);   // Android agrandit aussi la taille qu'on pose : on compte dans la taille d'avant l'agrandissement
    for(let k=0;k<6;k++){ e.style.fontSize=t.toFixed(1)+"px"; if(e.scrollWidth<=e.clientWidth) break; t*=Math.min(.97, e.clientWidth/e.scrollWidth*.99); } }); }
  const plus=()=>{ if(!prevu){ prevu=true; requestAnimationFrame(tient); } };
  new MutationObserver(plus).observe(G,{childList:true}); if(window.ResizeObserver) new ResizeObserver(plus).observe(G); if(document.fonts && document.fonts.ready) document.fonts.ready.then(plus); window._symTient=tient;
})();
''')
s=rep(s,'>v2016 · 01/01</div>','>v2017 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
