import torch,soundfile as sf,numpy as np,time,sys
from fractions import Fraction
from demucs.htdemucs import HTDemucs
from demucs.apply import apply_model
torch.serialization.add_safe_globals([HTDemucs,Fraction])
p='modelos/5c90dfd2-34c22ccb.th'
k=torch.load(p,map_location='cpu',weights_only=True)
print(k['klass'],{a:b for a,b in k['kwargs'].items() if a in('sources','segment','channels')})
m=HTDemucs(*k['args'],**k['kwargs']); m.load_state_dict({a:b.float() for a,b in k['state'].items()}); m.eval()
x,s=sf.read('new.wav',dtype='float32'); w=torch.from_numpy(x.T.copy()); r=w.mean(0); w=(w-r.mean())/r.std()
t=time.time(); 
with torch.no_grad(): o=apply_model(m,w[None],shifts=1,split=True,overlap=.25)[0]
o=o*r.std()+r.mean(); print('t',time.time()-t)
S=0
for n,y in zip(m.sources,o): y=y.numpy().T; S=S+y; sf.write(f'dm_{n}.wav',y,s,subtype='FLOAT'); print(n,20*np.log10(y.std()))
print('residuo',20*np.log10((x-S).std()),'mezcla',20*np.log10(x.std()))
