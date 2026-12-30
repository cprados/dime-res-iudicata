# mapa fino CD->nuevo por ataques de bateria+bajo (envolvente espectral), y afinacion local
import numpy as np, soundfile as sf, scipy.signal as ss
from scipy.ndimage import median_filter,gaussian_filter1d
R=11025
ld=lambda p:ss.resample_poly(sf.read(p,dtype='float32')[0].mean(1),1,4)
n,c=ld('new.wav'),ld('cd.wav'); H=55
def fl(x):
    f,t,Z=ss.stft(x,R,nperseg=512,noverlap=512-H); S=np.log1p(200*np.abs(Z)); d=np.maximum(np.diff(S,axis=1),0); d=np.add.reduceat(d,range(0,257,8),axis=0); return d-d.mean(1,keepdims=True)
F,G=fl(n),fl(c); r=R/H; P=[]
for t in np.arange(2,272,1.):
    g=1.35+.0128*t; W=int(6*r); a=int((t-3)*r); 
    if a<0:a=0
    x=G[:,a:a+W]; b=int((a/r+g-.35)*r); y=F[:,max(b,0):b+W+int(.7*r)]
    W2=x.shape[1]; q=sum(ss.correlate(y[i],x[i],'valid',method='fft') for i in range(len(x))); e=np.sqrt((x**2).sum()*(y[:,:W2]**2).sum()); i=q.argmax(); P.append((a/r+W2/r/2,(b+i-a)/r,q[i]/e))
P=np.array(P); d=P[:,1]; ok=(np.abs(d-median_filter(d,9))<.03)&(P[:,2]>.2)
print('puntos buenos',ok.sum(),len(ok)); p=np.polyfit(P[ok,0],d[ok],1); print('pendiente %.5f, ordenada %.3f; residuo std %.3f s max %.3f'%(*p,(d[ok]-np.polyval(p,P[ok,0])).std(),abs(d[ok]-np.polyval(p,P[ok,0])).max()))
tg=np.arange(0,277,.5); dd=gaussian_filter1d(np.interp(tg,P[ok,0],d[ok]),3); np.save('map.npy',np.c_[tg,tg+dd])
for t in (5,30,62,76,108,137,160,175,206,240,265): print(t,round(float(np.interp(t,tg,tg+dd)),2),end=' | ')
print()
# relacion de tono local por espectro log
def sp(x,a,w=8):
    s=x[int(a*R):int((a+w)*R)]; f,Pp=ss.welch(s,R,nperseg=16384,noverlap=12288); lf=np.arange(0,4*1200)/1200; v=np.interp(130*2**lf,f,np.log(Pp+1e-9)); v-=gaussian_filter1d(v,60); return v
from collections import Counter
o=[]
for t in range(5,260,15):
    u,v=sp(c,t),sp(n,np.interp(t,tg,tg+dd)); L=range(-80,81); q=[np.corrcoef(u[100:-100],v[100+l:len(v)-100+l])[0,1] for l in L]; o.append((t,L[int(np.argmax(q))],round(max(q),2)))
print('tono nuevo-CD (centesimas):',o); print('mediana',np.median([a[1] for a in o]),'; por velocidad seria',1200*np.log2(1/(1+p[0])))
