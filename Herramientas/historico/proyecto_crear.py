import numpy as np, uuid, os, soundfile as sf
D='C:/Users/grupo/OneDrive/Escritorio/Dime'; S=D+'/Separacion_WAV'; OUT=D+'/Mezcla'; os.makedirs(OUT,exist_ok=True)
gs=np.load('cd_beats.npy'); db=gs[1::4]            # compases (downbeats) desde que entra la banda
L=sf.info(D+'/CD/09 Dime (CD).wav').duration
intro_bars=16; bar0=db[0]/intro_bars
def bpm(dur): return 6*60/dur                      # 12/8: 6 negras por compás; Reaper cuenta BPM en negras
pts=[(0.0,bpm(bar0))]+[(db[i],bpm(db[i+1]-db[i])) for i in range(len(db)-1)]
g=lambda: '{'+str(uuid.uuid4()).upper()+'}'
def col(r,gr,b): return (b<<16|gr<<8|r)|0x1000000
def item(path,pos,soffs,length,fin=0.0,fout=0.0,name=None):
    return f'''    <ITEM
      POSITION {pos:.6f}
      LENGTH {length:.6f}
      FADEIN 1 {fin:.4f} 0 1 0 0 0
      FADEOUT 1 {fout:.4f} 0 1 0 0 0
      NAME "{name or os.path.basename(path)}"
      SOFFS {soffs:.6f}
      IGUID {g()}
      <SOURCE WAVE
        FILE "{path.replace('/', chr(92))}"
      >
    >'''
def track(name,color,items,vol=1.0,bus=(0,0),pan=0.0):
    return f'''  <TRACK {g()}
    NAME "{name}"
    PEAKCOL {color}
    VOLPAN {vol:.6f} {pan:.3f} -1 -1 1
    MUTESOLO 0 0 0
    ISBUS {bus[0]} {bus[1]}
    NCHAN 2
    TRACKID {g()}
'''+'\n'.join(items)+'\n  >'
I=S+'/1_Instrumentos/1_09 Dime (CD)_'; P=S+'/2_Bateria_piezas/1_1_09 Dime (CD)_(Drums)_'
band=29.0   # entra el redoble (29.25 s); las pistas separadas empiezan aquí
def from_band(p,name=None): return item(p,band,band,L-band,0.03,0.5,name)
db_=dict(vol=0.7)
tracks=[
 track('Voz',col(230,180,40),[item(S+'/3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav',0,0,L)]),
 track('Intro (sintetizador)',col(150,110,220),[item(S+'/7_Teclados_xlance/Intro_v4_brillo_EQ.wav',0,0,29.6,0,0.3,'Intro')]),
 track('Teclado (marimba)',col(120,90,210),[from_band(S+'/7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav','Teclado')]),
 track('Guitarra',col(220,110,50),[from_band(I+'(Guitar).wav')]),
 track('Bajo',col(60,150,220),[from_band(I+'(Bass).wav')]),
 track('BATERÍA',col(200,60,60),[],bus=(1,1)),
 track('Batería completa',col(200,60,60),[from_band(I+'(Drums).wav')]),
 track('Bombo (refuerzo)',col(170,40,40),[from_band(P+'(Kick).wav')],vol=0.5),
 track('Caja (refuerzo)',col(170,40,40),[from_band(P+'(Snare).wav')],vol=0.5,bus=(2,-1)),
 track('Referencia: CD original (mute)',col(120,120,120),[item(D+'/CD/09 Dime (CD).wav',0,0,L,name='CD original')]),
]
tracks[-1]=tracks[-1].replace('MUTESOLO 0 0 0','MUTESOLO 1 0 0')
tempo='\n'.join(f'    PT {t:.6f} {b:.6f} 1'+(' 524300 0 1' if i==0 else '') for i,(t,b) in enumerate(pts))
markers=[(0,'Intro'),(db[0],'Entra la banda (estrofa)'),(262.35,'Final: el bajo sigue en la guitarra')]
mk='\n'.join(f'  MARKER {i+1} {t:.6f} "{n}" 0' for i,(t,n) in enumerate(markers))
rpp=f'''<REAPER_PROJECT 0.1 "7.86/win64" 1766246400
  RIPPLE 0
  SAMPLERATE 44100 0 0
  TEMPO {pts[0][1]:.6f} 12 8
  PLAYRATE 1 0 0.25 4
  <TEMPOENVEX
    EGUID {g()}
    ACT 1 -1
    VIS 1 0 1
    LANEHEIGHT 0 0
    ARM 0
    DEFSHAPE 1 -1 -1
{tempo}
  >
{mk}
''' + '\n'.join(tracks) + '\n>\n'
open(OUT+'/Dime - Mezcla.rpp','w',encoding='utf-8').write(rpp)
print('proyecto escrito; compases detectados:',len(db),' tempo intro %.1f BPM(negras) = %.1f por negra con puntillo'%(pts[0][1],pts[0][1]/1.5))
print('rango tempo banda: %.1f-%.1f (negra con puntillo)'%(min(b for _,b in pts[1:])/1.5,max(b for _,b in pts[1:])/1.5))
missing=[l for l in rpp.splitlines() if 'FILE "' in l and not os.path.exists(l.split('"')[1].replace(chr(92),'/'))]
print('archivos que no existen:',missing or 'ninguno')
