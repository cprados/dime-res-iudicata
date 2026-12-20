import numpy as np, librosa, soundfile as sf, scipy.signal as ss, subprocess
from scipy.ndimage import gaussian_filter1d
B='C:/Users/grupo/OneDrive/Escritorio/Dime/'; SW=B+'Separacion_WAV/'; Mv=B+'09-dime_bs6stem_mt_0_'; K=SW+'7_Teclados_xlance/'
wm=np.load('warp_map.npy'); p=np.load('intro_pts.npy'); p=p[(p[:,2]>0.25)&(p[:,0]<30)]
tg=wm[:,0]; base=wm[:,1]; d=np.interp(tg,p[:,0],p[:,1]-np.interp(p[:,0],tg,base)); d=gaussian_filter1d(d,4)*np.clip((31-tg)/2,0,1)
sr=44100; U=4; L=int(37*sr); t=np.arange(L)/sr; pos=np.interp(t,tg,base+d)*sr*U
def warp(name):
    y,_=librosa.load(Mv+name+'.mp3',sr=sr,mono=False,duration=40); o=np.zeros((L,2),'float32')
    for c in range(2):
        up=ss.resample_poly(y[c],U,1).astype('float32'); o[:,c]=np.interp(pos,np.arange(len(up)),up,left=0,right=0)
    return o
ins=warp('instrum'); syn=warp('piano')+warp('other')
fo=np.clip((29.2-t)/0.4,0,1)[:,None]                      # full instrumental until the drum fill (29.25)
ft=(1-fo)*np.where(t<29.5,1.0,np.clip(1-(t-29.5)/5.5,0,1)**2)[:,None]  # synth tail takes over, fades by 35 s
x=ins*fo+syn*ft
sf.write(K+'Intro_v8_MP3_instrum.wav',x,sr,subtype='FLOAT')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',K+'Intro_v8_MP3_instrum.wav','-af','equalizer=f=3500:t=q:w=0.8:g=3,highshelf=f=6000:g=5','-c:a','pcm_f32le',K+'Intro_v8_MP3_instrum_brillo.wav'],check=True)
E=sf.read(K+'Intro_v8_MP3_instrum_brillo.wav',dtype='float32')[0]
def seg(path,b):
    q=sf.read(path,dtype='float32',frames=b)[0][:,:2]; o=np.zeros((b,2),'float32'); o[:len(q)]=q; return o
b=int(42*sr); tt=np.arange(b)/sr; gate=np.clip((tt-29.0)/0.03,0,1)[:,None].astype('float32')
band=seg(SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav',b)+(seg(SW+'1_Instrumentos/1_09 Dime (CD)_(Guitar).wav',b)*0.9+seg(SW+'1_Instrumentos/1_09 Dime (CD)_(Bass).wav',b)+seg(SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav',b)*0.9)*gate+seg(SW+'9_Bateria_MP3_sincronizada.wav',b)
pad=lambda q: np.r_[q,np.zeros((b-len(q),2),'float32')] if len(q)<b else q[:b]
A=band+pad(x); Bm=band+pad(E); m=max(np.abs(A).max(),np.abs(Bm).max())/0.9; sil=np.zeros((int(1.5*sr),2),'float32')
sf.write(SW+'Comparar_intro_instrum_MP3.wav',np.concatenate([A/m,sil,Bm/m]),sr,subtype='PCM_24')
print('ok')
