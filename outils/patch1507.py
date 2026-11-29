import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read()
LV=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def trem(n,a,b,step=0.125): 
    out=[]; t=a
    while t<b-1e-9: out.append([round(t,3),n,step]); t+=step
    return out
def seq(start,notes,step): return [[round(start+i*step,3),n,step] for i,n in enumerate(notes)]
S={}
# 4/7 Rock : surf (Misirlou)
S["rock-echhong-double-harm"]=[
 (trem("E4",0,2)+trem("G#4",2,3)+trem("A4",3,5)+trem("G#4",5,6)+trem("E4",6,7.5),
  trem("A4",0,1)+trem("C#5",1,2)+trem("E5",2,4)+trem("G#5",4,5)+trem("A5",5,7.5)),
 (trem("D4",0,2)+trem("F4",2,3)+trem("G#4",3,4)+trem("A#4",4,6)+trem("G#4",6,7.5),
  trem("A#5",0,2)+trem("G#5",2,3)+trem("F5",3,4)+trem("D5",4,6)+trem("F5",6,7.5)),
 (trem("A4",0,2)+trem("C#5",2,3)+trem("E5",3,5)+trem("C#5",5,6)+trem("A4",6,7.5),
  trem("E5",0,1)+trem("F5",1,2)+trem("A5",2,4)+trem("C#6",4,6)+trem("A5",6,7.5)),
 (trem("D5",0,1)+trem("C#5",1,1.5)+trem("A#4",1.5,3)+trem("G#4",3,4)+trem("E4",4,6)+[[6,"E4",1.5,"glissé↓ vib"]],
  seq(0,["D6","C#6","A#5","G#5","F5","E5","D5","C#5","A#4","G#4"],0.25)+trem("E4",3,6)+[[6,"E4",1.5,"glissé↓ vib"]])]
# 3/7 Classique : tzigane (Liszt)
def trill(a,b,n1,n2,step=0.125):
    out=[]; t=a; k=0
    while t<b-1e-9: out.append([round(t,3),(n1 if k%2==0 else n2),step]); t+=step; k+=1
    return out
S["cla-echhong-hongrois"]=[
 ([[0,"E5",2,"vib"],[2,"F5",0.125],[2.125,"E5",0.125],[2.25,"D#5",0.125],[2.375,"E5",0.125],[2.5,"C5",0.5],[3,"D#5",0.5],[3.5,"E5",1.5,"vib"],[5.5,"G#5",0.25],[5.75,"A5",1.25,"vib"]],
  seq(0,["A4","B4","C5","D#5","E5","F5","G#5","A5"],0.25)+[[2,"C6",2,"vib"]]+trill(4,5,"B5","C6")+[[5,"A5",0.5],[5.5,"G#5",0.5],[6,"E5",1.5,"vib"]]),
 ([[0,"D#5",1,"vib"]]+trill(1,2,"E5","D#5")+[[2,"B4",0.5],[2.5,"G#4",0.5],[3,"F5",0.5],[3.5,"D#5",2,"vib"],[6,"B4",1.5,"vib"]],
  [[0,"B5",1,"vib"],[1,"G#5",0.25],[1.25,"F5",0.25],[1.5,"D#5",0.25],[1.75,"B4",0.25],[2,"D#5",2,"vib"],[4,"F5",0.25],[4.25,"G#5",0.25],[4.5,"B5",1.5,"vib"],[6,"G#5",1.5]]),
 ([[0,"C5",0.25],[0.25,"D#5",0.25],[0.5,"E5",0.25],[0.75,"F5",0.25],[1,"G#5",2,"vib"],[3,"F5",0.25],[3.25,"E5",0.25],[3.5,"D#5",0.25],[3.75,"E5",0.25],[4,"C5",2,"vib"]],
  trill(0,2,"C5","D#5")+[[2,"E5",0.25],[2.25,"F5",0.25],[2.5,"G#5",0.25],[2.75,"C6",0.25],[3,"C6",2,"vib"],[5,"G#5",0.5],[5.5,"F5",0.5],[6,"E5",1.5,"vib"]]),
 ([[0,"B4",1.5,"vib"],[1.5,"D#5",0.5],[2,"G#5",2,"vib"],[4,"E5",0.25],[4.25,"D#5",0.25],[4.5,"B4",2.5,"vib"]],
  [[0,"G#5",1,"vib"],[1,"E5",0.5],[1.5,"D#5",0.5],[2,"B4",2,"vib"],[4.5,"D#5",0.5],[5,"G#4",2.5,"vib"]])]
