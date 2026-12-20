import re, uuid, mido, numpy as np
F='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/Dime - Mezcla.rpp'; M='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'
s=open(F,encoding='utf-8').read()
g=lambda: '{'+str(uuid.uuid4()).upper()+'}'
L=277.87
# 1) unmute everything except the CD reference
blocks=s.split('  <TRACK ')
for i in range(1,len(blocks)):
    if 'Referencia: CD original' not in blocks[i]:
        blocks[i]=blocks[i].replace('MUTESOLO 1 0 0','MUTESOLO 0 0 0',1)
s='  <TRACK '.join(blocks)
# 2) drums -> version without snare, + ducking envelope after each snare hit
s=s.replace('NAME "Batería completa"','NAME "Batería (sin caja)"')
s=s.replace('NAME "1_09 Dime (CD)_(Drums).wav"','NAME "Batería sin caja"')
s=s.replace(r'Separacion_WAV\1_Instrumentos\1_09 Dime (CD)_(Drums).wav',r'Separacion_WAV\8_Bateria_sin_caja.wav')
def hits(path):
    m=mido.MidiFile(path); t=0; out=[]
    for msg in m:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: out.append(t)
    return out
sn=hits(M+'Golpes_caja.mid')
dip=10**(-9/20); pts=['      PT 0 1 0']
for i,t in enumerate(sn):
    nxt=sn[i+1] if i+1<len(sn) else 1e9
    a,b,c,d=t+0.035,t+0.07,min(t+0.30,nxt-0.03),min(t+0.36,nxt-0.005)
    if c<=b: continue
    pts+=[f'      PT {a:.4f} 1 0',f'      PT {b:.4f} {dip:.4f} 0',f'      PT {c:.4f} {dip:.4f} 0',f'      PT {d:.4f} 1 0']
env='    <VOLENV2\n      EGUID '+g()+'\n      ACT 1 -1\n      VIS 1 1 1\n      LANEHEIGHT 0 0\n      ARM 0\n      DEFSHAPE 0 -1 -1\n'+'\n'.join(pts)+'\n    >\n'
tid='{A0B78F04-0CC8-43B5-9047-20C4717ED89E}'
anchor=f'    TRACKID {tid}\n'
assert anchor in s; s=s.replace(anchor, anchor+env,1)
# 3) new MIDI tracks inside the drum folder (before "Caja (refuerzo)", which closes the folder) ; mute old snare reinforcement
def midi_item(path,note,name):
    m=mido.MidiFile(path); tr=[t for t in m.tracks if any(x.type=='note_on' for x in t)][0]
    lines=[]; 
    for msg in tr:
        if msg.type in ('note_on','note_off'):
            st=(0x90 if (msg.type=='note_on' and msg.velocity>0) else 0x80)|9
            lines.append(f'        E {msg.time} {st:02x} {msg.note:02x} {msg.velocity if st&0xF0==0x90 else 0:02x}')
    lines.append('        E 960 b0 7b 00')
    return f'''    <ITEM
      POSITION 0
      LENGTH {L:.6f}
      LOOP 0
      NAME "{name}"
      IGUID {g()}
      <SOURCE MIDI
        HASDATA 1 960 QN
'''+'\n'.join(lines)+'''
      >
    >'''
def trk(name,col,item):
    return f'''  <TRACK {g()}
    NAME "{name}"
    PEAKCOL {col}
    VOLPAN 0.5 0 -1 -1 1
    MUTESOLO 0 0 0
    ISBUS 0 0
    NCHAN 2
    TRACKID {g()}
{item}
  >
'''
new=trk('Caja nueva (Sitala)',(60<<16|60<<8|230)|0x1000000,midi_item(M+'Golpes_caja.mid',38,'Golpes caja'))+trk('Bombo nuevo (Sitala)',(40<<16|40<<8|170)|0x1000000,midi_item(M+'Golpes_bombo.mid',36,'Golpes bombo'))
i=s.index('  <TRACK {9B89FF66-2874-4ED9-B308-9E7DE95A640E}')
s=s[:i]+new+s[i:]
j=s.index('NAME "Caja (refuerzo)"'); k=s.index('MUTESOLO 0 0 0',j); s=s[:k]+'MUTESOLO 1 0 0'+s[k+len('MUTESOLO 0 0 0'):]
open(F,'w',encoding='utf-8').write(s)
print('golpes caja',len(sn),' puntos de envolvente',len(pts))
print('<',s.count('\n  <TRACK '),'pistas; balance <>:', sum(1 for l in s.splitlines() if l.strip().startswith('<')), sum(1 for l in s.splitlines() if l.strip()=='>'))
