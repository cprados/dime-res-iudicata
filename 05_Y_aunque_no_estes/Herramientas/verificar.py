import numpy as np, soundfile as sf
from bajo import T
SR=44100; x=sf.read('new.wav')[0]; y=sf.read('corr.wav')[0]; D3=146.832
def lev(z,a,b,f,M=1<<18):
    s=z[int(a*SR):int(b*SR)].mean(1); S=np.abs(np.fft.rfft(s*np.hanning(len(s)),M))/len(s)*4; k=f*M/SR; w=int(max(1.2,f*.004)*M/SR); return 20*np.log10(S[int(k)-w:int(k)+w].max()+1e-9)
print('En la mezcla completa: energia del coro alto (arm. 4,5,8) en la altura vieja y en la nueva, antes->despues')
for a,b,c in((63.75,64.30,42),(71.45,72.05,45),(110.45,111.05,47),(118.1,118.65,47),(133.55,134.2,43),(135.55,136.4,41),(187.45,188.0,43),(189.35,190.4,39),(195.3,195.95,38),(202.95,203.55,55)):
    r=[]
    for h in(4,5,8):
        f1=h*D3*2**((c-30)/1200); f2=h*D3*2**(-28/1200); r.append('x%d alta %.0f>%.0f ok %.0f>%.0f'%(h,lev(x,a,b,f1),lev(y,a,b,f1),lev(x,a,b,f2),lev(y,a,b,f2)))
    print(f'{int(a//60)}:{a%60:05.2f}',' | '.join(r))
print('Bajo: La (x1,x2,x3) -> La#')
for a,b in((161.13,161.32),(162.5,162.73),(222.83,223.05),(238.22,238.43),(253.58,253.76)):
    r=[]
    for h in(1,2,3):
        f=440*2**((32.83-69)/12)*h; r.append('La %.0f>%.0f La# %.0f>%.0f'%(lev(x,a,b,f),lev(y,a,b,f),lev(x,a,b,f*2**(1/12)),lev(y,a,b,f*2**(1/12))))
    print(f'{int(a//60)}:{a%60:05.2f}',' | '.join(r))
d=np.abs(y-x).max(1); print('muestras identicas (<1 LSB16): %.1f %%'%(100*(d<1/65536).mean()))
# clics: derivada segunda en los tramos tocados
for z,n in((x,'antes'),(y,'despues')): print(n,'max |d2|',np.abs(np.diff(z[d>1e-4],2,axis=0)).max().round(3))
