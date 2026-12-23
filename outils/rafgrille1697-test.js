// v1697 — interrupteur ⚡ Rafales : en fin d'accord, une rafale (3/5/7 double-croches de la gamme de l'accord) qui tombe sur le 1 de l'accord suivant,
// sur une note de cet accord, tenue.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
let html=require('fs').readFileSync(process.argv[2],'utf8');
if(SAB) html=html.replace('depart=Math.max(0, barBeats-n*0.25);','depart=Math.max(0, barBeats-n*0.25-0.5);');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 ok(typeof w._rafBar==="function" && w.eval('typeof _gridRafOn')==="boolean",'moteur des rafales présent');
 const G=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids)'); let n=0, faux=[];
 [1,2,3].forEach(p=>[1,-1].forEach(sens=>{ Object.assign(w._raf.etat,{palier:p,sens}); const N=w._raf.PALIERS[p-1];
  G.forEach(gr=>{ if(!gr.chords||!gr.chords.length) return; const L=gr.chords.length;
   gr.chords.forEach((ch,i)=>{ const bb=(ch.sig||4), beats=ch.beats||bb; if(beats<bb) return; const fin=beats-bb;
     const ev=w._rafBar(ch,gr,i,fin,bb).filter(e=>e.raf==="rafale"); const nx=gr.chords[(i+1)%L], cible=w._rafCibleDe?w._rafCibleDe(gr,i+1):w._rafCible(nx); if(cible===null) return; n++;
     const pcs=new Set(w._soloScalePcs(ch,gr)); const k=w.kvParseChord(nx.name); const tons=new Set(k.iv.map(x=>(k.root+x)%12));
     const der=ev[ev.length-1];
     const bon= ev.length===N && Math.abs(der.beat+0.25-bb)<1e-9 && ev.every(e=>pcs.has(e.midi%12)) && ev.every((e,j)=>!j || (sens>0 ? e.midi>ev[j-1].midi : e.midi<ev[j-1].midi))
        && (sens>0 ? der.midi<cible : der.midi>cible) && Math.abs(der.midi-cible)<=4 && tons.has(cible%12);
     if(!bon && faux.length<3) faux.push(gr.id+' #'+i+' p'+p+' s'+sens); if(!bon) n=-1e9; }); }); }));
 ok(n>1000 && !faux.length,'toutes les grilles, 3 paliers, 2 sens : la rafale finit sur la barre, dans la gamme, d\'un pas (≤ 2 tons, gammes pentatoniques comprises) vers une note de l\'accord suivant '+faux.join(', '));
 const gr=G.find(g=>g.id==="fus-quartes-basse"); Object.assign(w._raf.etat,{palier:1,sens:1});
 const a=w._rafBar(gr.chords[1],gr,1,0,4).find(e=>e.raf==="arrivee"), r=w._rafBar(gr.chords[0],gr,0,4,4).filter(e=>e.raf==="rafale");
 ok(a && a.beat===0 && a.dur>=1 && a.midi===w._rafCible(gr.chords[1]) && r.length && r[r.length-1].midi<a.midi,'l\'arrivée est sur le 1 de l\'accord suivant, tenue (Do 6/9 : '+(a&&w.eval('NOTES')[a.midi%12])+')');
 ok(w._rafBar(gr.chords[0],gr,0,0,4).every(e=>e.raf==="arrivee"),'au milieu d\'un accord, la guitare se tait (pas de rafale)');
 w.eval('enterApp(); const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-basse"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g;');
 const bt=[...d.querySelectorAll('.grid-toggle')].find(b=>/⚡ Rafales/.test(b.textContent)); ok(!!bt,'interrupteur ⚡ Rafales sur la grille');
 if(bt){ bt.click(); ok(w.eval('_gridRafOn')===true,'il s\'allume'); bt.click(); }
 ok(/v(169[7-9]|1[7-9]\d\d) · /.test(d.body.innerHTML),'badge ≥ v1697');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
