import numpy as np, librosa
B='C:/Users/grupo/OneDrive/Escritorio/Dime'; sr=22050; hop=64; fr=sr/hop
def env(p):
    y,_=librosa.load(p,sr=sr,mono=True); return librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
A=env(B+'/Separacion_WAV/1_Instrumentos/1_09 Dime (CD)_(Drums).wav'); M=env(B+'/Separacion_WAV/9_Bateria_MP3_sincronizada.wav')
res=[]
for t in np.arange(30,268,2.0):
    a=A[int(t*fr):int((t+4)*fr)]; best=None
    for k in range(-20,21):
        b=M[int(t*fr)+k:int(t*fr)+k+len(a)]
        v=np.dot(a-a.mean(),b-b.mean())/(a.std()*b.std()*len(a)+1e-9)
        if best is None or v>best[0]: best=(v,k/fr*1000)
    res.append((t,best[1],best[0]))
r=np.array(res); good=r[r[:,2]>0.35]
print('desfase restante (ms): mediana %.1f, |p90| %.1f, máx %.1f  (%d tramos)'%(np.median(good[:,1]),np.percentile(np.abs(good[:,1]),90),np.abs(good[:,1]).max(),len(good)))
for q in r[::10]: print('  %5.0f s  %+5.1f ms  corr %.2f'%tuple(q))
