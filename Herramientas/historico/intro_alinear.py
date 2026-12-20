import numpy as np, librosa
B='C:/Users/grupo/OneDrive/Escritorio/Dime/'; I=B+'Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_('; Mv=B+'09-dime_bs6stem_mt_0_'
sr=22050; hop=64; fr=sr/hop; D=40
ld=lambda p: librosa.load(p,sr=sr,mono=True,duration=D)[0]
cd=sum(ld(I+k+').wav') for k in ['Bass','Guitar','Piano','Other'])
mp=sum(ld(Mv+k+'.mp3') for k in ['bass','guitar','piano','other'])
A=librosa.onset.onset_strength(y=cd,sr=sr,hop_length=hop); M=librosa.onset.onset_strength(y=mp,sr=sr,hop_length=hop)
wm=np.load('warp_map.npy'); f=lambda t: np.interp(t,wm[:,0],wm[:,1])
print('mapa actual en t=1,10,20,29: ',[round(f(t)-t,3) for t in (1,10,20,29)])
pts=[]
for t in np.arange(0.5,33,1.0):
    a=A[int(t*fr):int((t+4)*fr)]; c=f(t); best=None
    for k in range(int((c-0.3)*fr),int((c+0.3)*fr)):
        b=M[k:k+len(a)]
        if k<0 or len(b)<len(a): continue
        v=np.dot(a-a.mean(),b-b.mean())/(a.std()*b.std()*len(a)+1e-9)
        if best is None or v>best[0]: best=(v,k/fr)
    pts.append((t+2,best[1]+2,best[0])); print('CD %5.1f -> MP3 %7.3f (mapa %7.3f, dif %+5.0f ms) corr %.2f'%(t+2,best[1]+2,f(t+2),1000*(best[1]+2-f(t+2)),best[0]))
np.save('intro_pts.npy',np.array(pts))
