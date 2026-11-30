# v1525 : questions grille par grille (Jérémy) — Polymétrie : folk en arpèges + étouffés saturés, 5 accords ; Phrygienne, Locrien, Grieg : plus d'accords (une note tenue en haut) ; descriptions à jour
import sys, re, json
sys.path.insert(0, "/home/claude/gmm/outils")
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def midi(n): m = re.match(r"([A-G]#?)(-?\d)$", n); return (int(m.group(2))+1)*12 + N.index(m.group(1))
def nom(m): return N[m%12] + str(m//12-1)
def tierce(note, g, dessous=False):
    m = midi(note); pc = m % 12
    if pc in g:
        i = g.index(pc); j = (i-2) % 7 if dessous else (i+2) % 7; d = (g[j]-pc) % 12
        return nom(m - (12-d) % 12 if dessous else m + d)
    return nom(m - 3 if dessous else m + 3)
def harmonise(l, g):
    out = []
    for e in l:
        out.append(e); h = list(e); h[1] = tierce(e[1], g)
        if midi(h[1]) > 88: h[1] = tierce(e[1], g, True)
        out.append(h)
    return out
def pcs(*x): return [N.index(v) for v in x]
PHRYG_E = pcs("E","F","G","A","B","C","D"); LOCR_E = pcs("E","F","G","A","A#","C","D"); HARM_B = pcs("B","C#","D","E","F#","G","A#")
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))   # sans toucher aux espaces dans « tiré vib » (bug v1523-v1533)
def arpege(notes, temps):
    out = []; seq = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1]]
    for b in range(temps):
        for k, n in enumerate(seq): out.append([round(b + k/6, 3), n, round(1/6, 3)])
    return out
def accord(nom_, beats, voi, sc, a, b, extra=""):
    return '{name:"%s",beats:%g,%svoicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (nom_, beats, extra, voi, sc, js(a), js(b))
def remplace_grille(gid, chords, entete_avant=None, entete_apres=None, desc=None):
    global s
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 3
    h = s[k:c]
    if entete_avant: h = h.replace(entete_avant, entete_apres, 1); assert entete_apres in h, gid
    if desc: h = re.sub(r'desc:"[^"]*"', 'desc:"'+desc+'"', h, count=1)
    s = s[:k] + h + "chords:[" + ",".join(chords) + "]}" + s[e:]

# 0. moteur : deux guitares dans le riff — f = folk (acier enregistrée, une note de l'accord, laissée sonner), c = étouffé saturé sur la basse de l'accord
o = '''  _rf.forEach(([beat,typ,dur])=>{ if(beat>=_barBeats-1e-6) return; const t0=rel(beat);'''
assert s.count(o) == 1
s = s.replace(o, '''  _rf.forEach(([beat,typ,dur,idx])=>{ if(beat>=_barBeats-1e-6) return; const t0=rel(beat);
    if(typ==="f" || typ==="c"){   /* v1525 — deux guitares : f = la folk (acier enregistrée) joue une note de l'accord (dur en temps, idx = rang depuis la plus grave) ; c = l'étouffé de la saturée sur la basse de l'accord */
      if(_horsFenetre(t0)) return; const t=audioCtx.currentTime+Math.max(0.08,t0), rv=(typeof _rythmeVol==="number"?_rythmeVol:1)*_arpGainRythme(g);
      if(typ==="f"){ const m=_asc[Math.min(_asc.length-1, idx|0)]; _guitEchJouer("acier", m, t, Math.max(0.3,(dur||1.5)*beatSec), vel(0.5,beat)*rv, _amBus().guitar); }
      else { _guitEchJouer("saturee", _asc[0], t, 0.11, vel(0.62,beat)*rv*(typeof _activeGrid.chugGain==="number"?_activeGrid.chugGain:1), _amBus().guitar); }
      return; }''')
o = '''  if(gr.soloGuitare==="electric") _gb.add("claire");   // v1299'''
assert s.count(o) == 1
s = s.replace(o, o + '''
  if(Array.isArray(gr.riff) && gr.riff.some(h=>h[1]==="c")) _gb.add("saturee");   // v1525 : étouffés saturés du riff à deux guitares
  if(Array.isArray(gr.riff) && gr.riff.some(h=>h[1]==="f")) _gb.add("acier");     // v1525 : la folk du riff''')

