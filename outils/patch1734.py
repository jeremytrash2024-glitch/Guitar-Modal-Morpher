import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1734 — fiche « accord · arpège · gamme » étendue à toutes les grilles dont chaque accord fixe son arpège (arpJoue) :
#   12 grilles Jazz + So What + Le doigt qui descend (Jérémy : « on étend aux autres grilles »).
#   En bas du manche (doigté avec cordes à vide, cases ≤ 5), les cordes à vide à gauche du sillet ; noms des notes
#   épelés par degré depuis la fondamentale de l'arpège (Si♭ maj7 : Si♭ Ré Fa La), bémols écrits ♭.

rep('>v1733 · 20/12</div>','>v1734 · 20/12</div>')

rep('if(gr.ficheArp){ const sfBtn=', 'if(_sfPropose(gr)){ const sfBtn=')

rep('''function _sfCadre(accords){
const F=[]; accords.forEach(a=>_grVoicing(a.voicing).forEach(v=>{ if(v.fret>0) F.push(v.fret); }));
if(!F.length) return {f0:1, n:5};
const f0=Math.min(...F), f1=Math.max(...F); return {f0, n:Math.max(5, f1-f0+1)}; }''',
'''function _sfPropose(gr){ return !!(gr && (gr.ficheArp || (Array.isArray(gr.chords) && gr.chords.length && gr.chords.every(c=>c.arpJoue)))); }   // v1734
function _sfCadre(accords){
const F=[]; let vide=false; accords.forEach(a=>_grVoicing(a.voicing).forEach(v=>{ if(v.fret>0) F.push(v.fret); if(v.fret===0) vide=true; }));
if(!F.length) return {f0:1, n:5, vide};
const f1=Math.max(...F);
if(vide && f1<=5) return {f0:1, n:5, vide:true};   // v1734 : en bas du manche, les cordes à vide à gauche du sillet
const f0=Math.min(...F); return {f0, n:Math.max(5, f1-f0+1), vide:false}; }
function _sfBem(t){ return String(t).replace(/^(Do|Ré|Mi|Fa|Sol|La|Si)(b+)$/, (m,n,b)=>n+"♭".repeat(b.length)); }   // Sib → Si♭
function _sfEpeler(arpNom, ivA){   // v1734 : une lettre par degré depuis la fondamentale écrite dans le nom (Bbmaj7 → Si♭ Ré Fa La)
const m=/^([A-G])([#b]?)/.exec(String(arpNom||"")), LET="CDEFGAB", NAT=[0,2,4,5,7,9,11], FR={C:"Do",D:"Ré",E:"Mi",F:"Fa",G:"Sol",A:"La",B:"Si"};
if(!m) return ivA.map(x=>String(x));
const r0=(NAT[LET.indexOf(m[1])]+(m[2]==="#"?1:m[2]==="b"?-1:0)+12)%12;
return ivA.map(iv=>{ const lab=_ficheRole(iv, ivA).lab, d=((parseInt(lab.replace(/[^0-9]/g,""),10)||1)-1)%7, L=LET[(LET.indexOf(m[1])+d)%7];
let a=((r0+iv-NAT[LET.indexOf(L)])%12+12)%12; if(a>6) a-=12;
return FR[L]+(a>0?"#".repeat(a):a<0?"♭".repeat(-a):""); }); }
function _sfEpelerDeg(ton, semis, labs){   // une lettre par degré depuis « ton » (C, Bb, F#…), degrés lus dans labs (R, b9, #4…)
const LET="CDEFGAB", NAT=[0,2,4,5,7,9,11], FR={C:"Do",D:"Ré",E:"Mi",F:"Fa",G:"Sol",A:"La",B:"Si"}, m=/^([A-G])([#b]?)$/.exec(ton||"");
if(!m) return null; const r0=(NAT[LET.indexOf(m[1])]+(m[2]==="#"?1:m[2]==="b"?-1:0)+12)%12;
return semis.map((sm,i)=>{ const d=((parseInt(String(labs[i]).replace(/[^0-9]/g,""),10)||1)-1)%7, L=LET[(LET.indexOf(m[1])+d)%7];
let a=((r0+sm-NAT[LET.indexOf(L)])%12+12)%12; if(a>6) a-=12; return FR[L]+(a>0?"#".repeat(a):a<0?"♭".repeat(-a):""); }); }
function _sfGamme(g){   // v1734 : la gamme épelée ; la tonique comme dans les accords si c'est plus simple (Sol♭ lydien plutôt que Fa# lydien)
const m=_sfMode(g.sc); if(!m) return null;
const pc=NOTES.indexOf(g.sc.root), labs=m.formula.map(x=>x===0?"1":_degLabelFromScale(x,m)), ENH={"C#":"Db","D#":"Eb","F#":"Gb","G#":"Ab","A#":"Bb"};
const cands=[]; g.accords.forEach(a=>{ const mm=/^([A-G][#b]?)/.exec(a.name||""), q=kvParseChord(a.name); if(mm && q && q.root===pc) cands.push(mm[1]); });
cands.push(g.sc.root); if(ENH[g.sc.root]) cands.push(ENH[g.sc.root]);
const cout=L=>L.join("").replace(/[^#♭]/g,"").length;
let best=null; cands.forEach(t=>{ const L=_sfEpelerDeg(t, m.formula, labs); if(L && (!best || cout(L)<cout(best.L))) best={t, L}; });
return {m, noms:best.L, ton:best.L[0], nom:best.L[0]+" "+m.name.toLowerCase(), labs}; }''')

