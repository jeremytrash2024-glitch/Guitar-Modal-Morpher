import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1735 — fiche 📋, retours de Jérémy : « diagrammes d'accords trop hauts et pas assez de cordes pour le deuxième » ;
#   « préciser quand un arpège ne joue pas pile l'accord, si c'est une tierce au-dessus / dessous ou autre ».

rep('>v1734 · 20/12</div>','>v1735 · 20/12</div>')

# 1. diagrammes : les 6 cordes, des cases carrées (moins hauts)
rep('const SF_W_ACC=52, SF_W_MAN=64, SF_GAP=3, SF_H_ACC=60;','const SF_W_ACC=52, SF_W_MAN=64, SF_GAP=3, SF_H_ACC=46;')
rep('''const W=SF_W_ACC, svg=_sfSvg(W, SF_H_ACC, "sf-accords"), tun=_sfTun(), k=g.accords.length, cw=(W-2)/k, dw=Math.min(24, cw-1);''',
    '''const W=SF_W_ACC, tun=_sfTun(), k=g.accords.length, cw=(W-2)/k, dw=Math.min(34, cw-1), hA=Math.min(30, dw*(0.88-0.2)/0.8), svg=_sfSvg(W, 17+hA+3, "sf-accords"); svg.dataset.h=String(17+hA+3);   // v1735 : la hauteur suit les diagrammes''')
rep('''const V=a.voicing ? _grVoicing(a.voicing) : null, I=V ? V.map((v,i)=>v.fret!=null ? i : -1).filter(i=>i>=0) : [], i0=I.length ? I[0] : 0, i1=I.length ? I[I.length-1] : tun.length-1;   // seulement les cordes jouées : des pastilles plus grosses
_ficheDiag(ca, x+(cw-dw)/2, 17, dw, 41, V ? V.slice(i0, i1+1) : null, q.root, tun.slice(i0, i1+1), {semis:q.iv, chiffres:true, gros:true, taille:3, fond:"#f7f2e6", gauche:0.22}); });''',
    '''const V=a.voicing ? _grVoicing(a.voicing) : null, gch=0.2;   // v1735 : les 6 cordes, cases carrées
_ficheDiag(ca, x+(cw-dw)/2, 17, dw, hA, V, q.root, tun, {semis:q.iv, chiffres:true, gros:true, taille:2.8, fond:"#f7f2e6", gauche:gch}); });''')
rep('''#grilleFiche .sf-cel-acc{justify-self:center;width:64%;}''','''#grilleFiche .sf-cel-acc{justify-self:center;width:78%;}''')

rep('c.setAttribute("height",i===0?SF_H_ACC:b.h);','c.setAttribute("height",i===0?+c.dataset.h:b.h);')
# 2. l'arpège dit où il est bâti par rapport à l'accord
rep('''arp.push("sur "+_accFr(a.name)+" : "+ivA.map(x=>_sfDegSur(p.root+x-q.root, q.iv, a.name)).join(" · ")); });''',
'''const d=((p.root-q.root)%12+12)%12, degs=ivA.map(x=>_sfDegSur(p.root+x-q.root, q.iv, a.name));
arp.push({t:_accFr(a.name)+" : "+_sfRelation(d, ivA, p.root, q), rel:true});
arp.push({t:(d===0?"":"bâti sur la "+_sfDegSur(d, q.iv, a.name)+" ")+"→ "+degs.join(" · ")}); });''')
rep('''function _sfMode(sc){''','''function _sfRelation(d, ivA, rootA, q){   // v1735 : où l'arpège est bâti, vu de l'accord
if(d===0){ const C=new Set(q.iv.map(x=>((x%12)+12)%12)); return ivA.every(x=>C.has(x)) && ivA.length>=Math.min(4, C.size) ? "l'arpège de l'accord" : "sur la même fondamentale"; }
return ["","un demi-ton au-dessus","un ton au-dessus","une tierce mineure au-dessus","une tierce majeure au-dessus","une quarte au-dessus","un triton plus loin",
"une quinte au-dessus","une tierce majeure en dessous","une tierce mineure en dessous","un ton en dessous","un demi-ton en dessous"][d]; }
function _sfMode(sc){''')
rep('''lignes.forEach((t,i)=>_ficheTexte(svg, 3, 58+i*4.4, t, i===0?3:2.8, {fill:i===0?FICHE_ENCRE:"#5b6270", gras:i===0}).classList.add("sf-ligne"));''',
    '''lignes.forEach((t,i)=>{ const o=typeof t==="string" ? {t} : t, gr=i===0||o.rel;   // v1735 : la ligne « où est bâti l'arpège » en encre
const e=_ficheTexte(svg, 3, 58+i*4.4, o.t, i===0?3:2.75, {fill:gr?FICHE_ENCRE:"#5b6270", gras:i===0}); e.classList.add("sf-ligne"); if(o.rel) e.classList.add("sf-rel"); });''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
s=open(p,encoding='utf-8').read()
rep('y+=6+b.h+9; });','y+=6+b.h+6; });   // v1735 : trois rangées par page malgré les lignes en plus')
open(p,'w',encoding='utf-8').write(s)
