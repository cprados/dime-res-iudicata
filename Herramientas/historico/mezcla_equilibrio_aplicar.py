import numpy as np, re
F='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/Dime - Mezcla.rpp'
s=open(F,encoding='utf-8').read()
gv=np.load('bal_gains.npy'); names=['Voz','Intro (sintetizador)','Teclado (marimba)','Guitarra','Bajo','Batería (del MP3, sincronizada)']
pans={'Teclado (marimba)':0.25}
def tblock(name):
    j=s.index(f'NAME {name}\n') if f'NAME {name}\n' in s else s.index(f'NAME "{name}"'); a=s.rindex('\n  <TRACK ',0,j)+1; b=s.index('\n  >\n',j); return a,b
for n,d in zip(names,gv):
    a,b=tblock(n); blk=s[a:b]
    blk=re.sub(r'\n    VOLPAN [^\n]*',f'\n    VOLPAN {10**(d/20):.6f} {pans.get(n,0.0)} -1 -1 1',blk,count=1)
    if n=='Voz': blk=re.sub(r'CHANMODE \d','CHANMODE 2',blk,count=1)
    s=s[:a]+blk+s[b:]; print('%-34s %+5.1f dB  pan %+.2f'%(n,d,pans.get(n,0.0)))
open(F,'w',encoding='utf-8').write(s)
