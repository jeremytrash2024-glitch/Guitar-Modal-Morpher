# v1524 : les 7 grilles Metal de style refaites sur le modèle de Haendel (Jérémy : « chug limite, accords de puissance merci au revoir »)
# vrais accords (add9/sus, pleins, notes communes, b5), guitare saturée enregistrée qui joue un riff écrit (riff), Solos v1523 gardés et ajustés
import sys, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
# 1. moteur : riff écrit par grille
o = 'if(g.mode==="djent"){'
assert s.count(o) == 1
s = s.replace(o, '''{ const _rf=(typeof _activeGrid!=="undefined" && _activeGrid) ? ((gridChord && gridChord.riff) || _activeGrid.riff) : null;
if(Array.isArray(_rf)){   /* v1524 — RIFF ÉCRIT : la guitare saturée enregistrée joue les vrais accords. p = l'accord qui sonne (dur en temps), a = l'accord frappé court, m = étouffé (les 2 notes graves, 110 ms) */
  const _asc=[...voicingMidi].sort((x,y)=>x-y);
  _rf.forEach(([beat,typ,dur])=>{ if(beat>=_barBeats-1e-6) return; const t0=rel(beat);
    if(typ==="m"){ const v=vel(0.52,beat); _asc.slice(0,2).forEach((m,i)=>playGuitarMidi(m, 0.11, t0+i*0.003, v)); }
    else if(typ==="a"){ const v=vel(0.66,beat); _asc.forEach((m,i)=>playGuitarMidi(m, Math.max(0.1,0.35*beatSec), t0+i*0.006, v)); }
    else { const v=vel(0.62,beat); _asc.forEach((m,i)=>playGuitarMidi(m, Math.max(0.2,(dur||1)*beatSec), t0+i*0.009, v)); } });
  return;
} }
if(g.mode==="djent"){''')
GALOP = '[[0,"a"],[.5,"m"],[.75,"m"],[1,"a"],[1.5,"m"],[1.75,"m"],[2,"p",.5],[2.5,"m"],[2.75,"m"],[3,"a"],[3.5,"m"],[3.75,"m"]]'
DOOM  = '[[0,"p",2.5],[2.5,"p",1.5]]'
DJENT = '[[0,"a"],[.75,"m"],[1,"m"],[1.5,"a"],[2.25,"m"],[2.5,"m"],[2.75,"a"],[3.5,"m"],[3.75,"m"]]'
BLAST = '[[0,"p",.5],[.5,"p",.5],[1,"p",.5],[1.5,"p",.5],[2,"p",.5],[2.5,"p",.5],[3,"p",.5],[3.5,"p",.5]]'
NIV = {   # v1524 : remesurés avec la guitare saturée (bande tél.) : rythmique ≈ −23 dB, Solo ≈ −21,5 dB
 "metal-heavy-phrygien":"rythmeDb:-6, soloDb:-10", "metal-doom-descente":"rythmeDb:-7, soloDb:-7", "metal-djent-poly":"rythmeDb:-5.5, soloDb:-8.5",
 "metal-djent-locrien":"rythmeDb:-5, soloDb:-9.5", "metal-black-blast":"rythmeDb:-8, soloDb:-7", "metal-croche-volee":"rythmeDb:-6, soloDb:-9.5", "metal-grieg-roi":"rythmeDb:-7.5, soloDb:-10"}
