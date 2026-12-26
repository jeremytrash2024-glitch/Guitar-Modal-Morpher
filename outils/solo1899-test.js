// node outils/solo1899-test.js <fichier> <fichier v1898> — Solo +2 dB sur « Le Sib chante en haut », rien d'autre ne change
const fs=require('fs'); const [A,B]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8').split('\n')); let ko=0; const ok=(n,v)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n); };
const l=A.find(x=>x.startsWith('{id:"prog-sib-en-haut"')); ok('Solo à -6.5, synthé 9.5, rythmique 5, basse -4.5',/soloDb:-6\.5, phraseDb:9\.5/.test(l)&&/rythmeDb:5, basseDb:-4\.5/.test(l));
ok('deux lignes changées en tout : la grille et le badge',A.length===B.length&&A.filter((x,i)=>x!==B[i]).length===2); console.log(ko?'ROUGE':'VERT'); process.exit(ko?1:0);
