import numpy as np, librosa
B='C:/Users/grupo/OneDrive/Escritorio/Dime'; sr=22050; hop=64; fr=sr/hop
def env(p):
    y,_=librosa.load(p,sr=sr,mono=True); return librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
A=env(B+'/Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Drums).wav'); M=env(B+'/09-dime_bs6stem_mt_0_drums.mp3')
print('duraciones: CD %.2f  MP3 %.2f'%(len(A)/fr,len(M)/fr))
i0,s0=np.load('drift.npy')
W=4.0; pts=[]
for t in np.arange(29,272,1.0):
    a=A[int(t*fr):int((t+W)*fr)]
    if a.std()<1e-3: continue
    c=t-(i0+s0*t); best=None
    for k in range(int((c-0.15)*fr),int((c+0.15)*fr)):
        b=M[k:k+len(a)]
        if k<0 or len(b)<len(a): continue
        v=np.dot(a-a.mean(),b-b.mean())/(a.std()*b.std()*len(a)+1e-9)
        if best is None or v>best[0]: best=(v,k/fr)
    if best: pts.append((t+W/2,best[1]+W/2,best[0]))
p=np.array(pts); np.save('warp_pts.npy',p)
lin=np.polyfit(p[:,0],p[:,1],1); res=(p[:,1]-np.polyval(lin,p[:,0]))*1000
print('velocidad media MP3/CD %.5f'%lin[0])
for q,r in zip(p[::6],res[::6]): print('CD %6.1f -> MP3 %7.3f  corr %.2f  desvío de la recta %+6.1f ms'%(q[0],q[1],q[2],r))
