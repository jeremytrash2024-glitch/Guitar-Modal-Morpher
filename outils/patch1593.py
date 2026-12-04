# v1593 — « Tout en français » (Jérémy, 04/12) : noms de notes et d'accords partout, mots anglais de l'interface traduits,
# en gardant Drone, Magic, Koto (noms propres ; « les Français disent drone aussi »).
# Méthode : un traducteur d'AFFICHAGE qui passe sur les nœuds de texte (MutationObserver) — les données (noms d'accords dans
# les grilles, gammes, réglages) ne changent pas, donc rien ne casse dans le moteur.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
VERSION=sys.argv[3]
js=r'''<script>/* v1593 — TOUT EN FRANÇAIS à l'affichage (Jérémy). Les données restent en lettres anglaises : seul le texte montré change.
   1) noms de notes et d'accords (E → Mi, Am7 → La m7, C#m7b5 → Do# m7♭5, G6/9/E → Sol 6/9/Mi) ;
   2) mots anglais de l'interface (Play, Loop, Backing, Pad, Scale Finder…) ; Drone, Magic, Koto, Taiko, Sax, Quiz, Groove restent. */
(function(){
const FR={C:"Do",D:"Ré",E:"Mi",F:"Fa",G:"Sol",A:"La",B:"Si"};
const note=(l,a)=>FR[l]+(a==="#"||a==="♯"?"#":(a==="b"||a==="♭")?"♭":"");
// un accord : lettre, altération, qualité (sans lettre minuscule autre que celles des qualités), basse éventuelle ;
// jamais collé à une lettre avant ou après, ni suivi d'une apostrophe (C'est, D'abord)
const QUAL="(?:maj|Maj|min|dim|aug|sus|add|alt|no|M(?=7|9|aj)|m|°|ø|\\+|\\d|#|b|♭|♯|\\/(?=\\d)|\\([A-Za-z0-9#b♭♯]+\\))*";
const RX=new RegExp("(^|[^A-Za-zÀ-ÿ'’])([A-G])([#b♯♭]?)("+QUAL+")(?:\\/([A-G])([#b♯♭]?))?(?=$|[^A-Za-zÀ-ÿ0-9'’#♯♭])","g");
function accords(s){
  return s.replace(RX,(tout,av,l,a,q,bl,ba)=>{
    let qq=q.replace(/b(?=\d)/g,"♭").replace(/^Maj/,"maj").replace(/^M(?=7|9)/,"maj");
    if(/^m(?!aj)/.test(qq)) qq=qq; // m7, m7♭5, m(maj7)
    const r=note(l,a), sep=(qq && !/^[\(\/]/.test(qq)) ? " " : "";
    return av+r+sep+qq+(bl?("/"+note(bl,ba)):"");
  });
}
const MOTS=[[/^▶ Play$/,"▶ Lecture"],[/^■ Play$/,"■ Lecture"],[/^▶ Backing$/,"▶ Accompagnement"],[/^Backing$/,"Accompagnement"],
  [/Scale Finder/g,"Trouver la gamme"],[/Chord Finder/g,"Trouver l'accord"],[/^Finders$/,"Chercher"],[/\bFinders\b/g,"Chercher"],
  [/Voice-leading/g,"Conduite des voix"],[/Chord Melody/g,"Mélodie harmonisée"],
  [/^Pad synth$/,"Nappe synthé"],[/^Pad$/,"Nappe"],[/\bLoop\b/g,"Boucle"],[/^Score :/,"Points :"],[/^Labels :/,"Étiquettes :"],[/\bShell\b/g,"Squelette"],[/\bQuartal\b/g,"Quartes"],
  [/ : ON$/," : oui"],[/ : OFF$/," : non"],[/ : on$/," : oui"],[/ : off$/," : non"]];
function traduire(s){
  let r=s; for(const [a,b] of MOTS) r=r.replace(a,b);
  return accords(r);
}
const SAUTE=new Set(["SCRIPT","STYLE","TEXTAREA","INPUT","CODE","PRE"]);
function texte(n){
  const el=n.parentElement; if(!el || SAUTE.has(el.tagName) || el.closest("#versionBadge,[data-nofr],[contenteditable]")) return;
  const v=n.nodeValue; if(!v || !/[A-G]|Play|Backing|Finder|Voice|Melody|Pad|Loop|Score|Labels|Shell|Quartal|ON|OFF|on|off/.test(v)) return;
  const f=traduire(v); if(f!==v) n.nodeValue=f;
}
function parcourir(root){
  if(root.nodeType===3){ texte(root); return; }
  if(root.nodeType!==1 || SAUTE.has(root.tagName)) return;
  const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); let n; while((n=w.nextNode())) texte(n);
}
window._frTraduire=traduire;   // pour les tests
function demarrer(){
  parcourir(document.body);
  new MutationObserver(ms=>{ for(const m of ms){ if(m.type==="characterData") texte(m.target); else m.addedNodes.forEach(parcourir); } })
    .observe(document.body,{subtree:true,childList:true,characterData:true});
}
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",demarrer); else demarrer();
})();
</script>
</body>'''
rep('</body>', js)
import re
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+VERSION+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1593.json','w'),ensure_ascii=False); print("ok",len(E))
