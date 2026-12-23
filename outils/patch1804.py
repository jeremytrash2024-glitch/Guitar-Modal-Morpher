# python3 outils/patch1804.py [base v1803] — ⚡ Rafales : la prochaine rafale se voit tout de suite (plus de texte d'attente), rien ne se sélectionne au toucher, un réglage changé se voit aussitôt, arpège 7e = 4 notes
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# arpège : une seule tierce, une seule quinte
r('const P=iv.filter(x=>x===0||x===3||x===4||x===6||x===7||x===8||(sus&&','const a5=iv.includes(7), a3=iv.includes(4);   // v1804 : une seule tierce, une seule quinte (Sol maj7#11 : R 3 5 7, le #11 n\'y est pas)\n    const P=iv.filter(x=>x===0||(x===3&&!a3)||x===4||x===7||(!a5&&(x===6||(x===8&&!iv.includes(6))))||(sus&&')
r('(RF.matiere==="7e"&&(x===9||x===10||x===11))','(RF.matiere==="7e"&&((x===10&&!iv.includes(11))||x===11||(x===9&&!iv.includes(10)&&!iv.includes(11))))')   # une seule 7e ; la 6 seulement sans 7e
# construction d'une rafale à montrer
r('function programmer(evs, relBase, beatSec, ch, gr, chordIdx){','''/* v1804 — ce qu'il faut dessiner : la rafale qui mène de l'accord i au suivant */
function lab(m, c){ const k=(typeof kvParseChord==="function")?kvParseChord(c && c.name):null; if(!k) return ""; const d=((m-k.root)%12+12)%12, iv=k.iv.map(x=>((x%12)+12)%12);
 return d===6 ? ((iv.includes(6)&&!iv.includes(7))?"b5":"#4") : LAB[d]; }
function construire(gr, i, raf){
 const L=gr.chords.length; i=((i%L)+L)%L; const ch=gr.chords[i], nx=gr.chords[(i+1)%L];
 if(!raf) raf=_rafBar(ch, gr, i, 0, ch.beats||4).filter(e=>e.raf==="rafale").map(e=>e.midi);
 if(!raf.length) return null;
 const cible=_rafCibleDe(gr,i+1), midis=raf.concat(cible!==null?[cible]:[]), pos=placer(midis); if(!pos) return null;
 const fr=x=>{ try{ return _accFr(x.name); }catch(e){ return x.name; } };
 return {titre:fr(ch)+" → "+fr(nx), notes:midis.map((m,k)=>{ const a=(k===midis.length-1 && cible!==null); return {midi:m, corde:pos[k].c, fret:pos[k].f, arr:a, lab:lab(m, a?nx:ch)}; })};
}
function prochaine(){ try{ const gr=(typeof _activeGrid!=="undefined")?_activeGrid:null; if(!gr || !Array.isArray(gr.chords) || !gr.chords.length) return null;
  const f=fenPrec, c=construire(gr, _gridPlayOn ? _gridAudibleIdx : (_gridReprise||0)); fenPrec=f; return c; }catch(e){ return null; } }
function renouveler(){ cur=(_gridPlayOn || _gridReprise!==null) ? prochaine() : null; dessinerPetit(); dessinerGrand(); }
function programmer(evs, relBase, beatSec, ch, gr, chordIdx){''')
a=s.index('   const cible=_rafCibleDe(gr,i+1), midis=raf.map(e=>e.midi)'); b=s.index("     at(raf[0].beat-0.5, ()=>{ cur={notes};",a)
s=s[:a]+'   const C=construire(gr, i, raf.map(e=>e.midi));\n   if(C){\n'+s[b:]
r("at(raf[0].beat-0.5, ()=>{ cur={notes};","at(raf[0].beat-0.5, ()=>{ cur=C;")
r(' if(raf.length){\n   const C=',' if(!cur) at(0, ()=>{ if(!cur){ cur=construire(gr, i); dessinerPetit(); dessinerGrand(); try{ if(window._boardZoom) window._boardZoom(); }catch(e){} } });   // v1804 : la première se voit dès le début de l\'accord\n if(raf.length){\n   const C=')
r(', nx=gr.chords[(i+1)%L];\n const raf=evs.filter',';\n const raf=evs.filter')
a=s.index(" if(!cur){ box.innerHTML='<div class=\"rfg-vide\">"); b=s.index(' const N=cur.notes,',a)
s=s[:a]+""" const V=cur||prochaine();   // v1804 : jamais de texte d'attente, la prochaine rafale
 if(!V){ box.innerHTML='<div class="rfg-vide">⚡ Choisis une grille.</div>'; return; }
"""+s[b:].replace(' const N=cur.notes,',' const N=V.notes,',1)
r(' box.innerHTML=g+"</svg>";\n}\nfunction dessinerGrand',' box.innerHTML=(V.titre?\'<div class="rfg-titre">⚡ \'+V.titre+"</div>":"")+g+"</svg>";\n}\nfunction dessinerGrand')
r('dessinerGrand, effacer, figer','dessinerGrand, effacer, renouveler, figer')
r('clic(); sauveRF(); paint(); });','clic(); sauveRF(); paint(); if(window._rafG) window._rafG.renouveler(); });')
r('.rfg-manche svg{display:block;margin:0 auto;}','.rfg-manche svg{display:block;margin:0 auto;}\n.rfg-titre{color:#c9d3e6;font-size:.85rem;text-align:center;padding:6px 4px 2px;}\n.grid-toggle,.rfg-manche,.rfg-manche *{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;}   /* v1804 : un appui ne sélectionne plus de texte */')
r('>v1803 · 23/12</div>','>v1804 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
