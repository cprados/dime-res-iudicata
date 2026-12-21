"""Baja solo las notas sostenidas (Re3) de los coros del 2.o estribillo.
Cada armonico se extrae de la pista de voz y se desplaza en frecuencia por fase (sin phase vocoder)."""
import sys; sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/run')
import soundfile as sf,numpy as np,scipy.signal as ss,scipy.ndimage as nd
from cor import load,track,W
SR=44100; TARGET=5.0          # cents: guitarra/teclado estan a +2..+5
SRC=W+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav'
PARTS=[('tm1',104.0,104.5,118.5),('tm',118.0,118.5,131.45),('tm3',129.5,131.45,141.0)]
def segments():
    S=[]
    for tag,t0,a,b in PARTS:
        l,c=load(tag,t0); T=track(c,t0); m=1200*np.log2(T[:,1]/146.832)
        ok=(T[:,3]>-31)&(T[:,2]>3.2)&(m>-20)&(m<80)&(T[:,0]>=a)&(T[:,0]<b)
        i=0
        while i<len(T):
            if not ok[i]: i+=1; continue
            j=i; last=i
            while j<len(T) and j-last<=3:
                if ok[j]: last=j
                j+=1
            if T[last,0]-T[i,0]>=.25: 
                k=np.arange(i,last+1)[ok[i:last+1]]; S.append((tag,t0,T[k,0],nd.median_filter(m[k],5,mode='nearest')))
            i=last+1
    return S
def run(out):
    x,sr=sf.read(SRC); y=x.copy(); P0=np.zeros_like(x); P1=np.zeros_like(x)
    for tag,t0,tt,cc in segments():
        print('%s %.2f-%.2f  de %+.0f a %+.0f cents (mediana)'%(tag,tt[0],tt[-1],np.median(cc),TARGET))
        l,c=load(tag,t0); a=int((tt[0]-.5)*sr); b=int((tt[-1]+.5)*sr); a=max(a,int(t0*sr)); b=min(b,int(t0*sr)+len(c))
        X=x[a:b]; o=a-int(t0*sr); n=b-a; t=(np.arange(n)+a)/sr
        cents=np.interp(t,tt,nd.gaussian_filter1d(cc,1.5,mode='nearest')); f=146.832*2**(cents/1200)
        N,H=4096,512; kw=dict(fs=sr,nperseg=N,noverlap=N-H)
        fr,tf,ZX=ss.stft(X.T,**kw); C=np.abs(ss.stft(c[o:o+n].mean(1),**kw)[2]); Lm=np.abs(ss.stft(l[o:o+n].mean(1),**kw)[2])
        M=C**2/(C**2+Lm**2+1e-12); ff=np.interp(tf+a/sr,t,f)
        env=np.interp(t,[tt[0]-.09,tt[0]-.02,tt[-1]+.06,tt[-1]+.16],[0,1,1,0])
        ef=np.interp(tf+a/sr,t,env)
        df=(f*2**((TARGET-cents)/1200)-f); ph=2*np.pi*np.cumsum(df)/sr
        for k in range(1,33):
            bw=max(26,k*ff.mean()*.022); d=np.abs(fr[:,None]-k*ff[None])
            comb=np.clip((bw*1.35-d)/(bw*.35),0,1)
            B=ss.istft(ZX*(M*comb*ef)[None],**kw)[1][:,:n]
            if B.shape[1]<n: B=np.pad(B,((0,0),(0,n-B.shape[1])))
            Q=np.real(ss.hilbert(B,axis=1)*np.exp(1j*k*ph)); y[a:b]+=(Q-B).T; P0[a:b]+=B.T; P1[a:b]+=Q.T
    for tag,t0,tt,cc in segments():
        r=[]
        for z in (P0,P1):
            u=int((tt[0]-.05)*sr); q=track(z[u:int((tt[-1]+.1)*sr)],u/sr); m=1200*np.log2(q[:,1]/146.832); r.append('%+.0f (min %+.0f max %+.0f)'%(np.median(m),*np.percentile(m,[10,90])))
        print('  %.2f coro antes %s -> despues %s'%(tt[0],*r))
    sf.write(out,y.astype(np.float32),sr,subtype='FLOAT'); print('pico',np.abs(y).max(),np.abs(x).max()); return x,y
if __name__=='__main__':
    x,y=run('C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/kar/voz_afinada.wav')
    print('cambia fuera del estribillo:',np.abs(y-x)[:104*SR].max(),np.abs(y-x)[142*SR:].max())
