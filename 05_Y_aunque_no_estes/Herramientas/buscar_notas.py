import numpy as np, soundfile as sf, librosa, sys
SR=22050; mp=np.load('map.npy'); inv=lambda t:float(np.interp(t,mp[:,1],mp[:,0])); T=lambda t:float(np.interp(t,mp[:,0],mp[:,1]))
def L(f): y,_=librosa.load(f,sr=SR,mono=True); return y
NM='Do Do# Re Re# Mi Fa Fa# Sol Sol# La La# Si'.split()
def notes(y,lo,hi,minlev,mind,fl):
    f,v,p=librosa.pyin(y,fmin=lo,fmax=hi,sr=SR,frame_length=fl,hop_length=256,resolution=.05); m=69+12*np.log2(f/440)+.30
    rms=20*np.log10(librosa.feature.rms(y=y,frame_length=fl,hop_length=256)[0]+1e-9); n=min(len(m),len(rms)); o=[]; i=0
    ok=v[:n]&(rms[:n]>minlev)
    while i<n:
        if not ok[i]: i+=1; continue
        j=i
        while j+1<n and ok[j+1] and abs(m[j+1]-np.median(m[i:j+1]))<.6: j+=1
        if (j-i)*256/SR>=mind: 
            k=m[i:j+1]; k=k[len(k)//5:]; q=np.median(k); o.append((i*256/SR,(j-i)*256/SR,q,np.median(rms[i:j+1])))
        i=j+1
    return o
if sys.argv[1]=='coro':
    c=L('dm_vocals.wav')-L('kar_lead.wav'); 
    for t,d,q,r in notes(c,100,500,-31,.22,2048): print(f'{int(t//60)}:{t%60:05.2f} (CD {inv(t):6.1f}) {d:.2f}s {NM[round(q)%12]}{round(q)//12-2} {100*(q-round(q)):+.0f} {r:.0f}dB')
else:
    o=notes(L('dm_bass.wav'),30,260,-30,.09,4096); np.save('bajo_notas.npy',np.array(o)); q=np.array(o); print(len(o),'notas; centro',100*np.median(q[:,2]-np.round(q[:,2])))
    d=100*(q[:,2]-np.round(q[:,2])); d-=np.median(d); 
    for (t,l,a,r),e in zip(o,d):
        if abs(e)>28: print(f'{int(t//60)}:{t%60:05.2f} (CD {inv(t):6.1f}) {l:.2f}s {NM[round(a)%12]}{round(a)//12-2} {e:+.0f} {r:.0f}dB')
