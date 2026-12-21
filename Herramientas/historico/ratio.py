import soundfile as sf,numpy as np,scipy.signal as ss,sys
S='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/'
sos=ss.butter(4,[250,5000],'band',fs=44100,output='sos')
for v in sys.argv[1:]:
    x,sr=sf.read(S+f'v4_{v}voz.wav',dtype='float32'); y,_=sf.read(S+f'v4_{v}ban.wav',dtype='float32')
    x=ss.sosfilt(sos,x,axis=0);y=ss.sosfilt(sos,y,axis=0)
    r=lambda z,a,b:10*np.log10((z[int(a*sr):int(b*sr)]**2).sum(1).mean()+1e-12)
    print(v,'len',len(x)/sr)
    for a,b in [(8,29),(23,29),(31,34),(34,38),(38,45),(45,61),(62,75)]: print('  %d-%d voz %.1f banda %.1f  dif %+.1f'%(a,b,r(x,a,b),r(y,a,b),r(x,a,b)-r(y,a,b)))
