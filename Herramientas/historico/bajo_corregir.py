"""Corrige notas del bajo. SEMI: La -> La# sobre Si con septima mayor. FINO: afinar al centro habitual de esa nota.
Cada armonico se desplaza en proporcion, sin alterar la duracion; fuera de cada nota el audio queda identico."""
import sys,numpy as np,soundfile as sf,scipy.signal as ss,scipy.ndimage as nd
SR=44100; SRC,DST=sys.argv[1:3]
SEMI=[(157.69,157.945),(159.075,159.40),(218.645,218.90),(233.85,234.085),(248.93,249.215)]
FINO=[(170.98,171.17,36+.13),(189.74,190.02,34+.12),(212.755,212.875,29+.33),(226.02,226.165,29+.33)]
x,_=sf.read(SRC); y=x.copy(); mono=x.mean(1)
def f0(z,t,lo,hi):                               # autocorrelacion normalizada, ventana 80 ms
    N=3528; i=int(t*SR)-N//2; a=z[i-500:i+N+500]; o=[]; L=np.arange(int(SR/hi),int(SR/lo)+1)
    b=z[i:i+N]; 
    for l in L: c=z[i+l:i+l+N]; o.append((b*c).sum()/np.sqrt((b*b).sum()*(c*c).sum()+1e-12))
    o=np.array(o); k=int(o.argmax()); return SR/L[k],o[k]
mid=lambda f:69+12*np.log2(f/440)
jobs=[(a,b,33.2,None) for a,b in SEMI]+[(a,b,round(m-.01),m) for a,b,m in FINO]
for a,b,c0,tg in jobs:
    g=np.arange(a+.015,b-.005,.01); lo,hi=440*2**((c0-1.3-69)/12),440*2**((c0+1.1-69)/12)
    p=np.array([mid(f0(mono,t,lo,hi)[0]) for t in g]); p=nd.median_filter(p,5,mode='nearest'); p=nd.gaussian_filter1d(p,1,mode='nearest')
    d=np.full(len(g),.95) if tg is None else np.clip(tg-p,-.8,.8)
    P=.25; A=int((a-P)*SR); n=int((b-a+2*P)*SR); X=x[A:A+n].T; t=A/SR+np.arange(n)/SR
    pf=440*2**((np.interp(t,g,p)-69)/12); r=2**(np.interp(t,g,d)/12)-1; r[(t<a-.02)|(t>b+.02)]=0
    kw=dict(fs=SR,nperseg=4096,noverlap=4096-256); fr,tf,Z=ss.stft(X,**kw); F=np.interp(tf+A/SR,t,pf); Y=X.copy(); ph0=2*np.pi*np.cumsum(pf*r)/SR
    for h in range(1,41):
        M=np.clip((.5*F[None]-np.abs(fr[:,None]-h*F[None]))/(.12*F[None])+.5,0,1)
        if h==1: M=np.maximum(M,(fr[:,None]<F[None]))
        B=ss.istft(Z*M[None],**kw)[1][:,:n]; B=np.pad(B,((0,0),(0,n-B.shape[1])))
        Y+=np.real(ss.hilbert(B,axis=1)*(np.exp(1j*h*ph0)-1))
    w=.5-.5*np.cos(np.pi*np.interp(t,[a-.006,a+.006,b-.006,b+.006],[0,1,1,0])); i=slice(A,A+n)
    y[i]=x[i]+((Y-X)*w).T
    q=np.arange(a+.05,b-.04,.02); m1=[mid(f0(y.mean(1)[:],t_,lo,hi*2**(1/12))[0]) for t_ in q]; cc=[f0(y.mean(1),t_,lo,hi*2**(1/12))[1] for t_ in q]
    rm=lambda z:20*np.log10(z[int(a*SR):int(b*SR)].std()); hp=lambda z:np.abs(np.diff(z[int((a-.02)*SR):int((b+.02)*SR)].mean(1),2)).max()
    print('%d:%05.2f  %.2f -> %.2f (objetivo %s) periodicidad %.2f nivel %.1f -> %.1f dB, salto %.4f -> %.4f'%(a//60,a%60,np.median(p),np.median(m1),'La#1=34.15' if tg is None else tg,np.median(cc),rm(x),rm(y),hp(x),hp(y)))
dd=np.abs(y-x).max(1)>1e-6; e=np.where(np.diff(np.r_[0,dd.astype(int),0]))[0]; print('segundos tocados: %.2f'%(dd.sum()/SR),'pico %.3f -> %.3f'%(np.abs(x).max(),np.abs(y).max()))
sf.write(DST,y,SR,subtype=sf.info(SRC).subtype)
