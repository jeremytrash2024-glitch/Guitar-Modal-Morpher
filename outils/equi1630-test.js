const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e)));
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; const E=w.eval('typeof EQUILIBRE_RB!=="undefined"?EQUILIBRE_RB:null');
 ok(!!E && Object.keys(E).length>=200,'table d\'équilibre présente ('+(E?Object.keys(E).length:0)+' grilles)');
 const db=(id,f)=>w.eval(`(()=>{ let g=null; STYLE_FAMILIES.forEach(F=>(F.grids||[]).forEach(x=>{ if(x.id==="${id}") g=x; })); _activeGrid=g; _rythmeDbGrille=0; return ${f}; })()`);
 const r=id=>20*Math.log10(db(id,'_arpGainRythme({mode:"strum"})')), b=id=>db(id,'_basseDbFamille()'), fam=id=>db(id,'(FAMILLE_BASSE_DB[_famParGrille.get(_activeGrid.id)]||0)');
 for(const [id,c] of [['rock-echelle-mixolydien',13.5],['fus-carlton-fa-dorien',null],['prog-plini-cordes-vides-re',null]]){
  const v=E?E[id]:undefined; ok(v>0,id+' corrigée ('+v+' dB)');
  { const m=w.eval('(typeof EQUILIBRE_MIX!=="undefined"&&EQUILIBRE_MIX["'+id+'"])||0'); ok(Math.abs(r(id)-v/2-m)<0.01,'  rythmique +'+(v/2)+' +'+m+' dB ('+r(id).toFixed(2)+')'); }
  ok(Math.abs((b(id)-fam(id))+v/2)<0.01,'  basse −'+(v/2)+' dB ('+(b(id)-fam(id)).toFixed(2)+')');
 }
 ok(!E || !E['jz-basse-immobile'],'jz-basse-immobile (guitare déjà au-dessus) : non touchée');
 { const m=w.eval('(typeof EQUILIBRE_MIX!=="undefined"&&EQUILIBRE_MIX["jz-basse-immobile"])||0'); ok(Math.abs(r('jz-basse-immobile')-m)<0.01 && Math.abs(b('jz-basse-immobile')-fam('jz-basse-immobile'))<0.01,'  basse inchangée, rythmique = seulement l\'équilibre du mélange'); }
 ok(errs.length===0,'aucune erreur JS');
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
