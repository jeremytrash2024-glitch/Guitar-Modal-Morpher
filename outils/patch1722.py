import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# bouton du sens, à côté de ▶ Jouer
rep('''                <button class="pill-btn primary" id="arpJouer" type="button" style="flex:1 1 auto;">▶ Jouer</button>
            </div>''','''                <button class="pill-btn primary" id="arpJouer" type="button" style="flex:1 1 auto;">▶ Jouer</button>
                <button class="pill-btn" id="arpSens" type="button" aria-label="Sens de lecture" style="flex:0 0 auto;min-width:86px;">↗↘</button>   <!-- v1722 : sens de lecture -->
            </div>''')
# état + mémoire
rep('''let dep="R", depMode="pose";''','''let sens="ar";   /* v1722 : sens de ▶ Jouer — m (monte), d (descend), ar (monte puis redescend), s1324 (1·3·2·4 qui monte) */
const SENS=["ar","m","d","s1324"], SENS_TXT={m:"↗",d:"↘",ar:"↗↘",s1324:"1·3·2·4"};
let dep="R", depMode="pose";''')
rep('''if(s.depMode==="part") depMode="part"; }catch(e){}''','''if(s.depMode==="part") depMode="part"; if(SENS.includes(s.sens)) sens=s.sens; }catch(e){}''')
rep('''localStorage.setItem("gmmArpOutil",JSON.stringify({note,type,vue,pos,dep,depMode}));''','''localStorage.setItem("gmmArpOutil",JSON.stringify({note,type,vue,pos,dep,depMode,sens}));''')
# la suite jouée
rep('''  let monte=[...vus.values()]; if(depOn()){ const d0=depart(), i=monte.findIndex(n=>n.s===d0); if(i>0) monte=monte.slice(i); }   // v1719 : on part du degré choisi
  const seq=monte.concat(monte.slice(0,-1).reverse());''','''  const tous=[...vus.values()]; let monte=tous; if(depOn()){ const d0=depart(), i=monte.findIndex(n=>n.s===d0); if(i>0) monte=monte.slice(i); }   // v1719 : on part du degré choisi
  let seq;   // v1722 : sens de lecture
  if(sens==="m") seq=monte;
  else if(sens==="d"){ let j=tous.length-1; if(depOn()){ const d0=depart(); for(let k=tous.length-1;k>=0;k--) if(tous[k].s===d0){ j=k; break; } } seq=tous.slice(0,j+1).reverse(); }   // du plus haut dans la position
  else if(sens==="s1324"){ seq=[]; for(let i=0;i+3<monte.length;i++) seq.push(monte[i],monte[i+2],monte[i+1],monte[i+3]); if(!seq.length) seq=monte; }
  else seq=monte.concat(monte.slice(0,-1).reverse());''')
# clic + affichage
rep('''  document.getElementById("arpJouer").addEventListener("click",jouer);''','''  document.getElementById("arpJouer").addEventListener("click",jouer);
  const sensB=document.getElementById("arpSens"); sensB.textContent=SENS_TXT[sens];   // v1722
  sensB.addEventListener("click",()=>{ arreter(); sens=SENS[(SENS.indexOf(sens)+1)%SENS.length]; sensB.textContent=SENS_TXT[sens]; garder(); });''')
rep('>v1721 · 18/12</div>','>v1722 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
