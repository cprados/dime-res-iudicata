import numpy as np, soundfile as sf, librosa
S='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_('
sr=22050
y=sum(librosa.load(S+f'{k}).wav',sr=sr,mono=True)[0]*g for k,g in [('Bass',1.0),('Guitar',0.5)])
C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=512,fmin=librosa.note_to_hz('B0'),n_octaves=5)
hb=np.load('halfbars.npy'); fr=librosa.time_to_frames(hb,sr=sr,hop_length=512)
N=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
out=[]
for a,b in zip(fr[:-1],fr[1:]):
    c=C[:,a:b].mean(1); out.append(N[int(np.argmax(c))])
for i in range(0,len(out),8):
    print('%3d %6.1f  '%(i//2,hb[i]),' '.join('%-3s'%x for x in out[i:i+8]))
