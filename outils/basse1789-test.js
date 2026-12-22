// v1789-1791 — lentes : basse rythmée (au moins 5 notes par mesure en moyenne, sur la grosse caisse 0 · 1¾ · 2½, plus serrée au 2e tour) et plus forte. node outils/basse1789-test.js essai/complet.html
const fs=require('fs'); const h=fs.readFileSync(process.argv[2],'utf8'); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
for(const id of ["fus-neosoul-chroma","fus-demiton-boucle","fus-asato-soupir-mineur"]){ const a=h.indexOf('{id:"'+id+'"'), z=h.indexOf('{id:"',a+10), t=h.slice(a,z);
  const l=[...t.matchAll(/beats:(\d+).*?basseLigne:(\[\[.*?\]\]),basseLigne2:(\[\[.*?\]\])/g)].map(m=>[+m[1],JSON.parse(m[2]),JSON.parse(m[3])]); const n=k=>l.reduce((s,x)=>s+x[k].length,0)/(l.reduce((s,x)=>s+x[0],0)/4);
  ok(l.length>3&&n(1)>=5.5&&n(2)>n(1),id+' : '+(l.length?n(1).toFixed(1)+' puis '+n(2).toFixed(1):'0')+' notes par mesure');
  ok(l.length>3&&l.every(x=>[1,2].every(k=>[0,1.75,2.5].every(b=>x[k].some(q=>q[0]===b))&&x[k].every((q,i)=>!x[k][i+1]||q[0]+q[2]<=x[k][i+1][0]+1e-6))),id+' : sur la grosse caisse, sans chevauchement');
  const s=+(t.match(/basseSortieDb:([\d.]+)/)||[])[1]; ok(s>3,id+' : sortie +'+s+' dB'); }
console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0);
