# python3 outils/patch1853.py [base v1852] — Chaque note en tête et Conduite de voix : un écran commun (maquette de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# les cartes gardent leur doigté ; la lecture dit où elle en est
r('c.className="nt-carte"; c.dataset.i=i;','c.className="nt-carte"; c.dataset.i=i; c._v=a.voicing;')
r('sym.textContent=_vlRoot+step.suffix;','sym.textContent=_vlRoot+step.suffix; card._v=voicing; card._r=rootPc;   // v1853')
r('sym.textContent=step.sym;\ncard.appendChild(sym);','sym.textContent=step.sym; card._v=voicing; card._r=_vlRootPcFromSym(step.sym);\ncard.appendChild(sym);')
r('if(cartes[i]) cartes[i].classList.add("nt-joue"); jouerAccord(A[i], tonPc); }','if(cartes[i]) cartes[i].classList.add("nt-joue"); if(window._vx) _vx.suivre(i); jouerAccord(A[i], tonPc); }')
r('jeu={to:[], b:bouton, txt}; bouton.innerHTML="&#9632; Stop";','jeu={to:[], b:bouton, txt}; bouton.innerHTML="&#9632; Stop"; bouton.setAttribute("data-vx","");')
r('if(jeu.b) jeu.b.innerHTML=jeu.txt; } jeu=null;','if(jeu.b){ jeu.b.innerHTML=jeu.txt; jeu.b.removeAttribute("data-vx"); if(window._vx) setTimeout(_vx.jeu,0); } } jeu=null;')
r('window._nt={ouvrir, fermer,','window._nt={arreter, ouvrir, fermer,')
r('playMidiNotes(_vlWithBass(_vlVoicingToMidi(voicings[i])),','if(window._vx) _vx.suivre(i);   // v1853\nplayMidiNotes(_vlWithBass(_vlVoicingToMidi(voicings[i])),')
i=s.index('function _vlPlayLine(){'); j=s.index('function openVoiceLeading(){',i); F=s[i:j]
assert F.count('_vlPlayTimer=null; return; }')==2,F
k=F.rindex('_vlPlayTimer=null; return; }'); F=F[:k]+'_vlPlayTimer=null; if(window._vx) _vx.jeu(); return; }'+F[k+len('_vlPlayTimer=null; return; }'):]; s=s[:i]+F+s[j:]
i=s.rindex('</body>'); s=s[:i]+'<style>'+open('outils/voix1853/vx.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/voix1853/vx.js',encoding='utf-8').read()+'</script>\n'+s[i:]
r('>v1852 · 24/12</div>','>v1853 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
