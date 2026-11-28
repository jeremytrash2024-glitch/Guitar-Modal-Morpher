import json,re
G={'g':'glissé','v':'vib','t':'tiré','t½':'tiré½','l':'lâché','l½':'lâché½'}
def parse(start,s):
    out=[];t=start
    for tok in s.split():
        p=tok.split(':'); n=p[0]; d=float(p[1]); ge=' '.join(G[x] for x in p[2].split('+')) if len(p)>2 else None
        if n!='-': out.append([round(t,4),n,d]+([ge] if ge else []))
        t+=d
    return out
def num(x): return int(x) if float(x).is_integer() else x
def J(L): return "["+",".join("["+",".join(json.dumps(num(x) if isinstance(x,float) else x,ensure_ascii=False) for x in e)+"]" for e in L)+"]"
def build(H,gid,spec,head_add,desc_old=None,desc_new=None,endmark='\n'):
    a=H.index('{id:"%s"'%gid); 
    # bloc jusqu'à la fin de la ligne qui ferme chords
    lines=H[a:].split('\n'); blk=[]
    for l in lines:
        blk.append(l)
        if re.search(r'\}\]\},?\s*(//.*)?$',l) and l.lstrip().startswith('{name'): break
    old='\n'.join(blk); new=old
    # en-tête
    first=blk[0]; new=new.replace(first, first.replace('{id:"%s",'%gid,'{id:"%s", %s'%(gid,head_add),1),1)
    if desc_old: assert desc_old in new; new=new.replace(desc_old,desc_new)
    acc=0; ph=[];ph2=[]; out=[]
    # anciennes Phrases (même en ligne) et anciens soloEcrit2 retirés
    new=re.sub(r'phrase2?:\[\[.*?\]\],[ ]?\n?','',new,flags=re.S)
    new=re.sub(r',soloEcrit2:(\[\]|\[\[.*?\]\])(?=[,}])','',new)
    chl=[l for l in new.split('\n') if re.match(r'\s*(chords:\[)?\{name:',l)]
    assert len(chl)==len(spec),(len(chl),len(spec))
    for l,(nm,sp) in zip(chl,spec):
        m=re.search(r'\{name:"([^"]+)",beats:(\d+)',l); assert m[1]==nm,(m[1],nm); b=int(m[2])
        s1=sum([parse(x,y) for x,y in sp.get('As',[])],[]); s2=sum([parse(x,y) for x,y in sp.get('Bs',[])],[])
        for x,y in sp.get('Ap',[]): ph+= [[e[1],round(e[0]+acc,4),e[2]]+e[3:] for e in parse(x,y)]
        for x,y in sp.get('Bp',[]): ph2+=[[e[1],round(e[0]+acc,4),e[2]]+e[3:] for e in parse(x,y)]
        for e in s1+s2: assert e[0]+e[2]<=b+1e-6,(nm,e)
        nl=re.sub(r',soloEcrit:\[.*\]\}',',soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+'}',l.split(']}]}')[0]+('}' if l.rstrip().endswith('},') or ']}]}' in l else '')) if False else None
        # remplace soloEcrit (dernier champ de l'accord)
        if ',soloEcrit:' not in l:   # accord sans Solo écrit : on ajoute le champ avant l'accolade fermante
            k=l.rindex('}]},') if l.rstrip().endswith('}]},') or '}]},' in l else l.rindex('},')
            l2=l[:k]+',soloEcrit:[]'+l[k:]; new=new.replace(l,l2,1); l=l2
        i=l.index(',soloEcrit:'); tail=l[i:]; close='}' 
        rest=re.match(r',soloEcrit:\[\[.*?\]\](\}.*)$',tail) or re.match(r',soloEcrit:\[\](\}.*)$',tail)
        nl=l[:i]+',soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+rest.group(1)
        new=new.replace(l,nl,1); acc+=b
    k=new.index('\nchords:['); new=new[:k]+'\nphrase:'+J(ph)+',\nphrase2:'+J(ph2)+','+new[k:]
    assert 'phrase2:' in new
    return old,new
