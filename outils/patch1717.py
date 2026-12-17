import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:70]}")
    s=s.replace(a,b)
rep('function _arpConstruire(chord){',
 '/* v1717 — les arpèges ★ faits dans l\'outil Arpèges, aussi dans « Qualité » */\n'
 'function _arpQualPerso(){ const LAB={0:"R",1:"b9",2:"9",3:"b3",4:"3",5:"11",6:"#11",7:"5",8:"b13",9:"13",10:"b7",11:"7"}, out={};\n'
 ' try{ (JSON.parse(localStorage.getItem("gmmArpPerso")||"[]")||[]).forEach(pp=>{ if(pp && pp.k && Array.isArray(pp.iv) && pp.iv.length){ const L={}; pp.iv.forEach(x=>{ x=((+x%12)+12)%12; L[x]=LAB[x]; }); L[0]="R"; out[pp.k]={nom:String(pp.nom||"★"), labels:L}; } }); }catch(e){}\n'
 ' return out; }\n'
 'function _arpConstruire(chord){')
rep(''' if(_fbArpQual && _fbArpQual!=="auto" && _ARP_QUAL[_fbArpQual]){   // qualité choisie, sur la fondamentale de l'accord''',
 ''' { const P=/^p\\d/.test(String(_fbArpQual)) ? _arpQualPerso()[_fbArpQual] : null;   // v1717 : un ★ de l'outil Arpèges
   if(P) return {pcs:new Set(Object.keys(P.labels).map(x=>(rc+(+x))%12)), rootPc:rc, labels:P.labels, nom:NN[rc]+P.nom+" sur "+chord.name, centre:_arpCentre(chord)}; }
 if(_fbArpQual && _fbArpQual!=="auto" && _ARP_QUAL[_fbArpQual]){   // qualité choisie, sur la fondamentale de l'accord''')
rep('''      q.value=_fbArpQual; }''',
 '''      { [...q.querySelectorAll("option[data-perso]")].forEach(o=>o.remove()); const P=_arpQualPerso();   // v1717 : les ★ suivent l'outil Arpèges
        Object.keys(P).forEach(k=>{ const o=new Option("Qualité : ★ "+P[k].nom,k); o.dataset.perso="1"; q.appendChild(o); });
        if(/^p\\d/.test(String(_fbArpQual)) && !P[_fbArpQual]){ _fbArpQual="auto"; try{ localStorage.setItem("gmmArpQual","auto"); }catch(x){} } }
      q.value=_fbArpQual; }''')
rep('>v1716 · 17/12</div>','>v1717 · 17/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
