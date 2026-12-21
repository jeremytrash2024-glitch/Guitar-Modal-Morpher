# Maquette paysage de l'Étude modale (919×411, téléphone de Jérémy en paysage)
T=[4,9,2,7,11,4]  # cordes à vide (Mi La Ré Sol Si Mi), pc
root=9
A={0:"R",1:"b2",3:"b3",4:"3",6:"#4",7:"5",9:"6",10:"b7"}   # Diminuée demi-ton
B={0:"R",2:"2",3:"b3",7:"5",8:"b6"}                          # Hirajoshi
W,H=520,330; x0,y0=46,26; nf=12; fw=(W-x0-10)/nf; sh=(H-y0-36)/5
svg=[f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">',
     f'<rect x="{x0}" y="{y0-10}" width="{W-x0-6}" height="{5*sh+20}" rx="12" fill="#2e3346"/>']
for f in range(1,nf+1): svg.append(f'<line x1="{x0+f*fw}" y1="{y0-10}" x2="{x0+f*fw}" y2="{y0+5*sh+10}" stroke="#454b61" stroke-width="2"/>')
svg.append(f'<line x1="{x0}" y1="{y0-10}" x2="{x0}" y2="{y0+5*sh+10}" stroke="#9aa0ad" stroke-width="4"/>')
for f in (3,5,7,9): svg.append(f'<circle cx="{x0+(f-0.5)*fw}" cy="{y0+2.5*sh}" r="5" fill="#4a5068"/>')
for s in range(6):
  y=y0+(5-s)*sh; svg.append(f'<line x1="{x0}" y1="{y}" x2="{W-6}" y2="{y}" stroke="#c9ccd6" stroke-width="{1+ (5-s)*0.35:.2f}"/>')
  for f in range(0,nf+1):
    d=(T[s]+f-root)%12; cx = x0-20 if f==0 else x0+(f-0.5)*fw
    inA, inB = d in A, d in B
    if not(inA or inB): continue
    lab = A.get(d) or B.get(d)
    if inA and inB: fill,stroke,dash="#4d82e8","#6f9cf0",""
    elif inA: fill,stroke,dash="#f0851f","#f5a623",""
    else: fill,stroke,dash="#33384a","#2fb36a","4,3"; lab=B[d]
    if d==0: stroke="#f5c518"
    svg.append(f'<circle cx="{cx}" cy="{y}" r="13" fill="{fill}" stroke="{stroke}" stroke-width="{3 if d==0 else 2.5}" stroke-dasharray="{dash}"/>')
    svg.append(f'<text x="{cx}" y="{y+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff" opacity="{0.75 if (inB and not inA) else 1}">{lab}</text>')