# grille : (riff, [(ancien nom, nouveau nom, doigté)], texte)
R = {
 "metal-heavy-phrygien": (GALOP, [("E5","Em","x-7-9-9-8-x"),("F5","Fmaj7","x-8-10-9-10-x"),("E5","Em","x-7-9-9-8-x")],
   "Mi reste en haut sous les doigts (Sol case 9) : de Mi mineur à Fa maj7, seule la basse monte d'un demi-ton — c'est elle qui fait le phrygien"),
 "metal-doom-descente": (DOOM, [("A5","Am","x-0-7-5-5-x"),("G5","G6","3-x-5-4-5-x"),("F5","Fmaj7","x-x-3-5-5-5"),("E5","E7","0-x-2-1-3-x")],
   "Le Mi de la corde de Si (case 5) ne bouge pas pendant que la basse descend La–Sol–Fa ; Mi7 et son Sol# ramènent vers La"),
 "metal-djent-poly": (DJENT, [("E5","Em9","0-x-4-4-3-x"),("G5","Gmaj7","3-x-4-4-3-x"),("F#5","Bm/F#","2-x-4-4-3-x")],
   "La main garde Fa#–Si–Ré (cases 4-4-3) : seul le pouce bouge, Mi–Sol–Fa# ; trois couleurs sans changer de forme"),
 "metal-djent-locrien": (DJENT, [("E5","Em7b5","0-x-2-3-3-x"),("Bb5","Bb","x-1-3-3-3-x"),("F5","Dm/F","1-x-3-2-3-x")],
   "Le Ré en haut (Si case 3) reste ; dessous, le Sib de Mi m7b5 — la quinte diminuée — devient la fondamentale de l'accord suivant"),
 "metal-black-blast": (BLAST, [("Em","Em","0-x-5-4-5-x"),("C","Cmaj7","x-3-5-4-5-x"),("Am","Am","x-0-2-5-5-x"),("B5","B","x-2-4-4-4-x")],
   "Le Mi en haut (Si case 5) tient sur trois accords pendant que la basse descend Mi–Do–La ; Si majeur le lâche pour le Ré#"),
 "metal-croche-volee": (GALOP, [("E5","Em","x-7-9-9-8-x"),("F5","Fmaj7","x-8-10-9-10-x"),("E5","Em","x-7-9-9-8-x"),("G5","G","3-5-5-4-x-x"),("E5","Em","x-7-9-9-8-x"),("C5","Cadd9","x-3-5-5-3-x"),("D5","Dsus2","x-5-7-7-5-x"),("E5","Em","x-7-9-9-8-x")],
   "Mi mineur et Fa maj7 gardent le Mi (Sol case 9) ; Cadd9 et Dsus2 ont la même forme, montée de deux cases"),
 "metal-grieg-roi": (GALOP, [("Bm","Bm","x-2-4-4-3-2"),("D","D","x-5-4-2-3-2"),("F#","F#7b9","2-x-2-3-2-3"),("Bm","Bm","x-2-4-4-3-2"),("D","D","x-5-4-2-3-2"),("F#","F#7b9","2-x-2-3-2-3")],
   "Fa#7b9 : le Sol (b9) et le La# du mineur harmonique, le frisson du roi de la montagne"),
}
for gid, (riff, chs, txt) in R.items():
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 3
    blk = s[k:e]
    blk = re.sub(r'\s*chug:"[^"]*",', '', blk, count=1)
    blk = blk.replace("rythmeChug:true, ", "", 1)
    blk = re.sub(r' rythmeDb:-?[\d.]+, soloDb:-?[\d.]+,', (' '+NIV[gid]+',') if gid in NIV else '', blk, count=1)
    blk = blk.replace('{id:"'+gid+'",', '{id:"'+gid+'", son:"crunch", riff:'+riff+',   /* v1524 — '+txt+' ; guitare saturée enregistrée, riff écrit (plus de chug) */', 1)
    ms = list(re.finditer(r'\{name:"([^"]+)",beats:[\d.]+,', blk))
    assert len(ms) == len(chs), (gid, len(ms), len(chs))
    for m, (old, new, voi) in reversed(list(zip(ms, chs))):
        assert m.group(1) == old, (gid, m.group(1), old)
        fin = blk.index("}", m.end()); seg = blk[m.start():fin]
        seg2 = seg.replace('name:"'+old+'"', 'name:"'+new+'"', 1)
        seg2 = re.sub(r'voicing:"[^"]*"', 'voicing:"'+voi+'"', seg2, count=1)
        if new == "Bm/F#": seg2 = seg2.replace('scale:"C#:5"', 'scale:"E:5"')   # Mi mineur garde le Ré de l'accord
        if new == "E7": seg2 = seg2.replace('scale:"A:5"', 'scale:"A:harmonicMinor:0"')   # le Sol# de Mi7
        blk = blk[:m.start()] + seg2 + blk[fin:]
    s = s[:k] + blk + s[e:]
# 2. Solos ajustés aux nouveaux accords (Polymétrie : sur Si m/Fa#, le Ré remplace le Do#)
k = s.index('{id:"metal-djent-poly"'); e = s.index("}]}", s.index("chords:[", k)) + 3; blk = s[k:e]
i = blk.index('name:"Bm/F#"'); seg = blk[i:]
seg2 = re.sub(r'soloEcrit:\[\[.*?\]\],soloEcrit2:', 'soloEcrit:[[0,"B4",0.25],[0.25,"D5",0.25],[0.5,"F#5",0.25],[0.75,"B5",0.25],[1,"F#5",0.25],[1.25,"D5",0.25],[1.5,"B4",0.25],[1.75,"D5",0.25],[2,"F#5",2,"tiré vib"]],soloEcrit2:', seg, count=1)
seg2 = seg2.replace('"A4"', '"B4"').replace('"C#5"', '"D5"').replace('[2,"E5",2,"vib"],[2,"D5",2,"vib"]', '[2,"F#5",2,"vib"],[2,"D5",2,"vib"]')
s = s[:k] + blk[:i] + seg2 + s[k+len(blk):]
# Nouveautés
nv = "const NOUVEAUTES=[\n"
s = s.replace(nv, nv + "".join('["%s","v1524 (vrais accords, riff saturé)"],\n' % g for g in R) + "   // v1524 — Metal refait sur le modèle de Haendel\n", 1)
open(dst, "w", encoding="utf-8").write(s)
print("ok")
