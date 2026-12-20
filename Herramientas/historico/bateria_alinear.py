import numpy as np, librosa, soundfile as sf, scipy.signal as ss
from scipy.ndimage import gaussian_filter1d, median_filter
B='C:/Users/grupo/OneDrive/Escritorio/Dime'
p=np.load('warp_pts.npy'); t,m,c=p.T
lin=np.polyfit(t,m,1); r=m-np.polyval(lin,t)
med=median_filter(r,7,mode='nearest'); ok=(np.abs(r-med)<0.02)&(c>0.35)
print('puntos usados %d/%d'%(ok.sum(),len(ok)))
tg=np.arange(0,278.0,0.5); rg=np.interp(tg,t[ok],r[ok])
rg=gaussian_filter1d(rg,sigma=6)  # 3 s
np.save('warp_map.npy',np.c_[tg,np.polyval(lin,tg)+rg])
sr=44100; U=4
y,_=librosa.load(B+'/09-dime_bs6stem_mt_0_drums.mp3',sr=sr,mono=False)
L=int(277.87*sr); tt=np.arange(L)/sr
pos=np.interp(tt,tg,np.polyval(lin,tg)+rg)*sr*U
out=np.zeros((L,2),'float32')
for ch in range(2):
    up=ss.resample_poly(y[ch],U,1).astype('float32')
    out[:,ch]=np.interp(pos,np.arange(len(up)),up,left=0,right=0)
    del up
fade=np.clip((tt-28.3)/0.3,0,1).astype('float32')[:,None]; out*=fade
sf.write(B+'/Separacion_WAV/9_Bateria_MP3_sincronizada.wav',out,sr,subtype='FLOAT')
print('escrito')
