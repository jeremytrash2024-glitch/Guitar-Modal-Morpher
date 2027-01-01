# controle(LV, V) : notes tenues à un demi-ton de l'accord, chevauchements, secondes entre les deux voix (outil commun aux patchs à trois tours)
import sys; sys.path.insert(0,'outils')
NO_=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def controle(LV,V,P,haut=90,RB=None):   # RB : {accord: note MIDI de la basse} — vérifie que chaque note de basse est dans l'accord (01/01, maquettes Becker)
    mi=lambda x:NO_.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]; n=0
    for i,x in enumerate(LV):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(V[x[0]].split('-')) if y!='x'}
        for t in range(3):
            if RB:
                for e in str(x[5][t]).split():
                    q=e.split(',')
                    if q[1].lstrip('-').isdigit() and q[2]!='x' and (RB[x[0]]+int(q[1]))%12 not in pcs: print('BASSE hors accord',i,x[0],'tour',t+1,'temps',q[0],NO_[(RB[x[0]]+int(q[1]))%12]); n+=1
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('p',z) for z in p]+[('g',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(i,x[0],'tour',t+1,w,z,'FROTTE'); n+=1
                if w=='g' and mi(z[1])>haut: print('trop haut',i,t+1,z); n+=1
            for A in (p,q):
                for a,b in zip(A,A[1:]):
                    if b[0]<a[0]+a[2]-3e-3: print('chevauche',i,t+1,a,b); n+=1
                if A and A[-1][0]+A[-1][2]>x[1]+1e-3: print('dépasse',i,t+1,A[-1]); n+=1
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[0],'tour',t+1,z,w); n+=1
    print('contrôle :',n,'remarques')
