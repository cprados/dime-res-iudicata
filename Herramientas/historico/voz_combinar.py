import numpy as np, soundfile as sf, subprocess, os
B='C:/Users/grupo/OneDrive/Escritorio/Dime'; sr=44100
def dec(p):
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2)
r,_=sf.read(f'{B}/Separacion_WAV/1_09 Dime (CD)_(Vocals).wav',dtype='float32')
d,_=sf.read(f'{B}/Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Vocals).wav',dtype='float32')
m=dec(f'{B}/09-dime_bs6stem_mt_0_vocals.mp3'); lu=int(np.load('align.npy')[0])
n=len(r); mm=np.zeros_like(r)
if lu>=0: mm[lu:lu+len(m)]=m[:n-lu]
else: mm[:len(m)+lu]=m[-lu:][:n]
d=d[:n]
h=441; k=n//h
E=lambda x:10*np.log10((x[:k*h]**2).mean(1).reshape(k,h).mean(1)+1e-12)
er,ed,em=E(r),E(d),E(mm)
loud=em>np.percentile(em,45)
gm=np.median((er-em)[loud]); gd=np.median((er-ed)[ed>np.percentile(ed,45)])
em2=em+gm; ed2=ed+gd
mm*=10**(gm/20); d*=10**(gd/20)
ref=np.maximum(em2,ed2)
diff=ref-er
w=np.clip((diff-3)/6,0,1)*(ref>np.percentile(er,30))
# smooth: fast attack, slower release (frames of 10 ms)
s=np.zeros_like(w); a,rl=0.5,0.12
for i in range(1,len(w)): s[i]=s[i-1]+(a if w[i]>s[i-1] else rl)*(w[i]-s[i-1])
useD=(ed2>=em2-3).astype(float)  # prefer CD-demucs when it has the sound
u=np.zeros_like(useD)
for i in range(1,len(u)): u[i]=u[i-1]+0.2*(useD[i]-u[i-1])
up=lambda v: np.repeat(v,h)[:n].reshape(-1,1) if len(np.repeat(v,h))>=n else np.pad(np.repeat(v,h),(0,n-k*h),mode='edge').reshape(-1,1)
W=up(s); U=up(u)
fill=U*d+(1-U)*mm
out=(1-W)*r+W*fill
O=f'{B}/Separacion_WAV/4_Voz_combinada'; os.makedirs(O,exist_ok=True)
sf.write(f'{O}/Voz_combinada.wav',out,sr,subtype='FLOAT')
print('nivel mvsep %+.1f dB, demucs %+.1f dB ajustados; tiempo rellenado (peso>0.5): %.1fs, de ello desde CD-demucs %.0f%%'%(gm,gd,(s>0.5).sum()*0.01,100*(u[s>0.5]>0.5).mean()))
print('pico', np.abs(out).max())
