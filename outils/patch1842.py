# python3 outils/patch1842.py [base v1841] — Couleurs modales, couché : tout sur un écran (maquette B, réglages derrière ⚙)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('boardWrap.appendChild(build3npsDiagramSVG(posFrets, tuningLowToHigh, _modalShowDegrees','const _cl=window._coul && _coul.manche(posFrets, tuningLowToHigh, _modalShowDegrees ? _mcActiveDegRoot : rootIdx, charPc, degRoot, _modalShowDegrees); if(_cl){ boardWrap.appendChild(_cl); return; }   // v1842 : couché\nboardWrap.appendChild(build3npsDiagramSVG(posFrets, tuningLowToHigh, _modalShowDegrees')
r('boardWrap.innerHTML="";\nconst degRoot = _modalShowDegrees','boardWrap.innerHTML=""; if(window._clQuinte){ _clQuinte(scalePcs.includes(((_modalShowDegrees ? _mcActiveDegRoot : rootIdx)+7)%12)); try{ _dessinerGamme(charPc); } finally{ _clQuinte(false); } } else _dessinerGamme(charPc);\n}\nfunction _dessinerGamme(charPc){\nconst degRoot = _modalShowDegrees')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/coul1842/cl.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/coul1842/cl.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1841 · 24/12</div>','>v1842 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
