# python3 outils/patch1872.py — l'app s'ouvre sans réseau, avec tous les sons (premortem du 25/12, point 1)
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('>v1871 · 25/12</div>','>v1872 · 25/12</div>')
i=s.rindex('</body>'); s=s[:i]+'<style>.ac-vh{display:flex;align-items:baseline;gap:10px;} .ac-vh small{margin:0 !important;} #horsEtat{font-size:11px;font-weight:600;color:#6fd695;white-space:nowrap;}</style>\n<script>\n'+open('outils/hors1872/hors.js',encoding='utf-8').read()+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
