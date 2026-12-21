"""Afina (Re3) y, en una segunda salida que se descarto, acorta los coros de los tres estribillos.
Parte de Voz_sin_reverb.wav. Cada nota: (separacion, inicio de la separacion, inicio, fin, instante en que la voz principal cambia de nota o None, fin del silencio)."""
import sys; sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/run8')
import soundfile as sf,numpy as np,scipy.signal as ss,scipy.ndimage as nd
from cor import load,track,W
SR=44100; TARGET=5.0; REF=146.832
NOTAS=[('e1a',60.5,61.50,62.15,61.71,62.45),('e1a',60.5,63.42,64.15,63.58,64.30),('e1a',60.5,69.10,69.80,69.33,70.00),('e1a',60.5,71.08,71.95,71.22,72.05),
('tm1',104,107.60,108.30,107.83,108.50),('tm1',104,109.50,110.25,109.71,110.45),('tm1',104,115.20,115.82,115.41,116.02),('tm1',104,117.13,117.95,117.36,118.10),
('tm',118,122.82,123.65,123.20,123.85),('tm',118,124.85,125.70,None,None),('tm',118,130.45,131.20,130.63,131.32),
('e3a',174,183.68,184.35,184.15,184.55),('e3a',174,185.50,186.35,None,None),
('e3b',188,191.42,192.15,191.61,192.35),('e3b',188,193.30,193.95,193.52,194.10),('e3b',188,199.03,199.70,199.22,199.85),('e3b',188,200.90,201.38,None,None)]
def run():
    x,sr=sf.read(W+'Voz_sin_reverb.wav'); af=x.copy(); co=x.copy(); inf=[]
    for tag,t0,ta,tb,fall,fin in NOTAS:
        l,c=load(tag,t0); T=track(c,t0,lo=142,hi=156); m=1200*np.log2(T[:,1]/REF)
        k=(T[:,0]>=ta)&(T[:,0]<=tb)&(T[:,2]>2.8); tt=T[k,0]; cc=nd.median_filter(m[k],7,mode='nearest'); assert len(tt)>=4,(ta,len(tt))
        a=max(int((ta-.6)*sr),int(t0*sr)); b=min(int(((fin or tb)+.6)*sr),int(t0*sr)+len(c)); o=a-int(t0*sr); n=b-a; t=(np.arange(n)+a)/sr; X=x[a:b]
        cents=np.interp(t,tt,nd.gaussian_filter1d(cc,1.5,mode='nearest')); f=REF*2**(cents/1200)
        kw=dict(fs=sr,nperseg=4096,noverlap=4096-512); fr,tf,Z=ss.stft(X.T,**kw)
        C=np.abs(ss.stft(c[o:o+n].mean(1),**kw)[2]); L=np.abs(ss.stft(l[o:o+n].mean(1),**kw)[2]); M=C**2/(C**2+L**2+1e-12)
        ff=np.interp(tf+a/sr,t,f); ef=np.interp(tf+a/sr,[ta-.08,ta-.01,tb+.05,tb+.15],[0,1,1,0]); ph=2*np.pi*np.cumsum(f*2**((TARGET-cents)/1200)-f)/sr
        def inv(Y):
            y=ss.istft(Y,**kw)[1][:,:n]; return np.pad(y,((0,0),(0,n-y.shape[1])))
        P0=np.zeros((2,n)); P1=np.zeros((2,n))
        for h in range(1,33):
            bw=max(26,h*ff.mean()*.022); comb=np.clip((bw*1.35-np.abs(fr[:,None]-h*ff[None]))/(bw*.35),0,1)
            B=inv(Z*(M*comb*ef)[None]); P0+=B; P1+=np.real(ss.hilbert(B,axis=1)*np.exp(1j*h*ph))
        af[a:b]+=(P1-P0).T; co[a:b]+=(P1-P0).T
        r=lambda z,u,v:20*np.log10(z[:,int((u-a/sr)*sr):int((v-a/sr)*sr)].std()+1e-9)
        q=track(P1.T,a/sr,lo=139,hi=162); q=q[(q[:,0]>ta+.05)&(q[:,0]<tb-.05)]
        s='%.2f afinado %+.0f -> %+.0f'%(ta,np.median(cc),1200*np.log2(np.median(q[:,1])/REF))
        if fall:
            G=np.ones(len(fr))                      # proteger la 2.a nota (Si3) de la voz principal
            if ta not in (122.82,183.68):
                for u in range(1,26):
                    bw=max(24,u*246.9*.03); G*=1-np.clip((bw*1.4-np.abs(fr-u*246.9))/(bw*.4),0,1)
            E=inv(Z*(M*G[:,None])[None])-inv(ss.stft(P0,**kw)[2][:,:,:len(tf)]*G[None,:,None])+inv(ss.stft(P1,**kw)[2][:,:,:len(tf)]*G[None,:,None]); h=np.interp(t,[fall-.03,fall+.06,fin-.08,fin],[0,1,1,0]); h=.5-.5*np.cos(np.pi*h); co[a:b]-=(E*h).T
            lead=inv(Z*(1-M)[None]); s+='  | corte %.2f: coro %.1f dB frente a voz %.1f dB'%(fall,r(E,fall+.05,tb),r(lead,fall+.05,tb))
            c0=(af[a:b]).T; c1=(co[a:b]).T; bp=lambda z,u:ss.sosfiltfilt(ss.butter(4,[u*.965,u*1.035],'band',fs=sr,output='sos'),z,axis=1)
            for nm,u in (('Re4',293.7),('Re3',146.8),('Si3',246.9),('Si4',493.9),('La4',440.5)): s+='  %s %+.0f'%(nm,r(bp(c1,u),fall+.08,min(tb,fin-.1))-r(bp(c0,u),fall+.08,min(tb,fin-.1)))
        inf.append(s)
    print('\n'.join(inf)); K='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/kar/'
    for nm,y in (('af123',af),('co123',co)):
        sf.write(K+nm+'.wav',y.astype(np.float32),sr,subtype='FLOAT'); d=np.abs(y-x)
        print(nm,'pico %.2f (antes %.2f)'%(np.abs(y).max(),np.abs(x).max()),'cambio fuera:',d[:60*sr].max(),d[73*sr:106*sr].max(),d[127*sr:129*sr].max(),d[133*sr:182*sr].max(),d[203*sr:].max())
run()
