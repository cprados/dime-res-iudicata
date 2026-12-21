import sys; sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/run')
import numpy as np
from cor import load,track
N='C C# D Eb E F F# G Ab A Bb B'.split()
for tag,t0,a,b in (('tm1',104,104.5,118.5),('tm',118,118.5,131.45),('tm3',129.5,131.45,141)):
    l,c=load(tag,t0)
    for nm,z in (('coro',c),('lead',l)):
        T=track(z,t0,lo=120,hi=420,H=(1,2,3,4)); m=69+12*np.log2(T[:,1]/440); i=0
        while i<len(T):
            j=i+1
            while j<len(T) and abs(m[j]-np.median(m[i:j]))<.35 and T[j,2]>2.2 and T[j,3]>-32: j+=1
            if j-i>=6 and a<=T[i,0]<b:
                q=np.median(m[i:j]); r=int(round(q)); print(nm,'%.2f-%.2f %s%d %+d'%(T[i,0],T[j-1,0],N[r%12],r//12-1,100*(q-r)))
            i=j
