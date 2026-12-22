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
# (moteur_egrene, v1785-1787 : folk égrenée, rejetée par Jérémy — « quatre notes stop, quatre notes stop… » ; retirée en v1788)
def moteur_pose(s):
    """groove lentPose (batterie posée) et coupsNets.frappes : une liste par mesure de l'accord, [temps, tenue en temps (0 = sec), "u"?]"""
    s=rep(s,'fusionEgrene:{label:','''lentPose:{label:"🌙 Lent, accords posés et relances", kit:"rock",   // v1788
drum:{kick:[[0,.9],[1.75,.35],[2.5,.65]],snare:[[1,1],[3,1]],clap:[[1,.38],[3,.38]],hihat:[[0,.7],[.5,.42],[1,.66],[1.5,.42],[2,.7],[2.5,.42],[3,.66],[3.5,.42]]},
guitar:{mode:"strum",hits:[[0,2.35],[2.75,.2],[3.5,.2,"u"]]}},
fusionEgrene:{label:''')
    s=rep(s,'shuffleBlues:"boogie_shuffle",','shuffleBlues:"boogie_shuffle", lentPose:"r5_basic",')
    s=rep(s,'fusionDroit fusionEgrene progCycle3','fusionDroit fusionEgrene lentPose progCycle3')
    s=rep(s,'shuffleBlues:"guitar",','shuffleBlues:"guitar", lentPose:"guitar",')
    s=rep(s,'const _frapperNet=(beat,sens,base)=>{','const _frapperNet=(beat,sens,base,tenue)=>{')
    s=rep(s,'tient=(beat===_cn.tient), total=tient ? _cn.temps*beatSec :','tient=(tenue>0 || beat===_cn.tient), total=tient ? (tenue||_cn.temps)*beatSec :')
    s=rep(s,'sw=tient ? 0.008 : 0.004;','sw=tient ? (_cn.balai||0.008) : 0.004;')
    s=rep(s,'} else { // strum\ng.hits.forEach(([beat,dur,sens])=>{','} else { // strum\nconst _fr=(_cn && _cn.frappes) ? _cn.frappes[_barDansAccord%_cn.frappes.length] : null;   // v1788 : le jeu change d\'une mesure à l\'autre\n(_fr||g.hits).forEach(([beat,dur,sens])=>{')
    return rep(s,'if(_cn){ _frapperNet(beat, sens, 0.5); return; }','if(_cn){ _frapperNet(beat, sens, _fr && !dur ? 0.42 : 0.5, _fr ? dur : 0); return; }')
def basse_lente_rythmee(b,app,q=7,h=10):
    """v1789 : grilles lentes, basse qui pousse (Jérémy : « un peu plus forte et rythmée ») : sur la grosse caisse (0, 1¾, 2½), octaves et couleur h entre les coups ; plus serrée au 2e tour"""
    A1=[[0,0,.75],[1.5,12,.2],[1.75,0,.5],[2.5,q,.5],[3.25,h,.2],[3.5,12,.4]]; Z1=[[0,0,.75],[.75,0,.2],[1.75,h,.5],[2.5,q,.5],[3,0,.4],[3.5,app,.5]]
    A2=[[0,0,.5],[.75,12,.2],[1.25,h,.2],[1.5,12,.2],[1.75,0,.5],[2.5,q,.4],[3,h,.2],[3.25,q,.2],[3.5,12,.4]]; Z2=[[0,0,.5],[.75,12,.2],[1.5,h,.2],[1.75,q,.5],[2.5,0,.4],[3,q,.2],[3.25,h,.2],[3.5,app,.5]]
    dec=lambda L,m:[[m+x[0]]+x[1:] for x in L]
    if b==4: return Z1,Z2
    return A1+dec(Z1,4),A2+dec(Z2,4)
def basse_mes(b,app,q=7,h=10):
    """comme basse(), pour un accord dont la durée n'est pas un nombre entier de mesures (6, 2 ou 10 temps)"""
    B1,B2=basse((b+3)//4*4,app,q,h,approche=False)
    b1=[x for x in B1 if x[0]+.4<b]; b1=[[t,n,min(d,b-t)] for t,n,d in b1]
    b2=[[t,n,min(d,b-.5-t)] for t,n,d in B2 if t+.2<=b-.5]+[[b-.5,app,.5]]
    return b1,b2
