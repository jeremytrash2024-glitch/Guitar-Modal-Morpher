# python3 outils/patch1840.py [base v1839] — Rafales : le mode en gros et centré (demande de Jérémy, « pour quand on apprend les arpèges ») ; couché, le manche tient entier
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('$("rfRafale").innerHTML=`${NOMS[tonPc]} ${MODES[RF.mode]}${arp?" · arpège de "+nomAccord(RF):""} · <b>','$("rfRafale").innerHTML=`<span class="rf-nom" style="--n:${(NOMS[tonPc]+MODES[RF.mode]).length+1}"><em>${NOMS[tonPc]}</em> ${MODES[RF.mode]}</span>${arp?`<span class="rf-arp">arpège de ${nomAccord(RF)}</span>`:""}<span class="rf-notes"><b>')   # v1840
r('→ <span class="rf-arr">${R[n].nom}</span><br><span class="rf-dim">${parC}</span>`;','→ <span class="rf-arr">${R[n].nom}</span></span> <span class="rf-dim">${parC}</span>`;')
css='''<style>
/* v1840 — Rafales : le mode en gros, au milieu ; ? et le titre dans les coins */
#rfPanel .rf-tete{position:relative;display:block;} #rfPanel .rf-tete .en-aide{position:absolute;top:0;right:0;}
#rfPanel h1{font-size:min(.9rem,16px);font-weight:600;color:#a9b0c0;text-align:center;margin:0;} #rfPanel:not(.rf-onglet) h1{display:flex;align-items:center;justify-content:center;min-height:44px;}
#rfRafale{text-align:center;} #rfRafale>span{display:block;} #rfRafale .rf-nom{--w:90px;font-size:min(2rem,36px,8.6vw,calc((100vw - var(--w)) / (var(--n) * .56)));white-space:nowrap;font-weight:700;line-height:1.15;color:#fff;} #rfRafale .rf-nom em{font-style:normal;color:#ffd24a;}
#rfPanel.rf-onglet .rf-nom{--w:140px;} #rfRafale .rf-arp{margin-top:2px;font-size:min(1.1rem,19px);font-weight:600;color:#c9d1ff;} #rfRafale .rf-notes{margin-top:4px;font-size:min(1rem,18px);} #rfPanel #rfRafale .rf-dim{margin-top:2px;}
#rfPanel.rf-onglet #rfManche{padding:0;}
@media (orientation:landscape) and (max-height:600px){
  #rfPanel:not(.rf-onglet) .rf-tete .en-aide{right:-54px;}
  #rfPanel:not(.rf-onglet) h1{display:none;} #rfRafale .rf-nom{display:inline-block !important;font-size:min(1.75rem,31px);} #rfRafale .rf-arp{display:inline-block !important;margin:0 0 0 12px;} #rfRafale .rf-nom,#rfRafale .rf-arp{vertical-align:baseline;}
  #rfRafale .rf-notes{margin-top:0;} #rfPanel #rfRafale .rf-dim{margin-top:0;} #rfPanel{gap:6px;} #rfManche{padding:2px;}
  #rfPanel #rfManche svg{max-height:calc(100vh - 148px);} body.in-app #rfPanel.rf-onglet #rfManche svg{max-height:calc(100vh - 190px);}
}
</style>
'''
k=s.rindex('</body>'); s=s[:k]+css+s[k:]
r('>v1839 · 24/12</div>','>v1840 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
