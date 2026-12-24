# python3 outils/patch1865.py — Triades & quartes : le manche ne bouge plus, toutes les formes tiennent dessus ; les pointillés suivent le sens (demande de Jérémy)
J=[('F=[...f.frets,...(g&&i+1<L.length?g.frets:[])], vide=','F=L.flatMap(z=>z.frets), vide='),
('nb=Math.max(6,hi-lo+2), a=vide?1:Math.max(1,Math.min(lo-1,hi+1-nb+(hi-lo+3<=nb?1:0))), b=Math.max(a+nb-1,hi), R=Math.min(17,(H-40)/(n-1)/2+3), x0=30+(vide?2*R+2:0), fw=(W-x0-R)/(b-a+1)','a=vide||lo<4?1:lo, b=Math.max(hi,a+6), R=Math.min(17,(H-40)/(n-1)/2+3,(W-46)/(b-a+1+(vide?1.4:0))*.77), x0=30+(vide?2*R+2:0), fw=(W-x0-4)/(b-a+1)'),
('x2="${W-R}"','x2="${W-4}"'),
('let on=false, c=null, L=[], i=0,','let nx=-1; const suiv=()=>joue?nx:M.ong!=="d"&&M.sens==="↘"?i-1:i+1<L.length?i+1:-1; let on=false, c=null, L=[], i=0,'),
('g=L.length>1?L[(i+1)%L.length]:null','ns=suiv(), g=L[ns]||null'),
('(g&&i+1<L.length?[[g,0]','(g?[[g,0]'),('r=p?R:R*.82;','r=p?R:R*(fw<26?.72:.82);'),('data-k="${p?i:i+1}"','data-k="${p?i:ns}"'),
('f=L[i], g=L[i+1]; p.innerHTML','f=L[i], g=L[suiv()]; p.innerHTML'),
('choisir(O[k]); const N=','nx=O[(k+1)%O.length]; choisir(O[k]); const N='),
('for(let q=a;q<=b;q++){ const k=[3,5,7,9,12,15,17,19].includes(q);','for(let q=a;q<=b;q++){ const k=[3,5,7,9,12,15,17,19].includes(q); if(k&&n>5) (q===12?[1.5,3.5]:[2.5]).forEach(s=>{ o+=`<ellipse cx="${X(q)}" cy="${Y(s)}" rx="4" ry="4" fill="#262c3a"/>`; });'),
('garder(); boutons(); if(r) jouer(); });','garder(); boutons(); manche(); ici(); if(r) jouer(); });')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
J+=[(':aug(f)?", une quarte augmentée"',':aug(f)?", quarte augmentée"')]
C=[('#qtIci{grid-area:ici;text-align:center;font-size:14px;line-height:1.35;color:#fff;}','#qtIci{grid-area:ici;height:19px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;text-align:center;font-size:min(14px,3.75vw);line-height:19px;color:#fff;}'),
('#qtPhrase,#qtIci{font-size:13px;}','#qtPhrase,#qtIci{font-size:13px;} #qtPanel #qtIci{height:36px;line-height:18px;white-space:normal;}')]
f('outils/tq1862/qt.css',C); f('outils/tq1862/qt.js',J); f('essai/complet.html',J+C+[('>v1864 · 24/12</div>','>v1865 · 24/12</div>')]); print('ok')