# 1. Polymétrie — 5 accords, même forme Fa#–Si–Ré, le pouce change la basse ; folk en arpèges + étouffés saturés sur les syncopes (3 contre 4)
RIFF_P = '[[0,"f",1.5,0],[.5,"f",1.5,1],[1,"f",1.5,2],[1.5,"f",1.5,3],[2,"f",1.5,1],[2.5,"f",1.5,2],[3,"f",1.5,3],[3.5,"f",1.5,2],[0,"c"],[.75,"c"],[1.5,"c"],[2.25,"c"],[3,"c"],[3.75,"c"]]'
P = [("Em9",4,"0-x-4-4-3-x",
      [[0,"E5",.25],[.25,"F#5",.25],[.5,"G5",.25],[.75,"E5",.25],[1,"F#5",.25],[1.25,"G5",.25],[1.5,"B5",1,"vib"],[2.5,"A5",.25],[2.75,"B5",.25],[3,"D6",.25],[3.25,"A5",.25],[3.5,"B5",.25],[3.75,"D6",.25]],
      arpege(["E4","G4","B4","E5"],2)+[[2,"F#5",2,"vib"],[2,"D5",2,"vib"]]),
     ("Cmaj7#11",4,"x-3-4-4-3-x",
      [[0,"E6",2,"tiré vib"],[2,"D6",.25],[2.25,"B5",.25],[2.5,"F#5",.25],[2.75,"E5",.25],[3,"D5",.25],[3.25,"E5",.25],[3.5,"F#5",.5]],
      arpege(["C5","E5","G5","B5"],2)+[[2,"F#5",2,"vib"],[2,"D5",2,"vib"]]),
     ("Gmaj7",4,"3-x-4-4-3-x",
      [[0,"D5",.25],[.25,"G5",.25],[.5,"B5",.25],[.75,"D6",.25],[1,"B5",.25],[1.25,"G5",.25],[1.5,"D5",.25],[1.75,"G5",.25],[2,"B5",2,"vib"]],
      arpege(["G4","B4","D5","G5"],2)+[[2,"F#5",2,"tiré vib"],[2,"D5",2,"tiré vib"]]),
     ("D6/A",2,"x-0-4-4-3-x",
      [[0,"A5",.25],[.25,"B5",.25],[.5,"D6",.25],[.75,"A5",.25],[1,"F#5",1,"vib"]],
      arpege(["A4","D5","F#5","A5"],1)+[[1,"B5",1,"vib"],[1,"F#5",1,"vib"]]),
     ("Bm/F#",2,"2-x-4-4-3-x",
      [[0,"B4",.25],[.25,"D5",.25],[.5,"F#5",.25],[.75,"B5",.25],[1,"F#5",1,"tiré vib"]],
      arpege(["F#4","B4","D5","F#5"],1)+[[1,"F#5",1,"vib"],[1,"D5",1,"vib"]])]
remplace_grille("metal-djent-poly", [accord(n,b,v,"E:5",a,bb) for n,b,v,a,bb in P],
    'son:"crunch", riff:[[0,"a"],[.75,"m"],[1,"m"],[1.5,"a"],[2.25,"m"],[2.5,"m"],[2.75,"a"],[3.5,"m"],[3.75,"m"]],',
    'riff:'+RIFF_P+', chugGain:0.12,   /* v1525 (Jérémy : « une guitare type folk pour les accords et quelques chugs avec une autre ; plus d\'accords ») : la folk arpège en croches, la saturée étouffe la basse sur les syncopes (toutes les 3 doubles croches) */',
    "Le geste : la main garde la même forme en haut (Fa# – Si – Ré, cases 4-4-3) et seul le pouce bouge : Mi, Do, Sol, La, Fa#. Cinq basses, cinq couleurs : Em9, Cmaj7#11, Gmaj7, Ré6/La, Si m/Fa#. À écouter : la guitare folk arpège en croches, la saturée frappe des étouffés toutes les trois doubles croches — trois contre quatre, le riff semble changer de mesure alors qu'il n'en change pas. Pour improviser : Mi éolien ; le Fa# et le Si tenus sont des notes sûres sur les cinq accords.")

