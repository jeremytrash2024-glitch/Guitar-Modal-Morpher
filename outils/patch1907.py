# python3 outils/patch1907.py [base v1906] — v1907 : Chercher → Un accord, « les autres positions » (idée de Jérémy : « dommage qu'on ne puisse pas voir et entendre les autres positions » ; maquette A choisie : toutes en dessous).
# Les positions sont les doigtés déjà écrits dans l'app (_ebReserveDoigtes, transposés, et les accords à vide des grilles tels quels) : aucun solveur. Même règles de main que l'arrangeur (_arr.geste), pas de barré en case 1.
# Aussi : notes écrites selon l'accord (Sib dans Sol mineur, plus La#), m(maj7) au lieu de mMaj7, la fondamentale cerclée d'or où qu'elle soit.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); js=open('outils/chercher1839/ch.js',encoding='utf-8').read(); css=open('outils/chercher1839/ch.css',encoding='utf-8').read()
OUT='''  // ---- v1907 : les autres positions de l'accord trouvé
  let pose=null, vides=null, defile=0;   // pose : l'accord gardé quand on touche une position ; la grille de la sienne reste dans la liste
  const cleA=()=>cfFrets.map(f=>f===null?"x":f).join("-");
  // les noms de notes d'un accord, une lettre par degré (Sol m : Si♭)
  const orth=m=>{ const t=CF_CHORD_TYPES[m.idx]||CF_CHORD_TYPES.find(q=>SF_NOTE_NAMES[m.root]+q.sym===String(m.name).replace(/ \\(.*\\)$/,"")); if(!t) return pc=>fr(NOTES[versNOTES(pc)]); const I=[...new Set(t.iv.map(x=>x%12))], NAT={C:0,D:2,E:4,F:5,G:7,A:9,B:11}, LET="CDEFGAB", d=x=>({0:0,1:1,2:1,3:I.includes(4)?1:2,4:2,5:3,6:/#11/.test(t.sym)?3:4,7:4,8:/aug|#5/.test(t.sym)?4:5,9:5,10:6,11:6})[x], n0=NOTES[versNOTES(m.root)], C=NOTES.indexOf("C");
    const essai=r=>{ let c=0; const T={}, p0=NAT[r[0]]+(r[1]==="#"?1:r[1]==="b"?-1:0); I.forEach(x=>{ const l=LET[(LET.indexOf(r[0])+d(x))%7], a=((p0+x-NAT[l]+6)%12+12)%12-6; c+=Math.abs(a)>1?3*Math.abs(a):Math.abs(a); T[(m.root+x)%12]=fr(l+(a>0?"#".repeat(a):"b".repeat(-a))); }); return {c,T}; };
    let e=essai(n0); if(BEM[n0]){ const b=essai(BEM[n0]); if(b.c<e.c||(b.c===e.c&&/[AD]#/.test(n0))) e=b; } return pc=>e.T[pc]||fr(NOTES[versNOTES(pc)]); };
  const courant=()=>{ const L=cfIdentify(); if(pose&&pose.cle!==cleA()) pose=null; if(pose){ const i=L.findIndex(x=>x.root===pose.root&&x.idx===pose.idx); if(i>0) L.unshift(L.splice(i,1)[0]); } return L; };
  function positions(m){ const t=CF_CHORD_TYPES[m.idx], I=new Set(t.iv.map(x=>x%12)), opt={}, vu=new Set(), L=[], large=I.size>4||m.partial, T=CF_TUNING_LOW2HIGH; Object.keys(t.opt||{}).forEach(k=>{ if(k%12!==4) opt[k%12]=1; });
    const ajoute=(f,force)=>{ const k=f.map(x=>x===null?"x":x).join("-"); if(vu.has(k)) return; const N=[]; f.forEach((x,c)=>{ if(x!==null) N.push({s:c,f:x,x:((sfMidiToPc(T[c]+x)-m.root)%12+12)%12}); }); const X=new Set(N.map(n=>n.x)), manque=[...I].filter(x=>!X.has(x));
      if([...X].some(x=>!I.has(x))) return; if(!force){ if(manque.length>(large?2:0)||manque.some(x=>!opt[x])) return; const F=N.filter(n=>n.f>0), V=N.length-F.length, mn=Math.min(...F.map(n=>n.f)), mx=Math.max(...F.map(n=>n.f)); if(V ? (!F.length||mx-mn>3||mx>4||!_iiviDoigts(f,F)) : (_arr.geste(f)===Infinity||(mn===1&&F.filter(n=>n.f===1).length>2))) return; }
      vu.add(k); L.push({k,f,N,mn:Math.min(...N.map(n=>n.f)),basse:N[0].x,manque,sienne:!!force}); };
    ajoute((pose?pose.sienne:cfFrets.map(f=>f==="x"?null:f)).slice(),true); _ebReserveDoigtes().forEach(d=>{ for(let k=1-d.mn;k<=13;k++){ const f=d.f.map(x=>x===null?null:x+k); if(Math.max(...f.map(x=>x||0))>15) break; ajoute(f); } });
    if(!vides){ const E=new Set(); STYLE_FAMILIES.forEach(q=>(q.grids||[]).forEach(g=>(g.chords||[]).forEach(c=>{ if(typeof c.voicing==="string"&&/(^|-)0(-|$)/.test(c.voicing)) E.add(c.voicing); }))); vides=[...E].map(v=>v.split("-").map(x=>x==="x"?null:+x)).filter(f=>f.length===6); } vides.forEach(f=>ajoute(f));
    // trois notes déjà contenues dans une forme plus complète au même endroit : une seule des deux
    return L.filter(a=>a.sienne||a.N.length>3||!L.some(b=>b!==a&&b.N.length>a.N.length&&a.N.every(n=>b.f[n.s]===n.f))).sort((a,b)=>a.mn-b.mn||a.N[0].s-b.N[0].s||a.N.length-b.N.length); }
  const DEG={0:"R",1:"b9",2:"9",3:"b3",4:"3",5:"4",6:"b5",7:"5",8:"b6",9:"6",10:"b7",11:"7"};
  function rangee(m){ if(!window._arr) return ""; const P=positions(m), e=orth(m), t=CF_CHORD_TYPES[m.idx], I=t.iv.map(x=>x%12), cle=cleA(), dg=x=>x===3&&I.includes(4)?"#9":x===5&&/11/.test(t.sym)?"11":x===6&&/#11/.test(t.sym)?"#11":x===8&&/aug|#5/.test(t.sym)?"#5":x===9&&/13/.test(t.sym)?"13":x===9&&/dim7/.test(t.sym)?"bb7":x===2&&t.sym==="sus2"?"2":DEG[x];
    if(P.length<2) return '<p class="ch-p">Pas d\\'autre position dans les grilles pour cet accord.</p>';
    return '<p class="ch-p ch-pt">'+P.length+' positions · touche pour voir et entendre</p><div class="ch-pos" role="group" aria-label="Positions de l\\'accord">'+P.map(p=>{ const h=p.mn===0?1:p.mn, R=Math.max(4,...p.N.map(n=>n.f-h+1)), H=80/R, bas=p.basse?e((m.root+p.basse)%12)+" en bas":p.manque.includes(7)?"sans la 5":""; let g='<svg viewBox="-13 0 105 102" aria-hidden="true">'+(h>1?'<text x="-1" y="32" class="n">'+h+"</text>":"");
      for(let r=0;r<=R;r++) g+='<line x1="20" x2="84" y1="'+(18+r*H)+'" y2="'+(18+r*H)+'" stroke="'+(r||h>1?"#3a3f4c":"#8a8f9c")+'" stroke-width="'+(r||h>1?1.2:3)+'"/>'; for(let c=0;c<6;c++){ const x=20+c*12.8; g+='<line x1="'+x+'" x2="'+x+'" y1="18" y2="98" stroke="#d7dae2" stroke-width="'+(1.6-c*.15).toFixed(2)+'"/>'; if(p.f[c]===null) g+='<text x="'+x+'" y="13" class="x">✕</text>'; }
      p.N.forEach(n=>{ const x=20+n.s*12.8, y=n.f?18+(n.f-h+.5)*H:9, d=dg(n.x); g+='<circle cx="'+x+'" cy="'+y+'" r="7.6" fill="#3f78e8"'+(n.x?"":' stroke="#f5c518" stroke-width="2.2"')+'/><text x="'+x+'" y="'+(y+3)+'" class="d"'+(d.length>2?' style="font-size:6.6px"':"")+">"+d+"</text>"; });
      return '<button type="button" class="ch-mini" data-v="'+p.k+'" aria-pressed="'+(p.k===cle)+'" aria-label="Position '+p.k.replace(/-/g," ")+(bas?", "+bas:"")+'">'+g+"</svg><small>"+bas+"</small></button>"; }).join("")+"</div>"; }
  const jouer=()=>{ const L=[]; cfFrets.forEach((f,s)=>{ if(f!==null && f!=="x") L.push(CF_TUNING_LOW2HIGH[s]+f); }); if(L.length) try{ playMidiNotes(L,"strum","kit:"+(typeof _chordKit!=="undefined"?_chordKit:"clean")); }catch(x){} };
  $("cfResults").addEventListener("click",e=>{ const z=e.target.closest(".ch-mini"); if(!z) return; e.stopImmediatePropagation(); const m=courant()[0]; if(!m) return; const f=z.dataset.v.split("-").map(x=>x==="x"?"x":+x), sienne=pose?pose.sienne:cfFrets.map(x=>x==="x"?null:x), n=f.filter(x=>x!=="x"), mx=Math.max(...n), q=z.closest(".ch-pos"); defile=q.scrollLeft;
    f.forEach((x,i)=>{ cfFrets[i]=x; }); cfBaseFret=mx<=CF_ROWS?1:Math.min(Math.min(...n),CF_MAXFRET-CF_ROWS+1); pose={root:m.root,idx:m.idx,sienne,cle:cleA()}; cfRenderFretboard(); cfRenderResults(); jouer(); });
'''
def les2(a,b):
    global s,js
    s=rep(s,a,b); js=rep(js,a,b)
