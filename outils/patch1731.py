import sys,re
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1731 — So What en quartes : un arpège qui ne bouge pas (choix de Jérémy) : Do maj7 sous Ré m11 et Mi m11, Fa maj7 sous Sol m11 et La m11
i=s.index('{id:"fus-quartes-sowhat"'); j=s.index('{id:"fus-sixte-doigt"',i)
g=s[i:j]
for nom,arp,n in [("Dm11","Cmaj7",2),("Em11","Cmaj7",2),("Gm11","Fmaj7",2),("Am11","Fmaj7",2)]:
    a='{name:"%s",beats:4,'%nom
    if g.count(a)!=n: sys.exit('accord '+nom)
    g=g.replace(a,'{name:"%s",arpJoue:"%s",beats:4,'%(nom,arp))
a='Pour improviser : Ré dorien, puis Sol dorien.'
if g.count(a)!=1: sys.exit('desc')
g=g.replace(a,'Pour improviser : Ré dorien, puis Sol dorien ; l\'arpège ne bouge pas quand l\'accord glisse : Do maj7 (9, 11, 13 sur Ré m11), puis Fa maj7.')
g=g.replace('/* v1698 — So What','/* v1731 : arpJoue Do maj7 / Fa maj7, l\'arpège immobile (Jérémy) */   /* v1698 — So What',1)
s=s[:i]+g+s[j:]
rep('>v1730 · 19/12</div>','>v1731 · 20/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
