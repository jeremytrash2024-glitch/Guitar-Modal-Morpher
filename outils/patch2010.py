# python3 outils/patch2010.py [base v2009] — v2010 : « Vamp funk en La — le lit de Greg Howe », la basse slap une octave plus bas (Jérémy : « bien mais la basse je pense qu'elle est une octave trop haute. Le rendu donne film comique »). Mêmes notes, même rythme ; La1 et son octave La2 au lieu de La2 et La3.
import sys; sys.path.insert(0,'outils')
from recette import *
DB=float(sys.argv[2]) if len(sys.argv)>2 else 9
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); i=s.index('{id:"fus-howe-vamp-lam"'); k=s.index(']}]}',i)+4; b=s[i:k]
n=[0]
def bas(m):
    def f(x): n[0]+=1; return '[%s,%d,'%(x[1],int(x[2])-12)
    return re.sub(r'\[([\d.]+),(\d+),',f,m[0])
b=re.sub(r'basseLigne:\[\[.*?\]\]',bas,b); b=rep(b,'basseDbSynth:5.2','basseDbSynth:%g'%DB); s=s[:i]+b+s[k:]; print(n[0],'notes descendues')
s=rep(s,'>v2009 · 01/01</div>','>v2010 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s)
