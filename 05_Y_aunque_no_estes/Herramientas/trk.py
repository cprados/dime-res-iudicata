import numpy as np, soundfile as sf, scipy.signal as ss
SR=44100; mp=np.load('map.npy'); T=lambda t:float(np.interp(t,mp[:,0],mp[:,1])); D3=146.832
N=[(61.5,62.15),(63.42,64.15),(69.10,69.80),(71.08,71.95),(107.6,108.3),(109.5,110.25),(115.2,115.82),(117.13,117.95),(122.82,123.65),(124.85,125.7),(130.45,131.2),(132.38,133.1),(177.8,178.5),(183.68,184.35),(185.5,186.35),(191.42,192.15),(193.3,193.95),(199.03,199.7),(200.9,201.38)]
v=sf.read('dm_vocals.wav')[0]; l=sf.read('kar_lead.wav')[0]; c=v-l
CG=np.arange(-80,141,4)
def track(z,A,B,hs=range(3,13),step=.04,W=.14,base=D3):
    z=z.mean(1); n=int(W*SR); M=1<<16; w=np.hanning(n); o=[]
    for t in np.arange(A,B,step):
        i=int((t-W/2)*SR); s=z[i:i+n]; S=np.abs(np.fft.rfft(s*w,M)); f=np.arange(len(S))*SR/M
        q=[sum(np.sqrt(np.interp(h*base*2**(g/1200),f,S)) for h in hs)-.5*sum(np.sqrt(np.interp(h*base*2**((g+d)/1200),f,S)) for h in hs for d in(-110,110)) for g in CG]
        # contraste frente a la media
        k=int(np.argmax(q)); o.append((t,CG[k],q[k]/(np.abs(q).mean()+1e-9),20*np.log10(np.sqrt((s**2).mean())+1e-9)))
    return np.array(o)
if __name__=='__main__':
    for a,b in N:
        A,B=T(a)-.25,T(b)+.25; k=track(c,A,B); print(f'CD {a:6.2f} {int(A//60)}:{A%60:05.2f}',' '.join('%d'%(g+30) for g in k[:,1]),'\n    niv',' '.join('%d'%g for g in k[:,3]))
