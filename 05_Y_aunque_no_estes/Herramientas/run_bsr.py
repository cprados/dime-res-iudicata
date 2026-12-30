import sys; from bsr import *
f,out=sys.argv[1:3]; x,s=sf.read('new.wav',dtype='float32'); m=load(f,512)
C=512*860
def sep2(m,x):
    st=int(C*.75)//512*512; n=len(x); X=np.pad(x,((C//4,C),(0,0))); o=np.zeros_like(X); w=np.zeros((len(X),1),'f4'); win=(np.hanning(C+2)[1:-1]).astype('f4')[:,None]+1e-4; T=time.time(); P=list(range(0,len(X)-C+1,st))
    for i,a in enumerate(P):
        with torch.inference_mode(): y=m(torch.from_numpy(X[a:a+C].T.copy())[None]).reshape(2,-1).numpy().T
        k=len(y); o[a:a+k]+=y*win[:k]; w[a:a+k]+=win[:k]; print(out,i+1,len(P),round(time.time()-T),flush=True)
    return (o/np.maximum(w,1e-6))[C//4:C//4+n]
y=sep2(m,x); sf.write(out,y,s,subtype='FLOAT'); print('HECHO',out)
