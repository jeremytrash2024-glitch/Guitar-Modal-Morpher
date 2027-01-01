# quelle note entend-on au haut-parleur du téléphone ? (coupe sous ~350 Hz, 18 dB/octave) : la classe de note la plus forte parmi les harmoniques
import json,base64,numpy as np
B=json.load(open('/tmp/banque.json')); NN=["Do","Do#","Ré","Mib","Mi","Fa","Fa#","Sol","Sol#","La","Sib","Si"]
def entendu(y,sr,m,coupe=350,creux=()):
    n=1<<18; F=np.abs(np.fft.rfft(y*np.hanning(len(y)),n)); f0=440*2**((m-69)/12); P={}
    for h in range(1,13):
        if f0*h>sr/2-200: break
        k=int(f0*h*n/sr); a=F[k-12:k+13].max()*(1/np.sqrt(1+(coupe/(f0*h))**6)); a*=.06 if h in creux else 1
        f=f0*h; A=1/np.sqrt(1+(600/f)**2); pc=int(round(m+12*np.log2(h)))%12; P[pc]=P.get(pc,0)+(a*A)**2
    o=sorted(P.items(),key=lambda x:-x[1]); return ' '.join('%s %.0f%%'%(NN[p],100*v/sum(P.values())) for p,v in o[:3])
for id in B:
    for c,nom in (((),'brut'),((3,5,6,7,9,10,11),'octaves seules')):
        print(id,nom)
        for m in (45,43,41,39,36,33,31,29):
            sr,t=B[id][str(m)]; y=np.frombuffer(base64.b64decode(t),dtype=np.float32); print('   ',NN[m%12]+str(m),'→',entendu(y,sr,m,creux=c))
