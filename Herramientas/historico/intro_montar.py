import numpy as np, soundfile as sf
SW='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/'; I=SW+'1_Instrumentos/1_09 Dime (CD)_('
sr=44100; L=int(37*sr); t=np.arange(L)/sr
rd=lambda k: sf.read(I+k+').wav',dtype='float32',frames=L)[0]
bg=rd('Bass')+rd('Guitar'); syn=rd('Piano')+rd('Other')
f1=np.clip((29.5-t)/0.5,0,1)                       # bass+guitar out as before (29.0-29.5)
f2=np.where(t<29.5,1.0,np.clip(1-(t-29.5)/5.5,0,1)**2)  # synth keeps ringing, smooth fade until 35 s
x=bg*f1[:,None]+syn*f2[:,None]
sf.write('intro_v5_raw.wav',x,sr,subtype='FLOAT')
