import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read()
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rep(a,c):
    global src; assert src.count(a)==1,(a[:70],src.count(a)); src=src.replace(a,c)
# moteur : geste « trémolo » = UNE note, l'aller-retour du médiator fait par le volume (au lieu de dizaines de notes : moins de craquements, plus de corps)
rep('  if(mots.includes("vib")) g.vib=true;\n  return (g.de||g.vib) ? g : null;',
    '  if(mots.includes("vib")) g.vib=true;\n  if(mots.includes("trémolo")) g.trem=true;   // v1508 : trémolo surf (Jérémy : « mécanique, faible, ça craque »)\n  return (g.de||g.vib||g.trem) ? g : null;')
rep("  g.gain.setValueAtTime(lvl,t+tenue); g.gain.linearRampToValueAtTime(0.0001,t+tenue+rel);\n  src.connect(g);",
    "  g.gain.setValueAtTime(lvl,t+tenue); g.gain.linearRampToValueAtTime(0.0001,t+tenue+rel);\n"
    "  if(_geste && _geste.trem && tenue>0.2){ try{ const L=lvl*1.5, p=0.068, n=Math.max(1,Math.floor(tenue/p)); g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(0.0001,t);\n"
    "    for(let k=0;k<n;k++){ const tk=t+k*p, acc=(k%2===0)?1:0.82; g.gain.setValueAtTime(L*0.22,tk); g.gain.linearRampToValueAtTime(L*acc,tk+0.005); g.gain.exponentialRampToValueAtTime(L*0.22,tk+p-0.003); }   /* v1508 : chaque coup de médiator = une attaque de 5 ms qui retombe, sur une seule note qui sonne */\n"
    "    g.gain.setValueAtTime(L*0.22,t+n*p); g.gain.linearRampToValueAtTime(0.0001,t+n*p+rel); }catch(e){} }\n  src.connect(g);")
# grille 4/7 : le trémolo en notes longues
def T(n,a,b): return [a,n,b-a,"trémolo"]
A=[[T("E4",0,2),T("G#4",2,3),T("A4",3,5),T("G#4",5,6),T("E4",6,7.5)],
   [T("D4",0,2),T("F4",2,3),T("G#4",3,4),T("A#4",4,6),T("G#4",6,7.5)],
   [T("A4",0,2),T("C#5",2,3),T("E5",3,5),T("C#5",5,6),T("A4",6,7.5)],
   [T("D5",0,1),T("C#5",1,1.5),T("A#4",1.5,3),T("G#4",3,4),T("E4",4,6),[6,"E4",1.5,"glissé↓ vib"]]]
B=[[T("A4",0,1),T("C#5",1,2),T("E5",2,4),T("G#5",4,5),T("A5",5,7.5)],
   [T("A#5",0,2),T("G#5",2,3),T("F5",3,4),T("D5",4,6),T("F5",6,7.5)],
   [T("E5",0,1),T("F5",1,2),T("A5",2,4),T("C#6",4,6),T("A5",6,7.5)],
   [[round(i*0.25,2),n,0.25] for i,n in enumerate(["D6","C#6","A#5","G#5","F5","E5","D5","C#5","A#4","G#4"])]+[T("E4",3,6),[6,"E4",1.5,"glissé↓ vib"]]]
g="rock-echhong-double-harm"
i0=src.index('{id:"%s"'%g); i1=src.index('}]}',src.index('chords:[',i0))+3; b=src[i0:i1]
L=b.split('\n'); k=0
for i,l in enumerate(L):
    if 'soloEcrit:' in l:
        l2=re.sub(r'soloEcrit:\[.*?\]\],soloEcrit2:\[.*?\]\]','soloEcrit:'+J(A[k])+',soloEcrit2:'+J(B[k]),l,count=1); assert l2!=l; L[i]=l2; k+=1
assert k==4; b='\n'.join(L)
sd=float(sys.argv[3]) if len(sys.argv)>3 else -10
b=b.replace('soloSon:"saturee", soloDb:-10,','soloSon:"saturee", soloDb:%s,'%(int(sd) if sd==int(sd) else sd),1)
src=src[:i0]+b+src[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(src)
