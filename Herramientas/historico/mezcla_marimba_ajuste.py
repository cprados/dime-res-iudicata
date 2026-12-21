import re,importlib.util
s=importlib.util.spec_from_file_location('v4','mezcla_marimba_y_voz_intro.py'); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
v.make('C',3,-6,-6,0.8)
t=open('v4_C.rpp','rb').read().decode()
# dobles laterales de la intro: +3 en vez de +5
t=t.replace('PT 0 %.6f 0'%v.db(5),'PT 0 %.6f 0'%v.db(3)).replace('PT 30 %.6f 0'%v.db(5),'PT 30 %.6f 0'%v.db(3))
open('v4_C.rpp','wb').write(t.encode())
# pistas solas, sin master, para ver picos
def solo(tag,names):
    L=t.split('\r\n'); cur=None; m=False
    for i,l in enumerate(L):
        if l.startswith('  <TRACK'): cur=L[i+1].strip()[5:].strip('"')
        if cur and l.startswith('    MUTESOLO'): L[i]='    MUTESOLO %d 0 0'%(0 if cur in names else 1)
        if cur is None and l.startswith('  MASTER_FX'): L[i]='  MASTER_FX 0'
        if l.startswith('  RENDER_FILE'): L[i]=l.replace('v4_C','v4_'+tag)
    open('v4_%s.rpp'%tag,'wb').write('\r\n'.join(L).encode())
solo('mar',['Teclado (marimba)']); solo('viz',['Voz intro (cuerpo)'])
