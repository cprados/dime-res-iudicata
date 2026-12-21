import sys; sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/run8')
import numpy as np,librosa,warnings; warnings.filterwarnings('ignore')
from cor import load
N='C C# D Eb E F F# G Ab A Bb B'.split()
def nn(m): r=int(round(m)); return '%s%d%+03d'%(N[r%12],r//12-1,round(100*(m-r)))
def pist(z,t0,a,b,lo,hi):
    i=int((a-t0)*44100); y=z.mean(1)[max(i,0):int((b-t0)*44100)]; y=librosa.resample(y,orig_sr=44100,target_sr=22050)
    f,v,p=librosa.pyin(y,fmin=lo,fmax=hi,sr=22050,frame_length=1024,hop_length=220); e=20*np.log10(librosa.feature.rms(y=y,frame_length=1024,hop_length=220)[0]+1e-9)
    return a+np.arange(len(f))*220/22050,69+12*np.log2(f/440),e
if __name__=='__main__':
    for tag,t0,a in [(u.split(':')[0],float(u.split(':')[1]),float(u.split(':')[2])) for u in sys.argv[1:]]:
        l,c=load(tag,t0); print('\n###',a)
        for nm,z in (('PRIN',l),('CORO',c)):
            t,m,e=pist(z,t0,a-.7,a+1.0,110,700)
            print(nm,' '.join('%.2f:%s(%d)'%(t[i],nn(m[i]) if m[i]==m[i] else '--',e[i]) for i in range(0,len(t),5) if e[i]>-45))