k = s.index('{id:"metal-djent-poly"'); c = s.index("chords:[", k); h = s[k:c]
h2 = h.replace("rythmeDb:-5.5, soloDb:-8.5", "rythmeDb:15.5, soloDb:5", 1); assert h2 != h   # sans la saturée en rythmique : folk ≈ −24 dB, étouffés ≈ −27, Solo ≈ −21,5 (mesurés)
s = s[:k] + h2 + s[c:]
# 2. Descente phrygienne — le Mi en haut (Si case 5), la basse descend Mi–Ré–Do puis Fa retombe sur Mi
A = [("Em",4,"0-x-5-4-5-x",[[0,"E5",1],[1,"F5",.5],[1.5,"G5",.5],[2,"A5",1],[3,"G5",.5],[3.5,"F5",.5]]),
     ("Dsus2",2,"x-5-7-7-5-x",[[0,"E5",1,"vib"],[1,"D5",.5],[1.5,"E5",.5]]),
     ("Cmaj7",2,"x-3-5-4-5-x",[[0,"B4",1,"vib"],[1,"C5",.5],[1.5,"D5",.5]]),
     ("Fmaj7",4,"x-x-3-5-5-x",[[0,"C5",1],[1,"A4",.5],[1.5,"C5",.5],[2,"F5",2,"tiré vib"]]),
     ("Em",4,"0-x-5-4-5-x",[[0,"E5",.5],[.5,"D5",.5],[1,"C5",.5],[1.5,"B4",.5],[2,"E5",2,"vib"]])]
remplace_grille("metal-heavy-phrygien", [accord(n,b,v,"E:2",a,harmonise(a,PHRYG_E)) for n,b,v,a in A], desc=
    "Le geste : le Mi reste en haut, corde de Si case 5, sous les cinq accords ; la basse descend Mi – Ré – Do, puis le Fa remonte et retombe sur Mi. À écouter : Fa maj7 contre Mi, le demi-ton du phrygien, la seconde bémol qui écrase la tonique par en dessous. Au galop : la guitare saturée alterne accords frappés et étouffés. Pour improviser : Mi phrygien ; le Fa est la note qui fait peur.")

# 3. Djent locrien — le Ré en haut (Si case 3) ; le Sib de Mi m7b5 fait tourner les accords
L = [("Em7b5",4,"0-x-2-3-3-x",[[0,"E5",1,"vib"],[1,"F5",.25],[1.25,"G5",.25],[1.5,"A5",.25],[1.75,"A#5",.25],[2,"C6",1,"tiré vib"],[3,"A#5",.25],[3.25,"A5",.25],[3.5,"G5",.25],[3.75,"F5",.25]],[[0,"E5",2,"vib"],[2,"A#5",2,"tiré vib"]]),
     ("Bb",2,"x-1-3-3-3-x",[[0,"F5",.25],[.25,"D5",.25],[.5,"A#4",.25],[.75,"D5",.25],[1,"F5",1,"vib"]],[[0,"F5",2,"vib"]]),
     ("Gm7",2,"3-x-3-3-3-x",[[0,"G5",.25],[.25,"A#5",.25],[.5,"D6",.25],[.75,"A#5",.25],[1,"G5",1,"vib"]],[[0,"D5",2,"vib"]]),
     ("C9",2,"x-3-5-3-3-x",[[0,"C5",.25],[.25,"E5",.25],[.5,"G5",.25],[.75,"A#5",.25],[1,"D6",1,"tiré vib"]],[[0,"E5",2,"vib"]]),
     ("Dm/F",2,"1-x-3-2-3-x",[[0,"C6",.5],[.5,"A#5",.5],[1,"A5",1,"vib"]],[[0,"A5",2,"vib"]]),
     ("Em7b5",4,"0-x-2-3-3-x",[[0,"G5",.25],[.25,"F5",.25],[.5,"E5",.25],[.75,"D5",.25],[1,"E5",1,"vib"],[2,"A#4",2,"vib"]],[[0,"G5",2],[2,"E5",2,"vib"]])]
remplace_grille("metal-djent-locrien", [accord(n,b,v,"E:6",a,harmonise(bb,LOCR_E)) for n,b,v,a,bb in L], desc=
    "Le geste : le Ré reste en haut, corde de Si case 3, sous les six accords ; dessous, la basse tourne Mi – Sib – Sol – Do – Fa et revient au Mi. À écouter : Mi m7b5 et sa quinte diminuée, le Sib, qui devient la fondamentale de l'accord suivant — le triton Mi–Sib fait tourner toute la grille. Pour improviser : Mi locrien ; le Ré et le Fa sont sûrs partout.")

