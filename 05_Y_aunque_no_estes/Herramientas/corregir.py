"""Afina los coros (Re) y corrige notas del bajo DIRECTAMENTE sobre el máster de partida, sin remezclar.
salida = máster + (nota corregida - nota original), solo en esos instantes. Fuera de ellos el audio es idéntico.
Necesita: new.wav (máster), dm_vocals.wav y dm_bass.wav (htdemucs_6s), kar_lead.wav (karaoke_bs_roformer_anvuew), map.npy (tiempos CD -> máster)."""
import numpy as np, soundfile as sf, scipy.signal as ss, scipy.ndimage as nd
from trk import track,N as NC,T
from bajo import f0,SEMI,FINO
SR=44100; D3=146.832; REFC=-27
x,_=sf.read('new.wav'); coro=sf.read('dm_vocals.wav')[0]-sf.read('kar_lead.wav')[0]; bajo=sf.read('dm_bass.wav')[0]; n=len(x); dc=np.zeros_like(x); db_=np.zeros_like(x)
def istft(Z,kw,n):
    y=ss.istft(Z,**kw)[1][:,:n]; return np.pad(y,((0,0),(0,n-y.shape[1])))
print('COROS (centesimas respecto a la banda)')
lim=[T(a) for a,_ in NC]+[1e9]; hechos=[]
for i,(ta,tb) in enumerate(NC):
    if ta==177.8: continue                                  # ahi no hay coro
    A,B=T(ta)-.06,T(tb)+.02
    k=track(coro,A+.06,B+1.0,step=.02); g=k[:,1]; lv=k[:,3]; j0=(k[:,0]<B-.05)
    med=np.median(g[j0]); e=j0.sum()
    while e<len(k)-3 and np.abs(np.median(g[e:e+3])-med)<22 and lv[e]>lv[j0].max()-10: e+=1      # la nota sigue sonando
    B=k[e-1,0]+.02; g=g[:e]; tt=k[:e,0]; ok=np.abs(g-med)<40; g=np.interp(tt,tt[ok],g[ok]); g=nd.gaussian_filter1d(nd.median_filter(g.astype(float),7,mode='nearest'),2.5,mode='nearest')
    s0=int((A-.6)*SR); m=int((B-A+1.2)*SR); t=(s0+np.arange(m))/SR; C=coro[s0:s0+m].T
    ct=np.interp(t,tt,g); kw=dict(fs=SR,nperseg=4096,noverlap=4096-512); fr,tf,Z=ss.stft(C,**kw); F=D3*2**(np.interp(tf+s0/SR,tt,g)/1200)
    env=np.interp(tf+s0/SR,[A-.07,A,B,B+.09],[0,1,1,0]); ph=2*np.pi*np.cumsum(D3*(2**(REFC/1200)-2**(ct/1200)))/SR
    P0=np.zeros((2,m)); P1=np.zeros((2,m))
    for h in range(1,41):
        bw=max(24,h*D3*.02); M=np.clip((bw*1.35-np.abs(fr[:,None]-h*F[None]))/(bw*.35),0,1); Bn=istft(Z*(M*env)[None],kw,m); P0+=Bn; P1+=np.real(ss.hilbert(Bn,axis=1)*np.exp(1j*h*ph))
    dc[s0:s0+m]+=(P1-P0).T; hechos.append((ta,A,B,np.median(g)))
new_c=coro+dc
for ta,A,B,g in hechos:
    q=track(new_c,A+.1,B-.05,step=.02); print(f'  {int(A//60)}:{A%60:05.2f}-{B%60:05.2f}  {g+30:+.0f} -> {np.median(q[:,1])+30:+.0f}')
