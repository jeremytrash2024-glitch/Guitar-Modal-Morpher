# python3 outils/patch1944.py [base v1943] — v1944 : volumes du dossier Classique (Jérémy : « Ok »). Mesuré (40 % les plus forts, 300-3000 Hz) : les 15 grilles sortaient 8 à 10 dB sous les grilles récentes, et la nylon couvrait la mélodie dans quatre d'entre elles.
# Cible : rythmique, Solo et Phrase vers -20, contrebasse vers -19. Notes, accords, doigtés et sons inchangés. Les claviers n'écoutaient pas rythmeDb : nouveau champ clavierDb, lu seulement par les grilles qui l'ont.
import sys,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'function _rythmeGainClavier(){ return ','function _rythmeGainClavier(){ return ((typeof _activeGrid!=="undefined" && _activeGrid && typeof _activeGrid.clavierDb==="number") ? Math.pow(10,_activeGrid.clavierDb/20) : 1)*')
# id : (rythmique, basse, solo, phrase) ; la contrebasse reçoit basseHarmoniques -10 comme les grilles récentes : audible au téléphone sans gonfler le grave aux écouteurs
V={"cla-folia-corde-si":(11.5,6,9.2,4.1),"cla-bach-prelude-do":(-1.5,7,9.7,4),"cla-pachelbel-voix-descend":(1,5,8.8,4.2),"cla-satie-fa-flotte":(9.7,6,8.7,3.5),"cla-tarrega-lagrima":(-2.2,4,7.5,3.6),
"cla-beethoven-napolitaine":(8.7,8,8.9,4.1),"cla-purcell-ground":(10.2,4,8.1,4.3),"cla-haendel-quintes":(14,8.6,8,3.6),"cla-bach-choral-picarde":(14.2,8,7.6,3.7),"cla-chopin-prelude4":(5,6.5,8.5,3.8),
"cla-bach-toccata":(12.6,9.5,9.5,3.5),"cla-grieg-matin":(4.3,1.6,6.5,5),"cla-grieg-roi":(9.1,4.4,6.9,3.7),"cla-debussy-voiles":(8.8,9,9.2,3.7),"cla-echhong-hongrois":(-2,1.5,5.4,7.3)}
for id,(r,b,so,ph) in V.items():
    i=s.index('{id:"%s"'%id); j=s.index('\nname:',i); h=s[i:j]
    cle="clavierDb" if re.search(r'voix:"(piano|clavecin|orguePlein)"',h) else "rythmeDb"
    for k,v in ((cle,r),("basseDb",b),("soloDb",so),("phraseDb",ph)):
        m=re.search(r'\b'+k+r':(-?[\d.]+)',h)
        if m: h=h[:m.start(1)]+('%g'%round(float(m[1])+v,1))+h[m.end(1):]
        else: h=h.replace('{id:"%s",'%id,'{id:"%s", %s:%g,'%(id,k,v),1)
    if 'basseHarmoniques' not in h: h=h.replace('{id:"%s",'%id,'{id:"%s", basseHarmoniques:-10,'%id,1)
    s=s[:i]+h+s[j:]
i=s.index('{id:"cla-echharm-mineur"'); s=s[:i]+s[i:].replace('basseDb:14, basseHarmoniques:-12','basseDb:10.5, basseHarmoniques:-10',1)   # v1943 : trop de grave aux écouteurs (niveau total -11, les récentes sont vers -14)
s=rep(s,'>v1943 · 28/12</div>','>v1944 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
