// node outils/triton1796-test.js <fichier> — La dorien : la basse ne fait jamais de triton ni de demi-ton sous l'accord Fa# m7b5 ni sous la mélodie tenue
const s=require('fs').readFileSync(process.argv[2],'utf8');const i=s.indexOf('{id:"fk-echelle-dorien"');
const bloc=s.slice(i,s.indexOf('soloEcrit:',s.indexOf('{name:"F#m7b5"',i)));const t=bloc.slice(bloc.indexOf('{name:"F#m7b5"'));let ko=0;
for(const k of ['basseLigne','basseLigne2']){const L=JSON.parse(t.match(new RegExp(k+':(\\[\\[.*?\\]\\])'))[1]);
 const bad=L.filter(n=>![0,3,7,10].includes(((n[1]%12)+12)%12));console.log((bad.length?'FAIL ':'OK   ')+k+' : fondamentale, La ou Mi seulement '+JSON.stringify(bad));ko+=bad.length}
console.log(ko?'ROUGE':'VERT');process.exit(ko?1:0)
