import difflib,json,sys
a=open(sys.argv[1],encoding='utf8').read().split('\n'); b=open(sys.argv[2],encoding='utf8').read().split('\n'); vo,vn=sys.argv[3],sys.argv[4]
A='\n'.join(a)
ops=[o for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o[0]!='equal']
grp=[]
for o in ops:
    if grp and o[1]-grp[-1][2]<=4: g=grp[-1]; grp[-1]=('replace',g[1],o[2],g[3],o[4])
    else: grp.append(o)
E=[]
for tag,i1,i2,j1,j2 in grp:
    lo=i1-1 if i1==i2 else i1
    old='\n'.join(a[lo:i2])
    while A.count(old)!=1: lo-=1; old='\n'.join(a[lo:i2])
    new='\n'.join(a[lo:i1]+b[j1:j2])
    if 'versionBadge' in old and len(old)>700:
        bo='line-height:1.1;">'+vo+' · 06/12'; bn='line-height:1.1;">'+vn+' · 06/12'
        E.append({'old_text':bo,'new_text':bn}); continue
    E.append({'old_text':old,'new_text':new})
s=A
for e in E: assert s.count(e['old_text'])==1, e['old_text'][:100]; s=s.replace(e['old_text'],e['new_text'],1)
assert s=='\n'.join(b)
json.dump(E,open(sys.argv[5],'w'),ensure_ascii=False); print(len(E),'edits', max(len(e['old_text']) for e in E))
