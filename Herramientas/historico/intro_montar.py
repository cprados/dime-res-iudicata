import numpy as np, soundfile as sf, scipy.signal as ss, subprocess
SW='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/'; I=SW+'1_Instrumentos/1_09 Dime (CD)_('
sr=44100; L=int(37*sr); t=np.arange(L)/sr
rd=lambda k: sf.read(I+k+').wav',dtype='float32',frames=L)[0]
def eq(x,name):
    sf.write('tmp_in.wav',x,sr,subtype='FLOAT')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','tmp_in.wav','-af','equalizer=f=3500:t=q:w=0.8:g=3,highshelf=f=6000:g=5','-c:a','pcm_f32le',name],check=True)
    return sf.read(name,dtype='float32')[0]
lp=lambda x,f: ss.sosfiltfilt(ss.butter(6,f,'lowpass',fs=sr,output='sos'),x,axis=0).astype('float32')
f1=np.clip((29.5-t)/0.5,0,1)[:,None]; f2=(np.where(t<29.5,1.0,np.clip(1-(t-29.5)/5.5,0,1)**2))[:,None]
bg=eq(rd('Bass')+rd('Guitar'),'tmp_bg.wav')*f1; pi=eq(rd('Piano'),'tmp_pi.wav')*f2; oth=rd('Other')
B=bg+pi+lp(oth,3500)*np.where(t<29.0,0.0,1.0)[:,None]*f2*np.clip((t-29.0)/0.4,0,1)[:,None]   # sin Other en la intro; cola filtrada
C=bg+pi+lp(oth,3500)*f2                                                                      # Other filtrado todo el rato
sf.write(SW+'7_Teclados_xlance/Intro_v6_sin_other.wav',B,sr,subtype='FLOAT')
sf.write(SW+'7_Teclados_xlance/Intro_v6_other_filtrado.wav',C,sr,subtype='FLOAT')
A=sf.read(SW+'7_Teclados_xlance/Intro_v5_cola_larga.wav',dtype='float32',frames=L)[0]
a,b=int(19*sr),int(34*sr); m=max(np.abs(x[a:b]).max() for x in (A,B,C))/0.9; sil=np.zeros((int(1.5*sr),2),'float32')
sf.write(SW+'Comparar_intro_distorsion_A-B-C.wav',np.concatenate([A[a:b]/m,sil,B[a:b]/m,sil,C[a:b]/m]),sr,subtype='PCM_24')
