// Maquette de l'accueil (pas l'app) : appliquée sur la vraie page par Playwright. window._maq("A") = liste, ("B") = tuiles.
window._maq=function(v){
  const C={homeMagic:"Un mode et ses 7 accords",homeKoto:"13 cordes à pincer",homeStudy:"Passer d'un mode à l'autre",homeModalColor:"La gamme reste, les accords changent",homeEmotions:"Pourquoi ça sonne triste ou clair",homePentaMap:"Quelle penta sur quel accord",homePaires:"Un mode sur 3 cordes",homeTete:"La gamme au-dessus d'un accord",homeRafales:"La vitesse, par petits morceaux",homeSolfege:"Lire la musique",homeFinders:"À partir de tes notes",homeChordFinder:"À partir de tes doigts",homeChordMelody:"Des accords sous ta mélodie",homeVoiceLeading:"Une voix descend dans l'accord"};
  const st=document.createElement("style"); st.textContent=`
  body.home-open{background:#000!important;}
  #homeScreen{padding:2px 2px 24px!important;margin-top:-6px!important;gap:0!important;background:#000!important;border:0!important;align-items:stretch!important;text-align:left!important;min-height:0!important;justify-content:flex-start!important;}
  #homeScreen .home-title,#homeScreen>.home-sub{display:none!important;}
  .mq-h{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;font-size:19px;font-weight:600;color:#fff;}
  .mq-h i{font-style:normal;width:40px;height:40px;border-radius:12px;background:#1b1f2a;display:flex;align-items:center;justify-content:center;font-size:18px;color:#c9cedb;}
  .mq-r,.mq-s{display:flex;align-items:center;gap:12px;border-radius:14px;padding:0 14px;height:60px;margin-bottom:8px;}
  .mq-r{background:#234a9c;border:1.5px solid #3f78e8;} .mq-s{background:#12151d;border:1px solid #2a3040;}
  .mq-r b,.mq-s b{display:block;font-size:17px;font-weight:600;color:#fff;} .mq-r small,.mq-s small{display:block;font-size:13px;color:#c5d3f5;margin-top:1px;} .mq-s small{color:#9aa2b5;}
  .mq-r u,.mq-s u{text-decoration:none;font-size:24px;width:30px;text-align:center;color:#fff;}
  .home-cards{max-width:none!important;gap:0!important;display:grid!important;}
  .home-groupe{grid-column:1/-1;margin:10px 2px 6px!important;font-size:13px!important;letter-spacing:0!important;text-transform:none!important;color:#8d95a8!important;opacity:1!important;text-align:left!important;}
  .home-groupe:first-child{display:none!important;} .home-card{font-family:inherit!important;display:flex!important;align-items:center;gap:10px;margin:0!important;padding:0 10px!important;border-radius:12px!important;background:#12151d!important;border:1px solid #2a3040!important;text-align:left!important;}
  .home-card .hc-emoji{font-size:22px!important;margin:0!important;width:28px;flex:none;text-align:center;}
  .home-card .hc-title{font-size:15px!important;margin:0!important;line-height:1.15;font-weight:600!important;color:#fff;}
  .home-card .hc-desc{display:none!important;}
  #homeStyle{display:none!important;}
  .A .home-cards{grid-template-columns:1fr;} .A .home-card{height:52px;border-radius:0!important;background:none!important;border:0!important;border-bottom:1px solid #20242f!important;padding:0 4px!important;}
  .A .mq-t{flex:1;min-width:0;} .A .mq-t small{display:block;font-size:13px;color:#9aa2b5;margin-top:2px;}
  .B .home-cards{grid-template-columns:1fr 1fr;gap:8px!important;} .B .home-groupe{margin:4px 2px -3px!important;} .B .home-card{height:50px;}
  .home-credits{margin-top:28px!important;}`; document.head.appendChild(st);
  const H=document.getElementById("homeScreen"); H.classList.add(v);
  const t=document.createElement("div"); t.innerHTML='<div class="mq-h"><span>Guitar Modal Morpher</span><i>?</i></div><div class="mq-r"><u>▶</u><span><b>Reprendre</b><small>La lumière qui baisse</small></span></div><div class="mq-s"><u>🎸</u><span><b>Jouer sur un style</b><small>Choisir une grille et improviser</small></span></div>'; H.prepend(t);
  document.querySelectorAll("#homeCards .home-card").forEach(c=>{ const T=c.querySelector(".hc-title"); if(v==="A"){ const w=document.createElement("span"); w.className="mq-t"; T.before(w); w.appendChild(T); const s=document.createElement("small"); s.textContent=C[c.id]||""; w.appendChild(s); } });
};