# 2/7 Prog : arpèges en spirale (tierces majeures)
S["prog-echhong-ionien-5-2"]=[
 (seq(0,["A4","C#5","F5"],0.5)+[[1.5,"A5",1.5,"vib"]]+seq(3.5,["F5","C#5","A4","C#5","F5"],0.5)+[[6,"G#5",1.5,"vib"]],
  seq(0,["A4","C#5","F5","A5","G#5","F5","C#5","A4","C#5","F5","A5","C#6"],0.25)+[[3,"C#6",3,"vib"],[6,"A5",0.5],[6.5,"F5",1]]),
 (seq(0,["G#4","C5","D5","F#5"],0.5)+[[2,"G#5",1.5,"vib"]]+seq(4,["F#5","D5","C5","G#4"],0.5)+[[6,"C5",1.5,"vib"]],
  seq(0,["G#4","C5","D5","F#5","G#5","F#5","D5","C5","C5","D5","F#5","G#5","C6","G#5","F#5","D5"],0.25)+[[4,"C6",2,"tiré½ vib"],[6,"G#5",1.5]]),
 (seq(0,["F#4","A4","C#5","F5"],0.5)+[[2,"F#5",1.5,"vib"]]+seq(4,["F5","C#5","A4","C#5"],0.5)+[[6,"F5",1.5,"vib"]],
  seq(0,["F#4","A4","C#5","F5","F#5","A5","C#6","A5","F#5","F5","C#5","A4","C#5","F5","F#5","A5"],0.25)+[[4,"C#6",2.5,"vib"]]),
 (seq(0,["F4","G#4","C5","D5"],0.5)+[[2,"F5",1.5,"vib"]]+seq(4,["D5","C5","G#4","F4"],0.5)+[[6,"G#4",1.5,"vib"]],
  seq(0,["D6","C6","G#5","F5","D5","C5","G#4","F4"],0.25)+[[2,"C5",2,"vib"],[4.5,"G#4",0.5,"glissé"],[5,"C5",2.5,"vib"]])]
# 5/7 Fusion : legato glissé
T=1/3
def tr(a,notes): return [[round(a+i*T,3),n,round(T,3)] for i,n in enumerate(notes)]
S["fus-echhong-oriental"]=[
 ([[0,"G4",1,"glissé"],[1,"A4",0.5],[1.5,"C#5",0.5],[2,"D#5",2,"glissé½ vib"]]+tr(4,["D5","C#5","A#4"])+[[5,"A4",2,"vib"]],
  [[0,"C#5",1,"glissé"],[1,"D#5",1,"glissé½"]]+tr(2,["G5","A5","A#5"])+[[3,"C#6",2,"glissé vib"]]+tr(5,["A#5","A5","G5"])+[[6,"D#5",1.5,"vib"]]),
 ([[0,"F#4",0.5,"glissé½"],[0.5,"G4",0.5],[1,"A#4",1,"glissé"],[2,"D5",2,"vib"],[4,"F#5",1,"glissé"]]+tr(5,["D5","A#4","A4"])+[[6,"G4",1.5,"vib"]],
  [[0,"D5",1,"glissé"],[1,"F#5",1,"glissé½"],[2,"A5",2,"vib"],[4,"A#5",1,"glissé"]]+tr(5,["A5","G5","F#5"])+[[6,"D5",1.5,"vib"]]),
 ([[0,"C#5",1,"glissé"],[1,"D#5",1,"glissé½"],[2,"F#5",2,"vib"]]+tr(4,["D#5","C#5","A4"])+[[5,"F#4",2,"glissé vib"]],
  tr(0,["C#5","D#5","F#5","A5"])+[[1.333,"C#6",0.667],[2,"C#6",2,"glissé½ vib"]]+tr(4,["A5","F#5","D#5"])+[[5,"C#5",2,"vib"]]),
 ([[0,"A#4",1,"glissé"],[1,"D5",1],[2,"G5",2,"glissé vib"]]+tr(4,["G5","D5","A#4"])+[[5,"G4",2,"vib"]],
  [[0,"D5",1,"glissé"],[1,"A#4",1],[2,"G5",1.5,"vib"],[3.5,"D5",0.5],[4,"A#4",3,"glissé vib"]])]
for g,L in S.items():
    i0=src.index('{id:"%s"'%g); i1=src.index('}]}',src.index('chords:[',i0))+3; b=src[i0:i1]
    lines=b.split('\n'); k=0
    for i,l in enumerate(lines):
        if 'soloEcrit:' in l:
            s1,s2=L[k]; l2=re.sub(r'soloEcrit:\[.*?\]\],soloEcrit2:\[.*?\]\]','soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2),l,count=1); assert l2!=l; lines[i]=l2; k+=1
    assert k==4,g; b='\n'.join(lines)
    src=src[:i0]+b+src[i1:]
# basse devant la guitare (+3 dB)
B={"cin-echhong-lydien-2-6":(-3,1.5),"cin-echhong-locrien-bb3-bb7":(-4,0),"prog-echhong-ionien-5-2":(-10.5,-5),"cla-echhong-hongrois":(0,5),"rock-echhong-double-harm":(-11,-5.5),"fus-echhong-oriental":(-16,-12),"metal-echhong-ultraphrygien":(-8,-2.5)}
fmt=lambda v:str(int(v)) if v==int(v) else str(v)
for g,(o,n) in B.items():
    n=LV.get(g,n); i=src.index('{id:"%s"'%g); j=src.index('\n',i); line=src[i:j]
    l2=line.replace('basseDb:%s,'%fmt(o),'basseDb:%s,'%fmt(n),1); assert l2!=line or o==n,g; src=src[:i]+l2+src[j:]
open(sys.argv[2],'w',encoding='utf-8').write(src)
