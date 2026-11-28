import json,glob,re,hashlib
D='/tmp/claude-tool-results/2ef61957-cfb0-57ca-9aa8-69466bc91b54/'
def body(tag):
    f=glob.glob(D+'*'+tag+'*')[0]; d=json.load(open(f)); m=json.loads(d[0]['text']); t=d[1]['text']
    t=re.sub(r'^<untrusted-document-[0-9a-f]+>','',t); t=re.sub(r'</untrusted-document-[0-9a-f]+>$','',t)
    return m['offset'],m.get('next_offset',25405),t
parts=[]
for tag in ['mern12','su019s','fdz7d7','t56x9m']:
    o,n,t=body(tag); L=t.split('\n')
    if L and L[-1]=='': L=L[:-1]
    print(tag,o,n,len(L)); parts.append((o,L))
loc=open('/home/claude/w/gmm1486.html',encoding='utf-8').read().split('\n')
mid=loc[2131:2156]   # local 2132..2156 -> artifact 2129..2153
lines=parts[0][1]+mid+parts[1][1]+parts[2][1]+parts[3][1]
print(len(lines))
# vérif des lignes échantillons lues
for tag in ['969lah','in8fgk','ptrr7w','s6rikm']:
    o,n,t=body(tag); L=t.split('\n')
    for k in range(n-o): print(tag,o+k, L[k]==lines[o+k-1])
s='\n'.join(lines)
for cand in [s, s+'\n']:
    print(len(cand.encode()), hashlib.sha256(cand.encode()).hexdigest()[:16])
open('/home/claude/w/art1486.html','w',encoding='utf-8').write(s+'\n')
