# python3 outils/patch1858.py [base v1857] — Ma mélodie : une flèche dit si la note monte ou descend (oui de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r('if(i===courant&&joue()) b.classList.add("joue"); l.append(b); });','if(i===courant&&joue()) b.classList.add("joue"); if(!rev()&&i){ const d=o.midi-_cmMelody[i-1].midi; b.dataset.fl=d>0?"↗":d<0?"↘":"="; if(Math.abs(d)>4) b.dataset.saut="1"; b.setAttribute("aria-label",b.getAttribute("aria-label")+(d>0?", monte":d<0?", descend":", même note")+(Math.abs(d)>4?" d\'un saut":"")); } l.append(b); });   // v1858')
r('#mhListe small{font-size:min(11.5px','#mhPanel #mhListe button{position:relative;} #mhListe button[data-fl]::before{content:attr(data-fl) "\\FE0E";position:absolute;left:5px;top:3px;font-size:14px;font-weight:700;line-height:1;color:#8fb0ff;} #mhListe button[data-saut]::before{color:#ff9f43;font-size:16px;} #mhListe small{font-size:min(11.5px')
r('>v1857 · 24/12</div>','>v1858 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
