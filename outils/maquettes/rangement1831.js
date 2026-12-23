(function(){
 const card=document.querySelector('#progressionList .prog-card'), T=card.querySelector('.grid-toggles'), I=card.querySelector('.grid-inst-row'), avis=[...card.querySelectorAll('.grid-toggles')].find(x=>x!==T);
 const tx=e=>e.tagName==='SELECT'?(e.selectedOptions[0]||{}).textContent||'':e.textContent, tous=()=>[...T.children,...I.children];
 const pris=rx=>tous().filter(e=>e.nodeType===1 && !e.dataset.rg && rx.test(tx(e).trim())).map(e=>{e.dataset.rg=1;return e});
 const css=document.createElement('style'); css.textContent=`
 .rg{margin-top:12px;display:flex;flex-direction:column;gap:8px}
 .rg-t{font-size:13px;font-weight:700;color:#8d95a8;margin:8px 2px 0}
 .rg-l{border:1px solid #2a3040;border-radius:14px;background:#12151d;overflow:hidden}
 .rg-h{display:flex;align-items:center;min-height:52px}
 .rg-h>.grid-toggle{flex:0 0 104px;height:40px;margin:6px 0 6px 6px;padding:0 4px !important;border-radius:10px;font-size:15px !important;font-weight:700;text-align:center;border:1.5px solid #3b4050;background:#000;color:#a9b0c0}
 .rg-h>.grid-toggle.on{background:#234a9c;border-color:#3f78e8;color:#fff}
 .rg-o{flex:1;min-width:0;height:52px;display:flex;align-items:center;gap:8px;padding:0 14px 0 12px;border:0;background:none;color:#c9cedb;font:inherit;font-size:14px;text-align:left}
 .rg-o span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.rg-o i{font-style:normal;color:#7aa5ff;font-size:16px}
 .rg-d{display:none;padding:4px 8px 10px;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;border-top:1px solid #2a3040;padding-top:10px}
 .rg-l.ouvert .rg-d{display:grid}
 .rg-d>*,.rg-e>*{width:100% !important;max-width:none !important;min-width:0;min-height:42px;margin:0 !important;padding:0 6px !important;font-size:13px !important;white-space:nowrap;border-radius:10px;text-align:center}
 .rg-d>select{grid-column:1/-1;text-align:left;text-overflow:ellipsis;font-size:15px !important;padding:0 12px !important}
 .rg-e{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .rg-e>.at-aide{grid-column:1/-1;min-height:0;text-align:left;padding:0 4px !important}`; document.head.appendChild(css);
 const R=document.createElement('div'); R.className='rg'; T.before(R);
 const titre=t=>{const d=document.createElement('div');d.className='rg-t';d.textContent=t;R.appendChild(d)};
 const court=s=>s.replace(/^(Son basse|Basse|Batterie|Rythmique|Nappe|Son nappe|Chœur|Niveau [^:]+|Solo|Voix solo|Feel)\s*:\s*/,'').replace(/^(Chœur|Nappe|Solo) /,'').trim();
 function ligne(nom,rxT,rxD,resume){ const t=pris(rxT)[0]; const D=rxD.flatMap(r=>pris(r)); if(!t) return; const l=document.createElement('div'); l.className='rg-l'; l.dataset.nom=nom;
  const h=document.createElement('div'); h.className='rg-h'; t.removeAttribute('style'); h.appendChild(t); t.textContent=t.textContent.replace(/ : .*/,'');
  const o=document.createElement('button'); o.type='button'; o.className='rg-o'; const s=document.createElement('span'), c=document.createElement('i'); c.textContent=D.length?'▾':''; s.textContent=resume(D.map(e=>court(tx(e)))); o.append(s,c); h.appendChild(o);
  const d=document.createElement('div'); d.className='rg-d'; D.forEach(e=>{e.style.cssText='';d.appendChild(e)}); l.append(h,d); o.onclick=()=>{const v=l.classList.contains('ouvert');R.querySelectorAll('.ouvert').forEach(x=>{x.classList.remove('ouvert');x.querySelector('i').textContent='▾'}); if(!v){l.classList.add('ouvert');c.textContent='▴'}}; R.appendChild(l); }
 const inst=[...I.children].filter(e=>e.classList.contains('grid-inst-select')||/^[‹›]$/.test(e.textContent)); 
 titre('Le groupe');
 const sel=I.querySelector('.grid-inst-select'); [...I.children].forEach(e=>{ if(/^[‹›]$/.test(e.textContent)) e.dataset.rg=1,e.style.display='none'; });
 const an=sel.selectedOptions[0].textContent;
 ligne('Rythmique',/^Rythmique : (ON|OFF|oui|non)$/,[new RegExp('^'+an+'$'),/^Rythmique :/,/^Articulation/,/^Notes/,/^Clavier/,/^Arpège/],a=>a[0]);
 ligne('Basse',/^Basse : (ON|OFF|oui|non)$/,[/^Son basse/,/^Basse : /,/^Basse HP/],a=>a[0]);
 ligne('Batterie',/^Batterie : (ON|OFF|oui|non)$/,[/^Batterie :/,/^Feel/,/^Taiko/],a=>a[0]);
 ligne('Nappe',/^Nappe : (ON|OFF|oui|non)$/,[/^Son nappe/,/^Nappe :/],a=>a[0]);
 ligne('Chœur',/^Chœur : (ON|OFF|oui|non)$/,[/^Chœur : /,/^Voyelle/,/^Niveau chœur/],a=>a[0]);
 titre('Les solistes');
 ligne('Solo',/^Solo : (ON|OFF|oui|non)$/,[/^Solo :/,/^Niveau solo/,/^Voix solo/,/^Registre/],a=>a[0]);
 ligne('Sax',/^(Sax|Phrase|Synthé|Shakuhachi) : (ON|OFF|oui|non)$/,[/^Niveau (sax|phrase|synth|shaku)/i,/^Phrase libre/],a=>a[0]);
 titre("Pour s'entraîner"); const e=document.createElement('div'); e.className='rg-e'; R.appendChild(e); [/^🎷/,/^🎤/,/^⚡/,/^Note en tête/,/^📖/].flatMap(r=>pris(r)).forEach(x=>{ e.appendChild(x)});
 const l=document.createElement('div'); l.className='rg-l'; l.innerHTML='<div class="rg-h"><button type="button" class="rg-o"><span style="font-weight:700;font-size:15px">Autres réglages</span><i>▾</i></button></div><div class="rg-d"></div>'; const d=l.querySelector('.rg-d'); tous().filter(x=>!x.dataset.rg && x.offsetParent && tx(x).trim() && x.id!=='rfgManche').forEach(x=>{x.style.cssText='';d.appendChild(x)}); avis.style.gridColumn='1/-1';d.appendChild(avis); l.querySelector('.rg-o').onclick=()=>l.classList.toggle('ouvert'); R.appendChild(l);
 {const x=(l,a,b)=>[...R.querySelectorAll(`[data-nom=${l}] option`)].forEach(o=>o.textContent=o.textContent.replace(a,b)); x('Basse','Son basse :','Son :'); x('Basse',/^Basse :/,'Jeu :');}
 T.style.display='none'; I.style.display='none';
})();
