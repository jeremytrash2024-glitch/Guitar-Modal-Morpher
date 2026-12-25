# python3 outils/patch1870.py — retours de Jérémy : pad plus fort et vraies cordes dans Triades & quartes ; manche de Mélodie harmonisée aux proportions d'un manche, debout
J=[('M.accord?.6:[.88,.21,.8,.19][k]','M.accord?.78:[1.14,.27,1.04,.25][k]'),
('stroke="${q===1?"#8a93a6":"#3a4152"}" stroke-width="${q===1?3:1.5}"/>`; for(let s=0;s<n;s++)','stroke="${q===1?"#8a93a6":"#2e3442"}" stroke-width="${q===1?4:1.5}"/>`; for(let s=0;s<n;s++)'),
('x2="${W-4}" y1="${Y(s)}" y2="${Y(s)}" stroke="${u?"#aab2c5":"#2f3542"}" stroke-width="${1+(n-1-s)*.3}"/>','x2="${W}" y1="${Y(s)}" y2="${Y(s)}" stroke="${u?"#dde3f0":"#78819a"}" stroke-width="${(1+(n-1-s)*.45).toFixed(2)}"/>'),
('fill="${u?"#a9b0c0":"#4b5262"}">','fill="${u?"#dde3f0":"#78819a"}">')]
M=[('z.innerHTML=""; const s=_coul.dessin(r,pos,tun,R,()=>false,f,pos.flat()); if(s) z.append(s); }',
 'z.innerHTML=""; const L=pos.flat(), nb=Math.max(...L)-Math.min(...L.filter(q=>q>0))+1, pas=(r.width-34)/Math.max(5,nb+(L.includes(0)?1:0))*.75, h=Math.min(r.height,(pos.length-1)*pas+58), s=_coul.dessin({width:r.width,height:h},pos,tun,R,()=>false,f,L); if(s){ s.style.height=h+"px"; s.style.marginTop=Math.max(0,(r.height-h)/2)+"px"; z.append(s); } }')]
M+=[('  $("mhManche").addEventListener("click",e=>{ const c=e.target.closest(".cl-pt"); if(!c) return; const [h,f]','  { let av=""; new ResizeObserver(()=>{ const m=$("mhMain"), t=m.clientWidth+"x"+m.clientHeight; if(t!==av&&m.clientHeight){ av=t; manche(); } }).observe($("mhMain")); }\n  $("mhManche").addEventListener("click",e=>{ const c=e.target.closest(".cl-pt"); if(!c) return; const [h,f]')]
C=[(' #mhPanel #mhManche{height:100%;}',' #mhPanel #mhManche{height:100%;overflow:hidden;} @media (orientation:portrait){ #mhPanel[data-s=manche] #mhMain{margin:0 -10px 0 -12px;} }')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.js',J); f('essai/complet.html',J+M+C+[('>v1869 · 24/12</div>','>v1870 · 25/12</div>')]); print('ok')
