#!/usr/bin/env python3
"""v1647 — deux adresses sur GitHub Pages (choix de Jérémy, 08/12).

    python3 outils/publier.py essai    # après chaque modification
    python3 outils/publier.py stable   # seulement quand Jérémy dit « passe en stable »

- essai/complet.html est LA version de travail (on la modifie, on la publie sur l'artefact).
- essai/ : essai/index.html + essai/sons/ fabriqués depuis essai/complet.html, badge orange « · ESSAI »,
  manifeste « Morpher essai » (l'icône de Jérémy ouvre l'essai).
- racine : le lien partagé. complet.html (secours hors ligne) + index.html + sons/, copiés depuis l'essai
  au moment du passage en stable, badge bleu normal.
Les réglages (localStorage) sont communs aux deux : même site.
"""
import json, os, shutil, subprocess, sys

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ICI)
quoi = sys.argv[1] if len(sys.argv) > 1 else ''
build = [sys.executable, 'outils/build-sons-separes.py']

if quoi == 'essai':
    if not os.path.exists('essai/complet.html'):
        sys.exit('ERREUR : essai/complet.html absent')
    subprocess.run(build + ['essai/complet.html', 'essai/index.html', 'essai/sons', '--essai'], check=True)
    m = json.load(open('manifest.webmanifest', encoding='utf-8'))
    m['name'] = 'Guitar Modal Morpher — essai'
    m['short_name'] = 'Morpher essai'
    with open('essai/manifest.webmanifest', 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
    for ic in ('icon-192.png', 'icon-512.png'):
        shutil.copyfile(ic, os.path.join('essai', ic))
    shutil.copyfile('outils/hors1872/sw.js', 'essai/sw.js')   # v1872 : ouvrir sans réseau
    print('essai prêt : https://jeremytrash2024-glitch.github.io/Guitar-Modal-Morpher/essai/')
elif quoi == 'stable':
    shutil.copyfile('essai/complet.html', 'complet.html')
    subprocess.run(build + ['complet.html', 'index.html', 'sons'], check=True)
    shutil.copyfile('essai/sw.js', 'sw.js')
    print('stable = essai : https://jeremytrash2024-glitch.github.io/Guitar-Modal-Morpher/')
else:
    sys.exit(__doc__)
