# python3 outils/patch1874.py — tablette : les écrans du téléphone, en grand (premortem du 25/12, point 3)
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
m='<meta name="viewport" content="width=device-width, initial-scale=1.0">'; i=s.index(m); assert i<3000,i
s=s[:i+len(m)]+'\n<script>'+open('outils/tab1874/tb.js',encoding='utf-8').read()+'</script>'+s[i+len(m):]
r('>v1873 · 25/12</div>','>v1874 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
