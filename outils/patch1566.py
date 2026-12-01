# v1566 — la pédale Drive ne fait plus chuter la guitare sur les grilles qui montent rythmeDb / soloDb
# Cause mesurée : le gain de la grille (rythmeDb, soloDb) entre AVANT la saturation, qui l'écrase ; le niveau de sortie du drive restait celui d'une grille à 0 dB
# (« Un arpège, six accords » : rythmique −21,1 → −35,6 dB, Solo −23,1 → −39,5). Correctif : le gain de la grille est retiré avant l'ampli et rendu après.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    assert t.count(o)==1,(o[:60],t.count(o)); E.append({'old_text':o,'new_text':n}); return t.replace(o,n)
t=rep('  P.dPre.gain.value=d.pre; P.dPost.gain.value=Math.pow(10,post/20);\n',
      '  const gDb=_driveGainGrilleDb(P.src);   /* v1566 : le gain de la grille passe après l\'ampli (sinon la saturation l\'écrase) */\n'
      '  P.dPre.gain.value=d.pre*Math.pow(10,-gDb/20); P.dPost.gain.value=Math.pow(10,(post+gDb)/20);\n')
t=rep('function _planchesAppliquer(){',
      'function _driveGainGrilleDb(src){ try{ if(src==="rythme") return _rythmeDbGrille||0; const g=(typeof _activeGrid!=="undefined")?_activeGrid:null; return ((g && typeof g.soloDb==="number") ? g.soloDb : 0)+(_soloTon()==="acoustic" ? SOLO_FOLK_DB : 0); }catch(e){ return 0; } }   // v1566 : soloDb et le +3 dB du Solo en folk\n'
      'function _planchesAppliquer(){')
o='_rythmeDbGrille=(typeof gr.rythmeDb==="number")?gr.rythmeDb:(RYTHME_DB_FAMILLE[(STYLE_FAMILIES.find(f=>!f.nouveautes && (f.grids||[]).indexOf(gr)>=0)||{}).id]||0);'
t=rep(o, o+' try{ _planchesAppliquer(); }catch(e){}   /* v1566 : le drive suit le gain de la nouvelle grille */')
t=rep('soloA:[null,-29.6,-33,-34.4,-35.1]', 'soloA:[null,-27.6,-31,-32.4,-33.1]')   # v1566 : +2 dB, mesuré : le Solo folk perdait 1,4 (Fusion) à 4 dB (Jazz, arpèges) en passant dans le drive
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1566.json','w'),ensure_ascii=False); print("ok",len(E))
