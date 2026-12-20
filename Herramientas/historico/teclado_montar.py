import numpy as np, soundfile as sf
B='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV'
k,sr=sf.read(f'{B}/7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav',dtype='float64')
p,_=sf.read(f'{B}/5_Teclado/Teclado (Piano+Other).wav',dtype='float64')
n=min(len(k),len(p)); k=k[:n]; p=p[:n]
h=int(0.1*sr); m=n//h
lk=20*np.log10(np.sqrt((k[:m*h]**2).mean(1).reshape(m,h).mean(1))+1e-9)
lp=20*np.log10(np.sqrt((p[:m*h]**2).mean(1).reshape(m,h).mean(1))+1e-9)
start=np.argmax(lk>-45)*0.1
print('Keys empieza a sonar en %.1fs'%start)
print('Piano+Other  20-40s:',' '.join('%.0f'%v for v in lp[200:400:5]))
print('Keys         20-40s:',' '.join('%.0f'%v for v in lk[200:400:5]))
t=np.arange(n)/sr
fade=np.clip((t-(start-0.5))/1.0,0,1)[:,None]   # Piano+Other out, crossfade 1 s around keys entry
out=(1-fade)*p + k
sf.write(f'{B}/7_Teclados_xlance/Teclado_completo.wav',out.astype(np.float32),sr,subtype='FLOAT')
print('pico %.2f'%np.abs(out).max())
