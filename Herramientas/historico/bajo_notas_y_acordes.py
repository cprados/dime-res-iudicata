import numpy as np,soundfile as sf,scipy.signal as ss
B="C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/"
NN="C C# D Eb E F F# G Ab A Bb B".split(); nm=lambda m:NN[int(m)%12]+str(int(m)//12-1)
T=np.load(B+'bajo/T.npy'); t,f,q,r=T.T; m=69+12*np.log2(f/440); db=20*np.log10(r+1e-9); ref=np.percentile(db,90)
ok=(q<.25)&(db>ref-24)
dev=(m[ok&(q<.08)]+.5)%1-.5; print('afinacion global cents: mediana %.0f, p10 %.0f p90 %.0f'%tuple(100*np.percentile(dev,[50,10,90]))); tun=np.median(dev)
# segmentar: tramos de afinacion continua y ataques
seg=[]; cur=[]
def close():
    global cur
    if len(cur)>=6: seg.append(cur)
    cur=[]
for i in range(len(t)):
    if not ok[i]: 
        if cur and i-cur[-1]>4: close()
        continue
    if cur and (abs(m[i]-np.median(m[cur[-8:]]))>.55): close()
    if cur and i>6 and db[i]-db[i-5:i].min()>5 and i-cur[0]>10: close()
    cur.append(i)
close()
bt=np.load(B+'cd_beats.npy'); out=[]
for s in seg:
    s=np.array(s); a,b=t[s[0]],t[s[-1]]; c=s[len(s)//5:max(len(s)//5+3,int(len(s)*.85))]; mm=np.median(m[c])-tun
    k=np.interp(a,bt,np.arange(len(bt))); out.append((a,b,mm,db[s].max()-ref,k,m[c].std(),np.median(q[c])))
O=np.array(out); np.save(B+'bajo/N.npy',O); print(len(O),'notas')
h=lambda n:sf.read(f"C:/Users/grupo/OneDrive/Escritorio/Dime/02_Pistas_separadas/{n}.wav")
X=[ss.resample_poly(h(n)[0].mean(1),1,8) for n in ('Guitarra','Marimba')]; sr=44100/8
def chroma(a,b):
    v=np.zeros(12)
    for x in X:
        s=x[int(a*sr):int(b*sr)]; S=np.abs(np.fft.rfft(s*np.hanning(len(s)),1<<15)); fr=np.fft.rfftfreq(1<<15,1/sr); g=(fr>125)&(fr<1100); p=69+12*np.log2(fr[g]/440)
        w=np.zeros(12); np.add.at(w,np.round(p).astype(int)%12,S[g]**2); v+=np.sqrt(w)/np.sqrt(w).max()
    return v/v.max()
for bar in range(0,len(bt)-4,4):
    a,b=bt[bar],bt[bar+4]; cs=[]
    for u,v in ((a,bt[bar+2]),(bt[bar+2],b)):
        c=chroma(u,v); cs.append(' '.join(NN[i] for i in np.argsort(-c)[:5]))
    ns=O[(O[:,4]>=bar-.2)&(O[:,4]<bar+3.8)]
    print('%3d %d:%05.2f [%s | %s] '%(bar//4,a//60,a%60,*cs),' '.join('%s%+03.0f@%.1f/%d'%(nm(round(n[2])),100*(n[2]-round(n[2])),n[4]-bar+1,1000*(n[1]-n[0])) for n in ns))
