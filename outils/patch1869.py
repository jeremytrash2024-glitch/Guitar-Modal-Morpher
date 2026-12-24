# python3 outils/patch1869.py — l'électrique claire aussi dans Mélodie harmonisée (demande de Jérémy : « il est beaucoup mieux »).
# Dans l'échantillon, la fondamentale est 5 à 34 dB sous ses harmoniques : seule, la note s'entend une octave trop haut. On la remonte, note par note ; Triades & quartes ne change pas.
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('window._sonFab=function(CLE,SONS,DEF){','window._sonFab=function(CLE,SONS,DEF,CORPS){')
r('  function sonner(m,rel,dur,db){ const st=banque();','''  // combien remonter la fondamentale de l'échantillon k pour qu'elle passe juste derrière son plus fort harmonique ; e = l'énergie que ça ajoute
  function corps(st,k,r){ st.corps=st.corps||{}; const cle=k+":"+r.toFixed(3); if(st.corps[cle]) return st.corps[cle]; const b=st.bufs[k], x=b.getChannelData(0), sr=b.sampleRate, i0=Math.round(((st.debut[k]||0)+.02)*sr), N=Math.min(x.length-i0,16384), f0=440*Math.pow(2,(k-69)/12), A=[1,2,3,4].map(h=>{ let M=0; for(const d of [-.012,-.006,0,.006,.012]){ const w=2*Math.PI*f0*h*(1+d)/sr; let p=0,q=0; for(let i=0;i<N;i++){ const v=x[i0+i]*(.5-.5*Math.cos(2*Math.PI*i/N)); p+=v*Math.cos(w*i); q+=v*Math.sin(w*i); } M=Math.max(M,Math.hypot(p,q)); } return 4*M/N; }), g=Math.max(0,Math.min(32,20*Math.log10(Math.max(...A)/(A[0]+1e-9))+1)), f=f0*r; return st.corps[cle]={g,f,e:(Math.pow(10,g/10)-1)*A[0]*A[0]/2}; }
  function sonner(m,rel,dur,db){ const st=banque();''')
r('deb=st.debut[k]||0, src=audioCtx.createBufferSource(), g=audioCtx.createGain(), v=Math.min(6,Math.pow(10,((db===undefined?-31:db)-niveau(st,k,r))/20));','deb=st.debut[k]||0, src=audioCtx.createBufferSource(), g=audioCtx.createGain(), co=CORPS&&son==="claire"?corps(st,k,r):null, nv=niveau(st,k,r), v=Math.min(6,Math.pow(10,((db===undefined?-31:db)-(co?10*Math.log10(Math.pow(10,nv/10)+co.e):nv))/20));')
r('g.gain.linearRampToValueAtTime(0,t+d+e); } src.connect(g);','g.gain.linearRampToValueAtTime(0,t+d+e); } if(co){ const q=audioCtx.createBiquadFilter(); q.type="peaking"; q.frequency.value=co.f; q.Q.value=2; q.gain.value=co.g; src.connect(q); q.connect(g); } else src.connect(g);')
r('window._melSon=_sonFab("gmmMelSon",[["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"nylon");','window._melSon=_sonFab("gmmMelSon2",[["claire","Électrique"],["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"claire",true);')
r(' .pe-l{display:grid;',' .pe-l:has(button:nth-child(5)){grid-auto-flow:row !important;grid-template-columns:repeat(3,minmax(0,1fr));} .pe-l{display:grid;')
r('acier:[[43,48,49],[68,74,67],[75,75,76]]};','acier:[[43,48,49],[68,74,67],[75,75,76]], claire:[[43,44,45]]};')
r('>v1868 · 24/12</div>','>v1869 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
