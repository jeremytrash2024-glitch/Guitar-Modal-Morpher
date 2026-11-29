import numpy as np,sys
d=np.load('/tmp/rec.npz'); sr=int(d['sr'])
N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def peaks(x,t0,t1,fmin=40,fmax=2000,k=8):
    seg=x[int(t0*sr):int(t1*sr)]
    if len(seg)<1000: return []
    w=np.hanning(len(seg)); F=np.abs(np.fft.rfft(seg*w)); f=np.fft.rfftfreq(len(seg),1/sr)
    m=(f>fmin)&(f<fmax); F2=F.copy(); F2[~m]=0
    res=[]
    for _ in range(k):
        i=int(np.argmax(F2)); 
        if F2[i]<=0: break
        # parabolic interp
        a,b,c=np.log(F[i-1]+1e-12),np.log(F[i]+1e-12),np.log(F[i+1]+1e-12); p=0.5*(a-c)/(a-2*b+c); fr=(i+p)*sr/len(seg)
        midi=69+12*np.log2(fr/440); n=int(round(midi)); cents=(midi-n)*100
        res.append((N[n%12]+str(n//12-1),round(fr,1),round(cents),round(20*np.log10(F[i]+1e-9),1)))
        lo=max(0,i-int(len(seg)/sr*15)); F2[lo:i+int(len(seg)/sr*15)]=0
    return res
bus=sys.argv[1]; step=float(sys.argv[2]) if len(sys.argv)>2 else 7.27
x=d[bus]; T=len(x)/sr; t=0.3
while t+1.5<T:
    print(f"{t:5.1f}s", peaks(x,t+0.3,t+2.3)); t+=step
