import numpy as np, librosa
from scipy.signal import savgol_filter
B='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV'
y,sr=librosa.load(f'{B}/1_Instrumentos/1_09 Dime (CD)_(Drums).wav',sr=22050)
oenv=librosa.onset.onset_strength(y=y,sr=sr,hop_length=128)
_,b=librosa.beat.beat_track(onset_envelope=oenv,sr=sr,hop_length=128,start_bpm=125,tightness=300)
bt=librosa.frames_to_time(b,sr=sr,hop_length=128)
bt=bt[bt>29.5]
d=np.diff(bt); print('pulsos',len(bt),'primero %.3f último %.3f'%(bt[0],bt[-1]),'periodo mediano %.4f (%.1f BPM negra con puntillo)'%(np.median(d),60/np.median(d)))
print('periodos raros:',[(round(bt[i],1),round(d[i],3)) for i in np.where(abs(d-np.median(d))>0.12*np.median(d))[0]][:15])
gs=savgol_filter(bt,9,2)
# downbeat: strongest low-band (kick) at beat phases mod 4
S=np.abs(librosa.stft(y,hop_length=128)); f=librosa.fft_frequencies(sr=sr)
ok=librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[f<150]),sr=sr,hop_length=128)
fr=librosa.time_to_frames(gs,sr=sr,hop_length=128); v=np.array([ok[max(0,x-2):x+3].max() for x in fr])
print('fuerza bombo por posición en compás:',[round(v[k::4].mean(),2) for k in range(4)])
np.save('cd_beats.npy',gs)
