#!/usr/bin/env python3
"""Sort la version « sons à part » du Morpher à partir de la version complète.

    python3 outils/build-sons-separes.py [complet.html] [index.html] [sons/]

- complet.html : la version de travail, un seul fichier, sons enregistrés dedans
  (c'est elle qu'on modifie, qu'on publie en artefact et qu'on télécharge pour
  jouer sans réseau).
- index.html   : la version GitHub Pages, légère ; chaque banque de sons
  (window.XXX_ECH_YYY = {...}) part dans sons/XXX_ECH_YYY.js.
  v1646 : les banques ne se chargent plus à l'ouverture. À la place de la 1re
  banque, un petit chargeur pose window._SONS (nom -> adresse) et
  window._sonsCharger(nom) ; l'app demande chaque banque quand une grille en a
  besoin (voir _sonsBanque dans complet.html). Un repère <!--son:NOM--> reste à
  la place de chaque banque, pour l'aller-retour.
- ?v=<empreinte> : change dès que le contenu d'une banque change, pour que le
  navigateur ne garde pas un vieux son en mémoire.

Le script vérifie qu'en remettant chaque banque à sa place on retrouve
exactement complet.html, octet pour octet. Sinon il s'arrête sans rien écrire.
"""
import hashlib
import os
import re
import sys

src = sys.argv[1] if len(sys.argv) > 1 else 'complet.html'
dst = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
dossier = sys.argv[3] if len(sys.argv) > 3 else 'sons'

html = open(src, encoding='utf-8').read()

# Une banque = un <script> sans attribut qui ne contient qu'un commentaire
# facultatif puis window.NOM_ECH_XXX={...};
BANQUE = re.compile(
    r'<script>(\s*(?:/\*(?:(?!\*/|</script>).)*\*/\s*)?window\.([A-Z]+_ECH_[A-Z]+)=\{[^<]*?\};\s*)</script>',
    re.S)

banques = []
morceaux = []
pos = 0
for m in BANQUE.finditer(html):
    corps, nom = m.group(1), m.group(2)
    empreinte = hashlib.sha256(corps.encode('utf-8')).hexdigest()[:10]
    banques.append((nom, corps, empreinte))
    morceaux.append(html[pos:m.start()])
    morceaux.append('<!--son:%s-->' % nom)
    pos = m.end()
morceaux.append(html[pos:])
leger = ''.join(morceaux)

# Le chargeur, posé juste avant le repère de la 1re banque (avant tout le code de l'app).
import json
adresses = {nom: '%s/%s.js?v=%s' % (dossier, nom, empreinte) for nom, corps, empreinte in banques}
CHARGEUR = ('<script>/* v1646 — sons à la demande, fabriqué par outils/build-sons-separes.py */\n'
    'window._SONS=' + json.dumps(adresses, separators=(',', ':')) + ';\n'
    'window._sonsCharger=(function(){ var vol={}; return function(nom){\n'
    '  if(window[nom]) return Promise.resolve(true); var url=window._SONS[nom]; if(!url) return Promise.resolve(false); if(vol[nom]) return vol[nom];\n'
    '  return vol[nom]=new Promise(function(res){ var s=document.createElement("script"); s.src=url; s.async=true;\n'
    '    s.onload=function(){ delete vol[nom]; res(!!window[nom]); };\n'
    '    s.onerror=function(){ delete vol[nom]; s.remove(); res(false); };   // réseau coupé : le synthé joue, on pourra redemander\n'
    '    document.head.appendChild(s); }); }; })();\n'
    '</script>')
premier = '<!--son:%s-->' % banques[0][0] if banques else None
if premier:
    leger = leger.replace(premier, CHARGEUR + premier, 1)

noms = [b[0] for b in banques]
if not banques:
    sys.exit('ERREUR : aucune banque de sons trouvée dans ' + src)
if len(set(noms)) != len(noms):
    sys.exit('ERREUR : banque en double : ' + ', '.join(noms))

# Aller-retour : on remet chaque banque à sa place, on doit retrouver la source.
retour = leger.replace(CHARGEUR, '', 1)
for nom, corps, empreinte in banques:
    balise = '<!--son:%s-->' % nom
    if retour.count(balise) != 1:
        sys.exit('ERREUR : balise introuvable ou en double pour ' + nom)
    retour = retour.replace(balise, '<script>' + corps + '</script>')
if retour != html:
    sys.exit('ERREUR : l\'aller-retour ne redonne pas ' + src + ' ; rien n\'est écrit')

os.makedirs(dossier, exist_ok=True)
attendus = set()
for nom, corps, empreinte in banques:
    chemin = os.path.join(dossier, nom + '.js')
    attendus.add(nom + '.js')
    with open(chemin, 'w', encoding='utf-8', newline='') as f:
        f.write(corps)
# Une banque retirée de l'app ne doit pas rester dans sons/.
for f in os.listdir(dossier):
    if f.endswith('.js') and f not in attendus:
        os.remove(os.path.join(dossier, f))
        print('retiré :', f)
with open(dst, 'w', encoding='utf-8', newline='') as f:
    f.write(leger)

ko = lambda n: '%d Ko' % round(n / 1024)
print('%s : %s' % (src, ko(len(html.encode('utf-8')))))
print('%s : %s' % (dst, ko(len(leger.encode('utf-8')))))
for nom, corps, empreinte in banques:
    print('  %s/%s.js  %s  v=%s' % (dossier, nom, ko(len(corps.encode('utf-8'))), empreinte))
print('OK — %d banques, aller-retour identique' % len(banques))
