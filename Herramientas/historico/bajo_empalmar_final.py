import numpy as np, soundfile as sf, scipy.signal as ss, os
B='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV'; S=f'{B}/1_Instrumentos/1_09 Dime (CD)_'
b,sr=sf.read(S+'(Bass).wav',dtype='float64'); g,_=sf.read(S+'(Guitar).wav',dtype='float64')
sos=ss.butter(4,400/(sr/2),output='sos'); gl=ss.sosfiltfilt(sos,g,axis=0); gh=g-gl
n=len(b); t=np.arange(n)/sr
w=np.clip((t-262.6)/0.2,0,1)[:,None]
ref=lambda x,a,c: np.sqrt(np.mean(x[int(a*sr):int(c*sr)]**2))
k=ref(b,255,262.5)/ref(gl,263,268.5); k=min(k,2.0)
bass=b+w*k*gl; guit=g-w*gl
O=f'{B}/6_Corregidas'; os.makedirs(O,exist_ok=True)
sf.write(f'{O}/Bajo_con_final.wav',bass.astype(np.float32),sr,subtype='FLOAT')
sf.write(f'{O}/Guitarra_sin_bajo_final.wav',guit.astype(np.float32),sr,subtype='FLOAT')
print('ganancia aplicada %.2f (%.1f dB)'%(k,20*np.log10(k)))
H=sr//2
for nm,x in [('bajo antes',b),('bajo ahora',bass)]:
    seg=x[int(258*sr):int(277*sr)].mean(1); m=len(seg)//H
    print(f'{nm:11s}',' '.join(f'{v:4.0f}' for v in 20*np.log10(np.sqrt((seg[:m*H]**2).reshape(m,H).mean(1))+1e-9)))
