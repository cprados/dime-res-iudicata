import numpy as np, librosa, soundfile as sf, scipy.signal as ss, subprocess
from scipy.ndimage import gaussian_filter1d
B='C:/Users/grupo/OneDrive/Escritorio/Dime/'; SW=B+'Separacion_WAV/'; Mv=B+'09-dime_bs6stem_mt_0_'
wm=np.load('warp_map.npy'); p=np.load('intro_pts.npy'); p=p[(p[:,2]>0.25)&(p[:,0]<30)]
tg=wm[:,0]; base=wm[:,1].copy()
d=np.interp(tg,p[:,0],p[:,1]-np.interp(p[:,0],tg,base))
w=np.clip((31-tg)/2,0,1); d=gaussian_filter1d(d,4)*w   # intro correction, fading out by 31 s
mp_of=lambda t: np.interp(t,tg,base+d)
sr=44100; U=4; L=int(37*sr); t=np.arange(L)/sr; pos=mp_of(t)*sr*U
def warp(name):
    y,_=librosa.load(Mv+name+'.mp3',sr=sr,mono=False,duration=40); o=np.zeros((L,2),'float32')
    for c in range(2):
        up=ss.resample_poly(y[c],U,1).astype('float32'); o[:,c]=np.interp(pos,np.arange(len(up)),up,left=0,right=0)
    return o
bg=warp('bass')+warp('guitar'); syn=warp('piano')+warp('other')
f1=np.clip((29.5-t)/0.5,0,1)[:,None]; f2=(np.where(t<29.5,1.0,np.clip(1-(t-29.5)/5.5,0,1)**2))[:,None]
x=bg*f1+syn*f2
sf.write(SW+'7_Teclados_xlance/Intro_v7_MP3.wav',x,sr,subtype='FLOAT')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SW+'7_Teclados_xlance/Intro_v7_MP3.wav','-af','equalizer=f=3500:t=q:w=0.8:g=3,highshelf=f=6000:g=5','-c:a','pcm_f32le',SW+'7_Teclados_xlance/Intro_v7_MP3_brillo.wav'],check=True)
C=sf.read(SW+'7_Teclados_xlance/Intro_v6_other_filtrado.wav',dtype='float32',frames=L)[0]
E=sf.read(SW+'7_Teclados_xlance/Intro_v7_MP3_brillo.wav',dtype='float32',frames=L)[0]
a,b=0,int(35*sr); m=max(np.abs(q[a:b]).max() for q in (C,x,E))/0.9; sil=np.zeros((int(1.5*sr),2),'float32')
sf.write(SW+'Comparar_intro_CD_vs_MP3.wav',np.concatenate([C[a:b]/m,sil,x[a:b]/m,sil,E[a:b]/m]),sr,subtype='PCM_24')
# with the band, from 18 s, to judge sync
def seg(path,a,b):
    q=sf.read(path,dtype='float32',frames=b)[0][:,:2]; o=np.zeros((b,2),'float32'); o[:len(q)]=q; return o[a:b]
a,b=int(0*sr),int(42*sr); tt=np.arange(a,b)/sr; gate=np.clip((tt-29.0)/0.03,0,1)[:,None].astype('float32')
band=seg(SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav',a,b)+(seg(SW+'1_Instrumentos/1_09 Dime (CD)_(Guitar).wav',a,b)*0.9+seg(SW+'1_Instrumentos/1_09 Dime (CD)_(Bass).wav',a,b)+seg(SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav',a,b)*0.9)*gate+seg(SW+'9_Bateria_MP3_sincronizada.wav',a,b)
ee=np.zeros((b-a,2),'float32'); ee[:min(L,b)-a]=E[a:min(L,b)]
mix=band+ee; sf.write(SW+'Intro_MP3_con_voz_y_banda.wav',mix/np.abs(mix).max()*0.9,sr,subtype='PCM_24')
print('ok')
