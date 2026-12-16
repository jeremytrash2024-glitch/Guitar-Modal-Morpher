// v1679 — carte « Chaque note en tête » : 5 qualités × 2 jeux de cordes × 12 tonalités, chaque note du mode en haut d'un accord.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const carte=d.getElementById('homeTete'); ok(!!carte,'carte « Chaque note en tête » à l\'accueil');
 if(!carte) throw new Error('pas de carte');
 if(SAB) w._nt.T["m7/aigu"][2][0][3]+=1;
 carte.click(); const P=d.getElementById('ntPanel');
 ok(P && !P.classList.contains('hidden'),'la carte ouvre son panneau');
 const OUV=[40,45,50,55,59,64]; let err=[];
 for(const Q of w._nt.QUAL) for(const cor of ["aigu","milieu"]) for(let r=0;r<12;r++){
   const A=w._nt.placer(Q.k,cor,r);
   if(A.length!==7) err.push(Q.k+cor+r+' : '+A.length+' accords');
   const tops=A.map(a=>((a.haut-r)%12+12)%12).sort((x,y)=>x-y).join();
   if(tops!==Q.mode.join()) err.push(Q.k+' '+cor+' '+r+' : notes du haut '+tops);
   A.forEach(a=>{ const f=a.frets; if(Math.min(...f)<1||Math.max(...f)>17) err.push(Q.k+cor+r+' hors cases '+f);
     if(Math.max(...f)-Math.min(...f)>3) err.push(Q.k+cor+r+' écart '+f);
     a.midis.forEach(m=>{ if(!Q.mode.includes(((m-r)%12+12)%12)) err.push(Q.k+cor+r+' note hors mode '+f); });
     for(let i=1;i<4;i++) if(a.midis[i]<=a.midis[i-1]) err.push(Q.k+cor+r+' voix croisées '+f); });
 }
 ok(!err.length,'120 rangées : 7 accords, chaque note du mode en haut, cases 1-17, écart ≤ 3, notes du mode'+(err.length?' — '+err.slice(0,3).join(' | '):''));
 w._nt.etat.ton="C"; w._nt.etat.q="m7"; w._nt.etat.cordes="aigu"; w._nt.rendre();
 const cartes=[...d.querySelectorAll('#ntSeq .nt-carte')];
 ok(cartes.length===7,'7 cartes affichées');
 ok(cartes.map(c=>c.querySelector('.nt-deg').textContent.split(' ')[0]).join(' ')==="b7 1 9 b3 11 5 13",'Do m7 aigu : rangé dans l\'ordre où la note du haut monte (b7 replié une octave plus bas)');
 ok(cartes.map(c=>c.querySelector('.nt-nom').textContent).join('|')==="Do m7|Do m7|Do m9|Do m7|Do m11|Do m7|Do m6",'Do m7 aigu : noms');
 ok(cartes[2].querySelector('.nt-grille').textContent==="x-x-8-8-8-10",'Do m9 = x-x-8-8-8-10');
 ok(/Fa 7/.test(cartes[6].textContent),'la 13 avertit : triton de Fa 7');
 w._nt.etat.ton="A"; w._nt.rendre(); const cA=[...d.querySelectorAll('#ntSeq .nt-carte')];
 ok(!!cA[1].querySelector('.nt-couloir') && !!cA[6].querySelector('.nt-couloir') && cA[1].querySelector('.nt-grille').textContent==="x-x-5-5-5-7",'La m7 : 1→9 et 13→b7, seule la note du dessus bouge ; La m9 = x-x-5-5-5-7');
 w._nt.etat.ton="C"; w._nt.etat.q="maj7"; w._nt.rendre();
 ok(/Ré m7 \/ Do/.test(d.getElementById('ntSeq').textContent),'la 4 du ionien : Ré m7 / Do');
 ok(+(d.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]>=1679,'badge ≥ v1679');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0); },1800);
