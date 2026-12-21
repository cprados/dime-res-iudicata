import soundfile as sf,numpy as np,scipy.signal as ss
W='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/'
F={'NoReverb':W+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav','Vocals':W+'1_09 Dime (CD)_(Vocals).wav'}
bins=np.arange(-12,25,2)
for n,p in F.items():
    for s,a,b in (('intro',5,29),('estrofa1',31,61),('estr1',62,76),('estr2 a',107,122),('estr2 b',122,138),('estr3',175,205)):
        x,sr=sf.read(p,dtype='float32',start=a*44100,frames=(b-a)*44100)
        f,t,Z=ss.stft(x.T,sr,nperseg=4096,noverlap=3072); k=(f>200)&(f<5000); L,R=Z[0][k],Z[1][k]
        P=abs(L)**2+abs(R)**2; r=20*np.log10((abs(L)+1e-9)/(abs(R)+1e-9)); m=P>P.max()*1e-4
        h,_=np.histogram(r[m],bins,weights=P[m]); c=np.real(L*np.conj(R))/(abs(L)*abs(R)+1e-12)
        print('%-9s %-9s'%(n,s),'fase %.2f |'%((c*P)[m].sum()/P[m].sum()),' '.join('%d:%d'%(b,100*v/h.sum()) for b,v in zip(bins,h) if v/h.sum()>.015))