# 4. Grieg — le Fa# en haut (Mi aiguë case 2) ; Sol maj7 et Mim9 avant Fa#7b9, comme une cadence en mineur harmonique
k = s.index('{id:"metal-grieg-roi"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 1
anciens = re.findall(r'\{name:"[^{}]*\}', s[c:e]); assert len(anciens) == 6
def sol(ch, n2=False):
    m = re.search(r'soloEcrit2?:(\[\[.*?\]\])' if not n2 else r'soloEcrit2:(\[\[.*?\]\])', ch); return m.group(1)
BL = 'basseLigne:[[0,0],[1,7],[2,0],[3,7]],'
G1 = [[0,"B5",1,"vib"],[1,"A5",.5],[1.5,"G5",.5],[2,"F#5",1],[3,"D5",1]]
E1 = [[0,"E5",.5],[.5,"F#5",.5],[1,"G5",.5],[1.5,"B5",.5],[2,"D6",2,"vib"]]
F1 = [[0,"A#5",2,"tiré½ vib"],[2,"C#6",.5],[2.5,"B5",.5],[3,"A#5",.5],[3.5,"G5",.5],[4,"F#5",2,"vib"]] + [[6+i*.25,n,.25] for i,n in enumerate(["C#6","B5","A#5","G5","F#5","E5","D5","C#5"])]
def bloc(tx):
    x = 'tempoX:1.5,' if tx else ''
    harm = (lambda l: harmonise(l, HARM_B))
    if tx: g,e_,f = harm(G1), harm(E1), harm(F1); g2,e2,f2 = g,e_,f
    else:  g,e_,f = G1, E1, F1; g2,e2,f2 = harm(G1), harm(E1), harm(F1)
    return [accord("Gmaj7",4,"3-x-4-4-3-2","B:5",g,g2,x+BL), accord("Em9",4,"0-x-2-4-3-2","B:5",e_,e2,x+BL), accord("F#7b9",8,"2-x-2-3-2-3","F#:harmonicMinor:4",f,f2,x+BL)]
nouv = [anciens[0], anciens[1]] + bloc(False) + [anciens[3], anciens[4]] + bloc(True)
remplace_grille("metal-grieg-roi", nouv, desc=
    "Le geste : le Fa# reste en haut, Mi aiguë case 2, sur Si m, Ré, Sol maj7 et Mi m9 ; il ne monte d'une case, au Sol, que sur Fa#7b9. À écouter : Sol puis Mi m préparent Fa#7b9 comme une vraie cadence en mineur harmonique — le La# et le Sol (b9) font le frisson du roi de la montagne. La reprise accélère. Pour improviser : Si mineur, et Si mineur harmonique (La#) sur Fa#7b9.")

# 5. descriptions des trois grilles refaites en v1524 et laissées telles quelles
D = {"metal-doom-descente": "Le geste : le Mi reste en haut, corde de Si case 5, pendant que la basse descend très lentement La – Sol – Fa ; Mi7 et son Sol# ramènent vers La. Accords : La m, Sol6, Fa maj7, Mi7, laissés sonner en guitare saturée. À écouter : le dernier pas, Fa vers Mi, n'est qu'un demi-ton et pèse plus que les autres. Pour improviser : La éolien, La mineur harmonique (Sol#) sur Mi7.",
     "metal-black-blast": "Le geste : le Mi reste en haut, corde de Si case 5, sur Mi m, Do maj7 et La m ; la basse descend Mi – Do – La, puis Si majeur lâche le Mi pour le Ré#. Accords en croches, guitare saturée, sous un trémolo. À écouter : la note tenue fait un mur de son pendant que l'harmonie s'assombrit dessous. Pour improviser : Mi éolien, le Ré# sur Si.",
     "metal-croche-volee": "Le geste : Mi m et Fa maj7 gardent le Mi sous les doigts ; Do add9 et Ré sus2 ont la même forme, montée de deux cases. Neuf mesures à quatre temps au galop, puis une mesure de sept croches. À écouter : une seule croche manque, et la boucle repart un cran trop tôt ; le riff semble accélérer alors que le tempo ne bouge pas. Pour improviser : Mi phrygien, en appuyant le Fa sur le Mi."}
for gid, d in D.items():
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); h = re.sub(r'desc:"[^"]*"', 'desc:"'+d+'"', s[k:c], count=1); s = s[:k] + h + s[c:]

nv = "const NOUVEAUTES=[\n"
s = s.replace(nv, nv + '["metal-djent-poly","v1525 (folk + saturée, 5 accords)"],\n["metal-heavy-phrygien","v1525 (5 accords, le Mi tenu)"],\n["metal-djent-locrien","v1525 (6 accords, le Ré tenu)"],\n["metal-grieg-roi","v1525 (Sol maj7 et Mi m9 avant Fa#7b9)"],\n   // v1525\n', 1)
for g in ["metal-djent-poly","metal-heavy-phrygien","metal-djent-locrien","metal-grieg-roi"]:
    s = s.replace('["%s","v1524 (vrais accords, riff saturé)"],\n' % g, "", 1)
open(dst, "w", encoding="utf-8").write(s)
print("ok")
