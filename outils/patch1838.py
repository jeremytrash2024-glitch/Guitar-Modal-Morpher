# python3 outils/patch1838.py [base v1837] — onglet Théorie : comparer deux modes sur un écran (maquette A, choix de Jérémy ; au départ, les modes de la grille)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('document.getElementById("arpMorphBtn").innerHTML="&#9209; Stop arpège";','document.getElementById("arpMorphBtn").innerHTML="&#9209; Arrêter";')
r('if(b) b.innerHTML="&#9654; Arpège morphé";','if(b) b.innerHTML="&#9654; Le passage";')
r('document.getElementById("arpLoopToggle").textContent="Loop : "+(arpMorphLoop?"ON":"OFF");','{ const b=document.getElementById("arpLoopToggle"); b.classList.toggle("on",arpMorphLoop); b.setAttribute("aria-pressed",arpMorphLoop?"true":"false"); }   // v1838')
r('b.textContent = sustainOn ? "Sustain : ON" : "Sustain : OFF";','b.dataset.etat = sustainOn ? "oui" : "non";   // v1838')
r("`L'arpège traverse les ${segs} segments de la chaîne ; le slider Morph avance tout seul.`","`Le passage traverse les ${segs+1} modes choisis, l'un après l'autre.`")
r(''': "L'arpège tourne sur ce segment ; pousse le slider Morph pendant que ça joue.";''',''': "Les notes communes restent, celles qui changent glissent.";''')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/theorie1838/th.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/theorie1838/th.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1837 · 23/12</div>','>v1838 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
