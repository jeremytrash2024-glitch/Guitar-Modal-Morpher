import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:70]}")
    s=s.replace(a,b)
rep('''<button class="pill-btn" id="boardDepuisBtn" type="button" title="Arpèges superposés (Jack Gardiner) : l'arpège bâti sur la 3, la 5 ou la 7 de l'accord fait sonner 9, 11, 13" style="display:none">Arpège depuis : R</button>''',
 '''<select class="pill-btn" id="boardDepuisBtn" title="Arpèges superposés (Jack Gardiner) : l'arpège bâti sur la 3, la 5, la 6 ou la 7 de l'accord fait sonner 9, 11, 13" style="display:none"></select>''')
rep('if(![0,2,4,6].includes(_fbArpDepuis)) _fbArpDepuis=0;','if(![0,2,4,5,6].includes(_fbArpDepuis)) _fbArpDepuis=0;   /* v1718 : 5 = depuis la 6 */')
rep('deg={2:"3",4:"5",6:"7"}[_fbArpDepuis];','deg={2:"3",4:"5",5:"6",6:"7"}[_fbArpDepuis];')
rep('const d0=[0,2,4,6].includes(_fbArpDepuis)?_fbArpDepuis:0,','const d0=[0,2,4,5,6].includes(_fbArpDepuis)?_fbArpDepuis:0,')
rep('" depuis la "+({2:"3",4:"5",6:"7"}[d0])','" depuis la "+({2:"3",4:"5",5:"6",6:"7"}[d0])')
rep('''d.style.display=_fbArpMode>0?"":"none"; d.textContent="Arpège depuis : "+({0:"R",2:"3",4:"5",6:"7"}[_fbArpDepuis]); d.setAttribute("aria-pressed",_fbArpDepuis>0?"true":"false");''',
 '''d.style.display=_fbArpMode>0?"":"none";   /* v1718 : un menu R 3 5 6 7 */
  if(!d.options.length) [[0,"R"],[2,"3"],[4,"5"],[5,"6"],[6,"7"]].forEach(([v,t])=>d.appendChild(new Option("Arpège depuis : "+t,String(v))));
  d.value=String(_fbArpDepuis); d.setAttribute("aria-pressed",_fbArpDepuis>0?"true":"false");''')
rep('''d.addEventListener("click",()=>{ _fbArpDepuis=({0:2,2:4,4:6,6:0})[_fbArpDepuis];''',
 '''d.addEventListener("change",()=>{ _fbArpDepuis=+d.value||0; if(![0,2,4,5,6].includes(_fbArpDepuis)) _fbArpDepuis=0;''')
rep('>v1717 · 17/12</div>','>v1718 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