FA={212.755:(216.90,217.035),226.02:(230.305,230.425)}   # Fa cortos: bordes medidos a mano en este master
print('BAJO'); bm=bajo.mean(1); nt=np.load('bajo_notas.npy'); cen=lambda c:np.median(nt[(np.round(nt[:,2])==c)&(np.abs(nt[:,2]-c-.13)<.25),2])-.30
for a,b,*c in SEMI+FINO:
    if a==189.74: continue                                  # Si bemol: en este master ya esta afinado
    A,B=T(a),T(b)
    c0=c[0] if c else 33; lo,hi=(38,45.5) if a in FA else (440*2**((c0-1.75-69)/12),440*2**((c0+1.0-69)/12))
    # bordes de la nota en este master: donde la altura es estable
    g=np.arange(A-.06,B+.08,.01); fs=[f0(bm,t,lo,hi) for t in g]; p=np.array([q[0] for q in fs]); pr=np.array([q[1] for q in fs])
    cc=np.median(p[(g>A+.05)&(g<B-.03)]); good=(np.abs(p-cc)<.7)&(pr>.8); mid=np.abs(g-(A+B)/2).argmin(); u=v=mid
    while u>0 and good[u-1]: u-=1
    while v<len(g)-1 and good[v+1]: v+=1
    if c: tg=cen(c0); 
    else: tg=None
    a1,b1=max(g[u]-.02,A-.05),min(g[v]+.02,B+.06)
    if a in FA:
        a1,b1=FA[a]; gg=np.arange(a1+.02,b1-.015,.01); p=np.array([f0(bm,t,38,45.5)[0] for t in gg])
    else: gg=g[u:v+1]; p=p[u:v+1]
    p=nd.gaussian_filter1d(nd.median_filter(p,5,mode='nearest'),1,mode='nearest'); d=np.full(len(gg),1.) if tg is None else np.clip(tg-p,-.9,.9)
    s0=int((a1-.3)*SR); m=int((b1-a1+.6)*SR); t=(s0+np.arange(m))/SR; X=bajo[s0:s0+m].T
    pf=440*2**((np.interp(t,gg,p)-69)/12); r=2**(np.interp(t,gg,d)/12)-1; r[(t<a1-.02)|(t>b1+.02)]=0; ph=2*np.pi*np.cumsum(pf*r)/SR
    kw=dict(fs=SR,nperseg=4096,noverlap=4096-256); fr,tf,Z=ss.stft(X,**kw); F=np.interp(tf+s0/SR,t,pf); Y=np.zeros_like(X)
    for h in range(1,41):
        M=np.clip((.5*F[None]-np.abs(fr[:,None]-h*F[None]))/(.12*F[None])+.5,0,1)
        if h==1: M=np.maximum(M,fr[:,None]<F[None])
        Y+=np.real(ss.hilbert(istft(Z*M[None],kw,m),axis=1)*(np.exp(1j*h*ph)-1))
    w=.5-.5*np.cos(np.pi*np.interp(t,[a1-.008,a1+.008,b1-.008,b1+.008],[0,1,1,0])); db_[s0:s0+m]+=(Y*w).T
    z=(bajo[s0-SR:s0+m+SR]+db_[s0-SR:s0+m+SR]).mean(1); q=np.arange(a1+.04,b1-.03,.01); o=np.median([f0(z,tq-s0/SR+1,lo,hi*2**(1/12))[0] for tq in q])
    print(f'  {int(a1//60)}:{a1%60:05.2f}-{b1%60:05.2f}  {np.median(p)+.3:.2f} -> {o+.3:.2f}  objetivo {(tg if tg else np.median(p)+1)+.3:.2f}')
def informe(z,nom):
    w=np.abs(z).max(1)>1e-5; print(nom,'segundos tocados %.1f de %.0f'%(w.sum()/SR,n/SR))
informe(dc,'coros'); informe(db_,'bajo')
np.savez('deltas.npz',dc=dc.astype('f4'),db=db_.astype('f4'))
y=x+dc+db_; print('pico',np.abs(x).max(),'->',np.abs(y).max())
sf.write('corr.wav',y.astype('f4'),SR,subtype='FLOAT')
