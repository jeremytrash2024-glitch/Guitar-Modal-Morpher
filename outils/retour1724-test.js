// v1724 — retour à la v1722 (Jérémy : le menu Motif de la v1723 ne lui sert pas ; le 1·3·2·4 dans le bouton sens « était très bien »).
const fs=require('fs'); const SAB=process.argv[3]==='sabotage';
let h=fs.readFileSync(process.argv[2],'utf8'); if(SAB) h=h.replace('id="arpSens"','id="arpMotif"></select><button id="arpSens"');
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
ok(!h.includes('id="arpMotif"'),'plus de menu Motif');
ok(h.includes('const SENS=["ar","m","d","s1324"]'),'bouton sens : ↗↘ ↗ ↘ 1·3·2·4');
ok(h.includes('>v1724 · 18/12</div>'),'badge v1724');
console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0);
