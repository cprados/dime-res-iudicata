import numpy as np, soundfile as sf
SR=44100; mp=np.load('map.npy'); T=lambda t:float(np.interp(t,mp[:,0],mp[:,1]))
SEMI=[(157.69,157.945),(159.075,159.40),(218.645,218.90),(233.85,234.085),(248.93,249.215)]
FINO=[(170.98,171.17,36),(189.74,190.02,34),(212.755,212.875,29),(226.02,226.165,29)]
def f0(z,t,lo,hi):
    N=3528; i=int(t*SR)-N//2; b=z[i:i+N]; L=np.arange(int(SR/hi),int(SR/lo)+1); o=np.array([(b*z[i+l:i+l+N]).sum()/np.sqrt((b*b).sum()*(z[i+l:i+l+N]**2).sum()+1e-12) for l in L]); k=o.argmax(); return 69+12*np.log2(SR/L[k]/440),o[k]
if __name__=="__main__":
  old=sf.read('old_Bajo.wav')[0].mean(1); new=sf.read('dm_bass.wav')[0].mean(1)
  print('minuto CD | nuevo | nota vieja corregida | nota nueva (+0.30 por afinacion) periodicidad')
  for a,b,*n in SEMI+FINO:
      c=n[0] if n else 33.6; lo,hi=440*2**((c-2.2-69)/12),440*2**((c+2.2-69)/12)
      g=np.linspace(a+.05,b-.03,6); A,B=T(a),T(b); h=np.linspace(A+.05,B-.03,6)
      u=[f0(old,t,lo,hi)[0] for t in g]; v=[f0(new,t,lo,hi) for t in h]
      print(f'{a:7.2f} | {A//60:.0f}:{A%60:05.2f} | {np.median(u):.2f} | {np.median([q[0] for q in v])+.30:.2f}  per {np.median([q[1] for q in v]):.2f} | trayecto',np.round([q[0]+.3 for q in v],2))
