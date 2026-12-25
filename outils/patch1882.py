# python3 outils/patch1882.py — ⚡ Rafales en arpège (Jérémy : « je ne sais pas comment sont commencés les arpèges ») : « Part de » (auto, R, 3, 5, 6, 7) et « Bâti sur » (R, 3, 5, 6, 7) au choix ; la première note cerclée de vert et écrite
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('function _rafNotes(cible, pcs, n, sens){','''/* v1882 — le degré d d'un accord (R 3 5 6 7) : la note de l'accord si elle y est, sinon celle de sa gamme */
function _rafDegPc(ch, gr, d){ const k=_sfAcc(ch); if(!k) return null; const rc=((k.root%12)+12)%12, iv=new Set(k.iv.map(x=>((x%12)+12)%12)); if(d==="R") return rc;
  const C={"3":[4,3],"5":[7,6,8],"6":[9],"7":[10,11]}[d]; let x=C && C.find(z=>iv.has(z) && !(d==="6" && z===9 && iv.has(3) && iv.has(6) && !iv.has(10)));
  if(x===undefined){ const G=[...new Set(_soloScalePcs(ch,gr))].map(z=>((z-rc)%12+12)%12).sort((a,b)=>a-b); if(G.length===7 && G[0]===0) x=G[{"3":2,"5":4,"6":5,"7":6}[d]]; else if(G.length<12){ const S=new Set(G); x=({"3":[4,3],"5":[7,6,8],"6":[9,8],"7":[10,11]}[d]||[]).find(z=>S.has(z)); } }
  return x===undefined ? null : (rc+x)%12; }
/* « Bâti sur » : l'arpège empilé en tierces dans la gamme de l'accord, depuis ce degré ; gamme sans 7 notes : null (l'arpège de l'accord) */
function _rafBati(ch, gr){ const RF=(window._raf && window._raf.etat) || {}, d={"3":2,"5":4,"6":5,"7":6}[RF.bati]; if(!d || (RF.matiere!=="triade" && RF.matiere!=="7e")) return null; const k=_sfAcc(ch); if(!k) return null;
  const rc=((k.root%12)+12)%12, G=[...new Set(_soloScalePcs(ch,gr))].map(z=>((z-rc)%12+12)%12).sort((a,b)=>a-b); if(G.length!==7 || G[0]!==0) return null;
  return (RF.matiere==="7e"?[0,2,4,6]:[0,2,4]).map(j=>(rc+G[(d+j)%7])%12); }
/* la rafale, de sa première note jusqu'avant la cible. Avec « Part de » : on part du degré choisi, puis les notes de l'arpège ; la longueur la plus proche du palier, 8 notes au plus */
function _rafSuite(cible, ch, gr, n, sens){ const RF=(window._raf && window._raf.etat) || {}, pcs=_rafPcs(ch,gr), libre=()=>({N:_rafNotes(cible,pcs,n,sens), ok:false}); if(!RF.depart || RF.depart==="auto") return libre();
  const pc=_rafDegPc(ch,gr,RF.depart); if(pc===null) return libre(); const S=new Set(pcs), pas=sens>0?-1:1, entre=[]; let best=null;
  for(let m=cible+pas; m>=RAF_BAS && m<=RAF_HAUT && entre.length<8; m+=pas){ const p=((m%12)+12)%12; if(p===pc && entre.length){ const e=Math.abs(entre.length+1-n); if(!best || e<=best.e) best={e, N:[m,...[...entre].reverse()]}; } if(S.has(p)) entre.push(m); }
  return best ? {N:best.N, ok:true} : libre(); }
function _rafNotes(cible, pcs, n, sens){''')
r('  const RF=(window._raf && window._raf.etat) || {}, _arp=(RF.matiere==="triade"||RF.matiere==="7e"), _k=_arp ? _sfAcc(ch) : null;','  { const b=_rafBati(ch,gr); if(b) return b; }   // v1882\n  const RF=(window._raf && window._raf.etat) || {}, _arp=(RF.matiere==="triade"||RF.matiere==="7e"), _k=_arp ? _sfAcc(ch) : null;')
r('  const pcs=_rafPcs(gr.chords[(k-1+L)%L], gr);\n  const tient=x=>_rafNotes(x, pcs, n, RF.sens||1).length; let best=c;','  const tient=x=>{ const z=_rafSuite(x, gr.chords[(k-1+L)%L], gr, n, RF.sens||1); return z.ok ? 100-Math.abs(z.N.length-n) : z.N.length; }; let best=c;')
r('  const _pcs=_rafPcs(ch, gr);\n  if(dernier){','  if(dernier){')
r('const N=_rafNotes(c, _pcs, n, RF.sens||1), d0','const N=_rafSuite(c, ch, gr, n, RF.sens||1).N, d0')
r('depart=Math.max(0, barBeats-n*0.25);\n  if(debut<1e-6)','depart=Math.max(0, barBeats-Math.max(n, (RF.depart && RF.depart!=="auto")?8:0)*0.25);\n  if(debut<1e-6)')
r('clic:true, matiere:"gamme"};','clic:true, matiere:"gamme", depart:"auto", bati:"R"};')
# les deux menus, après les réglages de v1700
r('''  { const m=document.createElement("div"); m.id="rfgManche";''','''  const menu=(id, cle, tete, choix, vu)=>{ const e=document.createElement("select"); e.id=id; e.className="grid-toggle rf-reglage rf-menu"; e.setAttribute("aria-label",tete); choix.forEach(v=>e.append(new Option("⚡ "+tete+" : "+v,v)));   // v1882
    const paint=()=>{ e.value=choix.includes(RFo()[cle])?RFo()[cle]:choix[0]; e.style.display=(_gridRafOn && vu())?"":"none"; }; e.addEventListener("change",()=>{ RFo()[cle]=e.value; sauveRF(); if(window._rafG) window._rafG.renouveler(); }); paint(); _gridToggleSync.push({b:e, paint}); toggles.appendChild(e); return paint; };
  menu("rfgDep","depart","Part de",["auto","R","3","5","6","7"],()=>true);
  { const p=menu("rfgBati","bati","Bâti sur",["R","3","5","6","7"],()=>(RFo().matiere||"gamme")!=="gamme"); document.getElementById("rfgMat") ? document.getElementById("rfgMat").addEventListener("click",p) : toggles.querySelector("#rfgMat").addEventListener("click",p); }
  { const m=document.createElement("div"); m.id="rfgManche";''')
