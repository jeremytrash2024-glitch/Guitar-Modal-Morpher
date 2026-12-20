import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1738 — fiche 📋 sur toutes les grilles (Jérémy : « je veux l'ajouter aux autres grilles »). Choix : sans arpège fixé,
#   l'arpège suit le réglage « Arpège depuis » du manche (R / 3 / 5 / 6 / 7) : 4 notes empilées en tierces dans la gamme
#   de l'accord, depuis ce degré ; un accord déjà montré (même nom, même doigté, même arpège) n'a qu'une rangée.

rep('>v1737 · 20/12</div>','>v1738 · 20/12</div>')

rep('''function _sfGroupes(gr){
const G=[];
gr.chords.forEach(c=>{ const sc=c.scale||gr.scale, arp=c.arpJoue||c.name, cle=arp+"|"+(sc?sc.root+":"+sc.family+":"+sc.idx:"");''',
'''function _sfArpAuto(c, gr){   // v1738 : l'arpège de 4 notes depuis le degré de « Arpège depuis », dans la gamme de l'accord ; nom en lettres (Fmaj7)
const q=kvParseChord(c.name); if(!q) return c.name;
const rc=((q.root%12)+12)%12, LET="CDEFGAB", NAT=[0,2,4,5,7,9,11], m=/^([A-G])([#b]?)/.exec(String(c.name||""));
const d0=[0,2,4,5,6].includes(typeof _fbArpDepuis==="number"?_fbArpDepuis:0) ? _fbArpDepuis : 0;
const Q={"0,4,7,11":"maj7","0,4,7,10":"7","0,3,7,10":"m7","0,3,6,10":"m7b5","0,3,7,11":"m(maj7)","0,4,8,11":"maj7#5","0,3,6,9":"dim7","0,4,8,10":"7#5","0,3,6,11":"dim(maj7)"};
const nommer=(pc, deg, qual)=>{ if(!m) return NOTES[pc]+qual;   // la lettre suit le degré depuis la fondamentale de l'accord
const L=LET[(LET.indexOf(m[1])+deg)%7]; let a=((pc-NAT[LET.indexOf(L)])%12+12)%12; if(a>6) a-=12;
return Math.abs(a)>1 ? NOTES[pc]+qual : L+(a>0?"#":a<0?"b":"")+qual; };
const L=[...new Set(_soloScalePcs(c, gr))].map(x=>((x-rc)%12+12)%12).sort((a,b)=>a-b);
if(L.length===7 && L[0]===0){ const base=L[d0], iv=[0,2,4,6].map(j=>((L[(d0+j)%7]-base)%12+12)%12).join(), qu=Q[iv];
if(qu!=null) return nommer((rc+base)%12, d0, qu); }
// gamme à 5 ou 6 notes, ou accord hors de la gamme : les 4 notes de l'accord (R 3 5 7)
const S=new Set(q.iv.map(x=>((x%12)+12)%12)), pick=L=>{ for(const x of L) if(S.has(x)) return x; return null; }, t=pick([4,3,5,2]), f=pick([7,6,8]), s7=pick([11,10,9]);   // seulement les notes que l'accord a
const iv=[0,t,f,s7].filter(x=>x!=null).join(), qu=Q[iv]!=null ? Q[iv] : ({"0,4,7":"","0,3,7":"m","0,3,6":"dim","0,4,8":"aug","0,5,7":"sus4","0,2,7":"sus2","0,4,7,9":"6","0,3,7,9":"m6","0,5,7,10":"7sus4","0,7":"5","0,4,7,10":"7"})[iv];
return qu!=null ? nommer(rc, 0, qu) : c.name; }
function _sfGroupes(gr){
const G=[], deja=new Set();   // v1738 : un accord déjà montré (même nom, doigté, arpège) n'a qu'une rangée
gr.chords.forEach(c=>{ const sc=c.scale||gr.scale, arp=c.arpJoue||_sfArpAuto(c, gr), cle=arp+"|"+(sc?sc.root+":"+sc.family+":"+sc.idx:""), kd=c.name+"|"+c.voicing+"|"+arp;
if(deja.has(kd)) return; deja.add(kd);''')
rep('''function _sfPropose(gr){ return !!(gr && (gr.ficheArp || (Array.isArray(gr.chords) && gr.chords.length && gr.chords.every(c=>c.arpJoue)))); }   // v1734''',
    '''function _sfPropose(gr){ return !!(gr && Array.isArray(gr.chords) && gr.chords.length && gr.chords.some(c=>c.voicing)); }   // v1738 : toutes les grilles (v1734 : celles à arpège fixé)
function _sfArpFixe(gr){ return !!(gr && gr.chords.every(c=>c.arpJoue)); }''')
# l'en-tête dit d'où viennent les arpèges
rep('''_ficheTexte(svg, M, yy+0.6, "Fiche : accord · arpège · gamme, côte à côte, dans les mêmes cases", 3, {fill:"#5b6270"}); yy+=4.4;''',
'''_ficheTexte(svg, M, yy+0.6, "Fiche : accord · arpège · gamme, côte à côte, dans les mêmes cases", 3, {fill:"#5b6270"}); yy+=4.4;
if(!_sfArpFixe(gr)){ const d=[0,2,4,5,6].includes(typeof _fbArpDepuis==="number"?_fbArpDepuis:0)?_fbArpDepuis:0;   // v1738
_ficheTexte(svg, M, yy+0.6, "Arpèges : 4 notes depuis la "+({0:"fondamentale",2:"3",4:"5",5:"6",6:"7"})[d]+" de chaque accord, dans sa gamme (réglage « Arpège depuis » du manche)", 3, {fill:"#5b6270"}).classList.add("sf-depuis"); yy+=4.4;
if(gr.chords.some(c=>{ const m=_sfMode(c.scale||gr.scale); return !m || m.formula.length!==7; })){ _ficheTexte(svg, M, yy+0.6, "Sur une gamme de 5, 6 ou 8 notes : l'arpège de l'accord lui-même", 3, {fill:"#5b6270"}).classList.add("sf-depuis"); yy+=4.4; } }''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
s=open(p,encoding='utf-8').read()
# accords que kvParseChord ne lit pas (D(add9), A6sus2…) : fondamentale lue dans le nom, notes lues sur le doigté
rep('''function _sfArpAuto(c, gr){''','''function _sfAcc(a){   // v1738
const q=kvParseChord(a && a.name); if(q) return q;
const r=_degRootPc(String((a && a.name)||"").split("/")[0]); if(!r) return null;
const tun=_sfTun(), iv=new Set([0]); _grVoicing(a.voicing).forEach((v,i)=>{ if(v.fret!=null) iv.add(((tun[i]+v.fret-r.pc)%12+12)%12); });
return {root:r.pc, bass:null, iv:[...iv].sort((x,y)=>x-y)}; }
function _sfArpAuto(c, gr){''')
rep('''const q=kvParseChord(c.name); if(!q) return c.name;
const rc=''','''const q=_sfAcc(c); if(!q) return c.name;
const rc=''')
rep('''q=kvParseChord(a.name); if(mm && q && q.root===pc) c''','''q=_sfAcc(a); if(mm && q && q.root===pc) c''')
rep('''g.accords.forEach(a=>{ const q=kvParseChord(a.name); if(!q) return;\nconst d=''','''g.accords.forEach(a=>{ const q=_sfAcc(a); if(!q) return;\nconst d=''')
rep('''const x=1+i*cw, q=kvParseChord(a.name)||{root:0, iv:[0]}, nom=_accFr''','''const x=1+i*cw, q=_sfAcc(a)||{root:0, iv:[0]}, nom=_accFr''')
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
rep('const p=kvParseChord(g.arp)||{root:0, iv:[0,4,7]}, rn=','const p=kvParseChord(g.arp)||_sfAcc({name:g.arp, voicing:(g.accords[0]||{}).voicing})||{root:0, iv:[0,4,7]}, rn=')   # v1738
open(p,'w',encoding='utf-8').write(s)
