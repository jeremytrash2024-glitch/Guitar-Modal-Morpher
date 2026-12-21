import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1764 — La 7(♭9,#11) n'avait pas de doigté (aucune grille ne l'écrit). Jérémy a demandé à GPT, dont le relevé était une position
# de la gamme diminuée, pas un accord ; il a choisi parmi les doigtés vérifiés x-6-7-6-8-6 (Ré# La Do# Sol Si♭ : #11 R 3 b7 b9,
# 3 doigts ; vers La 7#9 x-x-7-6-8-8, seul le doigt du Mi aigu bouge, Si♭ → Do).
rep('>v1763 · 21/12</div>','>v1764 · 21/12</div>')
rep('''function _ebDoigte(acc, pres){   // acc : {pcs, basse, slash} ; pres : case moyenne du doigté voisin (pour garder la main au même endroit)
  const R=_ebReserveDoigtes(), r=acc.basse;''','''// Doigtés écrits, choisis par Jérémy, prioritaires sur la réserve (forme pour une fondamentale La, transposée). Clé : les degrés de l'accord.
const EB_DOIGTES_ECRITS={"0,1,4,6,10":{f:[null,6,7,6,8,6], root:9}};   // La 7(♭9,#11) : x-6-7-6-8-6 (21/12)
function _ebDoigte(acc, pres){   // acc : {pcs, basse, slash} ; pres : case moyenne du doigté voisin (pour garder la main au même endroit)
  const R=_ebReserveDoigtes(), r=acc.basse;
  if(!acc.slash){ const cle=[...new Set(acc.pcs.map(pc=>((pc-r)%12+12)%12))].sort((a,b)=>a-b).join(","), e=EB_DOIGTES_ECRITS[cle];
    if(e){ const d0=((r-e.root)%12+12)%12; let best=null;
      [d0-12, d0, d0+12].forEach(dec=>{ const f=e.f.map(x=>x===null?null:x+dec), n=f.filter(x=>x!==null), mn=Math.min(...n), mx=Math.max(...n); if(mn<2 || mx>15) return;
        const moy=n.reduce((a,b)=>a+b,0)/n.length, sc=pres!=null ? Math.abs(moy-pres) : Math.abs(moy-6.5); if(!best || sc<best.sc) best={sc, f, moy}; });
      if(best) return best; } }''')
open(p,'w',encoding='utf-8').write(s); print("ok")