les2('  // ---- un accord\n','  // ---- un accord\n'+OUT)
les2('''role="group" aria-label="Diagramme, cases '+b+" à "+(b+4)+'">'; const low=cfPlayedPcs().lowestPc;''','''role="group" aria-label="Diagramme, cases '+b+" à "+(b+4)+'">'; const low=cfPlayedPcs().lowestPc, mA=courant()[0], eA=mA?orth(mA):pc=>fr(NOTES[versNOTES(pc)]);''')
les2("n=fr(NOTES[versNOTES(pc)]), o=!basse && pc===low;","n=eA(pc), o=mA ? pc===mA.root : !basse && pc===low;")
a=js.index("  const nomAccord=m=>"); z=js.index("\n",a); old=js[a:z]
les2(old,'''  const nomAccord=m=>{ const e=orth(m), x=_accFr(m.name.replace(/ \\(.*\\)$/,"")), r0=fr(NOTES[versNOTES(m.root)]); return {r:e(m.root), s:(x.startsWith(r0)?x.slice(r0.length).trim():x).replace(/^mMaj7$/,"m(maj7)")+(m.slash?" / "+e(SF_NOTE_NAMES.indexOf(m.slash)):""), sans:(m.name.match(/ \\((.*)\\)$/)||["",""])[1].replace(/\\bno/g,"sans ").replace(/,/g,", ")}; };''')
les2("P=cfPlayedPcs().pcs, L=N<3?[]:cfIdentify();","P=cfPlayedPcs().pcs, L=N<3?[]:courant();")
les2(".map(p=>fr(NOTES[versNOTES(p)])).join(\" \");\n",".map(orth(m)).join(\" \");\n")
les2('''▶</button>')+(L.length>1 ?''','''▶</button>')+rangee(m)+(L.length>1 ?''')
a=js.index('  $("cfResults").addEventListener("click",e=>{ if(!e.target.closest("button")) return;'); z=js.index("\n",a)
les2(js[a:z],'  $("cfResults").addEventListener("click",e=>{ if(e.target.closest("button")) jouer(); });')
les2('''"</button>"; }).join("")+"</div>" : ""); };\n  $("cfResults").addEventListener("click",e=>{ if(e.target.closest("button")) jouer(); });''','''"</button>"; }).join("")+"</div>" : ""); const q=box.querySelector(".ch-pos"), on=q&&q.querySelector('[aria-pressed="true"]'); if(q){ q.scrollLeft=pose?defile:0; if(on){ const g=on.offsetLeft-q.offsetLeft; if(g<q.scrollLeft||g+on.offsetWidth>q.scrollLeft+q.clientWidth) q.scrollLeft=g-(q.clientWidth-on.offsetWidth)/2; } } };\n  $("cfResults").addEventListener("click",e=>{ if(e.target.closest("button")) jouer(); });''')
C='''#sfResults,#cfResults{display:block !important;max-height:none !important;overflow:visible !important;}'''
D=C+'''
/* v1907 : les autres positions */
.ch-pt.ch-pt{margin:2px 2px 5px;font-size:min(.78rem,13.5px);} .ch-pos{display:flex;gap:7px;margin:0 0 8px;padding:0 0 2px;overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none;-webkit-overflow-scrolling:touch;} .ch-pos::-webkit-scrollbar{display:none;}
.ch-mini{flex:0 0 82px;box-sizing:border-box;padding:3px 2px 4px;border:1.5px solid #2a3040;border-radius:11px;background:#12151d;font-family:inherit;text-align:center;cursor:pointer;touch-action:pan-x pan-y;} .ch-mini[aria-pressed="true"]{border-color:#3f78e8;background:#182a56;} .ch-mini svg{display:block;width:72px;height:68px;margin:0 auto;}
.ch-mini text{fill:#fff;font-weight:700;text-anchor:middle;} .ch-mini .n{font-size:13px;} .ch-mini .x{fill:#ff7b7b;font-size:10px;} .ch-mini .d{font-size:8px;} .ch-mini small{display:block;height:12px;font-size:10.5px;line-height:12px;color:#8fb0ff;white-space:nowrap;}'''
s=rep(s,C,D); css=rep(css,C,D)
s=rep(s,'>v1906 · 26/12</div>','>v1907 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s)
if len(sys.argv)<2 or '--source' in sys.argv: open('outils/chercher1839/ch.js','w',encoding='utf-8').write(js); open('outils/chercher1839/ch.css','w',encoding='utf-8').write(css)
print('ok')
