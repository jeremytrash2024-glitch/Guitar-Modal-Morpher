import re,json,sys
src=open(sys.argv[1]).read(); gid=sys.argv[2]
i0=src.index('{id:"%s"'%gid)
_L=[]
for l in src[i0:].split('\n'):
    _L.append(l)
    if re.search(r'\}\]\},?\s*(//.*)?$',l) and l.lstrip().startswith('{name'): break
blk='\n'.join(_L)
PC={'Db':1,'Eb':3,'Gb':6,'Ab':8,'Bb':10,'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def midi(n): m=re.match(r'([A-G][#b]?)(-?\d)',n); return 12*(int(m[2])+1)+PC[m[1]]
O=[40,45,50,55,59,64]; N=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"]
nm=lambda m:N[m%12]+str(m//12-1)
chs=[]; acc=0
for line in [l for l in blk.split('\n') if re.match(r'\s*(chords:\[)?\{name:',l)]:
    m=re.search(r'\{name:"([^"]+)",beats:(\d+)(.*)',line); body=m.group(3); v=re.search(r'voicing:"([^"]+)"',body)[1]
    vm=[O[i]+int(f) for i,f in enumerate(v.split('-')) if f!='x']
    se=json.loads(re.search(r'soloEcrit:(\[\[.*?\]\]|\[\])',body)[1]) if 'soloEcrit:' in body else []; se2=json.loads(re.search(r'soloEcrit2:(\[\[.*?\]\]|\[\])\}',body)[1]) if 'soloEcrit2:' in body else []
    chs.append((m[1],acc,int(m[2]),vm,se,se2)); acc+=int(m[2])
ph=json.loads(re.search(r'[{\s]phrase:(\[\[.*?\]\])',blk)[1]); _m2=re.search(r'phrase2:(\[\[.*?\]\])',blk); ph2=json.loads(_m2[1]) if _m2 else ph
def check(tour,solo,phr):
    ev=[('Solo',a+b,midi(n),d) for (nmc,a,L,vm,se,se2) in chs for b,n,d,*_ in (se if tour==1 else se2)]+[('Synth',t,midi(n),d) for n,t,d,*_ in phr]
    for lab,t,m,d in ev:
        for (nmc,a,L,vm,se,se2) in chs:
            if a<=t<a+L and d>=1:
                for c in vm:
                    if (m-c)%12==1 and m>c: print(f"T{tour} {lab} {nm(m)}@{t} ({d}t) frotte {nm(c)} de {nmc}")
    # Solo et synthé ensemble ?
    S=[e for e in ev if e[0]=='Solo']; P=[e for e in ev if e[0]=='Synth']
    for s in S:
        for p in P:
            if s[1]<p[1]+p[3]-1e-6 and p[1]<s[1]+s[3]-1e-6: print(f"T{tour} chevauchement Solo {nm(s[2])}@{s[1]} / Synth {nm(p[2])}@{p[1]}")
check(1,None,ph); check(2,None,ph2)
print("accords",[(c[0],c[1]) for c in chs])