rep('''const arp=[ivA.map(x=>_paireNom(p.root+x, rn, null)).join(" · ")];''',
    '''const arp=[_sfEpeler(g.arp, ivA).join(" · ")];''')
rep('''if(m){ gam.push(m.formula.map(x=>_paireNom(NOTES.indexOf(g.sc.root)+x, g.sc.root, m.formula)).join(" · "));''',
    '''const GS=_sfGamme(g);
if(m && GS){ gam.push(GS.noms.join(" · "));''')
rep('''gam.push("la note du mode : "+car.map(x=>_degLabelFromScale(x,m)+" ("+_paireNom(NOTES.indexOf(g.sc.root)+x, g.sc.root, m.formula)+")").join(", ")+", en violet"); }''',
    '''gam.push("la note du mode : "+car.map(x=>_degLabelFromScale(x,m)+" ("+GS.noms[m.formula.indexOf(x)]+")").join(", ")+", en violet"); }''')
# la tonique écrite comme la gamme dans les titres
rep('''return _sfManche("La gamme : "+_grNomGamme(g.sc), "le mode de ces accords", cad, N, L.gam, h, "sf-gamme"); }''',
    '''const GS=_sfGamme(g); return _sfManche("La gamme : "+(GS?GS.nom:_grNomGamme(g.sc)), "le mode de ces accords", cad, N, L.gam, h, "sf-gamme"); }''')
rep('''"  →  "+_accFr(g.arp)+"  →  "+_grNomGamme(g.sc), cad, h,''', '''"  →  "+_accFr(g.arp)+"  →  "+((_sfGamme(g)||{}).nom||_grNomGamme(g.sc)), cad, h,''')
rep("function _sfDegSur(semi, iv){","function _sfDegSur(semi, iv, nom){")
rep("_sfDegSur(p.root+x-q.root, q.iv)","_sfDegSur(p.root+x-q.root, q.iv, a.name)")
# b13 sur un accord à quinte bémol (Si m7♭5 : le Sol est la b13), #5 seulement sur un accord augmenté ou altéré
rep('''6:a5?"#11":"b5",7:"5",8:a5?"b13":"#5",''', '''6:(a5||!S.has(3))?"#11":"b5",7:"5",8:(nom && /aug|\\+|#5/.test(nom))?"#5":"b13",''')

# le manche : colonne des cordes à vide
rep('''const W=SF_W_MAN, svg=_sfSvg(W, h, "sf-manche "+(cls||"")), tun=_sfTun(), nS=tun.length, rh=6.2, x0=7.5, fw=(W-x0-2)/cad.n, yH=13;
const cy=s=>yH+(nS-1-s)*rh, cx=f=>x0+(f-cad.f0+0.5)*fw;''',
'''const W=SF_W_MAN, svg=_sfSvg(W, h, "sf-manche "+(cls||"")), tun=_sfTun(), nS=tun.length, rh=6.2, x0=cad.vide?12.5:7.5, fw=(W-x0-2)/cad.n, yH=13;
const cy=s=>yH+(nS-1-s)*rh, cx=f=>f===0 ? x0-3.6 : x0+(f-cad.f0+0.5)*fw;   // v1734 : à vide, à gauche du sillet''')
rep('''for(let st=0;st<tun.length;st++) for(let f=cad.f0;f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, iv=(pc-p.root+12)%12; if(!ivA.includes(iv)) continue;''',
    '''for(let st=0;st<tun.length;st++) for(let f=(cad.vide?0:cad.f0);f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, iv=(pc-p.root+12)%12; if(!ivA.includes(iv)) continue;''')
rep('''for(let st=0;st<tun.length;st++) for(let f=cad.f0;f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, semi=(pc-ton+12)%12; if(!F.has(semi)) continue;''',
    '''for(let st=0;st<tun.length;st++) for(let f=(cad.vide?0:cad.f0);f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, semi=(pc-ton+12)%12; if(!F.has(semi)) continue;''')
# le texte « cases 1 à 5 » dit aussi « + cordes à vide »
rep('''_ficheTexte(svg, 3, 9.4, "cases "+cad.f0+" à "+(cad.f0+cad.n-1), 2.7, {fill:"#5b6270"});''',
    '''_ficheTexte(svg, 3, 9.4, (cad.vide?"à vide et ":"")+"cases "+cad.f0+" à "+(cad.f0+cad.n-1), 2.7, {fill:"#5b6270"});''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
