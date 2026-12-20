import numpy as np, soundfile as sf
SW='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/'; I=SW+'1_Instrumentos/1_09 Dime (CD)_('; sr=44100
def rms(p,a,b,mono=False):
    x=sf.read(p,dtype='float32',start=int(a*sr),frames=int((b-a)*sr))[0]; return np.sqrt(np.mean(x**2))
db=lambda r: 20*np.log10(r)
A,B=31,262
pairs={
 'Voz':(SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav',[SW+'1_09 Dime (CD)_(Vocals).wav'],A,B),
 'Bateria':(SW+'9_Bateria_MP3_sincronizada.wav',[I+'Drums).wav'],A,B),
 'Teclado':(SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav',[I+'Piano).wav',I+'Other).wav'],A,B),
 'Intro':(SW+'7_Teclados_xlance/Intro_v8_MP3_instrum_brillo.wav',[SW+'1_09 Dime (CD)_(Instrumental).wav'],2,28),
}
for k,(mine,refs,a,b) in pairs.items():
    ref=sum(sf.read(r,dtype='float32',start=int(a*sr),frames=int((b-a)*sr))[0] for r in refs)
    g=db(np.sqrt(np.mean(ref**2)))-db(rms(mine,a,b)); print('%-8s ganancia para igualar al CD: %+5.1f dB'%(k,g))
for k in ['Bass','Guitar']: print('%-8s nivel %5.1f dB (ya es del CD)'%(k,db(rms(I+k+').wav',A,B))))
# stereo width of stems
for k,p in [('Guitarra',I+'Guitar).wav'),('Teclado',SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav'),('Bateria',SW+'9_Bateria_MP3_sincronizada.wav'),('Voz',SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav')]:
    x=sf.read(p,dtype='float32',start=int(A*sr),frames=int(60*sr))[0]; l,r=x[:,0],x[:,1]
    print('%-8s L %5.1f R %5.1f dB, correlación L/R %.2f'%(k,db(np.sqrt(np.mean(l**2))),db(np.sqrt(np.mean(r**2))),np.corrcoef(l,r)[0,1]))
