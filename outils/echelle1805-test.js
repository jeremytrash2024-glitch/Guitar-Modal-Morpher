// node outils/echelle1805-test.js <fichier> <id,…> — Échelle des modes : mêmes son, tempo, groove et nappe que La dorien ; notes dans le mode ; la note du mode tenue aux deux tours ; doigtés gardés
const s=require('fs').readFileSync(process.argv[2],'utf8');let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++};
const PC={C:0,'C#':1,D:2,'D#':3,E:4,F:5,'F#':6,G:7,'G#':8,A:9,'A#':10,B:11};
const M={ 'cin-echelle-lydien':['A:3',[9,11,1,3,4,6,8],[3],'5-x-6-6-5-x 4-x-4-4-4-x 2-x-2-2-2-x x-7-9-8-9-x'],'bea-echelle-ionien':['A:0',[9,11,1,2,4,6,8],[8,2],'5-x-6-6-5-x 4-x-4-4-3-x 2-x-2-2-2-x x-7-9-7-9-x'],'rock-echelle-mixolydien':['A:4',[9,11,1,2,4,6,7],[7],'5-x-5-6-5-x 3-x-4-4-3-x 2-x-2-2-2-x x-7-9-7-8-x'],
 'rock-echelle-eolien':['A:5',[9,11,0,2,4,5,7],[5],'5-x-5-5-5-x 3-x-3-4-3-x 1-x-2-2-1-x x-7-9-7-8-0'],'fk-echelle-phrygien':['A:2',[9,10,0,2,4,5,7],[10],'5-x-5-5-5-x 3-x-3-3-3-x 1-x-2-2-1-x x-7-8-7-8-x'],'fk-echelle-locrien':['A:6',[9,10,0,2,3,5,7],[3],'5-x-5-5-4-x 3-x-3-3-3-x 1-x-1-2-1-x x-6-8-7-8-x']};
for(const id of process.argv[3].split(',')){const [mode,G,N,V]=M[id];const i=s.indexOf('{id:"'+id+'"');if(i<0){ok(false,id+' : absente');continue}const t=s.slice(i,s.indexOf('{id:"',i+10));
 ok(/tempo:100, groove:"funkFusion"/.test(t)&&/voix:"nylon"/.test(t)&&/basseSon:"fingerReel"/.test(t)&&/nappe:"rhodes"/.test(t),id+' : le son de La dorien');
 if(V)ok([...t.matchAll(/voicing:"([^"]+)"/g)].map(x=>x[1]).join(' ')===V,id+' : doigtés gardés');
 const n=k=>{const r=[];for(const m of t.matchAll(k==='s'?/soloEcrit2?:(\[.*?\])(?=,soloEcrit2|\})/g:/phrase2?:(\[.*\]),/g)){try{for(const x of JSON.parse(m[1]))r.push(typeof x[0]==='string'?[x[0],x[2]]:[x[1],x[2]])}catch(e){}}return r};
 const T=n('s').concat(n('p')).map(x=>[PC[x[0].replace(/\d/,'')],x[1]]);ok(T.length>40&&T.every(x=>G.includes(x[0])),id+' : '+T.length+' notes, toutes dans '+mode);
 for(const q of N)ok(T.filter(x=>x[0]===q&&x[1]>=1.5).length>=2,id+' : la note du mode tenue '+T.filter(x=>x[0]===q&&x[1]>=1.5).length+' fois')}
console.log(ko?'ROUGE':'VERT');process.exit(ko?1:0);
