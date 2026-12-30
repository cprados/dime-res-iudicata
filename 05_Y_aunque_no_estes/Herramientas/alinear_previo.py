import numpy as np, librosa, soundfile as sf, scipy.signal as ss
sr=22050
n,_=librosa.load('new.wav',sr=sr); c,_=librosa.load('cd.wav',sr=sr)
print('afinacion (centesimas): nuevo',librosa.estimate_tuning(y=n,sr=sr)*100,'cd',librosa.estimate_tuning(y=c,sr=sr)*100)
h=1024
A=librosa.feature.chroma_cens(y=c,sr=sr,hop_length=h);B=librosa.feature.chroma_cens(y=n,sr=sr,hop_length=h)
for k in range(-3,4): print('transposicion',k, round(float(librosa.sequence.dtw(np.roll(A,k,0),B,metric='cosine',subseq=False)[0][-1,-1]/A.shape[1]),4))
D,wp=librosa.sequence.dtw(A,B,metric='cosine'); wp=wp[::-1]*h/sr
np.save('dtw.npy',wp)
for t in [1,15,30.2,45,61.7,76,92,107.8,122,137.3,145,160,175.2,190,205.9,220,240,260,270]:
    i=np.abs(wp[:,0]-t).argmin(); print(f'CD {t:6.1f} -> nuevo {wp[i,1]:6.1f}')
oe=librosa.onset.onset_strength(y=n,sr=sr,hop_length=256); fr=sr/256
for nm,y in(('nuevo',n),('cd',c)):
    oe=librosa.onset.onset_strength(y=y,sr=sr,hop_length=256)
    r=[]
    for a in range(40,260,20):
        s=oe[int(a*fr):int((a+20)*fr)]; s=s-s.mean(); s=s*np.hanning(len(s)); F=np.abs(np.fft.rfft(s,1<<18)); f=np.arange(len(F))*fr/(1<<18)*60; m=(f>115)&(f<140); r.append(f[m][F[m].argmax()])
    print(nm,'pulso',np.round(r,2))
