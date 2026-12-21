import sys; sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/run8')
import numpy as np
from cor import load,track
from caida import pist
tag,t0,a,b=sys.argv[1],*map(float,sys.argv[2:])
l,c=load(tag,t0); t,m,e=pist(l,t0,a,min(b,t0+len(l)/44100-.05),110,700); T=track(c,t0,lo=139,hi=162); C=1200*np.log2(T[:,1]/146.832)
i=0
while i<len(m)-12:
    d=np.abs(m[i:i+6]-62)<.7
    if d.sum()>=5 and e[i]>-36:
        j=i
        while j<len(m) and (abs(m[j]-62)<.7 or m[j]!=m[j]): j+=1
        g=np.nanmedian(m[j:j+15]) if j<len(m)-3 else np.nan; tb=t[min(j,len(t)-1)]
        k=(T[:,0]>t[i]-.05)&(T[:,0]<tb+.75)
        print('%s PRIN Re4 %.2f-%.2f -> %.1f | CORO %s'%(tag,t[i],tb,g,' '.join('%+.0f%s%d'%(x,'' if q>3 else '?',v) for x,q,v in zip(C[k],T[k,2],T[k,3]))))
        i=j+3
    else: i+=1
