import numpy as np, soundfile as sf, scipy.signal as ss, mido, librosa
W='C:/Users/grupo/OneDrive/Escritorio/Dime/'; P=W+'Separacion_WAV/2_Bateria_piezas/1_1_09 Dime (CD)_(Drums)_'
def det(name,rel,minsep,hp=None):
    x,sr=sf.read(P+f'({name}).wav',dtype='float64'); x=x.mean(1)
    if hp: x=ss.sosfilt(ss.butter(4,hp,'highpass',fs=sr,output='sos'),x)
    env=np.abs(ss.hilbert(x)); k=int(0.002*sr); env=np.convolve(env,np.ones(k)/k,'same'); e=env[::int(0.001*sr)]
    ref=np.percentile(e,99.5); thr=ref*10**(rel/20)
    pk,_=ss.find_peaks(e,height=thr,distance=int(minsep*1000),prominence=thr*0.6)
    pk=pk[pk>29500]; v=20*np.log10(e[pk]/ref); return pk/1000.0, v
hh,hv=det('Hi-Hat',-14,0.09,5000); cr,cv=det('Crash',-6,0.6)
print('charles',len(hh),' platos',len(cr))
d=np.diff(hh); print('intervalos charles',np.round(np.percentile(d,[10,25,50,75,90]),3))
np.save('hh.npy',np.c_[hh,hv]); np.save('cr.npy',np.c_[cr,cv])
dr,sr=sf.read(W+'Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Drums).wav',dtype='float32')
def load(f):
    z,s=sf.read(W+'Samples/'+f,dtype='float32'); z=np.stack([z,z],1) if z.ndim==1 else z[:,:2]
    if s!=sr: z=np.stack([librosa.resample(z[:,c],orig_sr=s,target_sr=sr) for c in (0,1)],1)
    return z/np.abs(z).max()
def midi(f):
    m=mido.MidiFile(W+'Mezcla/'+f); t=0; o=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: o.append((t,msg.velocity/127))
    return o
out=np.zeros_like(dr)
def put(z,ev,g,maxlen=None):
    z=z[:maxlen] if maxlen else z
    for t,a in ev:
        i=int(t*sr); n=min(len(z),len(out)-i); out[i:i+n]+=z[:n]*g*a**1.5
put(load('Radioking Snare3.wav'),midi('Golpes_caja.mid'),0.5)
put(load('20 Inch Kick4.wav'),midi('Golpes_bombo.mid'),0.6)
B=out.copy()
put(load('Flat Hats 14 Inch Closed3.wav'),[(t,10**(v/40)) for t,v in zip(hh,hv)],0.18,int(0.25*sr))
put(load('HHXtreme Crash 19 Inch4.wav'),[(t,10**(v/40)) for t,v in zip(cr,cv)],0.22)
s0,s1=int(60*sr),int(80*sr); sil=np.zeros((int(1.5*sr),2),dtype='float32')
fade=lambda x:(x*np.r_[np.linspace(0,1,2000),np.ones(len(x)-4000),np.linspace(1,0,2000)][:,None])
nrm=lambda x:fade(x/np.abs(x).max()*0.9)
sf.write(W+'Separacion_WAV/Comparar_samples_v3_B-D.wav',np.concatenate([nrm(B[s0:s1]),sil,nrm(out[s0:s1])]),sr,subtype='PCM_24')
print('hecho')
