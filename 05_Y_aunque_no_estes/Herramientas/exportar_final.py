import numpy as np, soundfile as sf, scipy.signal as ss, pyloudnorm as pl
SR=44100; O='../'; x=sf.read('new.wav')[0]; y=sf.read('corr.wav')[0]; M=pl.Meter(SR)
tp=lambda z:20*np.log10(np.abs(ss.resample_poly(z,8,1,axis=0)).max())
def biq(t,f,g,Q):
    A=10**(g/40); w=2*np.pi*f/SR; c=np.cos(w); a=np.sin(w)/(2*Q)
    if t=='bell': b=[1+a*A,-2*c,1-a*A]; d=[1+a/A,-2*c,1-a/A]
    else:
        q=2*np.sqrt(A)*a; b=[A*((A+1)+(A-1)*c+q),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-q)]; d=[(A+1)-(A-1)*c+q,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-q]
    return np.r_[np.array(b)/d[0],1,np.array(d[1:])/d[0]]
sos=np.array([biq('bell',38,-3,.9),biq('hs',6000,2,.6)]); z=ss.sosfilt(sos,y,axis=0)
ty,tz=tp(y),tp(z); L=[M.integrated_loudness(v) for v in(y,z)]; print('TP',ty,tz,'LUFS',L)
tgt=min(L[0]-1.05-ty,L[1]-1.05-tz); print('volumen comun',tgt)
for v,l,n in((y,L[0],'Alternativas/Y_aunque_no_estes_sin_limitador.wav'),(z,L[1],'Alternativas/Y_aunque_no_estes_con_brillo.wav')):
    w=v*10**((tgt-l)/20); r=np.random.default_rng(0); w=w+(r.random(w.shape)-r.random(w.shape))*2**-23; sf.write(O+n,w,SR,subtype='PCM_24'); print(n,'LUFS',M.integrated_loudness(w),'TP',tp(w),'crest',20*np.log10(np.abs(w).max()/w.std()))
print('excesos sobre 0 dB en',sorted({int(i/SR) for i in np.where(np.abs(y).max(1)>1)[0]}))
d=np.load('deltas.npz'); c=sf.read('dm_vocals.wav')[0]-sf.read('kar_lead.wav')[0]; b=sf.read('dm_bass.wav')[0]
for v,n in((c,'Coro_original'),(c+d['dc'],'Coro_afinado'),(sf.read('kar_lead.wav')[0],'Voz_principal'),(b,'Bajo_original'),(b+d['db'],'Bajo_corregido')):
    print(n,np.abs(v).max()); sf.write(O+'Intermedios/'+n+'.flac',np.clip(v*.7,-1,1),SR,subtype='PCM_24')
