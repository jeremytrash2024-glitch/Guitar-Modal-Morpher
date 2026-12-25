# python3 outils/patch1871.py — les autres manches aux proportions d'un manche (accord de Jérémy) : Couleurs modales, Arpège et gammes, Magic, onglet Manche ; et l'épaisseur des cordes de Positions, qui était à l'envers
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('r=Math.min(16,(H-24)/((nS-1)*2.3+2)-.8,(W-34)/(b-a+1+(vide?1:0))*.47), y0=r+3, pas=(H-y0-r-21)/(nS-1),',
  'maxi=(W-34)/(b-a+1+(vide?1:0))*.75, r=Math.min(16,(H-24)/((nS-1)*2.3+2)-.8,maxi*.47), pas=Math.min((H-2*r-24)/(nS-1),maxi), y0=r+3+Math.max(0,(H-2*r-24-pas*(nS-1))/2),')
r('s.append(S("text",{class:"cl-case",x:X(f),y:H-3,','s.append(S("text",{class:"cl-case",x:X(f),y:y(nS-1)+r+18,')
r('stroke:"#c9cdd6","stroke-width":1+(nStr-1-s)*0.35}));','stroke:"#c9cdd6","stroke-width":1+s*0.35}));')
r('>v1870 · 25/12</div>','>v1871 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
