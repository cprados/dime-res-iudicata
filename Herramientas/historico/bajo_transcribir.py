import soundfile as sf,numpy as np,scipy.signal as ss,sys
F="C:/Users/grupo/OneDrive/Escritorio/Dime/02_Pistas_separadas/Bajo.wav"
x,sr=sf.read(F); x=ss.resample_poly(x.mean(1),1,10); sr=4410
N=512; hop=44; L=np.arange(sr//260,sr//33); out=[]   # YIN, ventana 116 ms + desfase
idx=np.arange(28*sr,len(x)-1024,hop)
nf=2048
for s in range(0,len(idx),2000):
    I=idx[s:s+2000]; A=x[I[:,None]-256+np.arange(N)]; B=x[I[:,None]-256+np.arange(N+140)]
    c=np.fft.irfft(np.conj(np.fft.rfft(A,nf))*np.fft.rfft(B,nf))[:,:140]
    e=np.cumsum(np.c_[np.zeros(len(I)),B**2],1); E=e[:,N:N+140]-e[:,:140]; d=E[:,:1]+E-2*c; d[:,0]=0
    cm=d*np.arange(140)/np.maximum(np.cumsum(d,1),1e-12); cm[:,0]=1
    for k in range(len(I)):
        r=cm[k]; g=[t for t in range(17,138) if r[t]<r[t-1] and r[t]<=r[t+1]]
        g0=[t for t in g if r[t]<.15]; t=g0[0] if g0 else (min(g,key=lambda t:r[t]) if g else 0)
        if not t: out.append((I[k]/sr,np.nan,1,0)); continue
        a,b,c_=d[k][t-1:t+2]; p=t+.5*(a-c_)/(a-2*b+c_+1e-12); out.append((I[k]/sr,sr/p,r[t],np.sqrt(E[k,0]/N)))
T=np.array(out); np.save(sys.argv[1],T); print(T.shape,'claros',(T[:,2]<.15).mean())
