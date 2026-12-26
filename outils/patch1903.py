# python3 outils/patch1903.py [base v1902] — v1903 : dossier provisoire « Refaites » (demande de Jérémy) : les 36 grilles Rock, Prog et Metal dont les volumes ont été refaits en v1902, juste après les Nouveautés. Elles restent aussi dans leur style.
# Pour en sortir une : retirer son nom de REFAITES. Liste vide : le dossier disparaît.
import sys; sys.path.insert(0,'outils')
from recette import *
R='''rock-un-doigt-re rock-timmons-lumiere-la rock-cinq-boites-la rock-tierce-hesite-la rock-sans-quinte-la rock-trois-boites-la rock-timmons-triade-glisse rock-timmons-mi-pedale rock-carlton-ii-v-devie rock-loureiro-tierce-qui-bouge rock-thammarat-soulevement rock-thammarat-dernier-refrain rock-fadiese-en-haut rock-echhong-double-harm rock-re-ombre rock-re-soleil prog-echhong-ionien-5-2
metal-grieg-roi metal-malmsteen-sensible metal-malmsteen-bach metal-haendel-ballade metal-megadeth-mi metal-megadeth-kiko metal-becker-sweep metal-becker-si-reste metal-croche-volee metal-heavy-phrygien metal-black-blast metal-djent-poly metal-djent-locrien metal-echelle-phrygien metal-echelle-locrien metal-echmel-dorien-b2 metal-echmel-locrien-2 metal-echharm-phrygien-dom metal-echhmaj-phrygien-b4'''.split()
assert len(set(R))==36
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'function _groupeNouveautes(){','''// v1903 — PROVISOIRE : « Refaites », les grilles aux volumes refaits en v1902, à écouter (Jérémy). Retirer un nom pour sortir une grille ; liste vide = plus de dossier.
const REFAITES="%s".split(" ");
function _groupeRefaites(){
const famDe={}, versions={}, grids=[];
REFAITES.forEach(id=>{ const f=STYLE_FAMILIES.find(x=>(x.grids||[]).some(g=>g.id===id)); if(!f||famDe[id]) return; grids.push(f.grids.find(g=>g.id===id)); famDe[id]=f; versions[id]="v1902 : Solo plus fort"; });
return grids.length ? {label:"🔁 Refaites", nouveautes:true, id:null, groove:null, grids, famDe, versions} : null;
}
function _groupeNouveautes(){'''%' '.join(R))
s=rep(s,'return [nv, sh].filter(Boolean).concat(base);','return [nv, _groupeRefaites(), sh].filter(Boolean).concat(base);')
s=rep(s,'>v1902 · 26/12</div>','>v1903 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
