import soundfile as sf,numpy as np
W='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/'
N='C C# D Eb E F F# G Ab A Bb B'.split()
F=['7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav','1_Instrumentos/1_09 Dime (CD)_(Guitar).wav','1_Instrumentos/1_09 Dime (CD)_(Bass).wav']
for a,b in ((107.9,108.3),(109.6,110.2),(115.2,115.8),(117.2,117.9),(122.8,123.5),(124.8,125.3),(130.5,131.2),(132.65,133.0)):
    o=[]
    for f in F:
        x,sr=sf.read(W+f,start=int(a*44100),frames=int((b-a)*44100)); x=x.mean(1); X=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<17))**2; fr=np.arange(len(X))*sr/(1<<17)
        k=(fr>(35 if 'Bass' in f else 90))&(fr<(250 if 'Bass' in f else 1200)); m=(np.round(69+12*np.log2(fr[k]/440)).astype(int))%12
        c=np.bincount(m,X[k],12); c/=c.max(); o.append(' '.join('%s%.2f'%(N[i],c[i]) for i in np.argsort(-c)[:5])+'  [Re %.2f Mib %.2f]'%(c[2],c[3]))
    print(a,'| tecl',o[0],'| guit',o[1],'| bajo',o[2])
