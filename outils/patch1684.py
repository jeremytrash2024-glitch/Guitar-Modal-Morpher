#!/usr/bin/env python3
"""v1684 — Note en tête : sur le grand manche, la forme jouée en pastilles pleines avec leur degré (choix de Jérémy), au lieu
de cercles vides (en mode Arpège, le manche cache la gamme : les cercles entouraient des cases vides). Note du haut en rose,
la fondamentale cerclée d'or comme partout dans l'app, les autres en blanc."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1683 · 16/12</div>', '>v1684 · 16/12</div>')
rep(''' cordes.forEach(i=>{ const fr=f.voicing[i].fret, x=boardX+(fr-0.5)*fretW, y=padTop+(5-i)*rowH, top=(i===haut);
   const c=document.createElementNS(NS,"circle"); c.setAttribute("cx",x); c.setAttribute("cy",y); c.setAttribute("r",top?19:17);
   c.setAttribute("fill","none"); c.setAttribute("stroke",top?"#ff6fae":"#ffffff"); c.setAttribute("stroke-width",top?"5":"3"); c.setAttribute("class","nt-cercle"+(top?" nt-haut":"")); L.appendChild(c); });''',
''' const DEG=(QUAL.find(x=>x.k===f.q)||QUAL[0]).deg;
 cordes.forEach(i=>{ const fr=f.voicing[i].fret, x=boardX+(fr-0.5)*fretW, y=padTop+(5-i)*rowH, top=(i===haut);
   const midi=OUV[i]+fr, d=(((midi-f.root)%12)+12)%12, racine=(d===0), lab=racine?"R":(DEG[d]||"");   // R comme sur le reste du manche   // v1684 : pastille pleine + degré
   const c=document.createElementNS(NS,"circle"); c.setAttribute("cx",x); c.setAttribute("cy",y); c.setAttribute("r",top?18:16);
   c.setAttribute("fill",top?"#ff6fae":"#eef1f7"); c.setAttribute("stroke",racine?"#f5c518":"#151826"); c.setAttribute("stroke-width",racine?"3.5":"1.5");
   c.setAttribute("class","nt-cercle"+(top?" nt-haut":"")); L.appendChild(c);
   const t=document.createElementNS(NS,"text"); t.setAttribute("x",x); t.setAttribute("y",y+4.5); t.setAttribute("text-anchor","middle"); t.setAttribute("font-size",lab.length>2?"11":"13");
   t.setAttribute("font-weight","800"); t.setAttribute("fill",top?"#2a0016":"#0a1226"); t.setAttribute("class","nt-deg-manche"); t.textContent=lab; L.appendChild(t); });''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1684')
