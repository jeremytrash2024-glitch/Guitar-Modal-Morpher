# python3 outils/patch1855.py [base v1854] — Arranger : la mélodie garde sa ligne, de vraies formes sous les doigts (demandes de Jérémy sur v1854)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# le doigté choisi avec ‹ › est retenu par ses cases, plus par son rang
r('const k=_rcrSel[i+":"+et]; if(k!==undefined && c.alts[k]) Object.assign(c,c.alts[k]); });','const k=_rcrSel[i+":"+et], a=k&&c.alts.find(x=>x.frets&&x.frets.join()===k); if(a) Object.assign(c,{partiel:false,seule:false,basse:0},a); });')
r('_rcrSel[i+":"+et]=c.alts.indexOf(c.alts[nk]);','_rcrSel[i+":"+et]=c.alts[nk].frets.join();')
# les mots : la ligne entière à l'octave, ce qui manque, la note grave
i=s.index('  const basses=_cmMelody.filter(n=>n.string<4).length;'); j=s.index('  const box=document.getElementById("cmRcrCartes");',i)
s=s[:i]+"""  const haut=window._arr&&_arr.oct();
  document.getElementById("cmRcrTxt").innerHTML=(haut?`<span style="color:#e0b0ff">Toute ta mélodie sonne une octave plus haut : il faut de la place dessous pour les accords.</span>`:T[_rcrEtape]);
"""+s[j:]
i=s.index('+(c.deplace?`<div class="rcr-note rcr-depl">'); j=s.index(':`<div style="font-size:.72rem;color:var(--text-dim);padding:20px 4px">rien de jouable ici</div>`',i)
s=s[:i]+"""+(c.seule?`<div class="rcr-note">ta note seule : rien de jouable dessous</div>`:_rcrEtape!=="R"&&(c.basse||c.partiel)?`<div class="rcr-note">${[c.basse?"basse : "+c.labels.find(x=>x):"",c.partiel?"sans la "+(c.labels.some(x=>x==="3"||x==="♭3")?"7e":"3ce"):""].filter(Boolean).join(" · ")}</div>`:"")"""+s[j:]
r("se glissent entre la basse et la mélodie. Ce sont elles qui disent majeur, mineur ou dominante.","entre la basse et ta note, juste ce qu'il faut pour dire la couleur.")
r(" : la mélodie en haut, la fondamentale en bas, rien d'autre. Deux notes, et la grille s'entend déjà."," : ta note en haut, la fondamentale en bas, rien d'autre.")
r(" La mélodie tient par-dessus pendant que l'accord bouge."," Ta note tient par-dessus.")
# le cercle de la mélodie n'est plus coupé à droite
r('b=fx.length?Math.min(...fx):1, W=110,H=118,x0=26,dx=(W-36)/5','b=fx.length?Math.min(...fx):1, W=126,H=118,x0=26,dx=17.4')
r('r="10.5" fill="none" stroke="#e8b931"','r="10" fill="none" stroke="#e8b931"')
# étape 2 : ta note chante à sa vraie hauteur, à la guitare, par-dessus l'accord
r('playMidiNotes(choice.midis,"block",_voixEcran("cm","pad")); // accord choisi (contient la note de mélodie)\n}','playMidiNotes(choice.midis,"block",_voixEcran("cm","pad")); // accord choisi (contient la note de mélodie)\n}\n_guitareNette(_cmMelody[i].midi, 0.02, 1.6, NET_NOTE*2.6);   // v1855 : +8 dB, à la hauteur de la nappe (300-3000 Hz)')
r('_padEcran("cm")(_cmMelody[i].midi, null, 1.6); // pas d\'accord → note seule (v1217 : la nappe, comme les accords)','_guitareNette(_cmMelody[i].midi, 0.02, 1.1); // pas d\'accord → note seule, au son du manche (v1855)')
k=s.rindex('</body>'); s=s[:k]+'<script>\n'+open('outils/arranger1855/ar.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1854 · 24/12</div>','>v1855 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
