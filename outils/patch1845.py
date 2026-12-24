# python3 outils/patch1845.py [base v1844] — demandes de Jérémy : 4 sens de jeu, arpèges moins rapides, sons moins forts, ← vers l'écran d'avant
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# 1. sons moins forts : −11 dB
r('const NET_NOTE=6, NET_ACCORD=3.6;   // force d\'une note seule, d\'une note d\'accord (mesuré : tout entre −22 et −26 dB)','const NET_NOTE=1.7, NET_ACCORD=1.02;   // force d\'une note seule, d\'une note d\'accord ; v1845 : −11 dB (Jérémy, aux écouteurs : « sons trop forts »)')
r('const DB={pad:-12.5,guitarA:12,nylon:7,kit:-8,guitar:10,piano:1.5,rhodes:.5,wurli:-4.5,synthpad:1.5,poly:8}','const DB={pad:-23.5,guitarA:1,nylon:-4,kit:-19,guitar:0,piano:-9.5,rhodes:-10.5,wurli:-15.5,synthpad:-9.5,poly:-3}')
# 2. Rafales : quatre sens, arpèges en croches, même guitare que l'outil Arpèges
r('return {tierce:at(2), quinte:at(4), septieme:at(6)};\n}','return {tierce:at(2), quinte:at(4), septieme:at(6)};\n}\n/* v1845 — le sens : m monte · d descend · md aller-retour (n notes, puis retour à la première) · s1324 (1 3 2 4 3 5…). RF.sens (±1) reste pour les grilles */\nconst SENS=["m","d","md","s1324"], SENS_NOM={m:"↗ Monte",d:"↘ Descend",md:"↗↘ Aller-retour",s1324:"1·3·2·4"};\nconst jeuDe=o=>o.sens<0 ? "d" : (o.jeu==="md"||o.jeu==="s1324") ? o.jeu : "m", estArp=o=>o.matiere==="triade"||o.matiere==="7e";')
r(' const B=bloc(o), n=PALIERS[o.palier-1]||3;\n',' const B=bloc(o), n=PALIERS[o.palier-1]||3, j=jeuDe(o);\n if(j==="md"){ const h=B.slice(0,Math.min(n,B.length)); return h.concat(h.slice(0,-1).reverse()); }\n if(j==="s1324") return Array.from({length:n+1},(_,k)=>B[k%2 ? (k-1)/2+2 : k/2]);\n')
r('const R=rafale(o), b=60/o.tempo, dx=b/4, n=R.length-1;','const R=rafale(o), b=60/o.tempo, pt=estArp(o)?0.5:0.25, dx=b*pt, n=R.length-1, bar=4*Math.ceil((n*pt+1)/4);   // v1845 : l\'arpège en croches (« trop rapides ») ; la mesure s\'allonge si la montée-descente ne tient pas')
r('d:Math.max(dx, 4*b-n*dx)*0.92','d:Math.max(dx, bar*b-n*dx)*0.92')
r('for(let k=0;k<8;k++) clics.push({t:k*b, accent:k===0});\n return {notes, clics, cycle:8*b};','for(let k=0;k<bar+4;k++) clics.push({t:k*b, accent:k%4===0&&k<bar});\n return {notes, clics, cycle:(bar+4)*b, bar};')
r('accent?0.10:0.05,t+0.002','accent?0.05:0.025,t+0.002')
r('C.notes.forEach(x=>{ try{ playSoloTouche(x.midi, t0+x.t, x.d, x.arrivee?1:0.9); }catch(e){}','C.notes.forEach(x=>{ try{ _guitareNette(x.midi, 0.08+x.t, x.arrivee?Math.min(x.d,1.6):x.d*0.95); }catch(e){}   /* v1845 : la guitare de l\'outil Arpèges */')
r('(0.08+4*60/RF.tempo)*1000));','(0.08+C.bar*60/RF.tempo)*1000));')
r('$("rfSens").textContent=RF.sens>0?"↗ Elle monte":"↘ Elle descend";','$("rfSens").textContent=SENS_NOM[jeuDe(RF)]; $("rfSens").setAttribute("aria-label","Sens : "+SENS_NOM[jeuDe(RF)]);')
r('$("rfSens").addEventListener("click",()=>{ RF.sens=-RF.sens; sauver(); rendre(); });','$("rfSens").addEventListener("click",()=>{ const j=SENS[(SENS.indexOf(jeuDe(RF))+1)%4]; RF.jeu=j; RF.sens=j==="d"?-1:1; if(jeu) arreter(); sauver(); rendre(); });')
r('Les notes rapides sont des double-croches ; la note','Les notes rapides sont des double-croches, des croches en arpège ; la note')
# 3. Arpège et gammes : le sens aussi, et plus lent
r('eco=E("button","pgEcoute","pg-b","▶ Écouter"),','eco=E("button","pgEcoute","pg-b","▶ Écouter"), sensB=E("button","pgSens","pg-b"),')
r('S=L.slice(de,a+1); return S.filter((x,i)=>!i||x[0]!==S[i-1][0]); }','S=L.slice(de,a+1), U=S.filter((x,i)=>!i||x[0]!==S[i-1][0]);\n    if(sens==="d") return U.reverse(); if(sens==="md") return U.concat(U.slice(0,-1).reverse()); if(sens==="s1324"&&U.length>3) return Array.from({length:2*(U.length-2)},(_,k)=>U[k%2?(k-1)/2+2:k/2]); return U; }   // v1845')
r('let q="maj7", fam="major", idx=0, vue="arpege", pi=0,','const SENS=["m","d","md","s1324"], SENS_T={m:"↗",d:"↘",md:"↗↘",s1324:"1324"}, SENS_N={m:"monte",d:"descend",md:"aller-retour",s1324:"1 3 2 4"}; let sens="m"; try{ const v=localStorage.getItem("gmmPgSens"); if(SENS.includes(v)) sens=v; }catch(e){}\n  let q="maj7", fam="major", idx=0, vue="arpege", pi=0,')
r('const pas=vue==="arpege"?.34:vue==="penta"?.27:.23,','const pas=vue==="arpege"?.5:vue==="penta"?.4:.33,')
r('oct=S[0][0]<50?12:0;','oct=Math.min(...S.map(x=>x[0]))<50?12:0;')
r('eco.addEventListener("click",ecouter);','const sensP=()=>{ sensB.textContent=SENS_T[sens]; sensB.setAttribute("aria-label","Sens : "+SENS_N[sens]); }; sensP(); sensB.addEventListener("click",()=>{ stop(); sens=SENS[(SENS.indexOf(sens)+1)%4]; try{ localStorage.setItem("gmmPgSens",sens); }catch(e){} sensP(); }); eco.before(jeuL); jeuL.append(eco,sensB);\n  eco.addEventListener("click",ecouter);')
r('diag=E("div","pgDiag"),','diag=E("div","pgDiag"), jeuL=E("div","pgJeu"),')
r('if(pos.parentNode!==tete) tete.append(pos,eco); } else if(pos.parentNode===tete) zone.after(pos,eco); }','if(pos.parentNode!==tete) tete.append(pos,jeuL); } else if(pos.parentNode===tete) zone.after(pos,jeuL); }')
r('#pentaMapPanel.regl>:is(#pgManche,#pgPos,#pgEcoute,#pgEtude){display:none;}','#pentaMapPanel.regl>:is(#pgManche,#pgPos,#pgJeu,#pgEtude){display:none;} #pgJeu{display:grid;grid-template-columns:minmax(0,1fr) 84px;gap:7px;} #pentaMapPanel #pgSens{height:48px;font-size:17px;}')
r('#pentaMapPanel #pgTete #pgEcoute{flex:0 0 121px;height:36px;font-size:15px;}','#pentaMapPanel #pgTete #pgJeu{flex:0 0 164px;grid-template-columns:minmax(0,1fr) 46px;gap:6px;} #pentaMapPanel #pgTete #pgEcoute{height:36px;font-size:15px;} #pentaMapPanel #pgTete #pgSens{height:36px;font-size:14px;}')
r('#pentaMapPanel.regl #pgTete #pgEcoute{display:block;}','#pentaMapPanel.regl #pgTete #pgJeu{display:grid;}')
r('#pgTete #pgPos{flex:0 0 214px;grid-template-columns:38px minmax(0,1fr) 38px;gap:5px;','#pgTete #pgPos{flex:0 0 186px;grid-template-columns:36px minmax(0,1fr) 36px;gap:3px;white-space:nowrap;')
r('return {etat:()=>({q,fam,idx,vue,pi,','return {rouvrir:()=>{ $("homeCards").classList.add("hidden"); P.classList.remove("hidden"); renderPentaMap(); }, etat:()=>({q,fam,idx,vue,pi,sens,')
# 4. ← : l'écran d'avant
r('document.getElementById("appBackBtn").addEventListener("click",showHome);','document.getElementById("appBackBtn").addEventListener("click",()=>window._retour ? _retour() : showHome());   // v1845')
r('id="appBackBtn" aria-label="Retour à l\'accueil"','id="appBackBtn" aria-label="Retour"')
k=s.rindex('</body>'); s=s[:k]+'<script>\n'+open('outils/retour1845/re.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1844 · 24/12</div>','>v1845 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
