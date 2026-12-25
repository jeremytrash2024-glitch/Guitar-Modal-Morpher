# python3 outils/patch1875.py — ordinateur : les écrans du téléphone couché, agrandis (choix de Jérémy : B) ; Espace, ← →, Échap
P='essai/complet.html'; s=open(P,encoding='utf-8').read(); L=lambda f:open('outils/ordi1875/'+f,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('  try{ regler(); addEventListener("resize",regler);','  if(window.top!==window) return {vise:vise, regler:function(){}, etat:function(){ return mis; }};\n  try{ regler(); addEventListener("resize",regler);')
a='<title>Guitar Modal Morpher</title>'; i=s.index(a); assert i<6000,i
s=s[:i]+'<script>'+L('cadre.js')+'</script>\n'+s[i:]
r('tes notes et tes réglages ne sont que dans ce téléphone.','tes notes et tes réglages ne sont que dans cet appareil.')
r('>v1874 · 25/12</div>','>v1875 · 25/12</div>')
i=s.rindex('</body>'); s=s[:i]+'<script>\n'+L('clavier.js')+'</script>\n'+s[i:]
open(P,'w',encoding='utf-8').write(s); print('ok')
