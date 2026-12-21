import soundfile as sf, numpy as np, scipy.signal as ss, re, os
B='C:/Users/grupo/OneDrive/Escritorio/Dime/'
t=open(B+'Mezcla/Dime - Mezcla.rpp',encoding='utf-8',errors='replace').read()
fs=[]
for m in re.findall(r'FILE "([^"]+)"',t):
    p=m if os.path.isabs(m) else os.path.join(B+'Mezcla',m)
    if p not in fs and p.lower().endswith(('.wav','.mp3')): fs.append(p)
for p in [B+'Mezcla/Dime (remaster 2026) v2.wav',B+'CD/09 Dime (CD).wav']+fs:
    try: x,sr=sf.read(p,dtype='float32')
    except Exception as e: print(p,e); continue
    if x.ndim<2: print(os.path.basename(p)[:50],'MONO'); continue
    if len(x)>60*sr: x=x[31*sr:261*sr]
    L,R=x[:,0],x[:,1]; o=[]
    for a,b in [(40,150),(150,2000),(2000,6000),(6000,15000)]:
        s=ss.butter(4,[a,b],'band',fs=sr,output='sos'); l=ss.sosfilt(s,L); r=ss.sosfilt(s,R)
        o.append('%6.1f'%(10*np.log10((((l-r)**2).mean()+1e-15)/(((l+r)**2).mean()+1e-15))))
    print('%-50s corr %.2f  L-R %+.1f dB | S/M'%(os.path.basename(p)[:50],np.corrcoef(L,R)[0,1],10*np.log10((L**2).mean()/(R**2).mean())),*o)
