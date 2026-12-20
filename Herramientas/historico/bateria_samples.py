import scipy.signal as ss
import numpy as np, soundfile as sf, mido, librosa
W='C:/Users/grupo/OneDrive/Escritorio/Dime/'
dr,sr=sf.read(W+'Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Drums).wav',dtype='float32')
def load(f):
    z,s=sf.read(W+'Samples/'+f,dtype='float32'); z=np.stack([z,z],1) if z.ndim==1 else z[:,:2]
    if s!=sr: z=np.stack([librosa.resample(z[:,c],orig_sr=s,target_sr=sr) for c in (0,1)],1)
    return z/np.abs(z).max()
def hits(f):
    m=mido.MidiFile(W+'Mezcla/'+f); t=0; o=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: o.append((t,msg.velocity))
    return o
out=np.zeros_like(dr)
for smp,mid,g in [('Radioking Snare3.wav','Golpes_caja.mid',0.5),('20 Inch Kick4.wav','Golpes_bombo.mid',0.6)]:
    z=load(smp)
    for t,v in hits(mid):
        a=int(t*sr); n=min(len(z),len(out)-a); out[a:a+n]+=z[:n]*g*(v/127)**1.5
s0,s1=int(60*sr),int(80*sr); sil=np.zeros((int(1.5*sr),2),dtype='float32')
fade=lambda x:(x*np.r_[np.linspace(0,1,2000),np.ones(len(x)-4000),np.linspace(1,0,2000)][:,None])
A=dr[s0:s1]; B=out[s0:s1]; C=out[s0:s1]+dr[s0:s1]*10**(-12/20)
seq=np.concatenate([fade(A/np.abs(A).max()*0.9),sil,fade(B/np.abs(B).max()*0.9),sil,fade(C/np.abs(C).max()*0.9)])
sf.write(W+'Separacion_WAV/Comparar_samples_v2_A-B-C.wav',seq,sr,subtype='PCM_24')
# version C2: original only above 6 kHz (hi-hat/cymbals), samples on top
sos=ss.butter(4,6000,'highpass',fs=sr,output='sos'); hp=ss.sosfilt(sos,dr[s0:s1],axis=0).astype('float32')
C2=out[s0:s1]+hp*10**(-3/20)
seq=np.concatenate([fade(A/np.abs(A).max()*0.9),sil,fade(B/np.abs(B).max()*0.9),sil,fade(C2/np.abs(C2).max()*0.9)])
sf.write(W+'Separacion_WAV/Comparar_samples_v2_A-B-C.wav',seq,sr,subtype='PCM_24')
