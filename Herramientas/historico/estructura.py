import numpy as np, soundfile as sf, mido
W='C:/Users/grupo/OneDrive/Escritorio/Dime/'; S=W+'Separacion_WAV/'; P=S+'2_Bateria_piezas/1_1_09 Dime (CD)_(Drums)_'
def midi(f):
    m=mido.MidiFile(W+'Mezcla/'+f); t=0; o=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: o.append(t)
    return np.array(o)
sn=midi('Golpes_caja.mid'); H=0.955
anc=[sn[0]]
for t in sn[1:]:
    dt=t-anc[-1]; k=round(dt/H)
    if k>=1 and abs(dt-k*H)<0.12*k**0.5+0.05: anc.append(t)
anc=np.array(anc)
hb=[]
for a,b in zip(anc[:-1],anc[1:]):
    k=max(1,round((b-a)/H)); hb+=list(np.linspace(a,b,k,endpoint=False))
hb.append(anc[-1]); hb=np.array(hb)
np.save('halfbars.npy',hb)
sr=44100
def lv(path):
    x=sf.read(path,dtype='float32')[0].mean(1); return [10*np.log10(np.mean(x[int(a*sr):int(b*sr)]**2)+1e-12) for a,b in zip(hb[:-1:2],hb[2::2])]
cr=lv(P+'(Crash).wav'); rd=lv(P+'(Ride).wav'); hh=lv(P+'(Hi-Hat).wav'); vo=lv(S+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav')
print('primera caja %.2f; medio compás desde la caja'%sn[0])
for i,(a,c,r,h,v) in enumerate(zip(hb[:-1:2],cr,rd,hh,vo)):
    print('%3d %6.2f  plato %5.1f  ride %5.1f  charles %5.1f  voz %5.1f %s'%(i,a,c,r,h,v,'#'*int(max(0,c+45)/2)))
