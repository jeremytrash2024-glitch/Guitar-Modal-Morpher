# python3 outils/patch2009.py [base v2008] — v2009 : la basse écrite lue au bon endroit (basseLue, v2008) sur les sept autres grilles touchées, et une liste provisoire « 🎧 À écouter » en tête des styles, dans l'essai seulement (Jérémy : « Je ne la vois pas. Pourquoi ne pas refaire une liste provisoire ? », puis « Les huit »).
# La liste reprend le mécanisme de « Refaites » : retirer un nom de REFAITES pour sortir une grille ; liste vide = plus de dossier.
import sys; sys.path.insert(0,'outils')
from recette import *
L=["fus-howe-vamp-lam","fus-stern-sans-tierce-mi","fk-tierce-qui-mord","fus-carlton-dominante-sombre","fus-mineur-tiroirs-la","fus-mi-mixob6-harmonique","rock-thammarat-soulevement","cin-japon-cinq-gammes"]
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for x in L[1:]: s=rep(s,'{id:"%s",'%x,'{id:"%s", basseLue:true,'%x)
s=rep(s,'const REFAITES="".split(" ");','const REFAITES="%s".split(" ");'%' '.join(L))
a=s.index('versions[id]=f.id!=="metal"&&f.id!=="rock"&&id!=="prog-echhong-ionien-5-2"'); b=s.index('; });',a); s=s[:a]+'versions[id]="v2009 : la basse jouée comme elle est écrite"'+s[b:]
s=rep(s,'{label:"🔁 Refaites", nouveautes:true,','{label:"🎧 À écouter", nouveautes:true,'); s=rep(s,'return [_groupePreferees(), nv, _groupeRefaites(), sh]','return [_groupeRefaites(), _groupePreferees(), nv, sh]')
s=rep(s,'// v1903 — PROVISOIRE : « Refaites », les grilles aux volumes refaits en v1902, à écouter (Jérémy).','// v1903, v2009 — PROVISOIRE : « À écouter », les grilles retouchées que Jérémy doit entendre (essai seulement).')
s=rep(s,'>v2008 · 01/01</div>','>v2009 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
