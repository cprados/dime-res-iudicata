"""Versión corregida al mismo volumen que el máster de partida: limitador transparente (anticipación 2 ms, relajación ~60 ms) que solo actúa en los picos que se pasan."""
import numpy as np, soundfile as sf, scipy.signal as ss, scipy.ndimage as nd, pyloudnorm as pl
SR=44100; O='../'; x=sf.read('new.wav')[0]; y=sf.read('corr.wav')[0]; M=pl.Meter(SR); U=8
pk=lambda z:np.abs(ss.resample_poly(z,U,1,axis=0)).max(1).reshape(-1,U).max(1)
tp=lambda z:20*np.log10(pk(z).max())
L0=M.integrated_loudness(x); C=10**(-.2/20)
def lim(z):
    p=nd.maximum_filter1d(pk(z),3); r=20*np.log10(np.minimum(1,C/np.maximum(p,1e-9)))      # dB necesarios
    n=88; h=nd.minimum_filter1d(r,2*n+1); a=np.exp(-1/(.06*SR)); o=np.empty_like(h); s=0.
    for i,v in enumerate(h): s=v if v<s else a*s+(1-a)*v; o[i]=s
    w=np.hanning(2*n+1); o=np.convolve(o,w/w.sum(),'same'); return z*10**(o/20)[:,None],o
g=0
for _ in range(4):
    z,o=lim(y*10**(g/20)); g+=L0-M.integrated_loudness(z)
z,o=lim(y*10**(g/20)); print('ganancia previa',g,'LUFS partida',L0,'corregido',M.integrated_loudness(z),'TP partida',tp(x),'corregido',tp(z))
print('reduccion max',o.min(),'| % tiempo >0.1 dB',100*(o<-.1).mean(),'>1 dB',100*(o<-1).mean(),'| segundos con >0.5 dB',(o<-.5).sum()/SR)
r=np.random.default_rng(0); z=z+(r.random(z.shape)-r.random(z.shape))*2**-23
n='Y_aunque_no_estes.wav'; sf.write(O+n,z,SR,subtype='PCM_24')
for a,b in((0,30),(63,78),(110,140),(161,163),(187,205)): print(a,b,'RMS dif dB',round(20*np.log10(z[a*SR:b*SR].std()/x[a*SR:b*SR].std()),2))
