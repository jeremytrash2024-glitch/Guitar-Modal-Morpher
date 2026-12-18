import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1729 — So What en quartes, après écoute de Jérémy : shō en nappe ; basse « à 175 % c'est encore mieux » (×1,75 = +4,9 dB) ; Solo et sax « beaucoup trop forts, surtout Solo »
rep('rythmeDb:12, basseDbSynth:4.5, soloDb:9, phraseDb:4, soloTour1Muet:true,','rythmeDb:12, basseDbSynth:9.4, soloDb:1, phraseDb:-1, soloTour1Muet:true, nappe:"sho",   /* v1729 : basse +4,9 dB (175 %), Solo −8 dB, sax −5 dB, shō par défaut */')
rep('>v1728 · 18/12</div>','>v1729 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
