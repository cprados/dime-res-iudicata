import re
M='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'; S='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/'
def names(L): return [L[i+1].strip()[5:].strip('"') for i,l in enumerate(L) if l.startswith('  <TRACK')]
def split(t,tag,voz,win=(0,75)):
    """voz=True: solo pistas de voz; False: solo banda. Sin master, reverb fuera, 0-75 s"""
    L=t.split('\r\n'); cur=None
    for i,l in enumerate(L):
        if l.startswith('  <TRACK'): cur=L[i+1].strip()[5:].strip('"')
        if cur and l.startswith('    MUTESOLO') and l.split()[1]=='0':
            isv=cur.startswith('Voz')
            if cur=='Reverb' or (isv!=voz and cur!='BATERÍA'): L[i]='    MUTESOLO 1 0 0'
        if cur is None and l.startswith('  MASTER_FX'): L[i]='  MASTER_FX 0'
        if l.startswith('  RENDER_RANGE'): L[i]='  RENDER_RANGE 0 %g %g 2 1000'%win
        if l.startswith('  RENDER_FILE'): L[i]='  RENDER_FILE "%s"'%(S+'v4_%s.wav'%tag).replace('/','\\')
    open(S+'v4_%s.rpp'%tag,'wb').write('\r\n'.join(L).encode())