r('.grid-toggle.rf-reglage{border-color:#6b7cff;color:#c9d1ff;}','.grid-toggle.rf-reglage{border-color:#6b7cff;color:#c9d1ff;} select.rf-menu{text-align:center;text-align-last:center;} .rfg-dep{color:#2ecc71;font-weight:700;}')
# l'affichage
r('return {i, midis:midis.join(), titre:fr(ch)+" → "+fr(nx),','const b=_rafBati(ch,gr), RFe=(window._raf&&_raf.etat)||{}; let sur=""; if(b){ sur="bâti sur la "+RFe.bati; if(RFe.matiere==="7e"){ const v=_fbArpDepuis; try{ _fbArpDepuis={"3":2,"5":4,"6":5,"7":6}[RFe.bati]; sur="arpège de "+_accFr(_sfArpAuto(ch,gr))+", "+sur; }catch(e){} finally{ _fbArpDepuis=v; } } }   // v1882\n return {i, dep:raf.length?(x=>({"13":"6 (13)","b13":"b6 (b13)"})[x]||x)(lab(raf[0],ch)):"", sur, midis:midis.join(), titre:fr(ch)+" → "+fr(nx),')
r('return {midi:m, corde:pos[k].c, fret:pos[k].f, arr:a,','return {midi:m, dep:k===0 && !a, corde:pos[k].c, fret:pos[k].f, arr:a,')
r('stroke="${x.arr?"#f5c518":"#2f7df6"}" stroke-width="1.5"/>`;','stroke="${x.arr?"#f5c518":x.dep?"#2ecc71":"#2f7df6"}" stroke-width="${x.dep?3:1.5}"/>`;')
r('''box.innerHTML=(V.titre?'<div class="rfg-titre">⚡ '+V.titre+"</div>":"")''','''box.innerHTML=(V.titre?'<div class="rfg-titre">⚡ '+V.titre+(V.dep?'<br><span class="rfg-dep">part de '+V.dep+"</span>"+(V.sur?" · "+V.sur:""):"")+"</div>":"")''')
r('c.setAttribute("stroke","#ffffff"); c.setAttribute("stroke-width","3");   /* plus grosses','c.setAttribute("stroke",x.dep?"#2ecc71":"#ffffff"); c.setAttribute("stroke-width",x.dep?"5":"3");   /* v1882 : le départ en vert ; plus grosses')
r('function dessinerGrand(){\n','''/* v1882 — à côté du mode : R = … et la première note de la rafale */
function titre(){ const t=document.getElementById("boardScaleNow"); if(!t) return; const k=repere(); if(!k){ delete t.dataset.rafr; return; } let m=null; try{ m=NOTES.indexOf(effSrcRoot()); }catch(e){} const A=[]; if(k.root!==m) A.push("R = "+k.note); if(cur && cur.dep && cur.i===courant(_activeGrid)) A.push("part de "+cur.dep); if(A.length) t.dataset.rafr=A.join(" · "); else delete t.dataset.rafr; }
function dessinerGrand(){ titre();
''')
r('window._rafG={repere,','window._rafG={repere, titre,')
r('if(_rafR && _rafR.root!==srcRootIdx) _bsn.dataset.rafr="R = "+_rafR.note; else delete _bsn.dataset.rafr;','if(window._rafG && window._rafG.titre) window._rafG.titre();')
r('>v1881 · 25/12</div>','>v1882 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
