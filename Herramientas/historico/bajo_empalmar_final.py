import numpy as np, soundfile as sf, librosa, scipy.signal as ss
B='C:/Users/grupo/OneDrive/Escritorio/Dime'; sr=44100
cd,_=sf.read(f'{B}/Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Bass).wav',dtype='float64')
full,_=sf.read(f'{B}/CD/09 Dime (CD).wav',dtype='float64')
mv,_=sf.read('mvsep_bass_vs.wav',dtype='float64')
sos=ss.butter(4,180/(sr/2),output='sos')
def env(x,a,b,hop=64):
    y=x[int(a*sr):int(b*sr)].mean(1); return librosa.onset.onset_strength(y=y.astype(np.float32),sr=sr,hop_length=hop)
lowcd=ss.sosfiltfilt(sos,full,axis=0)
# remove kick influence: use only 262.5-270 where drums are silent after ~268; use whole 262.5-276
A=env(lowcd,262.5,276); fr=sr/64
best=None
for o_ms in range(0,1400,1):
    o=o_ms/1000
    Bv=env(mv,262.5-o,276-o)
    m=min(len(A),len(Bv)); v=np.corrcoef(A[:m],Bv[:m])[0,1]
    if best is None or v>best[0]: best=(v,o)
print('desfase por ataques en el final: %.3fs (corr %.2f)'%(best[1],best[0]))
o=int(round(best[1]*sr)); n=len(cd); al=np.zeros_like(cd); src=np.arange(n)-o; ok=(src>=0)&(src<len(mv)); al[ok]=mv[src[ok]]
# where does the CD bass go silent: find first 50ms frame after 262 below -50 dB
seg=cd[int(262*sr):int(264*sr)].mean(1); f=int(0.05*sr); lv=20*np.log10(np.sqrt((seg[:len(seg)//f*f]**2).reshape(-1,f).mean(1))+1e-9)
cut=262+np.argmax(lv<-50)*0.05; print('el bajo del CD se calla en %.2fs'%cut)
g=np.sqrt(np.mean(cd[int(250*sr):int(262*sr)]**2))/np.sqrt(np.mean(al[int(250*sr):int(262*sr)]**2)+1e-12)
t=np.arange(n)/sr; w=np.clip((t-(cut-0.05))/0.1,0,1)[:,None]
out=(1-w)*cd+w*g*al
sf.write(f'{B}/Separacion_WAV/6_Corregidas/Bajo_con_final.wav',out.astype(np.float32),sr,subtype='FLOAT')
# check mvsep onsets vs CD low-band onsets in final window
on_cd=librosa.onset.onset_detect(onset_envelope=A,sr=sr,hop_length=64,units='time')+262.5
Bv=env(al,262.5,276); on_mv=librosa.onset.onset_detect(onset_envelope=Bv,sr=sr,hop_length=64,units='time')+262.5
d=[1000*np.min(np.abs(on_cd-x)) for x in on_mv]
print('ataques del bajo nuevo en el final:',' '.join('%.2f'%x for x in on_mv)); print('distancia a ataques del CD (ms):',' '.join('%.0f'%x for x in d))
print('ganancia %.1f dB'%(20*np.log10(g)))
