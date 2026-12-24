# python3 outils/patch1841.py [base v1840] — couché : Rafales, le manche à gauche et les réglages à droite ; les boutons de la grille seulement sur la grille (maquette A, « oui, partout »)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r(' <div class="rf-g rf-jeu"><button class="mc-transport" id="rfGo">',' <div id="rfCote"><button type="button" id="rfMenu">⚡ Rafales</button>\n <div class="rf-g rf-jeu"><button class="mc-transport" id="rfGo">')
r(' <div class="rf-titre">La gamme</div>\n <div class="rf-g"><select id="rfTon"',' <button type="button" id="rfRegl">Réglages</button><div id="rfPlus">\n <div class="rf-titre">La gamme</div>\n <div class="rf-g"><select id="rfTon"')
r(' <div class="rf-g" id="rfCordes"></div>\n',' <div class="rf-g" id="rfCordes"></div></div></div>\n')
r(' const W=40, H=24, X0=26, Y0=14, larg=X0+(fMax-fMin+1)*W+10, haut=Y0+5*H+30;\n let g=`<svg',' const H=24, X0=26, Y0=14, haut=Y0+5*H+30, W=window._couche ? _couche.largeurCase(fMax-fMin+1,X0,haut) : 40, larg=X0+(fMax-fMin+1)*W+10;   // v1841 : couché, le manche remplit la place\n let g=`<svg')
r('fill="#7d8597" font-size="11" text-anchor="middle">${f}</text>`;\n   if([3,5,7,9,15,17]','fill="${[3,5,7,9,12,15,17].includes(f)?"#fff":"#7d8597"}" font-size="${[3,5,7,9,12,15,17].includes(f)?12.5:11}" font-weight="600" text-anchor="middle">${f}</text>`;\n   if([3,5,7,9,15,17]')
r('$("rfRafale").innerHTML=`<span class="rf-nom" style="--n:${(NOMS[tonPc]+MODES[RF.mode]).length+1}">','$("rfRafale").style.setProperty("--n",(NOMS[tonPc]+MODES[RF.mode]).length+1); $("rfRafale").innerHTML=`<span class="rf-nom">')
r('&#9654; Rafales','&#9654; Jouer',2)   # le menu dit déjà « Rafales »
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/couche1841/co.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/couche1841/co.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1840 · 24/12</div>','>v1841 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
