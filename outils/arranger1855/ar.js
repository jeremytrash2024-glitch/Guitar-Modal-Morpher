// v1855 — Arranger (Jérémy : « c'est monté d'un coup à l'octave », « ces positions c'est pour les gymnastes »). La mélodie garde sa ligne : jamais une note seule déplacée d'octave, au besoin toute la mélodie monte.
// Les doigtés viennent d'abord des vraies formes écrites dans les grilles (_ebReserveDoigtes), sinon de petites formes calculées avec les mêmes règles de main.
window._arr=(function(){
  const T=[40,45,50,55,59,64], mod=x=>((x%12)+12)%12;
  // ce que la forme demande à la main : 0 = facile, Infinity = refusée
  function geste(fr,deux){ const N=[]; fr.forEach((f,s)=>{ if(f!==null) N.push({s,f}); }); const F=N.filter(n=>n.f>0), vide=N.length-F.length; if(!F.length) return deux||vide<2?vide*2:Infinity;
    const mn=Math.min(...F.map(n=>n.f)), mx=Math.max(...F.map(n=>n.f)), span=mx-mn; if(span>3||!_iiviDoigts(fr,F)||vide>1||(vide&&mx>5)) return Infinity;
    let trous=0, c=0; for(let s=N[0].s+1;s<N[N.length-1].s;s++) if(fr[s]===null){ trous++; if(!deux&&s!==N[0].s+1) c+=3; } if(!deux){ if(trous>1) return Infinity; c+=trous; }
    const bas=F.filter(n=>n.f===mn), barre=F.length>4||bas.length>2||(bas.length===2&&bas[1].s-bas[0].s>1&&F.length>3); if(barre) c+=mn===1?9:2; else if(mn===1) c+=1;
    c+=span===3?(mn<5?5:3):span===2?.5:0; if(F.length>3&&!barre) c+=1; return c+vide*3; }
  const cache={};
  // toutes les façons de porter la note m (hauteur exacte, en haut) avec l'accord
  function formes(midi,r,iv,etape,gamme){ const k=[midi,r,iv,etape,gamme].join("|"); if(cache[k]) return cache[k]; const I=[...new Set(iv.map(mod))], a7=I.includes(10)||I.includes(11), G=_rcrGuides(I), ter=I.find(x=>x===3||x===4), sep=G.find(x=>x!==ter), mel=mod(midi-r), vu=new Set(), out=[];
    // extensions : 9, 11, 13 de la gamme, sauf celles qui frottent un demi-ton au-dessus d'une note de l'accord
    const ext=etape==="C+"?gamme.map(p=>mod(p-r)).filter(x=>!I.includes(x)&&!I.includes(mod(x-1))):[], bon=x=>I.includes(x)||x===mel||ext.includes(x);
    const poser=(fr,plus)=>{ const cle=fr.join(); if(vu.has(cle)) return; vu.add(cle); const N=[]; fr.forEach((f,s)=>{ if(f!==null) N.push({s,m:T[s]+f,x:mod(T[s]+f-r)}); }); const h=N[N.length-1]; if(!h||h.m!==midi||N.some(n=>n!==h&&n.m>=midi)||N.some(n=>!bon(n.x))) return; if(fr.some(f=>f!==null&&(f<0||f>15))) return;
      const g=geste(fr,etape==="R"); if(g===Infinity) return; const X=new Set(N.map(n=>n.x)), b=N[0].x, t=X.has(ter), s7=sep===undefined||X.has(sep), nb=N.length; let c=g+plus;
      if(etape==="R"){ if(nb!==2||b!==0) return; if(N[0].s>1) c+=6; if(midi-N[0].m<5) c+=3; } else { if(nb<3||!t&&!s7) return; if(!t) c+=5; if(!s7) c+=3; if(b!==0) c+=X.has(0)?3:4; if(nb===3) c+=1; if(X.size<nb) c+=1; if(etape==="C+") c+=N.some(n=>n!==h&&ext.includes(n.x))?0:6; }
      out.push({frets:fr.slice(), labels:fr.map((f,s)=>{ if(f===null) return null; const x=mod(T[s]+f-r); return x===6&&I.includes(7)?"♯11":_rcrRole(x,a7); }), score:c, partiel:etape!=="R"&&!(t&&s7), basse:b, mel:{string:h.s,fret:fr[h.s],midi,pc:midi%12}}); };
    if(etape!=="R") _ebReserveDoigtes().forEach(d=>{ let s=5; while(d.f[s]===null) s--; const dec=midi-T[s]-d.f[s]; if(d.mn+dec<1) return; poser(d.f.map(x=>x===null?null:x+dec),0); });
    // petites formes calculées : deux à quatre notes, une corde sautée au plus
    for(let s=5;s>=1;s--){ const f=midi-T[s]; if(f<0||f>15) continue; const rec=(k,fr,nb,saut)=>{ if(nb>=2) poser(fr,3); if(k<0||nb>=(etape==="R"?2:4)) return; for(let g=Math.max(0,f-3);g<=f+3;g++) if(bon(mod(T[k]+g-r))){ fr[k]=g; rec(k-1,fr,nb+1,saut); fr[k]=null; } if(etape==="R"||!saut) rec(k-1,fr,nb,true); }; const fr=[null,null,null,null,null,null]; fr[s]=f; rec(s-1,fr,1,false); }
    out.sort((a,b)=>a.score-b.score); return cache[k]=out.slice(0,12); }
  const moy=c=>{ const f=c.frets.filter(x=>x!==null&&x>0); return f.length?f.reduce((a,b)=>a+b,0)/f.length:5; };
  function ligne(mels,chords,etape,oct){ const m0=CHORD_MELODY_MODES[_cmModeIdx], R=NOTES.indexOf(_cmRoot), gamme=m0.formula.map(s=>(R+s)%12);
    const L=mels.map((m,i)=>{ const ch=chords[i], {r,iv}=_rcrChoix(ch), midi=m.midi+oct; let A=[];
      if(ch&&ch.harris&&etape!=="R"&&Array.isArray(ch.midis)&&ch.midis.length===4) A=_cmHarrisDoigtes(ch.midis.map(x=>x+oct),{...m,midi,string:-1,fret:0}).map(fr=>{ const s=fr.reduce((a,f,k)=>f!==null?k:a,-1), dim=/dim/.test(ch.symbol||""); return {frets:fr,labels:fr.map((f,k)=>{ if(f===null) return null; const x=mod(T[k]+f-r); return dim&&x===9?"°7":_rcrRole(x,false); }),harris:true,score:geste(fr),basse:0,mel:{string:s,fret:fr[s],midi:T[s]+fr[s],pc:midi%12}}; }).filter(c=>c.score<Infinity&&c.mel.midi===midi);
      if(!A.length) A=formes(midi,r,iv,etape,gamme); if(!A.length&&etape==="C+") A=formes(midi,r,iv,"C",gamme); const seule=!A.length; if(seule){ let s=m.string,f=m.fret+oct; if(f>15){ s=5; f=midi-T[5]; } const fr=[null,null,null,null,null,null], la=fr.slice(); fr[s]=f; la[s]=_rcrRole(midi-r,false); A=[{frets:fr,labels:la,score:12,seule:true,mel:{string:s,fret:f,midi,pc:midi%12}}]; } return A; });
    // le chemin le plus calme : la forme la plus facile, sans faire courir la main
    let P=[]; L.forEach((A,i)=>{ P.push(A.map(c=>{ let b=0,v=0; if(i){ v=Infinity; P[i-1].forEach((q,k)=>{ const x=q.v+Math.abs(moy(c)-moy(q.c))*.9; if(x<v){ v=x; b=k; } }); } return {c,v:v+c.score,b}; })); });
    const out=[]; if(P.length){ let k=P[P.length-1].reduce((a,q,j,X)=>q.v<X[a].v?j:a,0); for(let i=P.length-1;i>=0;i--){ out[i]=k; k=P[i][k].b; } }
    return {seq:L.map((A,i)=>{ const c=A[out[i]], alts=[c,...A.filter(x=>x!==c)].slice(0,8); return {...c,alts}; }), pauvres:L.filter(A=>A[0].seule).length, cout:P.length?Math.min(...P[P.length-1].map(q=>q.v)):0}; }
  let oct=0; _rcrArrange=function(mels,chords,etape){ if(!mels.length) return []; const ref=etape==="R"?"C":etape, A=ligne(mels,chords,ref,0), haut=Math.max(...mels.map(m=>m.midi))+12<=79; let o=0; if(haut){ const B=ligne(mels,chords,ref,12); if(B.pauvres<A.pauvres||(B.pauvres===A.pauvres&&B.cout<A.cout-3*mels.length)) o=12; } oct=o; return ligne(mels,chords,etape,o).seq; };
  return {geste,formes,oct:()=>oct};
})();
