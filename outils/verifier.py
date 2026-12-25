#!/usr/bin/env python3
"""Vérification de début de séance (premortem, point 4 : ne jamais repartir d'un mauvais fichier).

    python3 outils/verifier.py

Ne modifie rien. Affiche :
- le badge de chaque version (essai/complet.html = version de travail, complet.html = stable) ;
- si index.html et essai/index.html sont bien fabriqués à partir de leur complet.html
  (on refabrique dans un dossier temporaire et on compare octet pour octet) ;
- si la stable est en retard sur l'essai ;
- l'état git (fichiers modifiés, dernier commit, avance ou retard sur GitHub).
Sortie « TOUT EST COHÉRENT » ou la liste des problèmes.
"""
import filecmp
import os
import re
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ICI)
pb = []


def badge(f):
    if not os.path.exists(f):
        pb.append(f + ' absent')
        return None
    s = open(f, encoding='utf-8').read(400000)
    m = re.search(r'id="versionBadge"[^>]*>([^<]*)<', s)
    return m.group(1).strip() if m else None


def numero(b):
    m = re.search(r'v(\d+)', b or '')
    return int(m.group(1)) if m else None


print('Versions')
B = {}
for f in ('essai/complet.html', 'essai/index.html', 'complet.html', 'index.html'):
    B[f] = badge(f)
    print('  %-20s %s' % (f, B[f]))

if numero(B['essai/complet.html']) != numero(B['essai/index.html']):
    pb.append('essai/index.html n\'a pas été refabriqué : lancer python3 outils/publier.py essai')
if numero(B['complet.html']) != numero(B['index.html']):
    pb.append('index.html (stable) n\'a pas été refabriqué depuis complet.html')
ne, ns = numero(B['essai/complet.html']), numero(B['complet.html'])
if ne and ns and ne < ns:
    pb.append('la stable (v%d) est plus récente que l\'essai (v%d) : on ne travaille jamais sur la stable' % (ns, ne))

# Les pages fabriquées correspondent-elles exactement à leur source ?
print('Pages fabriquées')
for src, dst, sons, opt in (('essai/complet.html', 'essai/index.html', 'essai/sons', ['--essai']),
                            ('complet.html', 'index.html', 'sons', [])):
    with tempfile.TemporaryDirectory() as t:
        out = os.path.join(t, os.path.dirname(dst) or '.')
        os.makedirs(out, exist_ok=True)
        r = subprocess.run([sys.executable, 'outils/build-sons-separes.py', src,
                            os.path.join(t, dst), os.path.join(t, sons)] + opt,
                           capture_output=True, text=True)
        if r.returncode:
            pb.append('fabrication impossible pour ' + src + ' : ' + (r.stderr or r.stdout).strip()[-200:])
            continue
        ok = filecmp.cmp(os.path.join(t, dst), dst, shallow=False)
        d = filecmp.dircmp(os.path.join(t, sons), sons)
        ok = ok and not d.left_only and not d.right_only and not d.diff_files
        print('  %-20s %s' % (dst, 'identique à sa source' if ok else 'DIFFÉRENT'))
        if not ok:
            pb.append(dst + ' ou ' + sons + '/ ne correspond pas à ' + src)

if not os.path.exists('essai/sw.js') or not filecmp.cmp('outils/hors1872/sw.js', 'essai/sw.js', shallow=False):
    pb.append('essai/sw.js (sans réseau) ne correspond pas à outils/hors1872/sw.js : lancer python3 outils/publier.py essai')
if 'gmm-sons:' in open('index.html', encoding='utf-8').read() and not os.path.exists('sw.js'):
    pb.append('sw.js manque à la racine : la stable ne s\'ouvrira pas sans réseau')

if ne and ns and ne > ns:
    print('Essai en avance sur la stable : v%d contre v%d (normal tant que Jérémy n\'a pas dit « passe en stable »)' % (ne, ns))

print('Git')
g = lambda *a: subprocess.run(['git'] + list(a), capture_output=True, text=True).stdout.strip()
modifs = g('status', '--short')
print('  dernier commit :', g('log', '--oneline', '-1'))
if modifs:
    print('  fichiers modifiés non enregistrés :\n    ' + modifs.replace('\n', '\n    '))
subprocess.run(['git', 'fetch', '-q', 'origin', 'Guitar'], capture_output=True)
av = g('rev-list', '--left-right', '--count', 'HEAD...origin/Guitar')
if av:
    a, r = av.split()
    print('  par rapport à GitHub : %s commit(s) d\'avance, %s de retard' % (a, r))
    if r != '0':
        pb.append('le dépôt local est en retard sur GitHub : git pull origin Guitar avant de toucher à quoi que ce soit')

print()
print('TOUT EST COHÉRENT' if not pb else 'PROBLÈMES :\n- ' + '\n- '.join(pb))
sys.exit(1 if pb else 0)
