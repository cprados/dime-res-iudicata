import numpy as np, soundfile as sf, mido, librosa
W='C:/Users/grupo/OneDrive/Escritorio/Dime/'; SW=W+'Separacion_WAV/'
OFF=-0.008
def midi(f):
    m=mido.MidiFile(W+'Mezcla/'+f); t=0; o=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: o.append((t,msg.velocity/127))
    return o
SN=midi('Golpes_caja.mid'); KK=midi('Golpes_bombo.mid')
sn=np.array([t for t,_ in SN]); kk=np.array([t for t,_ in KK])
hb=np.load('halfbars.npy')
# eighth-note grid: 6 per half-bar, extend to the end
grid=[]
for a,b in zip(hb[:-1],hb[1:]): grid+=list(np.linspace(a,b,6,endpoint=False))
step=np.median(np.diff(hb[-8:]))/6; t=hb[-1]
while t<kk.max()+0.4: grid.append(t); t+=step
grid=np.array(grid)
choruses=[(hb[33],hb[48]),(hb[81],hb[112]),(hb[152],hb[184])]
print('estribillos:',[(round(a,1),round(b,1)) for a,b in choruses])
inch=lambda t: any(a-0.01<=t<b-0.01 for a,b in choruses)
act=lambda t0: ((kk>=t0-0.05)&(kk<t0+0.96)).any() or ((sn>=t0-0.05)&(sn<t0+0.96)).any()
hh=[]; cr=[]
for i,g in enumerate(grid):
    p=i%3; h0=grid[i-(i%6)]
    if not act(h0): continue
    if p==0: hh.append((g,0.9 if not inch(g) else 0.5))
    elif p==2: hh.append((g,0.55 if not inch(g) else 0.3))
    if p==0 and inch(g): cr.append((g,0.55))
# accent crashes at section starts
for t in [hb[0],hb[16],hb[56],hb[120],hb[136],hb[184]]+[a for a,b in choruses]:
    cr.append((t,1.0))
print('charles',len(hh),'platos',len(cr))
np.save('synth2_hh.npy',np.array(hh)); np.save('synth2_cr.npy',np.array(cr))
sr=44100; L=int(277.9*sr); out=np.zeros((L,2),'float32')
def load(f,maxs=None):
    z,s=sf.read(W+'Samples/'+f,dtype='float32'); z=np.stack([z,z],1) if z.ndim==1 else z[:,:2]
    if s!=sr: z=np.stack([librosa.resample(z[:,c],orig_sr=s,target_sr=sr) for c in (0,1)],1)
    z=z/np.abs(z).max()
    if maxs: n=int(maxs*sr); z=z[:n]*np.linspace(1,0,n)[:,None]**2
    return z
def put(z,ev,g,pan=0.0):
    pl=np.array([1-max(pan,0),1+min(pan,0)],'float32')
    for t,a in ev:
        i=int((t+OFF)*sr); n=min(len(z),L-i); out[i:i+n]+=z[:n]*g*a**1.5*pl
put(load('Radioking Snare3.wav'),SN,0.5); put(load('20 Inch Kick4.wav'),KK,0.6)
put(load('Flat Hats 14 Inch Closed3.wav',0.2),hh,0.2,0.3)
put(load('HHXtreme Crash 19 Inch4.wav',1.6),[c for c in cr if c[1]<1],0.14,-0.3)
put(load('HHXtreme Crash 19 Inch4.wav'),[c for c in cr if c[1]>=1],0.2,-0.3)
sf.write(SW+'Bateria_sintetica_v2.wav',out,sr,subtype='FLOAT')
d=out[int(52*sr):int(82*sr)]; sf.write(SW+'Bateria_sintetica_v2_trozo.wav',d/np.abs(d).max()*0.9,sr,subtype='PCM_24')
def rd(p):
    x=sf.read(p,dtype='float32')[0][:,:2]; y=np.zeros((L,2),'float32'); y[:min(len(x),L)]=x[:L]; return y
voc=rd(SW+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav')
gtr=rd(SW+'1_Instrumentos/1_09 Dime (CD)_(Guitar).wav'); bas=rd(SW+'1_Instrumentos/1_09 Dime (CD)_(Bass).wav')
key=rd(SW+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav'); intro=rd(SW+'7_Teclados_xlance/Intro_v4_brillo_EQ.wav')
gate=np.clip((np.arange(L)/sr-29.0)/0.03,0,1)[:,None].astype('float32')
mix=voc+intro+(gtr*0.9+bas+key*0.9)*gate+out*1.1; mix=mix/np.abs(mix).max()*0.95
sf.write('mix_v2.wav',mix,sr,subtype='PCM_16')
