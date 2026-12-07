# v1644 — « La tierce en dessous » : un 3e tour où le sax chante seul (l'ancien sax du 2e tour, v1591), choix de Jérémy.
# Moteur : champ de grille phrase3 = cycle de 3 tours (phrase, phrase2, phrase3) ; au 3e tour la guitare (Solo écrit) se tait.
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf8').read()
old=re.search(r'\{id:"jz-tierce-dessous".*?phrase:\[\], phrase2:(\[\[.*?\]\]),\n',open(sys.argv[2],encoding='utf8').read(),re.S).group(1)
a='if(gr.phrase) return ((gr.phrase2 && v%2===1) ? gr.phrase2 : gr.phrase)'
assert s.count(a)==1
s=s.replace('function _phraseDeBrut(gr, v){\nv=((v|0)%4+4)%4;','function _phraseDeBrut(gr, v){\nif(gr.phrase && gr.phrase3){ const k=((v|0)%3+3)%3; return [gr.phrase,gr.phrase2||gr.phrase,gr.phrase3][k].map(([n,t,d,g])=>[_phraseMidi(n),t,d,g]).filter(x=>x[0]!==null); }   // v1644 : phrase3 = cycle de trois tours (Jérémy, « La tierce en dessous » : le sax chante seul au 3e)\nv=((v|0)%4+4)%4;',1)
assert 'v1644 : phrase3' in s
b0='const _tour2=!!(gr && gr.chords && gr.chords.length && _tourI%2===1 && (Array.isArray(ch.soloEcrit2) || gr.soloTour2Muet));'
assert s.count(b0)==1
s=s.replace(b0,'const _cyc3=!!(gr && gr.phrase3), _tour3=_cyc3 && _tourI%3===2;   // v1644 : grille à trois tours (phrase3) : au 3e, la guitare se tait, le sax chante seul\nconst _tour2=!!(gr && gr.chords && gr.chords.length && (_cyc3 ? _tourI%3===1 : _tourI%2===1) && (Array.isArray(ch.soloEcrit2) || gr.soloTour2Muet));',1)
c0='if(_soloMode==="ecrit" && _tour2) evs=_soloEcritBar('
assert s.count(c0)==1
s=s.replace(c0,'if(_soloMode==="ecrit" && _tour3) evs=[];\nelse if(_soloMode==="ecrit" && _tour2) evs=_soloEcritBar(',1)
i0=s.index('{id:"jz-tierce-dessous"'); i1=s.index('{id:"jz-basse-immobile"',i0); b=s[i0:i1]
m=re.search(r'   /\* v1643 : dialogue, un accord chacun ; tour 1 sax sur les accords 2,4,6…, tour 2 rôles inversés \*/',b); assert m
b=b[:m.start()]+' phrase3:'+old+',   /* v1643 : dialogue, un accord chacun ; tour 1 sax sur les accords 2,4,6…, tour 2 rôles inversés ; v1644 : phrase3 = 3e tour, le sax seul (celui de v1591) */'+b[m.end():]
b=b.replace("rôles inversés au 2e tour (choix de Jérémy)","rôles inversés au 2e tour (choix de Jérémy) ; v1644 : 3e tour, le sax chante seul",1)
d0="et chaque arpège est passé une fois par la guitare. "
assert b.count(d0)==1
b=b.replace(d0,"et chaque arpège est passé une fois par la guitare. Au 3e tour, la guitare se tait et le sax chante seul sur toute la grille, en Do majeur puis en Fa majeur, une note de l'accord sur chaque temps fort. ",1)
s=s[:i0]+b+s[i1:]
assert s.count('>v1643 · 07/12<')==1; s=s.replace('>v1643 · 07/12<','>v1644 · 07/12<')
open(f,'w',encoding='utf8').write(s); print('ok')
