// node outils/niveau1895-test.js <fichier> <fichier v1894> — synthé et Solo +2 dB dans les deux grilles Rock en Ré, rien d'autre ne change dans l'app
const fs=require('fs'),vm=require('vm'); const [A,B]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8')); let ko=0; const ok=(n,v)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n); };
const G=(s,id)=>{ const i=s.indexOf('{id:"'+id+'"'); return s.slice(i,s.indexOf('\nname:',i)); };
for(const id of ['rock-re-ombre','rock-re-soleil']){ const n=k=>+(G(A,id).match(new RegExp('\\b'+k+':(-?[\\d.]+)'))||[])[1]; ok(id+' : Solo -8, synthé 6, rythmique 12, basse -4.5',n('soloDb')===-8&&n('phraseDb')===6&&n('rythmeDb')===12&&n('basseDb')===-4.5); }
const la=A.split('\n'),lb=B.split('\n'); const d=la.filter((l,i)=>l!==lb[i]).length; ok('trois lignes changées en tout (deux grilles, le badge) : '+d,la.length===lb.length&&d===3);
let e=0; for(const m of A.matchAll(/<script(?![^>]*src=)([^>]*)>([\s\S]*?)<\/script>/g)){ if(/json|module/.test(m[1])) continue; try{ new vm.Script(m[2]); }catch(x){ e++; } } ok('tous les scripts se lisent',!e);
console.log(ko?'ROUGE':'VERT'); process.exit(ko?1:0);
