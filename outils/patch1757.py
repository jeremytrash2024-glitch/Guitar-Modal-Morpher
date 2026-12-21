import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1757 — Étude modale (Jérémy : « Animer le passage et Arpège qui glisse sont muets »). Mesuré : l'arpège jouait La2-Sol#3
# en onde triangle (110-208 Hz, rien au haut-parleur d'un téléphone) ; Animer ne jouait aucun son.
# Choix : l'arpège 2 octaves plus haut au son de guitare du Solo (La4-Sol#5), la nappe qui glisse dessous une octave plus haut ;
# Animer fait entendre la note qui glisse sur la nappe du mode (la note de départ tenue, celle d'arrivée quand le manche bascule).
rep('>v1756 · 21/12</div>','>v1757 · 21/12</div>')
rep('''function arpPluck(freq){
initAudio();''','''function arpPluck(freq){
initAudio();
if(typeof playSoloTouche==="function" && freq>0){ playSoloTouche(Math.round(69+12*Math.log2(freq/440))+24, audioCtx.currentTime, 0.9, 0.95); return; }   // v1757 : 2 octaves plus haut, guitare du Solo''')
rep('''v.osc.frequency.setTargetAtTime(pairFreq(pair,p), now, 0.04);''','''v.osc.frequency.setTargetAtTime(pairFreq(pair,p)*2, now, 0.04);   // v1757 : une octave plus haut (sous l'arpège, audible au téléphone)''')
rep('''function animerPassage(){
 if(_anim){ cancelAnimationFrame(_anim); _anim=null; }
 const st=appState.chainStep, depart=appState.morphProgress, but=depart>=50?0:100;
 const t0=performance.now(), duree=1600;''','''function animerPassage(){
 if(_anim){ cancelAnimationFrame(_anim); _anim=null; }
 const st=appState.chainStep, depart=appState.morphProgress, but=depart>=50?0:100;
 const t0=performance.now(), duree=1600;
 try{ _animSon(st, but===100); }catch(e){}   // v1757''')
rep('''/* ── construction ── */
function bouton(''','''// v1757 — le son d'« Animer le passage » : sur la nappe de l'accompagnement (accord de chaque mode), la note de départ tenue,
// puis celle d'arrivée au moment où le manche bascule (à mi-chemin). Dans l'autre sens, le retour.
function _animSon(st, aller){
 initAudio(); const c=appState.chain, A=aller?c[st]:c[st+1], B=aller?c[st+1]:c[st]; if(!A || !B) return;
 const now=audioCtx.currentTime+0.05, mi=0.8, fin=1.5, P=_ebPlan(c), PA=P[aller?st:st+1], PB=P[aller?st+1:st];
 const nid=_ebNappeId(), nappe=(acc,t,d)=>_ebVoixNappe(acc).forEach((m,i)=>{ if(nid) playNappeEchNote(nid, m, t+i*0.004, d, 0.8*_ebGain("nappe")); else playPadNote(m, t+i*0.004, d); });
 nappe(PA.A, now, mi+0.1); nappe(PB.A, now+mi, fin);
 const {paires}=_ebPaires(A,B), pr=paires.find(x=>x[0]!==null && x[1]!==null) || paires[0];
 if(!pr) return;
 const x=pr[0]!==null?pr[0]:pr[1], y=pr[1]!==null?pr[1]:pr[0];
 let mx=60+((x-60)%12+12)%12; if(mx<64) mx+=12; let my=mx+(((y-x)%12+12)%12); if(my-mx>6) my-=12;
 playSoloTouche(mx, now, mi+0.05, 1); playSoloTouche(my, now+mi, fin, 1);
}
/* ── construction ── */
function bouton(''')
open(p,'w',encoding='utf-8').write(s); print("ok")
