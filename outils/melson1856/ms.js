// v1856 — le son de Ma mélodie (Jérémy : « pas les mêmes octaves, pas les mêmes volumes, sons bofs »). La folk des grilles passe par un filtre fait pour le mélange (−14 dB sous 320 Hz) : seule, sa fondamentale disparaît et l'oreille accroche l'octave.
// Ici : l'échantillon nu, toutes les notes au même volume, et des échantillons voisins choisis pour que le timbre ne saute pas d'une corde à l'autre.
window._melSon=(function(){
  const SONS=[["nylon","Nylon"],["acier","Folk"],["piano","Piano"]], CLE="gmmMelSon", $=id=>document.getElementById(id);
  // [de, à, échantillon] : les zones dont les harmoniques sautaient empruntent leur voisine
  const ZONES={nylon:[[43,48,49],[54,56,53],[57,58,59],[63,65,62],[66,67,68],[71,74,70]], acier:[[43,48,49],[68,74,67],[75,75,76]]};
  let son=(()=>{ try{ const s=localStorage.getItem(CLE); return SONS.some(x=>x[0]===s)?s:"nylon"; }catch(e){ return "nylon"; } })(), voix=[], jeton=0;
  const banque=()=>{ const s=_guitEch[son]; return s&&s.ctx===audioCtx?s:null; };
  // la guitare arrive par le réseau sur le téléphone : on attend la vraie note plutôt que de jouer un synthé à sa place
  async function prete(){ initAudio(); const id=son; for(let i=0;i<40&&id===son;i++){ const p=_guitEchPrepare(id), s=banque(); if(s&&s.pret){ await s.pret; return !!Object.keys(s.bufs).length; } if(p&&p.then) await p; else await new Promise(r=>setTimeout(r,150)); } return false; }
  function source(st,m){ const z=(ZONES[son]||[]).find(z=>m>=z[0]&&m<=z[1]); if(z&&st.bufs[z[2]]) return z[2]; return Object.keys(st.bufs).map(Number).reduce((a,k)=>Math.abs(k-m)<Math.abs(a-m)?k:a,999); }
  // volume entendu : sans le grave que ni l'oreille ni le haut-parleur ne suivent (passe-haut 250 Hz), 0,5 s après l'attaque
  function niveau(st,k,r){ st.niv=st.niv||{}; const cle=k+":"+r.toFixed(3); if(st.niv[cle]!==undefined) return st.niv[cle]; const b=st.bufs[k], x=b.getChannelData(0), i0=Math.round(((st.debut[k]||0)+.02)*b.sampleRate), n=Math.min(x.length-i0,Math.round(.5*b.sampleRate*r)), a=Math.exp(-2*Math.PI*250/(b.sampleRate*r)); let y=0,p=0,e=0; for(let i=0;i<n;i++){ const v=x[i0+i]; y=a*(y+v-p); p=v; e+=y*y; } return st.niv[cle]=10*Math.log10(e/Math.max(1,n)+1e-12); }
  function sonner(m,rel,dur,db){ const st=banque(); if(!st) return false; const k=source(st,m); if(!st.bufs[k]) return false; const b=st.bufs[k], r=Math.pow(2,(m-k)/12), t=audioCtx.currentTime+Math.max(.01,rel||0), deb=st.debut[k]||0, d=Math.min(dur||1.4,(b.duration-deb)/r-.15), src=audioCtx.createBufferSource(), g=audioCtx.createGain(), v=Math.min(6,Math.pow(10,((db===undefined?-31:db)-niveau(st,k,r))/20));
    src.buffer=b; src.playbackRate.value=r; g.gain.setValueAtTime(v,t); g.gain.setValueAtTime(v,t+d); g.gain.linearRampToValueAtTime(0,t+d+.12); src.connect(g); g.connect(_amBus().guitar); src.start(t,deb); src.stop(t+d+.15); const o={src,g}; voix.push(o); src.onended=()=>{ voix=voix.filter(x=>x!==o); try{ g.disconnect(); }catch(e){} }; return true; }
  // une note ; fort = par-dessus un accord
  function note(m,rel,dur,fort){ initAudio(); if(audioCtx.state!=="running") audioCtx.resume(); const db=fort?-25:-31; if(sonner(m,rel,dur,db)) return; const j=jeton, t0=performance.now(); prete().then(ok=>{ if(ok&&j===jeton&&performance.now()-t0<4000) sonner(m,rel,dur,db); }); }
  function taire(){ jeton++; if(!audioCtx) return; const n=audioCtx.currentTime; voix.forEach(o=>{ try{ o.g.gain.cancelScheduledValues(n); o.g.gain.setValueAtTime(o.g.gain.value,n); o.g.gain.linearRampToValueAtTime(0,n+.05); o.src.stop(n+.07); }catch(e){} }); }
  function choisir(id){ taire(); son=id; try{ localStorage.setItem(CLE,id); }catch(e){} const M=_cmDir==="m2c"&&_cmMelody.length?_cmMelody.map(n=>n.midi):[67,65,64,62,60]; prete().then(ok=>{ if(ok&&son===id) M.forEach((m,i)=>sonner(m,.03+i*.34,i===M.length-1?1.4:.45)); }); }
  return {note,taire,prete,choisir,sons:SONS,son:()=>son};
})();
