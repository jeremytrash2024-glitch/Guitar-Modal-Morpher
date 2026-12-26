// node outils/la71909-test.js <fichier> <fichier v1908> — La 7 x-0-2-0-2-x dans « La mixolydien b2 », deux lignes changées (l'accord, le badge)
const fs=require('fs'),vm=require('vm'); const [S,T]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8')),A=S.split('\n'),B=T.split('\n'); let ko=0; const ok=(n,v,d)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n+(v||d===undefined?'':' → '+JSON.stringify(d).slice(0,300))); };
let e=0; for(const m of S.matchAll(/<script(?![^>]*src=)([^>]*)>([\s\S]*?)<\/script>/g)){ if(/json|module/.test(m[1])) continue; try{ new vm.Script(m[2]); }catch(x){ e++; } } ok('tous les scripts se lisent',!e);
const i=S.indexOf('{id:"rock-echhmaj-mixo-b2"'),g=S.slice(i,S.indexOf('}]}',i)+3),V=[...g.matchAll(/name:"([^"]+)",beats:8,voicing:"([^"]+)"/g)].map(m=>m[1]+' '+m[2]);
ok('les quatre accords',V.join('|')==='A7 x-0-2-0-2-x|Gm(maj7) 3-5-4-3-3-3|F#m7 x-0-2-2-2-2|Em7b5 x-7-8-7-8-x',V);
const v=((V[0]||'').split(' ')[1]||'').split('-'),pc=[...new Set(v.map((f,k)=>f==='x'?-1:([4,9,2,7,11,4][k]+ +f)%12).filter(x=>x>=0))].sort((a,b)=>a-b).join(); ok('La 7 complet : La Do# Mi Sol',pc==='1,4,7,9',pc);
const D=A.filter((l,k)=>l!==B[k]); ok('deux lignes changées',A.length===B.length&&D.length===2,D.length); console.log(ko?'ROUGE':'VERT'); process.exit(ko?1:0);