svg.append('</svg>'); board="".join(svg)
def boardv(mode):
  out=[f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">', f'<rect x="{x0}" y="{y0-10}" width="{W-x0-6}" height="{5*sh+20}" rx="12" fill="#2e3346"/>']
  for f in range(1,nf+1): out.append(f'<line x1="{x0+f*fw}" y1="{y0-10}" x2="{x0+f*fw}" y2="{y0+5*sh+10}" stroke="#454b61" stroke-width="2"/>')
  out.append(f'<line x1="{x0}" y1="{y0-10}" x2="{x0}" y2="{y0+5*sh+10}" stroke="#9aa0ad" stroke-width="4"/>')
  for f in (3,5,7,9): out.append(f'<circle cx="{x0+(f-0.5)*fw}" cy="{y0+2.5*sh}" r="5" fill="#4a5068"/>')
  for st in range(6):
    y=y0+(5-st)*sh; out.append(f'<line x1="{x0}" y1="{y}" x2="{W-6}" y2="{y}" stroke="#c9ccd6" stroke-width="{1+(5-st)*0.35:.2f}"/>')
    for f in range(0,nf+1):
      d=(T[st]+f-root)%12; cx = x0-20 if f==0 else x0+(f-0.5)*fw
      if d not in A: continue
      part=(d not in B)
      fill,stroke=("#f0851f","#f5a623") if (part and mode==3) else ("#4d82e8","#6f9cf0")
      if d==0: stroke="#f5c518"
      out.append(f'<circle cx="{cx}" cy="{y}" r="13" fill="{fill}" stroke="{stroke}" stroke-width="{3 if d==0 else 2}"/>')
      out.append(f'<text x="{cx}" y="{y+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">{A[d]}</text>')
  out.append('</svg>'); return "".join(out)
def diag(nom, frets, joue):
  # diagramme : 6 cordes, 4 cases, case de départ écrite
  n=[x for x in frets if x is not None]; base=min(n); w,h=92,104; gx,gy,cw,ch=20,22,13,19
  o=[f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
  for i in range(6): o.append(f'<line x1="{gx+i*cw}" y1="{gy}" x2="{gx+i*cw}" y2="{gy+4*ch}" stroke="#8a90a0" stroke-width="1"/>')
  for j in range(5): o.append(f'<line x1="{gx}" y1="{gy+j*ch}" x2="{gx+5*cw}" y2="{gy+j*ch}" stroke="#8a90a0" stroke-width="1"/>')
  o.append(f'<text x="{gx-6}" y="{gy+ch*0.7}" text-anchor="end" font-size="12" font-weight="700" fill="#cfd6e6">{base}</text>')
  for i,x in enumerate(frets):
    if x is None: o.append(f'<text x="{gx+i*cw}" y="{gy-6}" text-anchor="middle" font-size="9" fill="#8a90a0">×</text>'); continue
    o.append(f'<circle cx="{gx+i*cw}" cy="{gy+(x-base+0.5)*ch}" r="5.5" fill="#4d82e8"/>')
  o.append('</svg>')
  return f'<div class="acc{" joue" if joue else ""}"><b>{nom}</b>{"".join(o)}</div>'
def page(etape):
  onglets="".join(f'<button class="{"on" if i==etape else ""}"><b>{i}</b>{n}</button>' for i,n in [(1,"Modes"),(2,"Écouter"),(3,"Ce qui change"),(4,"Jouer")])
  if etape==3:
    carte='''<div class="pas"><span class="fl">‹</span><span>Passage 1/1<br><b>Diminuée (demi-ton) → Hirajoshi</b></span><span class="fl off">›</span></div>
<div class="chg"><b>5 notes bougent :</b><br><s>La# (b2)</s> → <em>Si (2)</em> · <s>Fa# (6)</s> → <em>Fa (b6)</em><br><s>Do# (3)</s> <s>Ré# (#4)</s> <s>Sol (b7)</s> disparaissent</div>
<div class="cur"><span>Dim.</span><input type="range" value="0"><span>Hira.</span></div>
<div class="bt"><button class="p">▶ Entendre la note qui change</button><button>▶ Animer</button><button>🔍 Ce qui change</button><button>▶ Arpège l'un puis l'autre</button></div>'''
  else:
    carte='''<div class="nap"><span>🎹 Nappe</span><button class="on">Chaude</button><button>Cordes</button><button>Orgue</button><button>Rhodes</button></div>
<div class="vamp on"><small>Diminuée (demi-ton) · joue</small><div class="dd">'''+diag('La 7(♭9,#11)',[None,6,7,6,8,6],True)+diag('La 7#9',[None,None,7,6,8,8],False)+'''</div></div>
<div class="vamp"><small>ensuite : Hirajoshi</small><b>La m</b> ↔ <b>Fa/La</b></div>
<div class="bt"><button class="p">■ Arrêter l'accompagnement</button><button>⛶ Plein écran</button></div>
<div class="cur"><span>Tempo</span><input type="range" value="40"><span>80 bpm</span></div>'''
  return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}} body{{margin:0;width:919px;height:411px;background:#000;color:#e8eef8;font-family:Roboto,Arial,sans-serif;display:flex;overflow:hidden}}
.g{{width:59%;padding:6px 4px 4px 6px;display:flex;flex-direction:column}} .g .m{{flex:1;min-height:0}}
.leg{{display:flex;gap:14px;justify-content:center;font-size:12px;color:#c9cfdc;padding:2px 0 4px}} .leg i{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:5px;vertical-align:-1px}}
.d{{width:41%;background:#0d0f16;border-left:1px solid #1f2436;padding:8px 10px;display:flex;flex-direction:column;gap:7px;overflow:hidden}}
.top{{display:flex;gap:5px;align-items:stretch}} .ret{{width:38px;border-radius:50%;border:2px solid #2b3a66;background:#141a2e;color:#fff;font-size:18px}}
.top .o{{flex:1;display:flex;gap:5px}} .o button{{flex:1;background:#151826;color:#aab;border:1px solid #262b40;border-radius:9px;padding:3px 2px;font-size:10px;line-height:1.15}}
.o button b{{display:block;font-size:14px;color:#e8eef8}} .o button.on{{border-color:#4d82e8;background:#1e2a4a;color:#fff}}
.pas{{display:flex;align-items:center;justify-content:space-between;font-size:12px;text-align:center;color:#cfd6e6}} .fl{{width:30px;height:30px;border-radius:50%;background:#171a26;display:flex;align-items:center;justify-content:center;font-size:18px}} .off{{opacity:.3}}
.chg{{background:#2a2614;border:1px solid #6b5a1e;border-radius:10px;padding:6px 9px;font-size:12.5px;line-height:1.5}} s{{color:#f0851f}} em{{color:#4cd97b;font-style:normal;font-weight:700}}
.cur{{display:flex;align-items:center;gap:8px;font-size:11px;color:#9aa3b5}} .cur input{{flex:1}}
.bt{{display:flex;flex-wrap:wrap;gap:6px}} .bt button{{background:#171a26;color:#e8eef8;border:0;border-radius:18px;padding:7px 11px;font-size:12px}} .bt .p{{background:#24357a}}
.nap{{display:flex;gap:5px;align-items:center;font-size:11px;color:#9aa3b5}} .nap button{{background:#151826;color:#cfd6e6;border:1px solid #2a3046;border-radius:8px;padding:4px 7px;font-size:11px}} .nap .on{{border-color:#4d82e8;color:#fff}}
.vamp{{background:#151826;border-radius:9px;padding:5px 9px;font-size:13px}} .vamp small{{display:block;color:#9aa3b5;font-size:10px}} .vamp.on{{background:#1e2a4a;outline:1px solid #4d82e8}} .dd{{display:flex;gap:10px;margin-top:3px}} .acc{{text-align:center;border:1px solid transparent;border-radius:9px;padding:2px 4px;opacity:.6;font-size:12px}} .acc.joue{{opacity:1;border-color:#ffd54a;background:rgba(255,213,74,.08)}} .acc b{{display:block}} .j{{color:#ffd54a}}
</style></head><body>
<div class="g"><div class="m">{boardv(etape)}</div><div class="leg">{('<span><i style="background:#4d82e8"></i>Diminuée (demi-ton)</span><span><i style="background:#f0851f"></i>les notes qui vont changer</span>') if etape==3 else '<span><i style="background:#4d82e8"></i>Diminuée (demi-ton), le mode qui joue</span>'}</div></div>
<div class="d"><div class="top"><button class="ret">←</button><div class="o">{onglets}</div></div>{carte}</div></body></html>'''
for e in (3,4): open(f"maquette{e}.html","w").write(page(e))
