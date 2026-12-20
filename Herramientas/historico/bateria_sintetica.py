import numpy as np, soundfile as sf, mido, librosa
W='C:/Users/grupo/OneDrive/Escritorio/Dime/'; SW=W+'Separacion_WAV/'
def midi(f):
    m=mido.MidiFile(W+'Mezcla/'+f); t=0; o=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: o.append((t,msg.velocity/127))
    return o
SN=midi('Golpes_caja.mid'); KK=midi('Golpes_bombo.mid')
sn=np.array([t for t,_ in SN]); kk=np.array([t for t,_ in KK])
H=0.955
# anchors: snares that sit on the half-bar lattice of a neighbour
anc=[sn[0]]
for t in sn[1:]:
    dt=t-anc[-1]; k=round(dt/H)
    if k>=1 and abs(dt-k*H)<0.12*k**0.5+0.05: anc.append(t)
anc=np.array(anc); print('anclas',len(anc),'de',len(sn))
grid=[]
for a,b in zip(anc[:-1],anc[1:]):
    k=max(1,round((b-a)/H)); grid+=list(np.linspace(a,b,k*6,endpoint=False))
last=anc[-1]; step=(anc[-1]-anc[-6])/round((anc[-1]-anc[-6])/H)/6
endt=kk.max()+0.3; t=last
while t<endt: grid.append(t); t+=step
first=anc[0]; t=first-step
st=(anc[5]-anc[0])/round((anc[5]-anc[0])/H)/6
pre=[]
while t>30.0: pre.append(t); t-=st
grid=np.array(sorted(pre+grid))
# phase: half-bar starts are grid[i] where i%6 matches the anchors
idx0=np.argmin(np.abs(grid-anc[0])); hb=grid[idx0%6::6]
# active half-bars: some kick or snare inside
act=lambda t0: ((kk>=t0-0.05)&(kk<t0+H)).any() or ((sn>=t0-0.05)&(sn<t0+H)).any()
hh=[]
for i,g in enumerate(grid):
    p=(i-idx0)%6; h0=g-((i-idx0)%6)*step
    if not act(h0): continue
    vel=[1.0,0.45,0.65,0.85,0.45,0.65][p]
    hh.append((g,vel))
# crashes: first entry + every 8 bars from entry, only where band is playing; and snapped original crash hits
cr=np.load('cr.npy')
bars=hb  # half-bars
crash=set()
for c,v in cr:
    j=np.argmin(np.abs(bars-c))
    if abs(bars[j]-c)<0.15 and v>-3: crash.add(round(bars[j],4))
crash.add(round(bars[np.argmin(np.abs(bars-30.17))],4))
crash=sorted(crash); print('platos',len(crash),' charles',len(hh))
np.save('synth_hh.npy',np.array(hh)); np.save('synth_cr.npy',np.array(crash))
# render
sr=44100; L=int(277.9*sr); out=np.zeros((L,2),'float32')
def load(f):
    z,s=sf.read(W+'Samples/'+f,dtype='float32'); z=np.stack([z,z],1) if z.ndim==1 else z[:,:2]
    if s!=sr: z=np.stack([librosa.resample(z[:,c],orig_sr=s,target_sr=sr) for c in (0,1)],1)
    return z/np.abs(z).max()
def put(z,ev,g,pan=0.0):
    pl=np.array([1-max(pan,0),1+min(pan,0)],'float32')
    for t,a in ev:
        i=int(t*sr); n=min(len(z),L-i); out[i:i+n]+=z[:n]*g*a**1.5*pl
put(load('Radioking Snare3.wav'),SN,0.5); put(load('20 Inch Kick4.wav'),KK,0.6)
put(load('Flat Hats 14 Inch Closed3.wav')[:int(0.2*sr)],hh,0.16,0.3)
put(load('HHXtreme Crash 19 Inch4.wav'),[(c,0.9) for c in crash],0.2,-0.3)
sf.write(SW+'Bateria_sintetica.wav',out,sr,subtype='FLOAT')
d=out[int(58*sr):int(88*sr)]; d=d/np.abs(d).max()*0.9
sf.write(SW+'Bateria_sintetica_trozo.wav',d,sr,subtype='PCM_24')
# full mix preview with the other stems
def rd(p,off=0.0):
    x,s=sf.read(p,dtype='float32'); x=x[:,:2]; y=np.zeros((L,2),'float32'); i=int(off*sr); n=min(len(x)-i,L) if off>=0 else 0
    y[:min(len(x),L)]=x[:L]; return y
voc=rd(SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav')
gtr=rd(SW+'1_Instrumentos/1_09 Dime (CD)_(Guitar).wav'); bas=rd(SW+'1_Instrumentos/1_09 Dime (CD)_(Bass).wav')
key=rd(SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav'); intro=rd(SW+'7_Teclados_xlance/Intro_v4_brillo_EQ.wav')
gate=np.clip((np.arange(L)/sr-29.0)/0.03,0,1)[:,None].astype('float32')
mix=voc*1.0+intro+(gtr*0.9+bas*1.0+key*0.9)*gate+out*1.1
mix=mix/np.abs(mix).max()*0.95
sf.write(SW+'Mezcla_prueba_bateria_sintetica.wav',mix,sr,subtype='PCM_24')
print('ok')
