import soundfile as sf,numpy as np,scipy.signal as ss,sys
W='C:/Users/grupo/OneDrive/Escritorio/Dime/02_Pistas_separadas/'
def load(tag,t0):
    l,sr=sf.read(f'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/kar/1_{tag}_(Vocals).wav'); l=l/np.array([.7,1.0])
    v,_=sf.read(W+'Material_de_apoyo/Voz_con_reverb.wav',start=int(t0*44100),frames=len(l)); n=min(len(l),len(v)); return l[:n],v[:n]-l[:n]
def track(c,t0,lo=135,hi=165,H=(1,2,3,4,5,6)):
    sr=44100; x=c.mean(1); N=8192; hop=2205; w=np.hanning(N); F=np.arange(lo,hi,.15); out=[]
    for i in range(0,len(x)-N,hop):
        X=np.abs(np.fft.rfft(x[i:i+N]*w,8*N)); fr=sr/(8*N)
        s=sum(np.minimum(X[np.round(F*h/fr).astype(int)],1e9)/np.sqrt(h) for h in H); k=s.argmax(); e=np.sqrt((x[i:i+N]**2).mean())
        out.append((t0+(i+N/2)/sr,F[k],s[k]/(X[int(100/fr):int(1200/fr)].mean()*6),20*np.log10(e+1e-9)))
    return np.array(out)
if __name__=='__main__':
    for tag,t0 in [a.split(':') for a in sys.argv[1:]]:
        t0=float(t0); l,c=load(tag,t0)
        for t,f,q,e in track(c,t0):
            m=69+12*np.log2(f/440)
            if e>-32 and q>2.2: print('%.2f %.1fHz %+.0fc(Re3) q%.1f %d'%(t,f,100*(m-50),q,e))
