# v1572 — en paysage, vue Gamme : un bouton toujours visible pour passer le manche de gamme à gamme + arpège à arpège (Jérémy : « comme en portrait »)
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
# CSS : visible seulement en vue Gamme (en vue Accords, la place est à « Par 4 »)
rep('body:not(.pv-accords) #ltDispo{display:none !important;}',
    'body:not(.pv-accords) #ltDispo{display:none !important;}\n'
    '#ltArp{left:max(6px, env(safe-area-inset-left, 0px));font-size:.66rem;line-height:1.05;text-align:center;white-space:normal;}   /* v1572 */\n'
    'body.pv-accords #ltArp{display:none !important;}\n'
    '#ltArp.on{background:#f5c518;color:#182234;}')
# le bouton
rep('    mk("ltDispo","Par 4",',
    '    mk("ltArp","Gamme","Manche : gamme, gamme + arpège de l\'accord, ou arpège seul",()=>{ if(typeof _cycleArpMode==="function") _cycleArpMode(); });   // v1572\n'
    '    mk("ltDispo","Par 4",')
# il suit le même état que le bouton du portrait
rep('function _syncArpBtn(){\nconst b=document.getElementById("boardArpBtn"); if(!b) return;',
    'function _syncArpBtn(){\n'
    '{ const l=document.getElementById("ltArp"); if(l){ l.textContent=_fbArpMode===0?"Gamme":_fbArpMode===1?"Gamme + arp.":"Arpège"; l.classList.toggle("on",_fbArpMode>0); l.setAttribute("aria-pressed",_fbArpMode>0?"true":"false"); } }   // v1572 : le bouton du paysage\n'
    'const b=document.getElementById("boardArpBtn"); if(!b) return;')
# place : sous ⏮, les flèches des gammes descendent d'autant
rep('  const ah=Math.max(48, Math.min(96, H-fin-90));   // il reste de la place pour la colonne d\'info en dessous\n'
    '  ["gammePrec","gammeSuiv"].forEach(id=>{ const e=document.getElementById(id); if(!e) return;\n'
    '    if(on){ e.style.top=(fin+2)+"px";',
    '  { const la=document.getElementById("ltArp"); if(la){ la.style.top=on?fin+"px":""; la.style.height=on?bh+"px":""; } }   // v1572 : « Gamme / Arpège » sous ⏮\n'
    '  const fa=fin+bh+g;   // v1572 : les flèches des gammes laissent sa place\n'
    '  const ah=Math.max(48, Math.min(96, H-fa-90));   // il reste de la place pour la colonne d\'info en dessous\n'
    '  ["gammePrec","gammeSuiv"].forEach(id=>{ const e=document.getElementById(id); if(!e) return;\n'
    '    if(on){ e.style.top=(fa+2)+"px";')
rep('  const inf=document.getElementById("gammeInfo"); if(inf) inf.style.top=on?(fin+2+ah+6)+"px":"";',
    '  const inf=document.getElementById("gammeInfo"); if(inf) inf.style.top=on?(fa+2+ah+6)+"px":"";')
# état initial
rep('    mk("ltNext","⏭","Progression suivante (appui long)",()=>{});',
    '    mk("ltNext","⏭","Progression suivante (appui long)",()=>{});\n    setTimeout(()=>{ try{ _syncArpBtn(); _ltLayout(); }catch(e){} },0);   // v1572')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1572.json','w'),ensure_ascii=False); print("ok",len(E))
