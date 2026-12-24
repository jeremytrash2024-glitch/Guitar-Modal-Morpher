# python3 outils/patch1854.py [base v1853] — Mélodie harmonisée : trois onglets, Ma mélodie toujours en bas (maquette de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# la suite d'accords et l'arrangement disent aussi quel accord sonne
i=s.index('function _cmPlayChordSeq(){'); j=s.index('function _cmRenderSkipped(){',i); F=s[i:j]
a='else { clearInterval(_cmPlayTimer); _cmPlayTimer=null; return; }'; assert F.count(a)==1; F=F.replace(a,'else { clearInterval(_cmPlayTimer); _cmPlayTimer=null; if(window._mel) _mel.sonne(-1); return; }')
a='const ch=_cmChordSeq[i];'; assert F.count(a)==1; F=F.replace(a,a+' { const k=i; if(window._mel) setTimeout(()=>_mel.sonne(_cmPlayTimer?k:-1),0); }   // v1854'); s=s[:i]+F+s[j:]
r('x.classList.toggle("now",j===i)); },t0*1000)','x.classList.toggle("now",j===i)); if(window._mel) _mel.sonne(i); },t0*1000)')
# ouvrir Magic : la page de derrière ne défile plus sous le nouvel écran
r('if(c) setTimeout(()=>c.scrollIntoView({behavior:"smooth",block:"start"}),120);','if(c) setTimeout(()=>{ if(!document.body.classList.contains("magie")) c.scrollIntoView({behavior:"smooth",block:"start"}); },120);')
r('try{ mb.scrollIntoView({behavior:"smooth",block:"start"}); }catch(e){} },350); }','try{ if(!document.body.classList.contains("magie")) mb.scrollIntoView({behavior:"smooth",block:"start"}); }catch(e){} },350); }')
# une corde à vide sous des notes hautes : le diagramme commence aux notes, il ne rapetisse plus
r('const minFret=usedFrets.length?Math.min(...usedFrets):0;\nconst maxFret=usedFrets.length?Math.max(...usedFrets):4;\nconst startFret = ','const maxFret=usedFrets.length?Math.max(...usedFrets):4;\nconst minFret=usedFrets.length?Math.min(...(maxFret>5&&usedFrets.every(f=>f===0||f>2)?usedFrets.filter(f=>f>0):usedFrets)):0;   // v1854\nconst startFret = ')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/melodie1854/mh.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/melodie1854/mh.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1853 · 24/12</div>','>v1854 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
