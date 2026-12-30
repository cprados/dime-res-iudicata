import torch,soundfile as sf,numpy as np,time,sys,inspect
from audio_separator.separator.uvr_lib_v5.roformer.bs_roformer import BSRoformer
def load(f,hop):
    s=torch.load(f'modelos/{f}',map_location='cpu',weights_only=True)
    s=s.get('state_dict',s)
    fb=[v.shape[1]//4 for k,v in s.items() if k.startswith('band_split.to_features') and k.endswith('1.weight')]
    m=BSRoformer(dim=256,depth=12,stereo=True,num_stems=1,time_transformer_depth=1,freq_transformer_depth=1,freqs_per_bands=tuple(fb),dim_head=64,heads=8,flash_attn=True,stft_n_fft=2048,stft_hop_length=hop,stft_win_length=2048,stft_normalized=False,mask_estimator_depth=2)
    print(m.load_state_dict(s,strict=False)); return m.eval()
def sep(m,x,C,ov=2,log=None):
    st=C//ov; n=len(x); X=np.pad(x,((C,C),(0,0))); o=np.zeros_like(X); w=np.zeros((len(X),1),'f4'); win=np.hanning(C+2)[1:-1].astype('f4')[:,None]; T=time.time(); P=list(range(0,len(X)-C+1,st))
    for i,a in enumerate(P):
        z=X[a:a+C]
        if np.abs(z).max()>1e-5:
            with torch.inference_mode(): y=m(torch.from_numpy(z.T.copy())[None]); 
            y=y.reshape(2,-1).numpy().T; o[a:a+C][:len(y)]+=y*win[:len(y)]
        w[a:a+C]+=win
        if log and i%5==0: print(log,i,len(P),round(time.time()-T),flush=True)
    return (o/np.maximum(w,1e-6))[C:C+n]
if __name__=='__main__':
    x,s=sf.read('new.wav',dtype='float32'); q=x[60*s:76*s]
    for hop in (441,512):
        m=load('karaoke_bs_roformer_anvuew.ckpt',hop); t=time.time(); y=sep(m,q,8*s,1); print(hop,'t',time.time()-t,'voz',20*np.log10(y.std()),'resto',20*np.log10((q-y).std())); sf.write(f't_kar{hop}.wav',y,s)
