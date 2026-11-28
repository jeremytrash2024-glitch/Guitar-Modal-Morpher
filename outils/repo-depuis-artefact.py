# Construit index.html (GitHub) à partir de la copie exacte de l'artifact : retire l'enveloppe, remet le manifeste PWA et l'invite d'installation.
import sys
a=open(sys.argv[1],encoding='utf-8').read().split('\n'); L=open(sys.argv[2],encoding='utf-8').read().split('\n')
ib=[i for i,x in enumerate(a) if x.startswith('<script type="application/octet-stream" id="gmmSolfegeB64">')][0]
jb=[i for i,x in enumerate(L) if x.startswith('<script type="application/octet-stream" id="gmmSolfegeB64">')][0]
pwa=[x for x in L[:12] if 'manifest' in x or 'icon-192' in x or 'theme-color' in x]
k=[i for i,x in enumerate(a) if x.startswith('<title>')][0]
R=a[1:k+1]+pwa+a[k+1:ib+1]+L[jb+1:]
open(sys.argv[3],'w',encoding='utf-8').write('\n'.join(R))
