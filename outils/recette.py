"""Recette « guitare nette » (v1775) : réécrit une grille avec basse, sax et Solo écrits. Utilisé par patch1780.py et suivants.
phrases[tour][i] = (qui, notes) pour l'accord i ; qui = 's' (sax) ou 'g' (guitare claire) ; notes = [temps dans l'accord, "Note", durée, "vib"?]"""
import json,re
NT=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
V="vib"
def j(o): return json.dumps(o,ensure_ascii=False,separators=(',',':'))
def L(txt):
    """'.5 A4 .5 | 1 C#5 .5 | 2 E5 2 v' -> liste de notes"""
    o=[]
    for x in txt.split('|'):
        t=x.split(); o.append([float(t[0]),t[1],float(t[2])]+([V] if len(t)>3 else []))
    return o
def bouge(N,d,fin=None):
    o=[]
    for n in N:
        k=NT.index(n[1][:-1])+12*int(n[1][-1])+d; o.append([n[0],NT[k%12]+str(k//12),n[2]]+n[3:])
    if fin: o[-1]=[o[-1][0],o[-1][1],fin]
    return o
def lire(p='essai/complet.html'): return open(p,encoding='utf-8').read()
def rep(s,a,b,n=1):
    c=s.count(a)
    if c!=n: raise SystemExit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    return s.replace(a,b)
def fin_grille(s,a):
    """indice juste après l'accolade fermante de la grille qui commence en a (chaînes et commentaires respectés)"""
    i=a; prof=0
    while True:
        c=s[i]
        if c=='"':
            i+=1
            while s[i]!='"': i+=2 if s[i]=='\\' else 1
        elif s[i:i+2]=='/*': i=s.index('*/',i)+1
        elif s[i:i+2]=='//': i=s.index('\n',i)
        elif c in '{[': prof+=1
        elif c in ']}':
            prof-=1
            if prof==0: return i+1
        i+=1
def basse(b,app,q=7,h=10,approche=True):
    """sur la grosse caisse (0, 1¾, 2½) ; au 2e tour octave, couleur h sur le 3, puis approche"""
    b1=[];b2=[]
    for m in range(0,b,4):
        b1+=[[m,0,.75],[m+1.75,0,.5],[m+2.5,q,1.25]]; b2+=[[m,0,.5],[m+.75,12,.25],[m+1.75,0,.5],[m+2.5,q,.5],[m+3,h,.5]]
    if approche: b2.append([b-.5,app,.5])
    return b1,b2
def grille(id,entete,nom,tempo,groove,desc,accords,phrases):
    """accords : (nom, doigté, gamme, temps, supplément, (basse1,basse2))"""
    ph=[[],[]]; solo=[{},{}]; t0=0
    for i,a in enumerate(accords):
        for t in (0,1):
            qui,N=phrases[t][i]
            if qui=='s': ph[t]+=[[n[1],t0+n[0],n[2]]+n[3:] for n in N]
            else: solo[t][i]=N
        t0+=a[3]
    ch=[]
    for i,(n,v,sc,b,sup,(b1,b2)) in enumerate(accords):
        ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%sbasseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(n,b,v,sc,sup,j(b1),j(b2),j(solo[0].get(i,[])),j(solo[1].get(i,[]))))
    return '{id:"%s", %s\nname:"%s", tempo:%d, groove:"%s",\ndesc:"%s",\nphrase:%s,\nphrase2:%s,\nchords:[%s]}'%(id,entete,nom,tempo,groove,desc,j(ph[0]),j(ph[1]),',\n'.join(ch))
def entete(fixe,niv,coups='coupsNets:{sec:0.13, tient:2.25, temps:0.64}, ',voix='nylon'):
    r,bs,so,sl,p=niv
    return '%s%s feel:"droit", fondamentale:"nom", voix:"%s", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:%s, basseDbSynth:%s, basseSortieDb:%s, soloDb:%s, phraseDb:%s,'%(coups,fixe,voix,r,bs,so,sl,p)
def poser(s,id,texte,commentaire,nouveaute,v):
    """remplace la grille, met la nouveauté en tête et change le badge (v = numéro)"""
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a)
    s=s[:a]+texte.replace('\nname:','   /* v%d : %s */\nname:'%(v,commentaire),1)+s[z:]
    m=re.search(r'>v(\d+) · (\d+/\d+)</div>',s); s=s.replace(m.group(0),'>v%d · 22/12</div>'%v,1)
    return rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v%d : %s"],   // v%d\n'%(id,v,nouveaute,v))
def basse_lente(b,app,q=7,h=10,seule=True):
    """grilles lentes : tenue au 1er tour ; au 2e une relance, la couleur h, puis l'approche"""
    b1=[];b2=[]
    for m in range(0,b,4):
        b1+=[[m,0,2.25],[m+2.5,q,1.4]]; b2+=[[m,0,1.5],[m+1.75,0,.5],[m+2.5,q,.9]]
        if m+4<b: b2.append([m+3.5,h,.5])
    b2.append([b-.5,app,.5]); return b1,b2
def moteur_egrene(s):
    """groove lentEgrene (folk égrenée, batterie posée) et grille.egreneNet : les notes égrenées s'arrêtent au changement de mesure"""
    s=rep(s,'fusionEgrene:{label:','''lentEgrene:{label:"🌙 Lent, guitare égrenée", kit:"rock",   // v1785 — les grilles lentes réécrites : folk égrenée qui sonne (choix de Jérémy), batterie posée
drum:{kick:[[0,.9],[1.75,.35],[2.5,.65]],snare:[[1,1],[3,1]],clap:[[1,.38],[3,.38]],hihat:[[0,.7],[.5,.42],[1,.66],[1.5,.42],[2,.7],[2.5,.42],[3,.66],[3.5,.42]]},
guitar:{mode:"egrene",hits:[[0,2.5],[2.5,1.5]]}},
fusionEgrene:{label:''')
    s=rep(s,'shuffleBlues:"boogie_shuffle",','shuffleBlues:"boogie_shuffle", lentEgrene:"r5_basic",')
    s=rep(s,'fusionDroit fusionEgrene progCycle3','fusionDroit fusionEgrene lentEgrene progCycle3')
    s=rep(s,'shuffleBlues:"guitar",','shuffleBlues:"guitar", lentEgrene:"guitar",')
    return rep(s,'_asc.forEach((m,i)=>playGuitarMidi(m, Math.max(1.4,(dur||2)*beatSec), t0+i*_dc, v)); });',
     '''const _net=(typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.egreneNet);   // v1785 : un doigt glisse d'un demi-ton au changement d'accord, l'ancienne note ne doit pas traîner sur la nouvelle
_asc.forEach((m,i)=>playGuitarMidi(m, _net ? Math.max(0.15,(_barBeats-beat)*beatSec-i*_dc-0.05) : Math.max(1.4,(dur||2)*beatSec), t0+i*_dc, v)); });''')
