import numpy as np, soundfile as sf, scipy.signal as ss, mido
S='C:/Users/grupo/OneDrive/Escritorio/Dime/Separacion_WAV/2_Bateria_piezas/1_1_09 Dime (CD)_(Drums)_'
gs=np.load('cd_beats.npy'); db=gs[1::4]; L=277.87
pts=[(0.0,6*60/(db[0]/16))]+[(db[i],6*60/(db[i+1]-db[i])) for i in range(len(db)-1)]
TPQ=960
def t2tick(t):
    q=0.0; 
    for i,(t0,b) in enumerate(pts):
        t1=pts[i+1][0] if i+1<len(pts) else 1e9
        if t<=t1: return int(round((q+(t-t0)*b/60)*TPQ))
        q+=(t1-t0)*b/60
def hits(name,minsep,rel_db):
    x,sr=sf.read(S+f'({name}).wav',dtype='float64'); x=x.mean(1)
    env=np.abs(ss.hilbert(x)); k=int(0.002*sr); env=np.convolve(env,np.ones(k)/k,'same')
    h=int(0.001*sr); e=env[::h]
    ref=np.percentile(e[e>0],99.5); thr=ref*10**(rel_db/20)
    pk,pr=ss.find_peaks(e,height=thr,distance=int(minsep/0.001),prominence=thr*0.5)
    # onset = point before peak where envelope crosses 30% of peak
    t=[]; v=[]
    for p in pk:
        a=p
        while a>0 and e[a]>0.3*e[p] and p-a<30: a-=1
        t.append(a*0.001); v.append(e[p])
    v=np.array(v); vel=np.clip(40+87*(20*np.log10(v/ref)+18)/18,30,127).astype(int)
    return np.array(t),vel
mf=mido.MidiFile(ticks_per_beat=TPQ); tm=mido.MidiTrack(); mf.tracks.append(tm)
tm.append(mido.MetaMessage('time_signature',numerator=12,denominator=8,time=0)); prev=0
for t,b in pts:
    tk=t2tick(t); tm.append(mido.MetaMessage('set_tempo',tempo=int(60e6/b),time=tk-prev)); prev=tk
for name,note,minsep,rel in [('Snare',38,0.09,-16),('Kick',36,0.09,-16)]:
    t,vel=hits(name,minsep,rel); t=t[t>29.0]; vel=vel[-len(t):] if len(t) else vel
    print(f'{name}: {len(t)} golpes, velocidad media {vel.mean():.0f}')
    tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('track_name',name=name,time=0)); ev=[]
    for ti,vi in zip(t,vel): a=t2tick(ti); ev+= [(a,1,vi),(a+TPQ//8,0,0)]
    ev.sort(); prev=0
    for tk,on,vi in ev: tr.append(mido.Message('note_on' if on else 'note_off',note=note,velocity=int(vi),channel=9,time=tk-prev)); prev=tk
    single=mido.MidiFile(ticks_per_beat=TPQ); single.tracks.append(tm); single.tracks.append(tr)
    single.save(f'C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/{ {"Snare":"Golpes_caja","Kick":"Golpes_bombo"}[name] }.mid')
