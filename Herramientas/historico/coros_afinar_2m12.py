"""Afina el Re3 del coro en 2:12,4-2:13,1. Cada armonico se baja segun su propia desviacion,
sin tocar los de la voz principal (Re4 hasta 2:12,55 y Si3 despues)."""
import sys,numpy as np,soundfile as sf,scipy.signal as ss
SR=44100; D3=146.832; A,B=131.6,134.0; TARGET=5
SRC,DST=sys.argv[1:3]
x,_=sf.read(SRC); a=int(A*SR); X=x[a:int(B*SR)].T.copy(); n=X.shape[1]; t=A+np.arange(n)/SR
def pk(z,u,v,f0,w=.03):
    s=z[int((u-A)*SR):int((v-A)*SR)]; N=1<<18; S=np.abs(np.fft.rfft(s*np.hanning(len(s)),N)); f=np.arange(len(S))*SR/N
    m=(f>f0*(1-w))&(f<f0*(1+w)); i=np.argmax(S*m); return f[i],20*np.log10(S[i]+1e-9)
c=lambda f,h:1200*np.log2(f/D3/h)
def tabla(z):
    m=z.mean(0); print(' Re x1..x8 [cents(dB)]:',' '.join('%+.0f(%.0f)'%(c(*(lambda r:(r[0],h))(pk(m,132.55,133.05,D3*h*2**(35/1200),.028))),pk(m,132.55,133.05,D3*h*2**(35/1200),.028)[1]) for h in range(1,9)))
    print(' Si x1..x6:',' '.join('%+.0f(%.1f)'%(1200*np.log2(pk(m,132.55,133.05,246.94*h,.02)[0]/246.94/h),pk(m,132.55,133.05,246.94*h,.02)[1]) for h in range(1,7)))
    print(' inicio 2:12,38-12,58 x1,x3:',*['%+.0f(%.0f)'%(c(pk(m,132.38,132.58,D3*h*1.03,.04)[0],h),pk(m,132.38,132.58,D3*h*1.03,.04)[1]) for h in (1,3)])
print('ANTES'); tabla(X); m=X.mean(0)
kw=dict(fs=SR,nperseg=8192,noverlap=8192-512); fr,tf,Z=ss.stft(X,**kw); T=tf+A
P0=np.zeros_like(X); P1=np.zeros_like(X)
env=np.interp(T,[132.36,132.42,133.10,133.20],[0,1,1,0])
for h in range(1,21):
    d=c(pk(m,132.55,133.05,D3*h*2**(50/1200),.022)[0],h) if h<=8 else 62
    if not 25<d<90: d=62
    cen=np.interp(T,[132.50,132.60],[85 if h%2 else d,d]); f=D3*h*2**(cen/1200)
    bw=min(20,9+h*1.2); comb=np.clip((bw*1.5-np.abs(fr[:,None]-f[None]))/(bw*.5),0,1)
    ld=T<132.55
    for k in range(1,14):                       # armonicos de la voz principal
        for g,mk in ((293.7*2**(12/1200),ld),(246.94,~ld)):
            comb*=1-mk[None]*np.clip((12-np.abs(fr[:,None]-k*g))/5,0,1)
    if h%2==0: comb*=~ld[None]
    Bn=ss.istft(Z*(comb*env)[None],**kw)[1][:,:n]; Bn=np.pad(Bn,((0,0),(0,n-Bn.shape[1])))
    ct=np.interp(t,T,cen); ph=2*np.pi*np.cumsum(D3*h*(2**(TARGET/1200)-2**(ct/1200)))/SR
    P0+=Bn; P1+=np.real(ss.hilbert(Bn,axis=1)*np.exp(1j*ph))
Y=X+P1-P0; print('DESPUES'); tabla(Y)
y=x.copy(); y[a:a+n]=Y.T; dd=np.abs(y-x).max(1); w=np.where(dd>1e-4)[0]
print('cambio entre %.2f y %.2f s; pico %.3f -> %.3f'%(w[0]/SR,w[-1]/SR,np.abs(X).max(),np.abs(Y).max()))
r=lambda z,u,v:20*np.log10(z[:,int((u-A)*SR):int((v-A)*SR)].std())
print('nivel 2:12,5-13,1: %.1f -> %.1f dB'%(r(X,132.5,133.1),r(Y,132.5,133.1)))
import os; assert not os.path.exists(DST) or 'scratchpad' in DST
sf.write(DST,y.astype(np.float32),SR,subtype=sf.info(SRC).subtype)
