// node outils/doigtes1908-test.js <fichier> <fichier v1907> — trois doigtés de Jérémy dans « La mixolydien b2 » : notes justes, écart de main, rien d'autre ne bouge
const fs=require('fs'),vm=require('vm'); const [S,T]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8')),A=S.split('\n'),B=T.split('\n'); let ko=0; const ok=(n,v,d)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n+(v||d===undefined?'':' → '+JSON.stringify(d).slice(0,300))); };
let e=0; for(const m of S.matchAll(/<script(?![^>]*src=)([^>]*)>([\s\S]*?)<\/script>/g)){ if(/json|module/.test(m[1])) continue; try{ new vm.Script(m[2]); }catch(x){ e++; } } ok('tous les scripts se lisent',!e);
const i=S.indexOf('{id:"rock-echhmaj-mixo-b2"'),g=S.slice(i,S.indexOf('}]}',i)+3),V=Object.fromEntries([...g.matchAll(/name:"([^"]+)",beats:8,voicing:"([^"]+)"/g)].map(m=>[m[1],m[2]]));
const pc=v=>[...new Set(v.split('-').map((f,k)=>f==='x'?null:([4,9,2,7,11,4][k]+ +f)%12).filter(x=>x!==null))].sort((a,b)=>a-b).join();
ok('La 7 : x-0-x-0-2-x, La Do# Sol',V.A7==='x-0-x-0-2-x'&&pc(V.A7)==='1,7,9',V.A7);
ok('Sol m(maj7) : 3-5-4-3-3-3, Sol Sib Ré Fa#',V['Gm(maj7)']==='3-5-4-3-3-3'&&pc(V['Gm(maj7)'])==='2,6,7,10',V['Gm(maj7)']);
ok('Fa# m7 : x-0-2-2-2-2, Fa# La Do# Mi',V['F#m7']==='x-0-2-2-2-2'&&pc(V['F#m7'])==='1,4,6,9',V['F#m7']);
ok('Mi m7b5 ne bouge pas',V.Em7b5==='x-7-8-7-8-x',V.Em7b5);
ok('écart de main : 3 cases au plus',Object.values(V).every(v=>{ const f=v.split('-').filter(x=>x!=='x'&&x!=='0').map(Number); return Math.max(...f)-Math.min(...f)<=3; }));
const D=A.map((l,k)=>[l,B[k]]).filter(([a,b])=>a!==b); ok('peu de lignes changées : la grille, sa mention, le badge',A.length===B.length&&D.length<=6,D.map(x=>x[0].slice(0,60)));
ok('volumes gardés',/soloDb:10, phraseDb:2.5, basseSortieDb:8.5/.test(g)); console.log(ko?'ROUGE':'VERT'); process.exit(ko?1:0);
