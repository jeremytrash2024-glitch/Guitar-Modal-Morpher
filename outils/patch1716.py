import re,sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:70]}")
    s=s.replace(a,b)
rep('const ARP_FR=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"];',
 'const ARP_FR=["Do","Do#","Ré","Mi♭","Mi","Fa","Fa#","Sol","La♭","La","Si♭","Si"];   /* v1716 : les fondamentales comme on les lit sur une grille */\n'
 'const ARP_LET=["Do","Do","Ré","Mi","Mi","Fa","Fa","Sol","La","La","Si","Si"], ARP_L7=["Do","Ré","Mi","Fa","Sol","La","Si"], ARP_NAT=[0,2,4,5,7,9,11];\n'
 'const ARP_DL={R:0,b9:1,"9":1,"2":1,b3:2,"3":2,"4":3,"11":3,"#11":3,b5:4,"5":4,"#5":4,b13:5,"6":5,"13":5,bb7:6,b7:6,"7":6};\n'
 'function epeler(s){   /* v1716 : une lettre par degré depuis la fondamentale (Sol m9 : Sol La Si♭ Ré Fa) */\n'
 '  const L0=ARP_L7.indexOf(ARP_LET[note]), dl=ARP_DL[degre(s)]; if(dl===undefined) return ARP_FR[(note+s)%12];\n'
 '  const L=(L0+dl)%7, d=((((note+s)%12)-ARP_NAT[L])%12+12)%12, acc=d===0?"":d===1?"#":d===11?"♭":d===2?"##":d===10?"♭♭":null;\n'
 '  return acc===null ? ARP_FR[(note+s)%12] : ARP_L7[L]+acc; }')
rep('iv().map(s=>ARP_FR[(note+s)%12]+" ("+degre(s)+")")','iv().map(s=>epeler(s)+" ("+degre(s)+")")')
rep('>v1715 · 17/12</div>','>v1716 · 17/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
