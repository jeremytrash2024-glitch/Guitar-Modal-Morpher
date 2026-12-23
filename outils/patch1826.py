# python3 outils/patch1826.py [base v1825] — repères de frettes plus grands (Jérémy) sur le manche de la grille : numéros de case presque doublés (3 5 7 9 12 15 17 en clair et gras), points du manche plus gros et plus clairs ; ceux de la case 12 passent entre les cordes (ils étaient cachés par les pastilles)
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
i=s.index('function renderFretboard(){'); j=s.index('for(let s=0;s<nStr;s++){',i); bloc=s[i:j]
v='r:6,fill:"#565b6c",opacity:0.7'; assert bloc.count(v)==4
bloc=bloc.replace(v,'r:9,fill:"#757e97",opacity:0.9,class:"fb-point"')
assert bloc.count('midY-rowH*0.7')==1 and bloc.count('midY+rowH*0.7')==1
bloc=bloc.replace('midY-rowH*0.7','midY-rowH*(nStr%2?1.5:1)').replace('midY+rowH*0.7','midY+rowH*(nStr%2?1.5:1)')
s=s[:i]+bloc+s[j:]
STY='const rp=[3,5,7,9,12,15,17,19].includes(f); t.setAttribute("font-size",rp?"%s":"%s"); t.setAttribute("font-weight",rp?"800":"500"); t.setAttribute("fill",rp?"#f2f5fc":"#aab1c0");'
# couché, manche décalé
r('t.setAttribute("y",yb+7); t.setAttribute("text-anchor","middle"); t.setAttribute("font-size","13"); t.setAttribute("fill","#9aa0ab");','t.setAttribute("y",yb+13); t.setAttribute("text-anchor","middle"); '+STY%(22,18))
r('${nom?HT:HT+12}`); return; }','${nom?HT+13:HT+18}`); return; }')
r('if(nom) nom.setAttribute("x", x0+L/2);','if(nom){ nom.setAttribute("x", x0+L/2); nom.setAttribute("y", HT+4); nom.setAttribute("font-size", Math.min(21, L/((nom.textContent||"").length*0.56))); }')
# debout, cadré
r('t.setAttribute("y", H0+16);','t.setAttribute("y", H0+26);')
r('t.setAttribute("font-size","15"); t.setAttribute("fill","#9aa0ab"); t.textContent=f; svg.appendChild(t); }   // numéros',STY%(27,22)+' t.textContent=f; svg.appendChild(t); }   // v1826 — numéros')
r('nomT.setAttribute("y", H0+44);','nomT.setAttribute("y", H0+54);')
r('${H0+(nomT?54:26)}`','${H0+(nomT?64:34)}`')
r('>v1825 · 23/12</div>','>v1826 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
